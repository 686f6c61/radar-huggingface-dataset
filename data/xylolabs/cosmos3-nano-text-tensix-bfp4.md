# Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una version cuantizada del backbone de texto de nvidia/Cosmos3-Nano, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El proyecto, desarrollado por Xylolabs, aplica cuantizacion en bloque de punto flotante (block floating point, BFP) sobre las capas de atencion y MLP del modelo, manteniendo el resto de pesos en bfloat16, y distribuye los tensores en formato de tiles Tensix empaquetados.

Se trata de una variante orientada a despliegue en hardware de inferencia especializado, no a GPU convencional. Excluye la torre de generacion, el codificador de vision, el VAE de video y el tokenizador de audio del modelo base, conservando unicamente el componente de generacion de texto. La cuantizacion BFP4 reduce el tamano empaquetado a 6,409 GB frente a los 9,881 GB de la variante BFP8, con un incremento de la divergencia KL media respecto a BF16 de 0,03028 (BFP4) frente a 0,00078 (BFP8).

Su relevancia actual radica en que demuestra un flujo completo de cuantizacion y despliegue para aceleradores Tenstorrent, con metricas de rendimiento publicadas sobre Blackhole (TT-QuietBox 2) y una licencia permisiva OpenMDW-1.1 compatible con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto derivado de nvidia/Cosmos3-Nano; inicializacion identificada por NVIDIA como Qwen3-VL-8B) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atencion y MLP; resto de capas en `bf16` |
| Idiomas soportados | No disponible en la model card (la evaluacion KL incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | OpenMDW-1.1 (con terminos heredados Apache 2.0 de Qwen3-VL-8B) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`); se puede desempaquetar a `bf16` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ, segun el repositorio `tensix-bfp-gptq`) del backbone de texto de nvidia/Cosmos3-Nano. Las capas de atencion y MLP se cuantizan a `bfloat4_b` o `bfloat8_b` mediante block floating point, un esquema en el que bloques de valores comparten un exponente comun, lo que reduce el espacio de almacenamiento manteniendo precision relativa controlada. El resto de tensores permanece en `bf16`.

Los pesos se empaquetan en el formato de tiles nativo de Tensix para su ejecucion en NPU Tenstorrent mediante la pila `tt-metal`/`ttnn`/`tt-forge` y el runtime `tensix-runner`. No se ha realizado entrenamiento adicional mas alla del proceso de cuantizacion; el modelo base fue inicializado por NVIDIA a partir de Qwen3-VL-8B, segun la Tabla 2 del informe tecnico de Cosmos 3. La divergencia KL frente a BF16 se midio sobre 16.272 posiciones de WikiText-2 (test) y Wikipedia en coreano, en modo plano y con plantilla de chat.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y generacion de codigo heredados del backbone de Qwen3-VL-8B (no documentados explicitamente en la model card).
- Soporte multilingue no documentado; la evaluacion incluye coreano e ingles.
- Capacidades de vision, video y audio del modelo base NO estan incluidas: se excluyen el codificador de vision, el VAE de video, el tokenizador de audio y la torre de generacion.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.
- Inferencia optimizada para NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tiles empaquetados.

## Casos de uso

- Despliegue en NPU Tenstorrent Blackhole (TT-QuietBox 2): el modelo esta empaquetado en tiles Tensix y se ejecuta con `tensix-runner`, alcanzando 4.247,49 tok/s en prefill pp512 y 80,96 tok/s en decode tg128 con la variante BFP4 sobre un solo chip.
- Inferencia de bajo consumo energetico en edge o centros de datos con aceleradores Tenstorrent: la variante BFP4 consume 83,1 W y 0,981 J/token en Blackhole p300c, lo que la hace adecuada para despliegues con restricciones termicas o de energia.
- Servicio de generacion de texto en produccion sobre hardware no-GPU: al ejecutarse en NPU Tensix, permite integrar generacion de texto en infraestructura Tenstorrent sin depender de CUDA.
- Evaluacion comparativa de cuantizacion BFP: los datos de KL (0,03028 para BFP4 y 0,00078 para BFP8) permiten a investigadores medir el impacto de la cuantizacion en bloque sobre la calidad del modelo.
- Prototipado de pipelines de cuantizacion GPTQ para Tensix: el repositorio `tensix-bfp-gptq` y las herramientas de desempaquetado (`tensix_bfp.packed unpack`) sirven como referencia para cuantizar otros modelos al formato Tensix.
- Investigacion sobre eficiencia energetica en inferencia LLM: las metricas de J/token y potencia sostenida publicadas facilitan estudios comparativos entre precisiones y aceleradores.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP:

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp4-packed | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| text-bfp8-packed | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |

Calidad frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---:|---:|
| text-bfp4-packed | 6,409 | 0,03028 |
| text-bfp8-packed | 9,881 | 0,00078 |

La generacion greedy-32 coincide con transformers en 32/32 casos para BFP4 y 31+1/32 para BFP8, con PCC por capa >= 0,999989. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole). No esta disenado para GPU CUDA.
- Tamano empaquetado: 6,409 GB (BFP4) y 9,881 GB (BFP8) en disco; el repo completo ocupa 13,8 GB.
- VRAM: no aplica; el modelo se ejecuta en memoria de la NPU Tensix. No se dispone de cifra de memoria requerida en la model card.
- GPU recomendadas: no disponible (no es un modelo para GPU).
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga via `hf download`; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack`.
- Latencia y throughput: ver tabla de benchmarks (hasta 84,71 tok/s sostenidos en BFP4 con un chip Blackhole).
- No cabe en GPU consumer ni en GPU de centro de datos convencionales sin conversion previa a otro formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4 | No disponible | No disponible | Tenstorrent Tensix | OpenMDW-1.1 + Apache 2.0 heredada | Hugging Face (110 descargas) |
| Xylolabs/Cosmos3-Nano-Text-Tensix-BFP8 | No disponible | No disponible | Tenstorrent Tensix | OpenMDW-1.1 + Apache 2.0 heredada | Hugging Face (mismo repo) |
| nvidia/Cosmos3-Nano (base) | No disponible | No disponible | GPU convencional | OpenMDW-1.1 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (origen de inicializacion) | 8B (segun nombre) | No disponible | GPU convencional | Apache 2.0 | Hugging Face |

La comparativa se limita a estos modelos porque la model card no menciona otros rivales cuantizados para Tensix. La variante BFP4 sacrifica calidad (KL 0,03028) frente a BFP8 (KL 0,00078) a cambio de mayor throughput (84,71 vs 53,98 tok/s sostenidos) y menor consumo energetico (0,981 vs 1,483 J/token).

## Limitaciones y advertencias

- El modelo solo contiene el backbone de texto: no incluye vision, video, audio ni torre de generacion, por lo que no puede usarse para tareas multimodales del modelo base.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03028 frente a BF16, mayor que la de BFP8 (0,00078); en tareas sensibles a precision puede degradar la calidad.
- La generacion greedy-32 en BFP8 no coincide exactamente con transformers en 1 de 32 casos (31+1/32).
- No hay informacion publicada sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia OpenMDW-1.1 se combina con terminos Apache 2.0 heredados de Qwen3-VL-8B; es necesario revisar ambos documentos (`LICENSE`, `NOTICE`, `UPSTREAM_QWEN_LICENSE`) antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Depende de versiones concretas del runtime (`tensix-runner ce67aea`, `tensix-kernels 02d7470`, TT-NN 0.83.0); cambios de version pueden romper la compatibilidad.
- El recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Informe tecnico Cosmos 3: https://arxiv.org/html/2606.02800v2
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
