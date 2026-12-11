# veripazari/distilbert-base-turkish-cased

## Resumen

DistilBERTurk es un modelo de lenguaje tipo encoder basado en una versión destilada de BERT, entrenado específicamente para el turco con distinción de mayúsculas y minúsculas (cased). El modelo original fue desarrollado por el equipo de la MDZ Digital Library (dbmdz) de la Biblioteca Estatal de Baviera, y la ficha que nos ocupa es un espejo archivado por VeriPazarı con la documentación traducida al turco. Se trata, por tanto, de una redistribución del modelo original `dbmdz/distilbert-base-turkish-cased`, no de un entrenamiento nuevo.

El modelo resuelve tareas de comprensión del lenguaje natural en turco —clasificación de texto, etiquetado de secuencias, reconocimiento de entidades nombradas (NER), etiquetado gramatical (PoS)— con un coste computacional muy inferior al de BERTurk completo. Con 68.122.112 parámetros (frente a los ~110 millones de BERT-base), mantiene una diferencia de rendimiento de aproximadamente un 1,18 % respecto a su modelo profesor en las tareas evaluadas.

Es relevante para quienes necesitan un encoder turco ligero, desplegable en hardware modesto y con licencia MIT permisiva. No es un modelo generativo: es un encoder bidireccional que produce representaciones contextuales y requiere una cabeza de tarea (clasificación, token classification, etc.) para aplicaciones concretas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parámetros totales | 68.122.112 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estándar de BERT; no confirmado explícitamente en la model card) |
| Tipos de cuantización | no disponible (pesos PyTorch estándar; cuantización posible vía herramientas externas) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (pytorch_model.bin); también se referencian checkpoints TensorFlow en los tags |

## Arquitectura y entrenamiento

DistilBERTurk sigue la arquitectura DistilBERT descrita por Sanh et al. (2019): un transformer encoder de 6 capas (frente a las 12 de BERT-base), inicializado por destilación desde el modelo profesor BERTurk cased. La destilación reduce el número de capas a la mitad y elimina el entrenamiento de la tarea de masked language modeling en la fase de destilación, conservando las representaciones del profesor mediante una pérdida combinada de destilación y entrenamiento supervisado.

El entrenamiento se realizó sobre 7 GB de los datos originales empleados para entrenar BERTurk, usando la implementación oficial de Hugging Face para destilación, durante 5 días en 4 GPU RTX 2080 Ti. El modelo profesor fue la versión cased de BERTurk. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales; se trata de un encoder preentrenado, no de un modelo instruido.

## Capacidades

- Generación de representaciones contextuales del turco para tareas downstream (no genera texto de forma autoregresiva).
- Clasificación de texto y de secuencias (sentiment analysis, detección de temas, filtrado).
- Etiquetado de secuencias: NER y PoS tagging, con rendimiento superior a XLM-RoBERTa de 24 capas en PoS según la model card.
- Extracción de embeddings para búsqueda semántica y similitud de frases en turco.
- Distinción de mayúsculas y minúsculas (cased), relevante para nombres propios y siglas en turco.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo conversacional.
- Capacidades multilingües limitadas al turco; no se documenta transferencia a otras lenguas.

## Casos de uso

