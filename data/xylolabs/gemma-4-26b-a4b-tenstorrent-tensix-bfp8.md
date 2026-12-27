# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8 es un paquete de pesos cuantizados en formato *block floating point* (BFP) del modelo google/gemma-4-26B-A4B, preparado por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (Wormhole y Blackhole, ISA Tensix) mediante su runtime tensix-runner y los kernels tensix-kernels sobre tt-metal/ttnn/tt-forge. No es un modelo nuevo entrenado desde cero, sino una reformulacion de los pesos del Gemma 4 26B-A4B (arquitectura Mixture-of-Experts con 26B parametros totales y ~4B activos por token, segun el nombre) para aprovechar las unidades de computo en bloque del hardware Tensix.

El paquete ofrece dos variantes: BFP4 (`bfp4-packed/`, 17,926 GB empaquetados, KL media 0,04541) y BFP8 (`bfp8-packed/`, 30,168 GB empaquetados, KL media 0,00268). La cuantizacion afecta a atencion, MLP y expertos enrutados (bfloat4_b o bfloat8_b), manteniendo el resto en bf16. El pipeline declarado es `image-text-to-text`, es decir, soporta entrada multimodal de imagen y texto. Es relevante porque muestra un flujo real de despliegue de un LLM/MoE grande sobre silicio no-NVIDIA con metricas publicas de fidelidad (KL) y de rendimiento en tokens por segundo y Julios por token.

