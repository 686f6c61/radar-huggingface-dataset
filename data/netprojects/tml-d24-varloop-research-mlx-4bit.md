# netprojects/TML-d24-varloop-research-MLX-4bit

## Resumen

TML-d24-varloop-research es un modelo de investigación publicado por Thinking Machines: un transformer de mezcla de expertos (MoE) de 26.400 millones de parámetros con doce capas intermedias que pueden ejecutarse un número variable de veces en inferencia (de 1 a 5 pasadas, 3 por defecto). Es la variante "bucle variable" de Inkling 2 Mini, su hermano de producción, y Thinking Machines lo distribuye como artefacto de investigación, recomendando Inkling 2 Mini para uso productivo. La ficha que nos ocupa es la cuantización a 4 bits en formato MLX para Apple Silicon, publicada por el usuario netprojects junto con el codificador de visión y un borrador MTP para decodificación especulativa.

El interés de este checkpoint es doble: por un lado, permite estudiar el comportamiento de un modelo con cómputo adaptativo en inferencia, donde el número de pasadas por capa se convierte en un dial entre velocidad y capacidad de recuperación en contexto largo; por otro, ofrece una ruta práctica para ejecutar un MoE multimodal de 26.400 millones de parámetros en un Mac con memoria unificada, algo imposible con los pesos originales en NVFP4 y MXFP8.

El modelo cubre texto e imagen (pipeline image-text-to-text), admite tool calling, plantilla de chat con niveles de esfuerzo de razonamiento y decodificación especulativa mediante un borrador entrenado a 3 pasadas. Su licencia Apache 2.0 y su tamaño de repo de 17,2 GB lo hacen accesible para experimentación local en hardware de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle variable en 12 capas intermedias (inkling2_loop) |
| Parametros totales | 26.388.641.280 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks cubren ventanas de hasta 1M tokens) |
| Tipos de cuantizacion | 4 bits afín con grupo 64 (expertos enrutados, atención, embeddings, capa de salida y proyecciones de atención de visión); el modelo base usa NVFP4 / MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); borrador MTP en `mtp.safetensors` |
| Libreria | mlx (mlx-vlm con soporte Inkling) |
| Tamano del repo | 17,2 GB (16,5 GB de pesos + 0,64 GB de borrador) |
| Modalidad | image-text-to-text (visión + texto) |
| Pasadas de bucle | 1 a 5, por defecto 3 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura inkling2_loop: un transformer de mezcla de expertos en el que doce capas centrales se reutilizan un número configurable de veces. Con 3 pasadas por defecto se ejecutan 48 pasadas de capa por token; con 1 pasada, 24; con 5, 72. Esta reutilización de parámetros permite aumentar el cómputo efectivo sin incrementar el número de pesos, y el checkpoint incorpora un codificador de visión y un borrador MTP (DSpark) entrenado específicamente con 3 pasadas para decodificación especulativa.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card del build sí documenta el proceso de cuantización: los expertos enrutados, publicados originalmente en NVFP4 y MXFP8, se recuantizan a 4 bits afín con grupo 64, la misma receta que el build de Inkling 2 Mini del mismo autor. El resultado conserva el mismo siguiente token que el build 4/8 bits en el 93,2 % de las posiciones (KL media de 0,014 a 3 pasadas). El código de bucle de inkling2-mlx se validó contra la implementación de Transformers de Thinking Machines (5.24.1) a 1, 2, 3, 4 y 5 pasadas, con una diferencia máxima de logits de 3,6e-6.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables mediante la plantilla de chat: `none`, `minimal`, `low`, `medium`, `high` (por defecto), `xhigh`, `max` o un valor numérico entre 0,0 y 0,99.
- Comprensión de imágenes (image-text-to-text) gracias al codificador de visión incluido.
- Razonamiento de múltiples pasos y agentes: los resultados en SWE-bench Verified y Pro v2 indican capacidad para tareas de ingeniería de software con uso de bash.
- Tool calling / function calling: verificado por el autor del build a 3 pasadas.
- Recuperación en contexto largo: los benchmarks MRCR v2 con 8 agujas y GraphWalks BFS demuestran manejo de ventanas de hasta 1M tokens, con mejora notable al aumentar las pasadas.
- Decodificación especulativa mediante borrador MTP (solo a 3 pasadas).
- Procesamiento de documentos: resultados en OmniDocBench v1.6.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre cómputo adaptativo: el modelo permite medir cómo afecta el número de pasadas a la calidad en distintas tareas (recuperación en contexto largo, matemáticas, código) sin cambiar de checkpoint, ajustando `INKLING2_LOOP_PASSES` entre 1 y 5.
- Análisis de documentos largos en local: con 3 a 5 pasadas y su ventana de contexto extendida, puede procesar documentos técnicos o legales de cientos de miles de tokens en un Mac con memoria unificada, usando el codificador de visión para páginas escaneadas.
- Asistente de código en estación de trabajo Apple: los resultados de SWE-bench Verified (78,7 % a 3 pasadas) y el soporte de tool calling lo hacen viable para tareas de edición de código y ejecución de comandos en un entorno controlado.
- Automatización de agentes con bash: su rendimiento en SWE-bench Pro v2 Hard (78,9 % a 3 pasadas) sugiere uso en pipelines de resolución de incidencias donde el agente inspecciona repositorios y ejecuta pruebas.
- Extracción de información de documentos escaneados: OmniDocBench v1.6 al 92,1 % a 3 pasadas respalda tareas de parsing de tablas y formularios con entrada de imagen.
- Prototipado de aplicaciones multimodales en Apple Silicon: al ejecutarse con mlx-vlm y servirse con `mlx_vlm.server`, sirve como backend local para demos de chat con imagen antes de migrar a Inkling 2 Mini en producción.
- Evaluación comparativa de cuantizaciones: útil para estudiar la degradación de un modelo MoE multimodal al pasar de 4/8 bits a 4 bits puros, con métricas de KL y coincidencia de siguiente token ya publicadas.

