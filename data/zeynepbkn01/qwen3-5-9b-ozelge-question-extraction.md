# zeynepbkn01/qwen3.5-9b-ozelge-question-extraction

## Resumen

Qwen3.5-9b-ozelge-question-extraction es un modelo de lenguaje afinado por zeynepbkn01 a partir de mlx-community/Qwen3.5-9B-OptiQ-4bit, una conversión a formato MLX con cuantización de 4 bits del modelo Qwen3.5 de 9B parámetros. El modelo resuelve una tarea muy concreta: extraer la pregunta o preguntas originales del solicitante a partir del texto de respuesta de una consulta tributaria turca (vergi özelgesi), devolviendo un JSON en turco con el esquema `{"soru_sayisi": 1, "sorular": ["..."]}`.

El ajuste se realizó mediante LoRA sobre 2.000 documentos tributarios turcos revisados por humanos (conjunto T06), y el checkpoint seleccionado (paso 1.500) se fusionó directamente en los pesos base, por lo que no requiere cargar un adaptador separado. El modelo declara una puntuación de 94,35 COMPOSITE sobre un conjunto de test de 200 documentos, una métrica específica del proyecto y no un benchmark general.

Su relevancia es acotada pero clara: automatiza la estructuración de colecciones de consultas tributarias turcas para flujos de búsqueda, triaje y anotación. Es importante señalar que solo funciona en entornos MLX (Apple Silicon) y que no es un checkpoint estándar de Transformers/PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), pesos en formato MLX con cuantización de 4 bits (OptiQ) |
| Parametros totales | 8.953.801.728 (aproximadamente 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ajuste y la evaluación usaron una longitud máxima de secuencia de 2.048 tokens |
| Tipos de cuantizacion | 4 bits (OptiQ), formato MLX |
| Idiomas soportados | turco (tarea objetivo); el campo de idiomas del Hub figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (no compatible con `transformers.AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only de aproximadamente 8,95 mil millones de parámetros, convertido a MLX y cuantizado a 4 bits con el esquema OptiQ por mlx-community. Sobre esa base se aplicó un ajuste fino con LoRA empleando 2.000 documentos de consultas tributarias turcas revisados por humanos (conjunto T06). El checkpoint de LoRA seleccionado, correspondiente al paso 1.500, se fusionó con los pesos base mediante `mlx-lm`, de modo que el repositorio contiene un único conjunto de pesos fusionados sin adaptador separado.

No se detalla en la información disponible la composición exacta del dataset de preentrenamiento del modelo base, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La evaluación se realizó sobre un conjunto de test reservado de 200 documentos con una longitud máxima de secuencia de 2.048 tokens, y la métrica reportada (94,35 COMPOSITE) es propia del proyecto, no un benchmark estándar.

## Capacidades

- Extracción de preguntas del solicitante a partir de textos de respuestas de consultas tributarias turcas.
- Generación de salida estructurada en JSON con el esquema `{"soru_sayisi": <int>, "sorular": ["..."]}`.
- Conteo de preguntas legales distintas presentes en un documento.
- Distinción entre preguntas del solicitante y citas legislativas (la model card indica explícitamente que no debe convertir citas de legislación en preguntas).
- Conservación del contexto relevante del solicitante en la extracción.
- Procesamiento de conversaciones con plantilla de chat (`apply_chat_template`) y modo sin razonamiento explícito (`enable_thinking=False`).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües generales: no documentadas; el modelo está orientado al turco.

## Casos de uso

- Estructuración de archivos de consultas tributarias: el modelo recibe el texto completo de una respuesta de vergi özelgesi y devuelve un JSON con las preguntas del solicitante, lo que permite convertir documentos no estructurados en registros indexables.
- Búsqueda y recuperación documental: al extraer y normalizar las preguntas, se pueden construir índices de búsqueda sobre colecciones de consultas tributarias y facilitar la recuperación por similitud semántica.
- Triaje y clasificación previa: la salida con `soru_sayisi` permite detectar documentos con múltiples preguntas y enrutarlos a revisores especializados.
- Anotación asistida para equipos legales: el modelo genera una propuesta de extracción que un revisor humano valida, reduciendo el tiempo de anotación manual en corpus tributarios.
- Preparación de datasets de entrenamiento: las extracciones sirven como etiquetas iniciales para construir o ampliar conjuntos de datos de preguntas-respuesta en el dominio fiscal turco.
- Revisión de calidad de colecciones: comparar la extracción automática con la pregunta registrada originalmente permite detectar documentos mal catalogados o incompletos.
- Prototipado en Apple Silicon: al estar en formato MLX, permite ejecutar el flujo completo en un Mac con chip Apple para pruebas y desarrollo sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| COMPOSITE (test de 200 documentos) | 94,35 | Métrica específica del proyecto, no un benchmark estándar |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 7,1 GB en cuantización de 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos.
- Plataforma: exclusivamente MLX, orientado a Apple Silicon (chips M1, M2, M3, M4 y posteriores). No se puede cargar con `transformers.AutoModelForCausalLM`.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables al formato MLX; no hay soporte documentado para CUDA.
- Memoria unificada recomendada en Mac: al menos 16 GB para cargar el modelo de 7,1 GB con margen para el contexto; 24 GB o más para secuencias largas.
- Opciones de despliegue: `mlx-lm` (librería `mlx_lm`), con descarga mediante `huggingface_hub` (`hf download`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zeynepbkn01/qwen3.5-9b-ozelge-question-extraction | ~8,95B | no disponible (entrenado a 2.048 tokens) | MLX 4 bits | Apache 2.0 | Afinado para extracción de preguntas en consultas tributarias turcas |
| mlx-community/Qwen3.5-9B-OptiQ-4bit | ~8,95B | no disponible | MLX 4 bits | Apache 2.0 | Modelo base sin ajuste específico de dominio |
| Qwen3.5-9B (original) | ~8,95B | no disponible | safetensors / Transformers | Apache 2.0 | Modelo generalista; requiere adaptación para la tarea |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en extracción de preguntas de consultas tributarias turcas; su uso fuera de ese dominio no está validado.
- La salida es una extracción generada automáticamente y no constituye asesoramiento legal o fiscal; debe ser revisada por una persona cualificada antes de usarse en decisiones de alto impacto.
- Documentos muy largos pueden superar la longitud de contexto usada en entrenamiento (2.048 tokens) y producir resultados menos fiables.
- Solo funciona en entornos MLX sobre Apple Silicon; no es un checkpoint estándar de Transformers/PyTorch y no se puede cargar con `AutoModelForCausalLM`.
- La puntuación de 94,35 COMPOSITE es una métrica propia del proyecto sobre 200 documentos y no es comparable con benchmarks generales.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo generativo puede producir preguntas inexistentes o fusionar preguntas distintas; se recomienda validación.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del proceso de cuantización.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeynepbkn01/qwen3.5-9b-ozelge-question-extraction
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Documentación de MLX: https://ml-explore.github.io/mlx/