La licencia es Apache 2.0, coherente con el modelo base. El repositorio ocupa 44,0 GB y su uso esta orientado a entornos con NPU Tenstorrent; no esta pensado para ejecutarse directamente con transformers/GPU convencionales sin desempaquetar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (derivada de google/gemma-4-26B-A4B); pesos empaquetados en block floating point para Tensix |
| Parametros totales | 26B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | Aproximadamente 4B por token (segun sufijo A4B del nombre; no verificado) |
| Longitud de contexto | No disponible (la model card cita pruebas con `d4096`, es decir, decodificacion con 4096 tokens de contexto) |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block floating point) en atencion, MLP y expertos enrutados; resto en bf16 |
| Idiomas soportados | No disponible (la evaluacion KL incluye WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B, un Mixture-of-Experts de 26B parametros totales con aproximadamente 4B activos, segun la nomenclatura, y capacidad de entrada de imagen y texto. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento en block floating point (GPTQ segun la referencia al repositorio tensix-bfp-gptq) que sustituye atencion, capas MLP y expertos enrutados por tensores `bfloat4_b` o `bfloat8_b`, dejando el resto en `bf16`. Esta representacion coincide con el formato nativo de las unidades Tensix de Tenstorrent.

La fidelidad de la cuantizacion se reporta como divergencia KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,04541 para BFP4 y 0,00268 para BFP8, lo que indica que la variante BFP8 es casi indistinguible del modelo en BF16 en terminos de distribucion de salida. En pruebas de decodificacion greedy de 32 tokens, el runtime reproduce la salida de transformers en 32/32 casos con una correlacion PCC por capa >= 0,999977. No se describe en la informacion disponible el dataset de entrenamiento del modelo base, ni detalles de RLHF/DPO, ni innovaciones como decodificacion especulativa (la model card indica explicitamente que las pruebas se hicieron con MTP desactivado).

## Capacidades

- Generacion de texto en el modelo base; el pipeline declarado es `image-text-to-text`, de modo que acepta imagenes y texto como entrada.
- Razonamiento y generacion de codigo heredados del Gemma 4 26B-A4B (no se detallan capacidades especificas en la model card).
- Soporte multimodal (imagen + texto) en Tenstorrent Blackhole mediante `tensix-runner` v0.2.0 o superior con la opcion `--image`.
- Ejecucion optimizada en NPU Tensix (Wormhole y Blackhole) con soporte de tensor parallelism (TP2 y TP4).
- Desempaquetado a BF16 para inspeccion o uso fuera de la NPU mediante tensix-bfp-gptq.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Inferencia local sobre NPU Tenstorrent Blackhole (TT-QuietBox 2): con 1 chip y la variante BFP4 se obtienen 89,28 tok/s en generacion (tg128) y hasta 105,24 tok/s con TP4, con un consumo medido de 62,4 W y 0,612 J/tok en el caso de 1 chip, lo que convierte al paquete en una opcion viable para despliegues con restriccion energetica.
- Servidores de bajo consumo para generacion de texto en produccion: el rango de 0,6 a 1,6 J/tok y potencias de placa de 62,4 W (1 chip) a 199,6 W (4 chips) permite planificar costes energeticos por token en granjas de NPU.
- Evaluacion y benchmarking de silicio alternativo a GPU: las metricas publicadas (pp512, tg128, d4096, steady) sirven para comparar Tenstorrent frente a GPU en tareas de prompt processing y decodificacion a 4096 tokens de contexto.
- Aplicaciones multimodal de imagen y texto en edge/on-premise: usando `--image` con tensix-runner v0.2.0+, el modelo puede atender consultas sobre imagenes en entornos sin GPU NVIDIA.
- Despliegue en pipelines de agentes de codigo mediante el prompt de arranque incluido en la model card, que instruye a un agente para ejecutar el modelo en tensix-runner.
- Flujo de investigacion sobre cuantizacion block floating point: reproducir las cifras de KL (0,04541 en BFP4, 0,00268 en BFP8) y comparar fidelidad entre representaciones, util para validar tecnicas de cuantizacion en modelos MoE de ~26B.
- Pruebas de conformidad numerica: la coincidencia 32/32 greedy contra transformers con PCC >= 0,999977 por capa permite usarla como referencia de validacion de kernels Tensix.

## Benchmarks y rendimiento

Rendimiento de inferencia en Tenstorrent Blackhole p300c (limite de placa 180 W), batch 1, decodificacion trazada simple con MTP desactivado, medido con tensix-runner del 15 al 18 de diciembre de 2026 y tensix-kernels del 14 al 17 de diciembre de 2026 sobre TT-NN 0.83.0:

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| bfp4-packed | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| bfp4-packed | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |
| bfp8-packed | 2 (TP2) | 2.639,21 | 87,51 | 83,47 | 101,87 | 120,4 | 1,181 |

Fidelidad de la cuantizacion (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| bfp4-packed | Atencion, MLP y expertos enrutados bfloat4_b; resto bf16 | 17,926 | 0,04541 |
| bfp8-packed | Atencion, MLP y expertos enrutados bfloat8_b; resto bf16 | 30,168 | 0,00268 |

Validacion funcional: coincidencia greedy-32 con transformers 32/32 en todas las filas, con PCC por capa >= 0,999977. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU Tenstorrent Wormhole y Blackhole (ISA Tensix); las mediciones publicadas se hicieron en Blackhole p300c (limite de placa 180 W) y en TT-QuietBox 2.
- RAM de dispositivo/repositorio: 44,0 GB totales en el repo; la variante BFP4 empaquetada ocupa 17,926 GB y la BFP8 30,168 GB, mas los ficheros bf16 restantes hasta el total.
- Opciones de despliegue: tensix-runner (runtime CLI, version v0.2.0+ para entrada de imagen con `--image`) y tensix-kernels sobre tt-metal/ttnn (probado con TT-NN 0.83.0). No se indica soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Escalado multi-chip: TP2 y TP4 soportados; con TP2 y BFP4 se alcanzan 103,71 tok/s de decodificacion, y con TP4 105,24 tok/s con un coste energetico mayor (1,620 J/tok).
- Rendimiento y latencia: prompt processing de 2.519,67 a 3.338,33 tok/s (pp512); decodificacion de 87,51 a 105,24 tok/s segun variante y numero de chips; decodificacion con 4096 tokens de contexto entre 80,54 y 99,80 tok/s.
- No hay datos publicados de ejecucion en GPU consumer (RTX 4090, etc.) para esta variante empaquetada; el formato esta orientado a NPU Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8 (este) | 26B totales / ~4B activos (no verificado) | No disponible (pruebas a d4096) | BFP4 y BFP8 packed (bfloat4_b/bfloat8_b) | NPU Tenstorrent Wormhole/Blackhole | Apache 2.0 | Hugging Face, 29 descargas, 1 like |
| google/gemma-4-26B-A4B (base) | 26B totales / ~4B activos (no verificado) | No disponible | Pesos BF16 originales | GPU u otros aceleradores | Apache 2.0 | Disponible en Hugging Face |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La variante BFP4 introduce una divergencia KL media de 0,04541 frente al modelo base; puede ser aceptable para generacion abierta pero conviene evaluar tareas sensibles con la variante BFP8 (KL 0,00268).
- Los pesos estan empaquetados para Tensix; ejecutarlos en GPU o CPU requiere desempaquetar a BF16 con tensix-bfp-gptq y disponer de memoria suficiente para el modelo en BF16.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- No se indican idiomas soportados formalmente; la evaluacion KL incluye coreano, pero no hay lista de idiomas verificada.
- El proyecto es comunitario y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Las mediciones de rendimiento corresponden a compilaciones concretas de tensix-runner (2026-12-15 a 2026-12-18), tensix-kernels (2026-12-14 a 2026-12-17) y TT-NN 0.83.0; cambios de version pueden alterar los resultados.
- Se midio con MTP desactivado (decodificacion trazada simple) y batch 1, por lo que no se documenta rendimiento con batching ni con decodificacion especulativa.
- La entrada multimodal requiere tensix-runner v0.2.0 o superior; versiones anteriores solo soportan texto.
- El recuento de parametros (26B totales / ~4B activos) proviene del nombre del modelo y no ha sido verificado; no debe usarse para inferir tamano de pesos o VRAM.
- No se han publicado benchmarks academicos de calidad (MMLU, HumanEval, GSM8K) de esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Guia de ejecucion Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de empaquetado/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
- LICENSE y NOTICE (modificaciones respecto al modelo base): incluidos en el repositorio
