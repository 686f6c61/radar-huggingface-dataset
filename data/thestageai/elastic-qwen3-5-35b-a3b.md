# TheStageAI/Elastic-Qwen3.5-35B-A3B

## Resumen

Elastic-Qwen3.5-35B-A3B es un checkpoint optimizado y cuantizado del modelo Qwen/Qwen3.5-35B-A3B, producido por TheStage AI mediante su herramienta ANNA (Automated Neural Networks Accelerator). ANNA permite controlar el tamano, la latencia y la calidad del modelo mediante un "deslizador" que enruta distintos algoritmos de compresion a distintas capas de la red. El resultado es una familia de variantes de un mismo modelo base, identificadas por tamano (en este caso, la variante S frente a la XL original).

El modelo resuelve el problema de desplegar un modelo de gran tamano (35B parametros totales, arquitectura MoE con 3B activos segun la nomenclatura A3B) en hardware con memoria limitada, manteniendo practicamente intacta la calidad. Segun la model card, la variante S ocupa 19,7 GiB frente a los 64,7 GiB del modelo original, y aun asi conserva una puntuacion de 0,944 en GSM8K-Platinum frente a 0,949 del XL, con un rendimiento superior en tokens por segundo (4.975 tok/s frente a 3.527 tok/s en una B200 con 64 peticiones paralelas).

Es relevante ahora porque demuestra que la compresion selectiva por capas puede reducir el peso del modelo mas de tres veces con una perdida de calidad marginal en tareas de razonamiento matematico, y porque se sirve mediante un fork de vLLM (thestage-vllm) compatible con la API de OpenAI. La contrapartida es que el despliegue esta atado al ecosistema comercial de TheStage AI: requiere token de autenticacion, acceso a la oferta del modelo en su plataforma y sesiones de pago.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen3.5-35B-A3B); compresion selectiva por capas mediante ANNA |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de reproduccion usa `--max-model-len 36864`) |
| Tipos de cuantizacion | Variante S: checkpoint cuantizado propietario de TheStage; variante XL: sin cuantizar. No se detallan los esquemas exactos (INT8/INT4/FP8) |
| Idiomas soportados | Ingles (segun la model card y los tags del repositorio) |
| Licencia | `thestageai-elastic` (licencia propia, etiquetada como "other") |
| Formato de pesos | no disponible (repo de 23,6 GB; servido mediante thestage-vllm) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. Sobre esa base, TheStage AI aplica ANNA, un sistema de compresion que enruta distintos algoritmos de cuantizacion a distintas capas en funcion del objetivo de tamano y latencia. La variante S es el resultado de esa compresion selectiva; la variante XL es el modelo original sin cuantizar. No se especifica en la informacion disponible que algoritmos concretos (cuantizacion de pesos, de activaciones, mixta) se aplican en cada capa.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. La model card menciona que el modelo soporta modo de razonamiento (thinking mode) con un parser de razonamiento especifico (`--reasoning-parser qwen3`) que separa el contenido de razonamiento del contenido de respuesta. Tambien se menciona soporte de decodificacion especulativa mediante multi-token prediction (MTP), configurable con `num_speculative_tokens`.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con separacion del razonamiento en el campo `message.reasoning` mediante el parser `qwen3`.
- Razonamiento matematico: la model card reporta 0,944 en GSM8K-Platinum (variante S) y 0,949 (variante XL), con 1209 problemas y 3 semillas.
- Decodificacion especulativa mediante multi-token prediction (MTP), con configuracion de tokens draft por paso.
- Servicio compatible con la API de OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- Capacidades multilingues: la model card solo declara ingles.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Razonamiento matematico y resolucion de problemas verbales: el modelo mantiene una precision de 0,944 en GSM8K-Platinum tras la compresion, por lo que es adecuado para pipelines de evaluacion y tutoria matematica automatizada donde el coste por token importa.
- Despliegue en hardware de gama profesional: la variante S ocupa 19,7 GiB y se sirve en una B200 o RTX PRO 6000, lo que permite ejecutar un modelo de 35B totales en una sola GPU sin cluster.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, se puede integrar como backend en aplicaciones existentes que ya usan el SDK de OpenAI, cambiando solo la `base_url`.
- Razonamiento con separacion de trazas: el parser `qwen3` permite registrar el razonamiento en un campo aparte, util para auditoria, depuracion y evaluacion de cadenas de pensamiento en produccion.
- Aceleracion con decodificacion especulativa: en escenarios de baja latencia con MTP activado, se pueden generar varios tokens draft por paso para reducir el tiempo de respuesta en cargas interactivas.
- Evaluacion comparativa de compresion: el par S/XL permite medir el impacto de la cuantizacion selectiva en la misma tarea y con el mismo servidor, util para equipos que evaluan tecnicas de compresion antes de adoptarlas.
- Procesamiento por lotes de alta concurrencia: con 64 peticiones paralelas y 4.975 tok/s en la variante S, es adecuado para tareas batch de generacion donde el throughput agregado prima sobre la latencia individual.

