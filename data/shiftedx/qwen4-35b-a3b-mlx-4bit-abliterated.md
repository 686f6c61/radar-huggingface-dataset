# Shiftedx/Qwen4-35B-A3B-MLX-4bit-Abliterated

## Resumen

Qwen4-35B-A3B-MLX-4bit-Abliterated es una variante experimental del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Shiftedx. Se trata de un derivado "abliterated": se ha aplicado una proyeccion de la direccion de rechazo (refusal-direction projection) con preservacion de norma y fuerza 0,25 sobre 40 proyecciones de salida de atencion y de down-projection de expertos compartidos, con el objetivo de reducir los rechazos del modelo ante peticiones benignas. El modelo esta cuantizado en 4 bits y empaquetado en formato MLX para su ejecucion en hardware Apple Silicon.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con capacidades de vision y lenguaje (pipeline image-text-to-text). El checkpoint declara 35B de parametros en su nombre (A3B indica aproximadamente 3B activos por token), aunque el recuento real de parametros en los safetensors asciende a 55.964.637.075 (~56B), lo que sugiere que el total incluye el tower de vision y las tablas de embeddings PLE adicionales. El repositorio ocupa 32,2 GB.

Es relevante ahora porque combina tres tendencias tecnicas: modelos MoE multimodales de gran contexto, cuantizacion agresiva para hardware de consumo (MLX en Mac) y tecnicas de modificacion de comportamiento (abliteration) para eliminar sesgos de rechazo. No obstante, se trata de un derivado experimental sin descargas ni validacion de la comunidad en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con tower de vision y tablas PLE |
| Parametros totales | 55.964.637.075 (~56B, segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | ~3B por token (segun denominacion A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible (el ejemplo de servidor usa --max-kv-size 65536) |
| Tipos de cuantizacion | 4-bit affine con group size 64 (pesos de lenguaje); group size 32 en tablas PLE; 8-bit affine en routers elegibles; tower de vision en precision original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx / mlx-vlm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal image-text-to-text, desarrollado por Qwen (Alibaba). El checkpoint derivado conserva el tokenizer, el tower de vision y la receta de cuantizacion del modelo "Balanced" del que parte. La cuantizacion aplicada es 4-bit affine con group size 64 para los pesos de lenguaje, group size 32 para las tablas n-gram PLE y 8-bit affine para los routers elegibles, manteniendo el tower de vision en su precision original.

La modificacion "abliterated" consiste en una proyeccion de la direccion de rechazo con preservacion de norma, aplicada con fuerza 0,25 sobre 40 proyecciones de salida de atencion y down-projections de expertos compartidos. Las direcciones se obtuvieron usando dos conjuntos de prefijos de continuacion de asistente benignos emparejados. Segun la model card, tanto el padre "Balanced" como este derivado respondieron a las ocho sondas benignas de validacion, sin reduccion observada en falsos rechazos. El checkpoint es un empaquetado autoregresivo; los pesos MTP (multi-token prediction) nativos estan disponibles en el checkpoint fuente. Se ha probado con MLX 0.32.5, Transformers 5.26.0 y una revision concreta de MLX-VLM.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) gracias al tower de vision.
- Soporte de tool calling en formato XML de Qwen, habilitado mediante el parche incluido para el servidor compatible con OpenAI de MLX-VLM.
- Capacidades multilingues: no disponibles en la model card (el modelo base Qwen suele ser multilingue, pero no se confirma aqui).
- Modo de razonamiento extendido: no confirmado en la informacion disponible.
- Ejecucion en hardware Apple Silicon mediante MLX y MLX-VLM.
- Servidor compatible con la API de OpenAI para integracion en aplicaciones.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imagenes y texto en un equipo Apple Silicon gracias al empaquetado MLX 4-bit, lo que permite prototipar aplicaciones de vision-lenguaje sin GPU dedicada.
- Atencion al cliente con contexto largo: el ejemplo de servidor usa una ventana KV de 65.536 tokens, adecuada para conversaciones multi-turno y documentos extensos.
- Automatizacion de agentes con tool calling: el parche incluido habilita llamadas a herramientas en formato XML de Qwen, lo que permite construir agentes que consulten APIs o ejecuten acciones multi-paso.
- Analisis de documentos e imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios combinados con instrucciones textuales.
- Generacion de codigo asistida: un MoE de ~3B activos con contexto amplio puede integrarse en editores o pipelines de CI/CD para sugerencias y revisiones, aunque el rendimiento real no esta validado en la ficha.
- Investigacion sobre alineacion y rechazos: al ser un derivado abliterated, sirve para estudiar como la proyeccion de direcciones de rechazo afecta al comportamiento del modelo en pruebas controladas.
- Despliegue de bajo consumo en estaciones de trabajo Apple: la cuantizacion 4-bit reduce el peso a ~32 GB, lo que permite ejecutarlo en Mac con memoria unificada alta para tareas de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que tanto el padre "Balanced" como este derivado respondieron a las ocho sondas benignas de validacion, sin datos de MMLU, HumanEval, GSM8K ni metricas comparativas.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 32,2 GB en 4-bit, por lo que se necesita al menos ~32-36 GB de memoria unificada o VRAM para cargar los pesos, mas el espacio para la cache KV (el ejemplo usa 65.536 tokens de KV, lo que incrementa el consumo).
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 36 GB o superior (M2 Max, M3 Max, M2/M3 Ultra). En GPU NVIDIA no es el formato nativo (MLX), por lo que requeriria conversion.
- Cabe en GPU de consumo: en Mac con 36-64 GB de memoria unificada si; en GPUs NVIDIA de consumo (RTX 4090 con 24 GB) no cabe directamente en 4-bit sin cuantizacion adicional o offloading.
- Opciones de despliegue: MLX y MLX-VLM (servidor compatible con OpenAI mediante el parche incluido). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit-Abliterated (este) | ~56B totales (nombre 35B-A3B) | No disponible (ejemplo 65.536 KV) | Apache 2.0 | safetensors MLX 4-bit | Derivado abliterated experimental, multimodal |
| Shiftedx/Qwen4-35B-A3B-MLX-4bit (padre "Balanced") | ~56B totales | No disponible | Apache 2.0 | safetensors MLX 4-bit | Mismo tokenizer y vision, sin abliteration |
| Qwen/Qwen4-35B-A3B (original) | ~56B totales | No disponible | Apache 2.0 | safetensors BF16 | Modelo base oficial, incluye pesos MTP nativos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado experimental sin descargas ni validacion de la comunidad; su calidad y estabilidad no estan contrastadas.
- La abliteration puede alterar el comportamiento del modelo mas alla de los rechazos: no hay evidencia de que no degrade la coherencia o la seguridad en otros dominios.
- La model card indica que no se observo reduccion en falsos rechazos en las ocho sondas de validacion, lo que sugiere que el efecto de la modificacion puede ser limitado o nulo en la practica.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados no documentados; el rendimiento multilingue no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y las dependencias (MLX-VLM, parche) deben revisarse por separado.
- Requiere aplicar un parche a una revision concreta de MLX-VLM para el servidor compatible con OpenAI; sin el, el tool calling y el procesamiento de tokens de chat pueden no funcionar.
- Formato MLX limita el despliegue a hardware Apple Silicon; no es directamente compatible con ecosistemas CUDA.
- El recuento real de parametros (~56B) difiere del nombre comercial (35B-A3B), lo que puede confundir sobre los requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit-Abliterated
- Modelo base (padre Balanced): https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Mirror BF16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B/tree/9b467e7598180d34a90bd4af55f7720b514627ab
- Revision de MLX-VLM referenciada: https://github.com/Neywa-Labs/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
