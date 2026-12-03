# nlpai-lab/LEAN-base

## Resumen

LEAN-base es un compresor de contexto extractivo de tipo ligero desarrollado por el laboratorio nlpai-lab para su uso en pipelines de generación aumentada por recuperación (RAG). Se trata de un modelo de 149 millones de parámetros construido sobre el encoder ModernBERT-base, cuyo cometido es decidir, a nivel de frase, qué oraciones de los pasajes recuperados deben conservarse y cuáles descartarse antes de enviar el contexto a un LLM lector. El modelo se presenta en el artículo *LEAN: Lightweight Evidence Extraction for Advanced Context Compression through Goal-aligned Training* (arXiv:2612.03679), aceptado en AAAI 2027.

El problema que resuelve es el coste y la latencia asociados a inyectar veinte pasajes recuperados en la ventana de contexto de un LLM: LEAN-base comprime esos veinte pasajes en aproximadamente 20 ms por consulta con solo 0,1B de parámetros, alcanzando un CES de 0,968, el mejor equilibrio calidad-compresión-latencia entre ocho compresores comparados, incluidos varios basados en LLM de 7B. Frente a alternativas generativas que reescriben el contexto, LEAN-base opera de forma puramente extractiva: el contexto comprimido es siempre un subconjunto literal del texto original, lo que elimina el riesgo de introducir contenido alucinado durante la compresión.

