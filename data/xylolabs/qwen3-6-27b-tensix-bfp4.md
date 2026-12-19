# Xylolabs/Qwen3.6-27B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-27B-Tensix-BFP4 es una cuantizacion empaquetada en formatos de bloque (block floating point) del modelo multimodal Qwen/Qwen3.6-27B, preparada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El autor es Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc. El repositorio contiene dos variantes: `bfp4-packed/` (attention, DeltaNet y MLP en `bfloat4_b`, resto en `bf16`, 20,606 GB empaquetados) y `bfp8-packed/` (mismas capas en `bfloat8_b`, 32,770 GB empaquetados).

El problema que resuelve es la ejecucion eficiente de un modelo de 27B parametros sobre NPUs Tenstorrent, donde los formatos de punto flotante por bloques (`bfloat4_b`, `bfloat8_b`) son nativos del hardware. La relevancia practica esta en las metricas publicadas: la variante BFP4 alcanza una divergencia media KL de 0,03097 frente al modelo base, mientras que BFP8 baja a 0,00081, medida sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat.

El pipeline declarado es `image-text-to-text`, lo que indica que la cuantizacion conserva la torre de vision del modelo base. La licencia es Apache 2.0, heredada de Qwen3.6-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion, capas DeltaNet y MLP; cuantizacion block floating point por bloques |
| Parametros totales | 27B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en attention, DeltaNet y MLP; `bf16` en el resto |
| Idiomas soportados | no disponible en la model card (la evaluacion KL incluye ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 |
| Tamano del repo | 46,5 GB |
| Tamano empaquetado BFP4 | 20,606 GB |
| Tamano empaquetado BFP8 | 32,770 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B combina capas de atencion con capas DeltaNet (una variante de atencion lineal con estado recurrente) y MLP. La cuantizacion de Xylolabs aplica formatos de punto flotante por bloques propios del silicio Tensix: los tensores de atencion, DeltaNet y MLP se almacenan en `bfloat4_b` o `bfloat8_b`, mientras que el resto de pesos permanece en `bf16`. El proceso de cuantizacion se realiza con la herramienta `tensix-bfp-gptq`, que permite tanto empaquetar como desempaquetar a BF16.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base y no se detallan en esta model card. La innovacion tecnica destacable es el propio esquema de empaquetado BFP orientado a TT-NN 0.83.0 y a los kernels de `tensix-kernels`, con verificacion de fidelidad mediante KL sobre 16.240 posiciones y comprobacion de coincidencia greedy-32 frente a transformers (31+1/32 en 1 chip y BFP4 TP2; 32/32 exacto en BFP4 TP4 y BFP8 TP2/TP4, con PCC por capa >= 0,999976).

## Capacidades

- Generacion de texto y razonamiento, heredados de Qwen3.6-27B.
- Procesamiento de imagen y texto (`image-text-to-text`), con soporte de `--image` en `tensix-runner` a partir del commit `75a66da`.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole, con paralelismo tensorial (TP2, TP4).
- Decodificacion trazada (traced decode) en Blackhole; MTP desactivado en las mediciones publicadas.
- Soporte multilingue: la evaluacion KL cubre WikiText-2 (ingles) y Wikipedia en coreano, aunque la lista oficial de idiomas no esta disponible.
- Tool calling, function calling y modo agente: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en Blackhole TT-QuietBox 2: desplegar el modelo con `tensix-runner` sobre 1, 2 o 4 chips para tareas de imagen y texto, aprovechando el throughput medido (hasta 49,29 tok/s en tg128 con BFP4 TP4).
- Servicio de chat de bajo consumo energetico: la variante BFP4 en 1 chip consume 78,0 W y 3,561 J/tok, adecuada para entornos con limite termico o electrico estricto.
- Evaluacion de fidelidad de cuantizacion: usar BFP8 (KL 0,00081) cuando la precision es critica y BFP4 (KL 0,03097) cuando prima el rendimiento, comparando ambos con el mismo pipeline.
- Investigacion en formatos block floating point: el repositorio sirve como referencia reproducible para estudiar el impacto de `bfloat4_b` y `bfloat8_b` en capas DeltaNet y MLP.
- Desempaquetado a BF16 para validacion cruzada: convertir `bfp4-packed/` a BF16 con `tensix-bfp-gptq` y comparar salidas frente a transformers en tareas concretas.
- Prototipado en Wormhole: el mismo paquete empaquetado esta pensado para Wormhole y Blackhole, lo que permite portar un mismo checkpoint entre generaciones de NPU.
- Benchmarking de kernels: usar el modelo como carga de trabajo para medir pp512, tg128 y d4096 con `tensix-kernels` y distintas configuraciones TP.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.005,91 | 21,10 | 20,71 | 21,91 | 78,0 | 3,561 |
| `bfp4-packed/` | 2 (TP2) | 1.166,74 | 31,32 | 30,68 | 33,15 | 143,0 | 4,314 |
| `bfp4-packed/` | 4 (TP4) | 2.155,57 | 49,29 | 48,28 | 52,60 | 264,0 | 5,019 |
| `bfp8-packed/` | 2 (TP2) | 1.351,39 | 23,15 | 22,85 | 24,02 | 146,9 | 6,116 |
| `bfp8-packed/` | 4 (TP4) | 2.017,48 | 38,44 | 38,00 | 40,36 | 275,6 | 6,829 |

Fidelidad respecto al modelo base, medida como KL media sobre 16.240 posiciones (WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat):

| Variante | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| BFP4 | 20,606 | 0,03097 |
| BFP8 | 32,770 | 0,00081 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: el despliegue objetivo son NPUs Tenstorrent, no GPUs. Los pesos empaquetados ocupan 20,606 GB (BFP4) y 32,770 GB (BFP8), que deben repartirse entre los chips disponibles segun el grado de TP.
- Configuraciones soportadas en Blackhole: 1 chip (solo BFP4), 2 chips (TP2) y 4 chips (TP4) para ambas variantes.
- GPU consumer: no aplica; el formato `bfloat4_b`/`bfloat8_b` empaquetado es especifico de Tensix y no se ejecuta en CUDA. Para GPU habria que desempaquetar a BF16 con `tensix-bfp-gptq`.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla de benchmarks; el mejor caso publicado es 49,29 tok/s en tg128 con BFP4 TP4 y 52,60 tok/s en regimen estable.
- Eficiencia energetica: 3,561 J/tok en BFP4 con 1 chip frente a 6,829 J/tok en BFP8 con 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-Tensix-BFP4 | 27B | no disponible | BFP4/BFP8 empaquetado para Tensix | Apache 2.0 | Hugging Face, 76 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Xylolabs BFP8 (`bfp8-packed/`) | 27B | no disponible | `bfloat8_b` empaquetado | Apache 2.0 | Incluido en el mismo repo |

La comparativa con modelos de terceros de la misma categoria (por ejemplo, cuantizaciones GPTQ o AWQ de Qwen3.6-27B para GPU) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03097 frente al modelo base; en tareas sensibles a la precision conviene usar BFP8 (KL 0,00081).
- El formato empaquetado es exclusivo de Tenstorrent Tensix; no es portable a GPU sin desempaquetar a BF16, lo que multiplica el espacio en disco.
- Las mediciones publicadas usan batch 1 y decodificacion trazada con MTP desactivado; el rendimiento con MTP o con lotes mayores no esta documentado.
- La coincidencia greedy-32 no es exacta en todos los casos: 31+1/32 en 1 chip y BFP4 TP2, aunque si es 32/32 en BFP4 TP4 y BFP8 TP2/TP4.
- La lista de idiomas soportados no esta disponible; la evaluacion KL solo cubre ingles y coreano.
- El recuento de parametros de 27B procede del nombre del modelo base y no esta verificado.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0: permite uso comercial, pero las modificaciones deben reflejarse en el fichero `NOTICE`.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en esta model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
