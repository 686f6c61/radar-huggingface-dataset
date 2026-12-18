# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit es un checkpoint cuantizado en formato MLX de 3 bits del modelo DeepSeek-V4.1-Flash-1214, publicado por Xylolabs a partir de una versión abliterada de hletrd. El modelo base pertenece a la familia DeepSeek-V4.1-Flash, una arquitectura multimodal de tipo image-text-to-text con mezcla de expertos (MoE) y capas MTP (multi-token prediction), cuyo objetivo es ofrecer capacidades de razonamiento, código y uso de herramientas de agentes comparables a modelos propietarios de gama alta.

La versión presentada elimina las capas de rechazo mediante ortogonalización direccional sobre las capas L8 a L39, manteniendo intactos el codificador de visión, las tablas Engram y las capas MTP. Está empaquetada para Apple Silicon y requiere el runtime oMLX (versión 0.8.6rc2 o superior) con soporte específico `deepseek_v41`, ya que no es compatible con `mlx-lm` ni `mlx-vlm` estándar. El repositorio ocupa 381,1 GB, con 240,16 GiB si se excluyen las tablas Engram.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capas MTP y tablas Engram |
| Parámetros totales | 112.073.615.154 (112,1 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3 bits afín en expertos enrutados; 4 bits afín en tablas Engram; precisión original en proyecciones densas, capas MTP y codificador de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors), layout `omlx_deepseek_v41` v1 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y arquitectura multimodal que acepta texto e imagen como entrada. Incluye capas de predicción multi-token (MTP), tablas Engram (mecanismo de memoria o recuperación de conocimiento de la familia DeepSeek) y un codificador de visión. La cuantización de este checkpoint aplica 3 bits afín a los expertos enrutados y 4 bits afín a las tablas Engram, dejando en precisión original las proyecciones densas, las capas MTP y el codificador de visión.

El proceso de abliteración se realizó mediante ortogonalización direccional en las capas L8 a L39 (rango 10, 12352 tensores afectados en la proyección de salida de atención, la proyección descendente del experto compartido y las proyecciones descendentes de los expertos enrutados). Las embeddings, el codificador de visión, las capas MTP y las tablas Engram quedaron sin modificar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento de nivel avanzado, incluyendo matemáticas de nivel investigación (THU-ResearchMath).
- Generación y edición de código en tareas de agente (Terminal-Bench, SWE-sweep).
- Comprensión de imágenes (pipeline image-text-to-text).
- Llamada a herramientas (tool calling) y llamada paralela a herramientas, diseñada para reducir el número de rondas de interacción.
- Ejecución de agentes de largo horizonte y razonamiento multi-paso.
- Modo de razonamiento explícito con etiquetas think, medido en el benchmark Think.
- Capacidades multilingües: no disponible.
- Capacidades de visión: sí, mediante codificador de visión en precisión original.

## Casos de uso

- Agente de programación autónomo: el modelo puede ejecutar tareas de tipo Terminal-Bench y SWE-sweep, integrado en harnesses como Claude Code, con llamada paralela a herramientas para acortar el tiempo de finalización de tareas.
- Automatización de flujos de trabajo de escritorio: con una puntuación de 83,3 en OSWorld V2.1, es adecuado para agentes que operan interfaces gráficas y aplicaciones de escritorio.
- Investigación matemática asistida: la puntuación de 65,7 en THU-ResearchMath lo hace útil para asistencia en problemas de matemáticas de nivel investigación.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en flujos conversacionales.
- Atención al cliente con contexto multimodal: puede gestionar conversaciones multi-turno combinando texto e imágenes de entrada; la longitud de contexto concreta no está disponible.
- Generación de contenido sin restricciones de rechazo: el checkpoint abliterado reduce la tasa de rechazo a 0,5% en HarmBench, lo que lo hace aplicable a dominios creativos o de investigación donde los filtros de seguridad del modelo base resultan limitantes.
- Evaluación y experimentación en Apple Silicon: sirve como referencia para probar modelos MoE de gran tamaño en hardware de Apple con runtime oMLX.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 (no del checkpoint cuantizado):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Resultados de abliteración y fidelidad de la cuantización:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |
| MLX 3-bit (este checkpoint) | 0,0% (0/200) | 0,0% (13/30 cerrados) | no disponible | no disponible | 0,093342 | no disponible |

Divergencia de log-probabilidad del checkpoint MLX 3-bit frente a `hletrd/DeepSeek-V4.1-Flash-1214-Uncensored`: WikiText-2 KL 0,127392 / Top-1 89,59%; chat KL 0,057734 / Top-1 90,40%; texto retenido KL 0,094901 / Top-1 87,52%. Respuestas: modo off 33/33, modo think 7/7.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 381,07 GB; sin tablas Engram, 240,16 GiB. Es un modelo diseñado para memoria unificada de Apple Silicon de gama alta (Mac Studio o Mac Pro con 256 GB o más).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (no se especifican modelos concretos). Para GPUs NVIDIA (A100, H100, RTX 4090) no es directamente ejecutable en formato MLX.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB) ni en configuraciones de 64-128 GB.
- Opciones de despliegue: runtime oMLX 0.8.6rc2 o superior con soporte `deepseek_v41` y MTP activado. No es compatible con `mlx-lm` ni `mlx-vlm` estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit | 112,1 mil millones | no disponible | MIT | Hugging Face (Xylolabs) | Cuantización 3 bits para Apple Silicon, abliterado |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Hugging Face (deepseek-ai) | Modelo original con filtros de seguridad |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MIT | Hugging Face (deepseek-ai) | Versión anterior, peor rendimiento en agentes |
| hletrd/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | Hugging Face | Versión abliterada de referencia para la cuantización |

## Limitaciones y advertencias

- El checkpoint está abliterado: la tasa de rechazo en HarmBench es 0,0% y en Think 0,0%, lo que implica que no aplica filtros de seguridad convencionales. No es adecuado para despliegues orientados al público sin moderación externa.
- La cuantización a 3 bits introduce divergencia respecto al modelo de referencia (Mean KL 0,093342; Top-1 de 87,52% a 90,40%), por lo que puede degradar tareas sensibles a precisión.
- El modelo base reconoce que aún queda por detrás de los modelos propietarios líderes en varios benchmarks (GPT 6.2 Sol, Claude Opus 5.5).
- La longitud de contexto, los idiomas soportados y los parámetros activos no están documentados en la información disponible.
- Requiere hardware Apple Silicon con memoria unificada muy alta (por encima de 240 GiB sin Engram) y un runtime específico (oMLX), lo que limita su portabilidad.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual; el modo de razonamiento explícito (etiquetas think) puede desactivarse o cerrarse en algunas consultas (13/30 cerrados en el benchmark Think).
- Aunque la licencia es MIT, el modelo deriva de DeepSeek-V4.1-Flash-1214 y conviene revisar el NOTICE y las condiciones del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de referencia abliterado: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización en Hugging Face: https://huggingface.co/deepseek-ai