La relevancia actual del modelo radica en que ofrece una alternativa económica y determinista a los compresores basados en LLM grandes para sistemas RAG en producción, con licencia MIT y un coste computacional que permite ejecutarlo en GPU de consumo. Está entrenado exclusivamente en inglés y su arquitectura es un transformer encoder bidireccional con pooling de atención de 8 cabezas y una cabeza de decisión keep/drop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con pooling de atención de 8 cabezas y cabeza de clasificación keep/drop por frase |
| Parametros totales | 149.014.272 (0,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por entrada (consulta + pasaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; soporta carga en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LEAN-base parte de ModernBERT-base como encoder y añade un mecanismo de pooling de atención de 8 cabezas que agrega las representaciones de los tokens de cada frase, seguido de una cabeza que emite una decisión binaria keep/drop por oración. Cada pasaje se procesa en una única pasada del encoder: la consulta y todas las frases del pasaje se codifican juntas (hasta 512 tokens por entrada), y todas las decisiones de conservación se derivan de esa misma forward pass, lo que explica su baja latencia. El modelo es extractivo a nivel de frase: el contexto comprimido es siempre un subconjunto del texto original, sin reescritura.

El entrenamiento combina dos fases. Primero, un calentamiento supervisado sobre los hechos de soporte de HotpotQA (dataset `hotpotqa/hotpot_qa`). Después, la política se optimiza con RLOO (REINFORCE leave-one-out) contra un lector congelado Llama-3.1-8B-Instruct, con la recompensa `EM + F1 - F1^2 * (frases conservadas / frases totales)`, que equilibra la retención de calidad de respuesta con la tasa de compresión. Los datos de entrenamiento incluyen también `google-research-datasets/natural_questions`. La segmentación de frases en los datos de entrenamiento se realizó con spaCy `en_core_web_sm`, plegando el título del pasaje en su primera frase con el formato `"{title}\n{sentence}"`.

## Capacidades

- Compresión extractiva de contexto a nivel de frase: decide qué oraciones de cada pasaje recuperado se conservan y cuáles se descartan.
- Procesamiento de hasta 20 pasajes recuperados por consulta con una sola pasada del encoder por pasaje.
- Toma de decisiones de conservación en una única forward pass por (consulta, pasaje), sin generación autoregresiva.
- Optimización alineada con el lector: la política se entrena contra las respuestas de un lector Llama-3.1-8B-Instruct congelado.
- Soporte de carga en bfloat16 y de `flash_attention_2` para mejorar el throughput en GPU.
- Capacidad de batching de pasajes para aumentar el rendimiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un componente especializado de compresión, no un modelo generativo.
- Sin capacidades multimodales ni de audio.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Compresión de contexto en pipelines RAG de producción: antes de enviar los veinte pasajes recuperados al LLM lector, LEAN-base filtra las frases irrelevantes en unos 20 ms por consulta, reduciendo el número de tokens de entrada y el coste por llamada al LLM sin reescribir el contenido.
- Reducción de latencia en asistentes de pregunta-respuesta sobre documentación: al recortar el contexto a las frases de evidencia, se acorta el prompt del lector y disminuye el tiempo hasta el primer token, manteniendo la calidad de respuesta medida en NQ, TriviaQA, HotpotQA, 2WikiMultihopQA y MuSiQue.
- RAG multi-salto sobre corpus enciclopédicos: el modelo está entrenado con hechos de soporte de HotpotQA y Natural Questions, por lo que es adecuado para preguntas que requieren combinar evidencia de varios pasajes, conservando las frases puente necesarias.
- Despliegue en entornos con GPU de consumo: con 149M de parámetros y carga en bfloat16, cabe en GPUs consumer y permite ejecutar la compresión en la misma máquina que el servicio de recuperación, sin depender de un LLM grande adicional.
- Control de costes en sistemas de búsqueda aumentada a gran escala: al ser extractivo y determinista, el contexto comprimido es auditable (subconjunto literal del original), lo que facilita la trazabilidad y evita contenido alucinado en la fase de compresión.
- Preprocesado en pipelines de evaluación o anotación: puede usarse para seleccionar automáticamente las frases de evidencia de un conjunto de pasajes recuperados antes de pasarlos a un anotador humano o a un modelo de evaluación.

## Benchmarks y rendimiento

Resultados publicados en la model card. QCE es la media armónica de la retención de calidad de respuesta y la tasa de compresión; CES añade la latencia de compresión como tercer término. Ambos se promedian macro sobre cinco benchmarks (NQ, TriviaQA, HotpotQA, 2WikiMultihopQA y MuSiQue); mayor es mejor. La latencia es el tiempo de reloj por consulta.

| Modelo | Parametros | Latencia (ms) | QCE (EM) | QCE (F1) | CES (EM) | CES (F1) |
|---|---|---|---|---|---|---|
| CompAct | 7B | 3.106 | 0,939 | 0,940 | 0,481 | 0,481 |
| Refiner | 7B | 3.698 | 0,910 | 0,918 | 0,447 | 0,448 |
| LEAN-base | 0,1B | 20 | no disponible en el extracto | no disponible en el extracto | 0,968 | no disponible en el extracto |

Nota: la model card indica que LEAN-base alcanza un CES de 0,968, el mejor equilibrio entre los ocho compresores comparados, pero el extracto disponible no incluye la fila completa de LEAN-base ni las del resto de comparadores en la tabla de resultados. Los valores de CompAct y Refiner corresponden a la configuración top-5.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,6 GB en precisión completa (fp32) y aproximadamente 0,3 GB en bfloat16, dado el tamaño del repositorio (0,6 GB) y los 149M de parámetros.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en A100, H100, RTX 4090 y GPUs consumer de gama media.
- Cabe holgadamente en GPU de consumo (por ejemplo, RTX 3060, RTX 4060 o superiores).
- Opciones de despliegue: la clase del modelo vive en el repositorio GitHub de LEAN (`src.models.compressor.SentenceCompressor`), no en `transformers`; se carga con `from_checkpoint` y se recomienda `torch_dtype=torch.bfloat16` y `attn_implementation="flash_attention_2"` en GPU, con batching de pasajes.
- Latencia: aproximadamente 20 ms por consulta al comprimir los top-20 pasajes recuperados, según la model card.
- Throughput: no disponible de forma explícita; se recomienda el batching de pasajes para maximizarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Latencia (ms) | CES (EM) | Licencia |
|---|---|---|---|---|---|
| LEAN-base | 0,1B | Extractivo, nivel de frase | 20 | 0,968 | MIT |
| CompAct | 7B | Compresión basada en LLM | 3.106 | 0,481 | no disponible |
| Refiner | 7B | Compresión basada en LLM | 3.698 | 0,447 | no disponible |

LEAN-base logra un CES (EM) de 0,968 frente a 0,481 de CompAct y 0,447 de Refiner, con dos órdenes de magnitud menos de latencia y 70 veces menos parámetros. La comparación completa con los ocho compresores del artículo no está disponible en el extracto proporcionado.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado exclusivamente en inglés; su rendimiento en otros idiomas no está caracterizado.
- Modelo especializado, no generativo: no produce texto, no responde preguntas por sí mismo y no soporta tool calling ni razonamiento multi-step; debe integrarse con un lector LLM.
- Dependencia del lector: la política se optimizó contra Llama-3.1-8B-Instruct congelado; su comportamiento con otros lectores puede diferir del reportado.
- Ventana de 512 tokens por (consulta, pasaje): los pasajes más largos deben truncarse o dividirse.
- Riesgo de descartar evidencia: al ser una decisión binaria por frase, puede eliminar oraciones relevantes en preguntas que requieren matices; el contexto comprimido es un subconjunto del original, lo que evita alucinación en la compresión pero no errores de selección.
- Integración no estándar: la clase del modelo no está en `transformers` y requiere clonar el repositorio de LEAN y usar su código de tokenización de pasajes.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (HotpotQA y Natural Questions) para usos derivados.
- Sin datos publicados sobre sesgos; no se han caracterizado sesgos demográficos o culturales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nlpai-lab/LEAN-base
- Repositorio GitHub: https://github.com/dltmddbs100/LEAN
- Artículo arXiv: https://arxiv.org/abs/2612.03679
- Conferencia AAAI 2027: https://aaai.org/conference/aaai/aaai-27/
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Dataset Natural Questions: https://huggingface.co/datasets/google-research-datasets/natural_questions
