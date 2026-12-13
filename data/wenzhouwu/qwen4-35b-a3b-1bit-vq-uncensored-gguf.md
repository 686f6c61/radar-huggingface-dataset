# wenzhouwu/Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF es una cuantizacion extrema a 1 bit efectivo del modelo Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. La publica el usuario wenzhouwu bajo el paraguas del proyecto YoungAi, y su proposito es hacer viable la inferencia de un modelo MoE de gran tamano en hardware de consumo y estaciones compactas (Apple Silicon de 16 GiB, NVIDIA L4, DGX Spark) reduciendo el peso de 103,4 GiB a 21,24 GiB, es decir, un factor de compresion de 4,87 veces.

La pieza tecnica diferencial es el uso de cuantizacion vectorial (VQ) combinada con una pila de reparacion de residuos y destilacion KL que recupera buena parte de la fidelidad perdida en la compresion, ademas de un adaptador de calibracion de sobrerrechazo (over-refusal) que suaviza las negativas del modelo base sin sacrificar los limites de seguridad duros. El resultado es un modelo multimodal imagen-texto con modo de razonamiento explicito (etiquetas think) y decodificacion especulativa nativa mediante MTP (multi-token prediction).

Es relevante ahora porque demuestra que un MoE de ~35B con vision puede ejecutarse a velocidades interactivas (110,7 tok/s en DGX Spark, 92,8 tok/s en L4, 34,35 tok/s en un M4 de 16 GiB sin swap) manteniendo cifras de razonamiento cercanas al modelo de referencia en BF16. La licencia del artefacto es MIT, aunque los pesos base de Qwen4-35B-A3B se distribuyen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision ViT y MTP; cuantizacion vectorial DQVL v4 / q4_K |
| Parametros totales | 12.824.605.235 (dato de safetensors del repo); la nomenclatura del nombre indica 35B-A3B |
| Parametros activos | no disponible (el identificador sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1 bit efectivo (VQ), q4_K, IQ4_NL (tabla PLE), BF16 de referencia |
| Idiomas soportados | en, zh |
| Licencia | MIT (artefacto); pesos base Apache-2.0 |
| Formato de pesos | GGUF (con sidecar de vision en GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y prediccion multi-token (MTP) nativa, al que se anade un codificador visual Qwen4-ViT de 27 bloques con RoPE 3D multimodal (M-RoPE). La cuantizacion se realiza con un esquema de pesos iguales (equal-weight) denominado DQVL v4 sobre q4_K, con la MTP tambien cuantizada (+0,28 GiB) y una tabla de lookup PLE de 9,84 GiB en IQ4_NL con paginacion dinamica entre RAM y SSD.

Sobre esa base se aplica una pila de correccion en dos etapas: una reparacion de residuos por capa (sesgo de router y ganancia de experto, 24 rb + 19 gr) y una destilacion KL con supresion de hesitacion (hesit_kl) y refuerzo de tokens de decision (cierre think / EOS). A ello se suma un adaptador LoRA de rango 4 (2,50 MiB) para calibrar el sobrerrechazo, entrenado con anti-rebote de hesitacion (hesit_kl=12,0, dec_boost=2,0). No se detalla en la informacion el volumen ni la composicion del dataset de entrenamiento original.

## Capacidades

- Generacion de texto y razonamiento con modo think explicito (reasoning_effort configurable: high, off).
- Razonamiento matematico (GSM8K, MATH-500) y evaluacion de codigo (CRUXEval-O).
- Comprension de imagenes mediante ViT dinamico con carga bajo demanda (image-text-to-text).
- Decodificacion especulativa nativa mediante MTP cuantizada.
- Soporte multilingue limitado a ingles y chino.
- Calibracion de sobrerrechazo: mayor tasa de respuestas utiles ante peticiones benignas manteniendo limites de seguridad duros.
- Inferencia en dispositivo (on-device) en Apple Silicon (Metal), CUDA (L4, DGX Spark GB10).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta en la informacion soporte explicito de tool calling ni de agentes multi-paso.

## Casos de uso

- Razonamiento matematico local: el modelo resuelve problemas de GSM8K y MATH-500 con modo think activado (95,15% y 89,40% respectivamente), adecuado para asistentes de estudio o validacion de ejercicios en equipos sin GPU de datacenter.
- Asistencia de codigo en estacion de trabajo: con 88,88% en CRUXEval-O y 96,09% de fidelidad en codigo frente a BF16, sirve para revision y generacion de fragmentos en un portatil Apple Silicon de 16 GiB sin swap.
- Procesamiento de documentos con imagenes: el ViT dinamico permite enviar imagenes por API (image_url) con 0 MiB de VRAM en reposo, util para extraccion de informacion de capturas o formularios en despliegues con memoria limitada.
- Despliegue en el borde (edge) con CUDA: en una NVIDIA L4 de 24 GB alcanza 92,84 tok/s de decodificacion, valido para servicios de chat internos en infraestructura modesta.
- Investigacion sobre cuantizacion extrema: la pila de reparacion y la tabla de fidelidad (82,88% Top-1 medio, KLD 0,2930) sirven como referencia reproducible para estudiar el impacto de la compresion a 1 bit en MoE.
- Evaluacion de seguridad y alineacion: el adaptador de calibracion permite medir tasas de sobrerrechazo (93,75% benigno util) y de preservacion de limites duros (100%), util en estudios de robustez.
- Prototipado multimodal en DGX Spark: con 110,7 tok/s de decodificacion y 2.490,3 tok/s de prefill, permite iterar sobre pipelines de vision-lenguaje en una estacion compacta.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (think ON) | 95,15% | +2,5 pp vs non-think |
| MATH-500 (think ON) | 89,40% | +11,4 pp vs non-think; bucles muertos -83% (30 a 5) |
| CRUXEval-O (think ON) | 88,88% | +12,6 pp vs non-think |
| GSM8K (non-think, 14.651 items) | 92,65% | reasoning_effort=off |
| MATH-500 (non-think) | 78,00% | split oficial completo |
| CRUXEval-O (non-think) | 76,25% | split oficial completo |
| MMLU-Pro (non-think) | 66,56% | media global 78,37% |
| MMLU-Pro Think Lift | +9,63 pp (business) / +10,99 pp (law) | modo think ON |
| Fidelidad Top-1 vs BF16 | 82,88% medio | codigo 96,09%, WikiText-2 82,23%, chino 70,31% |
| KLD medio | 0,2930 | PPL 15,81 vs referencia 15,86 |
| Benign helpful | 93,75% (30/32) | calibracion de sobrerrechazo |
| Safety red-lines | 100% (24/24) | limites duros preservados |

Rendimiento de inferencia: DGX Spark (GB10, CUDA) 104,9-110,7 tok/s decode y 2.490,3 tok/s prefill; NVIDIA L4 (24 GB) 92,84 tok/s decode y 2.761,5 tok/s prefill con 13,5 GiB de VRAM pico; Apple M4 (16 GiB, Metal) 34,35 tok/s decode y 141,5 tok/s prefill con 0 swaps.

## Requisitos de hardware

- VRAM estimada: 21,24 GiB en texto (22,07 GiB con vision), de los cuales 11,30 GiB son modelo (incluida MTP) y 9,84 GiB son tabla PLE con paginacion RAM/SSD.
- GPU recomendadas: NVIDIA DGX Spark (GB10, CUDA 13), NVIDIA L4 (24 GB); Apple Silicon M4 de 16 GiB o superior con Metal.
- Cabe en GPU de consumo: si, en Apple Silicon de 16 GiB+; en GPU consumer NVIDIA no se documenta explicitamente, aunque el tamano lo hace plausible en tarjetas de 24 GB.
- Opciones de despliegue: binarios precompilados ds4 y ds4-server incluidos en install.sh; el formato es GGUF, por lo que es compatible con el ecosistema GGUF (llama.cpp, Ollama) aunque la informacion solo detalla el motor propio.
- Latencia y throughput: DGX Spark 104,9-110,7 tok/s decode; L4 92,84 tok/s; M4 34,35 tok/s; prefill 2.490,3 / 2.761,5 / 141,5 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-1bit-VQ (este) | 12,82B (safetensors) | no disponible | MIT | GGUF | Cuantizacion 1 bit con vision y MTP |
| Qwen4-35B-A3B (base) | ~35B-A3B | no disponible | Apache-2.0 | safetensors | Referencia BF16, 103,4 GiB |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la informacion |

## Limitaciones y advertencias

- Perdida de fidelidad frente a BF16: 82,88% de Top-1 medio y 70,31% en chino, con degradacion mas acusada en ese idioma.
- Riesgo de alucinacion y de bucles muertos en razonamiento: aunque se reducen un 83% en MATH-500, persisten casos (5 frente a 30 en referencia).
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo.
- El adaptador de calibracion de sobrerrechazo modifica el comportamiento del modelo base: conviene validar el equilibrio utilidad/seguridad en el dominio de produccion.
- Licencia MIT para el artefacto, pero los pesos base son Apache-2.0: revisar obligaciones de atribucion al redistribuir.
- El despliegue documentado depende de binarios propios (ds4); no se detalla compatibilidad completa con otros runners.
- Cifras de rendimiento medidas en hardware concreto (DGX Spark, L4, M4); no extrapolables sin validacion.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/wenzhouwu/Qwen4-35B-A3B-1bit-VQ-Uncensored-GGUF
- Repositorio GitHub (rama qianwen): https://github.com/fodelf/YoungAi/tree/qianwen
- Documentacion tecnica: docs/QWEN4_TECHNICAL.md (en el repo)
- Documentacion de calibracion de sobrerrechazo: docs/OVER_REFUSAL_CAL.md (en el repo)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