- Reconocimiento de entidades nombradas en turco: ajuste fino con una cabeza de token classification para extraer personas, organizaciones y lugares de textos periodísticos o documentos administrativos, aprovechando el vocabulario cased para preservar nombres propios.
- Etiquetado gramatical (PoS) en pipelines de procesamiento lingüístico: el modelo supera a XLM-RoBERTa de 24 capas en esta tarea según la model card, con un coste de inferencia mucho menor.
- Clasificación de opiniones y moderación de contenido: ajuste fino sobre el encoder para detectar toxicidad, spam o sentimiento en reseñas y comentarios en turco.
- Búsqueda semántica y deduplicación de documentos: uso de los embeddings del token [CLS] o mean-pooling para indexar y comparar textos turcos en sistemas de recuperación.
- Filtrado y enrutamiento de tickets de soporte: clasificación de consultas entrantes por categoría antes de derivarlas a un modelo generativo mayor, reduciendo coste y latencia.
- Preprocesamiento para RAG en turco: generación de embeddings de chunks de documentación para un recuperador ligero que alimente a un LLM generativo, dado el bajo coste del encoder.
- Análisis de redes sociales: extracción de entidades y clasificación de publicaciones en turco en tiempo casi real sobre CPU o GPU de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica cualitativamente que DistilBERTurk supera a XLM-RoBERTa de 24 capas en PoS tagging y que la diferencia global con el modelo profesor BERTurk es de aproximadamente un 1,18 %, pero no se aportan cifras concretas de MMLU, HumanEval, GSM8K ni de las tareas NER/PoS. Se remite al repositorio `stefan-it/turkish-bert` para resultados detallados, que no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (68 M parámetros × 4 bytes); en fp16 unos 0,14 GB. Con activaciones y batch pequeño, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 2080 Ti, RTX 3060, RTX 4090, así como A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer y también en CPU: es viable la inferencia en CPU para lotes pequeños, con latencias de decenas de milisegundos por secuencia.
- Opciones de despliegue: Hugging Face Transformers (PyTorch), ONNX Runtime, TorchScript, y exportación a GGUF/llama.cpp no está documentada para este modelo. También es posible servir con TGI o vLLM, aunque su naturaleza de encoder limita el beneficio de motores orientados a generación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| DistilBERTurk (este) | 68,1 M | 512 (estándar BERT) | turco | MIT | Destilado de BERTurk cased; ~1,18 % por debajo del profesor |
| BERTurk cased (profesor) | ~110 M | 512 | turco | MIT (según repo original) | Mayor precisión, mayor coste |
| XLM-RoBERTa base | ~278 M | 512 | 100 idiomas | MIT | Multilingüe; superado en PoS por DistilBERTurk según la model card |
| DistilBERT multilingüe | ~135 M | 512 | 104 idiomas | Apache 2.0 | Alternativa multilingüe, no específica de turco |

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no produce texto libre ni mantiene conversaciones; requiere una cabeza de tarea y ajuste fino para cada aplicación.
- Sesgos: al entrenarse sobre corpus turcos de origen diverso (incluyendo datos web y de noticias), puede heredar sesgos demográficos, geográficos y de género presentes en esos datos; no se documenta un análisis de sesgo específico.
- Riesgo de alucinación: bajo en el sentido generativo (no genera texto), pero los clasificadores ajustados pueden producir etiquetas erróneas con alta confianza en dominios alejados de los datos de entrenamiento.
- Limitación de contexto: 512 tokens, insuficiente para documentos largos sin truncado o segmentación.
- Limitación de idioma: entrenado exclusivamente para turco; su uso en otras lenguas no está respaldado por la documentación.
- Licencia MIT permisiva para uso comercial, pero conviene verificar la procedencia y los términos del repositorio original `dbmdz/distilbert-base-turkish-cased`, ya que esta ficha corresponde a un espejo de terceros (VeriPazarı) con documentación traducida.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un espejo reciente, no la fuente canónica; para producción se recomienda usar el repositorio original de dbmdz.
- No se documentan garantías de mantenimiento, versionado ni soporte por parte del redistribuidor.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/veripazari/distilbert-base-turkish-cased
- Modelo original: https://huggingface.co/dbmdz/distilbert-base-turkish-cased
- Repositorio BERTurk (resultados NER/PoS): https://github.com/stefan-it/turkish-bert
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Implementación de destilación de Hugging Face: https://github.com/huggingface/transformers/tree/master/examples/distillation
- Repositorio de BERTs de dbmdz (issues): https://github.com/dbmdz/berts/issues/new
- Plataforma del redistribuidor: https://veripazari.com.tr