## Benchmarks y rendimiento

Resultados publicados por Thinking Machines (sus harnesses y ajustes) para el modelo base, comparando el número de pasadas con Inkling 2 Mini:

| Benchmark | Inkling 2 Mini | 1 pasada | 2 pasadas | 3 pasadas | 4 pasadas | 5 pasadas |
|---|---|---|---|---|---|---|
| SWE-bench Verified (solo bash) | 79,2 % | 56,3 % | 76,5 % | 78,7 % | 79,3 % | 79,6 % |
| SWE-bench Pro v2 Hard | 77,9 % | 39,7 % | 69,1 % | 78,9 % | 76,0 % | 78,4 % |
| GPQA Diamond | 86,6 % | 69,6 % | 79,2 % | 84,2 % | 81,9 % | 83,1 % |
| MMMU Pro | 74,9 % | 63,6 % | 69,8 % | 71,4 % | 72,1 % | 73,2 % |
| OmniDocBench v1.6 | 92,8 % | 86,6 % | 90,5 % | 92,1 % | 91,8 % | 92,5 % |
| MRCR v2 8 agujas, 256K–512K | 46,4 % | 26,2 % | 65,2 % | 89,2 % | 93,4 % | 92,1 % |
| MRCR v2 8 agujas, 512K–1M | 37,7 % | 20,6 % | 49,7 % | 72,3 % | 81,4 % | 79,9 % |
| GraphWalks BFS 1M | 50,0 % | 5,7 % | 39,4 % | 52,1 % | 56,2 % | 57,8 % |

Rendimiento del build 4 bits frente al 4/8 bits (3 pasadas): mismo siguiente token en el 93,2 % de las posiciones, KL media de 0,014. En GSM8K con 20 preguntas fijas y razonamiento `none` en greedy: 14/20 para el build 4 bits a 3 pasadas, frente a 16/20 del 4/8 bits a 3 pasadas (15/20 a 2 pasadas y 16/20 a 5 pasadas).

Velocidad medida en un MacBook Pro M5 Max de 128 GB (26 de noviembre de 2026, dos prompts de 128 tokens, greedy, razonamiento `none`, cifras indicativas):

