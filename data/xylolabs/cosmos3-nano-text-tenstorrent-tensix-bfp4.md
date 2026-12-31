# Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 es una version cuantizada del backbone de texto de nvidia/Cosmos3-Nano, empaquetada como teselas Tensix en formato packed para ejecutarse en NPUs de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc. El modelo resuelve un problema concreto de despliegue: llevar un modelo de texto de gran tamano a hardware Tensix con cuantizacion de bloques en punto flotante (block floating point), usando los formatos de la propia pila de Tenstorrent (bfloat4_b y bfloat8_b).

La variante BFP4 empaqueta atencion y MLP en bfloat4_b y mantiene el resto en bf16, ocupando 6,409 GB empaquetado (frente a 9,881 GB de la variante BFP8). Se distribuye en safetensors con la libreria transformers y licencia OpenMDW-1.1, heredada del modelo base nvidia/Cosmos3-Nano y con terminos Apache 2.0 adicionales (UPSTREAM_QWEN_LICENSE) porque NVIDIA identifica Qwen3-VL-8B como fuente de inicializacion en Cosmos 3, tabla 2.

Su relevancia es doble: por un lado, es una de las pocas cuantizaciones publicadas especificamente para el stack tt-metal/ttnn/tt-forge; por otro, su ficha reporta benchmarks reales sobre Blackhole p300c con metricas de calidad (KL medio de 0,03028 sobre 16.272 posiciones frente a bf16) y de rendimiento (hasta 7.570,38 tokens/s de prefill pp512 y 126,35 tokens/s de decode en TP2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto del modelo base nvidia/Cosmos3-Nano); atencion y MLP en bfloat4_b sobre teselas Tensix |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no se infiere de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y variante BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (con terminos Apache 2.0 heredados de Qwen3-VL-8B en UPSTREAM_QWEN_LICENSE) |
| Formato de pesos | safetensors empaquetados en directorios text-bfp4-packed/ y text-bfp8-packed/; tambien generable la variante descomprimida text-bfp4-bf16 con python -m tensix_bfp.packed unpack |

Datos adicionales: tamano del repo 13,8 GB; tamano empaquetado de la carpeta BFP4 6,409 GB y de la BFP8 9,881 GB; pipeline text-generation; fecha de creacion 2026-11-11 y ultima actualizacion 2026-12-29; 20 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del modelo base, solo su origen: nvidia/Cosmos3-Nano, un modelo multimodal cuyo backbone de texto esta cuantizado aqui. La ficha indica que NVIDIA identifica Qwen3-VL-8B como fuente de inicializacion en la tabla 2 del informe de Cosmos 3, por lo que la lineage del backbone de texto pasa por un transformer de la familia Qwen3-VL. No se publican datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO) ni en la ficha ni en la informacion disponible.

La innovacion tecnica de esta version es el formato: la cuantizacion no es de enteros (GPTQ/AWQ) sino de bloques en punto flotante (block floating point) en los formatos propios de Tenstorrent, bfloat4_b y bfloat8_b. Los pesos se empaquetan en teselas Tensix y se ejecutan con la pila tt-metal/ttnn/tt-forge a traves de tensix-runner y los kernels versionados en tensix-kernels (rama v0.4.0). La primera ejecucion compila los kernels. Como salvaguarda de calidad, la ficha reporta un KL medio sobre 16.272 posiciones (texto plano y con plantilla de chat) de 0,03028 en BFP4 y 0,00078 en BFP8, frente al modelo original en bf16.

## Capacidades