## Benchmarks y rendimiento

| Metrica | S (TheStage) | XL (original) |
|---|---|---|
| GSM8K-Platinum (0-shot, 1209 problemas, media de 3 semillas) | 0,944 | 0,949 |
| Throughput (tok/s, 1x B200, 64 peticiones paralelas, sin decodificacion especulativa) | 4.975 | 3.527 |
| Tamano del checkpoint | 19,7 GiB | 64,7 GiB |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible. La model card indica que las mediciones se hicieron con lm-eval 0.4.12, vLLM 0.31.0 y thestage-vllm sobre una B200, con semillas 42, 1234 y 4158.

## Requisitos de hardware

- VRAM estimada: la variante S ocupa 19,7 GiB de checkpoint; la XL, 64,7 GiB. El consumo real de VRAM en inferencia es mayor por cache KV y overhead del servidor, pero no se detalla en la informacion disponible.
- GPU soportadas segun la model card: NVIDIA B200 o RTX PRO 6000. Un servidor por GPU.
- No se documenta soporte para GPUs de consumo (RTX 4090, 3090, etc.) ni para otras arquitecturas.
- Driver NVIDIA R580 o superior (CUDA 13), toolkit CUDA 13.x con cabeceras de desarrollo de cuBLAS, Python 3.12, CPU x86_64 Intel/AMD.
- Despliegue mediante `thestage-vllm` (fork de vLLM 0.31.0), instalable desde el indice privado de TheStage. No se mencionan llama.cpp, Ollama ni TGI.
- Throughput medido: 4.975 tok/s (S) y 3.527 tok/s (XL) en una B200 con 64 peticiones paralelas y sin decodificacion especulativa. No se publican datos de latencia individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-Platinum | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elastic-Qwen3.5-35B-A3B (S) | 35B totales / 3B activos | no disponible | 0,944 | thestageai-elastic | Requiere acceso y sesion de pago en TheStage AI |
| Qwen3.5-35B-A3B (XL) | 35B totales / 3B activos | no disponible | 0,949 | no disponible en la informacion | Modelo base en Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de la misma categoria para una comparativa mas amplia.

## Limitaciones y advertencias

- La licencia `thestageai-elastic` es propia y esta etiquetada como "other"; no se detallan en la informacion disponible las condiciones de uso comercial, por lo que hay que revisar los terminos antes de usarlo en produccion.
- El despliegue requiere un token de autenticacion de TheStage AI, acceso a la oferta del modelo en su plataforma y una sesion de pago; al terminar la sesion, las nuevas peticiones devuelven HTTP 402.
- Solo se declara soporte de ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- No hay datos publicados sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base ni del checkpoint comprimido.
- La compresion puede afectar a tareas distintas de GSM8K-Platinum; la model card solo valida esa metrica, por lo que el rendimiento en codigo, dialogo o tareas multilingues no esta verificado.
- El hardware soportado es muy restringido (B200 o RTX PRO 6000, CUDA 13, driver R580+); no se documenta compatibilidad con GPUs de consumo ni con otros runtimes.
- El contexto maximo no se especifica; el ejemplo de reproduccion usa 36.864 tokens como `max-model-len`, pero no se confirma que sea el limite del modelo.
- La primera puesta en marcha construye caches que aceleran arranques posteriores; su gestion anade complejidad operativa (comandos `start-cache build` y variable `THESTAGE_START_CACHE_BUNDLE`).

## Enlaces

- Hugging Face: https://huggingface.co/TheStageAI/Elastic-Qwen3.5-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Plataforma TheStage AI: https://app.thestage.ai
- Dataset GSM8K-Platinum: https://huggingface.co/datasets/madrylab/gsm8k-platinum
