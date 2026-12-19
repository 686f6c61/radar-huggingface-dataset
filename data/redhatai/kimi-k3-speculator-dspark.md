# RedHatAI/Kimi-K3-speculator.dspark

## Resumen

RedHatAI/Kimi-K3-speculator.dspark es un modelo "speculator" (borrador o drafter) de tipo DSpark, entrenado por Red Hat AI para acelerar la inferencia de moonshotai/Kimi-K3 mediante decodificacion especulativa. No es un modelo generativo autonomo: su funcion es proponer secuencias candidatas de tokens que el modelo objetivo (Kimi-K3) verifica en paralelo, reduciendo la latencia por token generado.

El modelo se distribuye a traves de la libreria `speculators` del proyecto vLLM, con pesos en formato safetensors y 4.744.900.481 parametros totales (aproximadamente 4,7 mil millones), lo que lo convierte en un drafter de gran tamano comparado con los borradores clasicos de decodificacion especulativa. Emplea 5 capas de borrador que consumen estados ocultos extraidos de las capas 24, 48, 72, 88 y 92 del modelo objetivo.

Su relevancia radica en que Kimi-K3 es un modelo de gran escala que no cabe en un unico nodo GB300, por lo que el entrenamiento del drafter requirio una infraestructura multi-nodo con extraccion de estados ocultos y almacenamiento distribuido via Mooncake. La licencia Apache 2.0 facilita su integracion en despliegues comerciales de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speculator DSpark (drafter de decodificacion especulativa con cabeza de confianza y componente Markov) |
| Parametros totales | 4.744.900.481 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con secuencias de 8192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code) |
| Modelo base | moonshotai/Kimi-K3 |
| Capas de borrador | 5 |
| Capas objetivo (target layer IDs) | 24, 48, 72, 88, 92 |
| Vocabulario del borrador | 163840 |
| Block size | 8 |
| Markov rank | 256 |
| Hardware de validacion | NVIDIA B300 NVL72 (4 GPU por nodo) |

## Arquitectura y entrenamiento

El modelo es un drafter DSpark para decodificacion especulativa, disenado para operar sobre los estados ocultos intermedios de Kimi-K3. La configuracion de entrenamiento indica 5 capas de borrador que leen las activaciones de las capas 24, 48, 72, 88 y 92 del modelo objetivo, un vocabulario de borrador de 163840 tokens, un block size de 8, un componente Markov de rango 256 con cabeza de tipo vanilla y una cabeza de confianza habilitada (confidence head con Markov, alpha 1.0). La funcion de perdida combina entropia cruzada (peso 0,1) y total variation (peso 0,9), y el optimizador empleado es Muon con learning rate 1e-4 y scheduler coseno con warmup del 3 por ciento.

El entrenamiento se realizo con la libreria Speculators del proyecto vLLM, con computo proporcionado por Verda. Dado que Kimi-K3 no cabe en un unico nodo GB300, se empleo un esquema multi-nodo con dos grupos disjuntos: uno dedicado a la extraccion de estados ocultos mediante vLLM y otro al entrenamiento del borrador, comunicados a traves de un almacen Mooncake. Se procesaron secuencias de 8192 tokens con un minimo de 16 tokens validos por muestra y un ratio de datos de entrenamiento de 0,999.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Kimi-K3.
- Prediccion de multiples tokens por paso (block size de 8) con verificacion posterior por el modelo objetivo.
- Estimacion de confianza por token mediante cabeza de confianza con componente Markov.
- Modelado de dependencias locales entre tokens mediante el componente Markov de rango 256.
- Integracion con el endpoint `/chat/completions` de vLLM usando la plantilla de chat de Kimi-K3.
- No es un modelo de proposito general: no genera texto de forma autonoma ni responde instrucciones por si mismo.

## Casos de uso

- Aceleracion de inferencia en produccion de Kimi-K3: desplegar el drafter junto al modelo objetivo en vLLM para reducir la latencia por token en cargas interactivas, aprovechando que el borrador propone bloques de hasta 8 tokens que Kimi-K3 verifica en una sola pasada.
- Servicio de chat de baja latencia: usar el speculator en el endpoint `/chat/completions` para mejorar el tiempo hasta el primer token y la tasa de generacion en aplicaciones conversacionales con la plantilla de chat de Kimi-K3.
- Despliegues multi-nodo con expert parallelism: en configuraciones TP8 con dos nodos y backend de all2all FlashInfer NVLink, el drafter reduce el coste de decodificacion autoregresiva del modelo MoE objetivo.
- Evaluacion de tecnicas de decodificacion especulativa: servir como referencia reproducible para investigar el impacto de drafter grandes (4,7 mil millones de parametros) frente a borradores ligeros en modelos de frontera.
- Pipelines de generacion por lotes: con `max-num-seqs 64` y `max-num-batched-tokens 32768`, el drafter ayuda a sostener throughput en cargas batch donde la verificacion paralela amortiza el coste del borrador.
- Integracion en infraestructura de inferencia gestionada: al estar bajo Apache 2.0 y distribuido via la libreria speculators, puede empaquetarse en imagenes Docker de vLLM para clusters con GPU B300 o GB300.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion (acceptance rate), speedup medido ni metricas de latencia; solo indica que la validacion se realizo en NVIDIA B300 NVL72 con 4 GPU por nodo.