- Generacion de texto en ingles segun los ejemplos de la ficha (por ejemplo, la pregunta "What is the capital of France?"), con decodificacion greedy que coincide con transformers: 32/32 en BFP4 y BFP8 con TP4 y 31+1/32 en BFP8 con 1 chip y TP2.
- Trazado de ejecucion (opcion --trace) y soporte de MTP citado en los benchmarks, aunque las metricas reportadas usan decodificacion trazada simple con MTP desactivado.
- Inferencia en paralelo de tensores TP2 y TP4 con FABRIC_1D_RING sobre TT-QuietBox 2 (Blackhole).
- Soporte de ejecucion con oTensix (comando otensix run cosmos3:nano).
- Compatibilidad con transformers para las capas de referencia y para las capacidades del modelo base.
- Capacidades del modelo base nvidia/Cosmos3-Nano: no detalladas en la informacion disponible (la ficha solo trata el backbone de texto).
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no documentado en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto sobre aceleradores Tenstorrent: el modelo permite desplegar un backbone de texto en Wormhole o Blackhole con un consumo medido de 83,1 W y 0,981 J/token en un solo chip BFP4 (84,71 tokens/s en regimen estable), util para entornos donde la eficiencia energética por token es el criterio principal.
- Experimentacion con cuantizacion block floating point: investigadores que quieran comparar el impacto de bfloat4_b y bfloat8_b en la calidad de un modelo de texto disponen de KL medio medido (0,03028 frente a 0,00078) y de codigos de empaquetado y desempaquetado para reproducir el analisis.
- Escalado en paralelismo de tensores: con TT-QuietBox 2 en configuracion TP2 se alcanzan 5.872,43 tokens/s de prefill y 126,35 tokens/s de decode (84,71 tokens/s estables por chip en TP1), por lo que encaja en bancos de pruebas de inferencia multi-chip con trazas FABRIC_1D_RING.
- Evaluacion de invariancia frente a cuantizacion en pipelines de CI: el script de desempaquetado permite generar text-bfp4-bf16 y comparar salidas greedy con transformers, con las comprobaciones ya reportadas (32/32 coincidencias) como linea base.
- Generacion de texto en lote (batch 1 en las mediciones publicadas) con decodificacion trazada para aplicaciones de baja latencia por token, como asistentes interactivos en nodos Blackhole p300c.
- Exploracion de la pila tt-forge/tt-metal para portar otros modelos: la combinacion de tensix-runner, tensix-kernels v0.4.0 y los formatos empaquetados sirve como plantilla reproducible para cuantizar y empaquetar modelos de texto del ecosistema Hugging Face en teselas Tensix.

## Benchmarks y rendimiento

Lo que reporta la ficha: KL medio calculado sobre 16.272 posiciones (texto plano y con plantilla de chat) frente al modelo en bf16.

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| text-bfp4-packed/ | Atencion y MLP bfloat4_b; resto bf16 | 6,409 | 0,03028 |
| text-bfp8-packed/ | Atencion y MLP bfloat8_b; resto bf16 | 9,881 | 0,00078 |

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), p300c de 180 W TDP, batch 1, decodificacion trazada simple con MTP desactivado, TT-NN 0.83.0 y fuente de tensix-runner de 2026-12-15 a 2026-12-18:

| Carpeta | Chips | pp512 | tg128 | d4096 | Estable | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp4-packed/ | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| text-bfp4-packed/ | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| text-bfp4-packed/ | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| text-bfp8-packed/ | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| text-bfp8-packed/ | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| text-bfp8-packed/ | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