| Pasadas | Pasadas de capa por token | 4/8 bits (tok/s) | 4 bits (tok/s) |
|---|---|---|---|
| 1 | 24 | 97,7 | no disponible |
| 2 | 36 | 69,3 | 117,3 |
| 3 (por defecto) | 48 | 51,6 | 85,5 |
| 4 | 60 | 42,2 | no disponible |
| 5 | 72 | 35,3 | 54,2 |

## Requisitos de hardware

- VRAM o memoria unificada: 16,5 GB de pesos más 0,64 GB de borrador; en la práctica se necesita margen para el contexto KV, por lo que un equipo de 32 GB es el mínimo razonable y 64 GB o más permite ventanas largas.
- Hardware validado: MacBook Pro con M5 Max y 128 GB de memoria unificada, MLX 0.32.5.
- GPU dedicadas: no disponible; este build es específico para Apple Silicon mediante MLX y no se ha validado en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no aplica a este formato; para CUDA habría que recurrir a los pesos originales o a otras cuantizaciones del modelo base.
- Despliegue: `mlx_vlm.server` o la API de `mlx_vlm` con la librería `inkling2-mlx` v0.2.8 (MLX-VLM estándar rechaza checkpoints de bucle variable). PyTorch y torchvision solo se usan en CPU por el procesador de imágenes.
- Throughput: entre 54,2 y 117,3 tok/s en el build 4 bits según pasadas (2 a 5) en M5 Max; 35,3 a 97,7 tok/s en el build 4/8 bits (1 a 5 pasadas).
- Configuración de pasadas: variable de entorno `INKLING2_LOOP_PASSES` o `loop_num_passes` en `text_config` del `config.json`. El borrador MTP solo carga a 3 pasadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TML-d24-varloop-research (este build, 4 bits) | 26,4 mil millones | no disponible (evaluado hasta 1M) | Apache 2.0 | Hugging Face, MLX | Bucle variable 1-5 pasadas, visión, 16,5 GB |
| TML-d24-varloop-research-MLX-4-8bit | 26,4 mil millones | no disponible | Apache 2.0 | Hugging Face, MLX | Build recomendado por el autor, 19,5 GB, sin pérdida en expertos |
| Inkling 2 Mini | no disponible | no disponible | no disponible | Hugging Face | Hermano de producción recomendado por Thinking Machines; supera al varloop en la mayoría de benchmarks |
| thinkingmachines/TML-d24-varloop-research (original) | 26,4 mil millones | no disponible | Apache 2.0 | Hugging Face | Pesos en NVFP4 / MXFP8, orientado a CUDA |

## Limitaciones y advertencias

- Es un artefacto de investigación: Thinking Machines recomienda Inkling 2 Mini para producción, y el propio autor del build señala el 4/8 bits como opción preferente.
- La cuantización a 4 bits puros degrada la calidad: mismo siguiente token que el 4/8 bits solo en el 93,2 % de las posiciones y 14/20 en GSM8K frente a 16/20.
- El borrador MTP solo funciona a 3 pasadas; con otros valores hay que renunciar a la decodificación especulativa.
- Requiere `inkling2-mlx` v0.2.8 o superior; MLX-VLM estándar no carga checkpoints de bucle variable.
- Dependencia de Apple Silicon: no hay soporte validado para CUDA en este formato.
- El modelo puede razonar durante mucho tiempo; es necesario fijar `max_tokens` para evitar generaciones excesivamente largas.
- Con 1 pasada el rendimiento cae de forma drástica en tareas de contexto largo (26,2 % en MRCR v2 256K–512K frente a 89,2 % a 3 pasadas) y en agentes (39,7 % en SWE-bench Pro v2 Hard).
- Sesgos conocidos, idiomas soportados y riesgos de alucinación específicos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un modelo de investigación conviene validar el comportamiento en el dominio de aplicación antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/TML-d24-varloop-research-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Build 4/8 bits recomendado: https://huggingface.co/netprojects/TML-d24-varloop-research-MLX-4-8bit
- Build de referencia Inkling 2 Mini 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Inkling 2 Mini MLX 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Repositorio inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