## Requisitos de hardware

- VRAM estimada para el drafter: con 4,74 mil millones de parametros en safetensors, el peso en precision de 16 bits ronda los 9,5 GB (tamano del repo reportado: 9,5 GB); en precision de 8 bits seria aproximadamente 4,7 GB.
- El drafter se ejecuta junto a Kimi-K3, que no cabe en un unico nodo GB300; el despliegue de referencia usa 2 nodos con tensor-parallel 8 y expert parallelism.
- GPU recomendadas: NVIDIA B300 NVL72 (hardware de validacion), GB300 y, en general, clusters con NVLink e InfiniBand para el modelo objetivo.
- No cabe en GPU de consumo: el requisito conjunto con Kimi-K3 excede cualquier RTX 4090 o similar.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-o...` con `VLLM_USE_V2_MODEL_RUNNER=1`, `VLLM_USE_RUST_FRONTEND=1` y `VLLM_ALLREDUCE_USE_FLASHINFER=1`), con `--load-format fastsafetensors`, `--moe-backend auto` y `--all2all-backend flashinfer_nvlink_one_sided`.
- Latencia y throughput: no disponible. La configuracion de referencia usa `--max-model-len 8193`, `--max-num-seqs 64`, `--max-num-batched-tokens 32768` y `--gpu-memory-utilization 0.95`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Kimi-K3-speculator.dspark | Drafter DSpark para Kimi-K3 | 4,74 mil millones | no disponible | Apache 2.0 | Hugging Face (437 descargas, 8 likes) |
| Borradores EAGLE/EAGLE-3 para modelos abiertos | Drafter de decodificacion especulativa | Tipicamente 0,1-1 mil millones | no disponible | Variable | Hugging Face / repos de investigacion |
| Drafters de la libreria Speculators para otros modelos base | Drafter DSpark/EAGLE | no disponible | no disponible | Apache 2.0 en su mayoria | Hugging Face |

No se dispone de datos comparativos de rendimiento (acceptance rate o speedup) entre estas alternativas en la informacion proporcionada. La diferencia principal de este modelo es su tamano inusualmente grande para un drafter y su acoplamiento especifico a las capas 24, 48, 72, 88 y 92 de Kimi-K3.

## Limitaciones y advertencias

- No es un modelo autonomo: solo tiene sentido acoplado a moonshotai/Kimi-K3 y a la libreria `speculators`; no debe usarse como modelo de chat o generacion independiente.
- Requiere `trust_remote_code` y codigo personalizado (`custom_code`), lo que implica revisar el codigo antes de desplegarlo en entornos sensibles.
- Depende de la extraccion de estados ocultos en capas concretas del modelo objetivo; cambios en la arquitectura o version de Kimi-K3 pueden invalidar el drafter.
- La model card no documenta sesgos, idiomas soportados ni tasas de alucinacion; al ser un drafter, los errores se manifiestan como tokens rechazados por el verificador, con impacto en latencia mas que en calidad final.
- El despliegue de referencia exige infraestructura multi-nodo (B300/GB300 con NVLink) y variables de entorno especificas (`VLLM_ENGINE_READY_TIMEOUT_S=3600`, `GLOO_SOCKET_IFNAME`, `NCCL_SOCKET_IFNAME`); no es apto para hardware de consumo.
- Aunque la licencia es Apache 2.0, el uso en produccion esta condicionado por la licencia y los terminos del modelo base Kimi-K3, que deben verificarse por separado.
- El repo ocupa 9,5 GB, lo que exige almacenamiento y ancho de banda considerables durante la carga.
- No hay informacion publicada sobre cuantizaciones soportadas ni sobre el comportamiento del drafter con longitudes de contexto superiores a 8192 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Kimi-K3-speculator.dspark
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3
- Libreria Speculators (vLLM): https://github.com/vllm-project/speculators
- Conectores de estados ocultos: https://github.com/vllm-project/speculators/tree/main/hs_connectors
- Mooncake: https://github.com/kvcache-ai/Mooncake
- Verda (proveedor de computo de entrenamiento): https://verda.com/
- vLLM: https://github.com/vllm-project/vllm