Coincidencia greedy-32 frente a transformers: 32/32 en todos los casos BFP4 y BFP8 con TP4 y 31+1/32 en BFP8 con 1 chip y TP2, con PCC minimo de 0,999987. No se han publicado resultados en benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. Las mediciones publicadas se hicieron en Blackhole p300c (180 W TDP) en configuraciones de 1, 2 y 4 chips sobre TT-QuietBox 2.
- Memoria: la carpeta BFP4 empaquetada ocupa 6,409 GB y la BFP8 9,881 GB; el tamano de inferencia en VRAM propia de GPU NVIDIA no esta disponible porque el modelo no se distribuye para ese destino.
- GPU consumer: no procede; el paquete esta en teselas Tensix empaquetadas y se ejecuta con tensix-runner, tt-metal/ttnn o oTensix, no con backends CUDA.
- Despliegue: tensix-runner (flujo documentado en el README con descarga de text-bfp4-packed, clonado de tensix-kernels v0.4.0 y ejecucion), oTensix (otensix run cosmos3:nano) y el empaquetado/desempaquetado con python -m tensix_bfp.packed unpack. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 84,71 tokens/s estables con 1 chip BFP4 (83,1 W, 0,981 J/token), 126,35 tokens/s con 2 chips (149,7 W), 123,76 con 4 chips (228,8 W); prefill de hasta 7.570,38 tokens/s (pp512) con 4 chips. En BFP8, 53,98, 89,48 y 102,54 tokens/s estables para 1, 2 y 4 chips respectivamente.
- Compilacion: la primera ejecucion compila los kernels, lo que anade un coste inicial no cuantificado en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 (esta ficha) | no disponible | no disponible | Tensix (Wormhole, Blackhole) | openmdw-1.1 (+ Apache 2.0 upstream) | Hugging Face, 20 descargas |
| Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix BFP8 (misma familia) | no disponible | no disponible | Tensix (Wormhole, Blackhole) | openmdw-1.1 (+ Apache 2.0 upstream) | Variable de la misma ficha; KL 0,00078 frente a 0,03028 y 53,98 frente a 84,71 tokens/s estables en 1 chip |
| nvidia/Cosmos3-Nano (modelo base) | no disponible | no disponible | no disponible | openmdw-1.1 | Hugging Face, referencia de calidad y del backbone sin cuantizar |
| Qwen/Qwen3-VL-8B-Instruct (fuente de inicializacion citada por NVIDIA) | no disponible en la informacion | no disponible en la informacion | GPU convencional (no especificado) | Apache 2.0 | Hugging Face |

No hay mas alternativas comparables en la informacion proporcionada; las cifras de esta ficha y de la variante BFP8 son directamente comparables entre si por compartir la misma metodologia de medicion.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits en bloques en atencion y MLP: el KL medio de 0,03028 frente al modelo sin cuantizar es casi 39 veces mayor que el de la variante BFP8 (0,00078); para tareas sensibles a la fidelidad exacta, la BFP8 es la opcion conservadora a cambio de 9,881 GB y menos throughput.
- Las mediciones son con batch 1, decodificacion trazada simple y MTP desactivado; el rendimiento con batching real, MTP activo o prompts largos no esta documentado.
- La coincidencia greedy-32 es de 31+1/32 en BFP8 con 1 chip y TP2, es decir, no es identica al 100 % en todos los casos.
- La longitud de contexto, los idiomas y la cardinalidad de parametros no estan declarados; no conviene asumir capacidades derivadas del modelo base sin verificarlas.
- El paquete solo se ha validado en Tenstorrent Wormhole y Blackhole; no hay ruta documentada para GPU NVIDIA o AMD, y la primera ejecucion requiere compilar kernels.
- Licencia OpenMDW-1.1 con terminos Apache 2.0 heredados de Qwen3-VL-8B: antes de uso comercial conviene revisar LICENSE, NOTICE y UPSTREAM_QWEN_LICENSE del repositorio, porque los terminos heredados se suman a los de OpenMDW-1.1.
- Proyecto comunitario independiente: la ficha declara que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y que Tenstorrent, Tensix, Blackhole y Wormhole son marcas de esa compania.
- Adopcion muy baja (20 descargas y 0 likes) y fecha de actualizacion reciente (2026-12-29): el ecosistema de herramientas y kernels puede cambiar entre versiones.
- Riesgo de alucinacion y sesgos: no hay evaluacion publicada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de kernels (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de Cosmos 3 (tabla 2, fuente de inicializacion Qwen3-VL-8B): https://arxiv.org/html/2606.02800v2#S2.T2
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE](https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE)
- Qwen3-VL-8B-Instruct (Apache 2.0): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
