# ronke21/HEntailment-xlm-roberta-large

## Resumen

HEntailment-xlm-roberta-large es un modelo de inferencia de lenguaje natural (NLI) en hebreo, desarrollado por Ron Keinan (usuario ronke21) en el marco de un trabajo academico con Reut Tsarfaty, publicado en EACL 2027. Se trata de un fine-tuning completo de FacebookAI/xlm-roberta-large con una cabeza de clasificacion de tres clases (entailment, contradiction, neutral) sobre el conjunto HEntailment, que agrega cinco fuentes de datos en hebreo con 15.000 filas balanceadas por clase.

El modelo resuelve la tarea de determinar la relacion logica entre un par (premisa, hipotesis) en hebreo, un area con recursos escasos en comparacion con el ingles. Su relevancia radica en que establece un punto de referencia solido para NLI en hebreo nativo, con resultados de macro-F1 que superan el 0,95 en varios conjuntos de prueba, y en que el articulo asociado investiga la transferencia entre tareas y la degradacion que se produce al evaluar sobre conjuntos traducidos automaticamente.

Arquitectura transformer encoder (XLM-RoBERTa large) con 559 millones de parametros, licencia Apache 2.0 y pesos en formato safetensors. El repositorio ocupa 2,3 GB y el modelo esta pensado exclusivamente para clasificacion de pares de frases, no para generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de clasificacion de 3 clases |
| Parametros totales | 559.893.507 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (XLM-RoBERTa large admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 (se aplica tambien la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa large, un transformer encoder multilingue preentrenado con objetivos de lenguaje enmascarado. Sobre esa base se anade una cabeza de clasificacion de secuencia con tres etiquetas (0 = entailment, 1 = contradiction, 2 = neutral) y se realiza un fine-tuning completo, no basado en adaptadores ni en LoRA. La entrada es el par (premisa, hipotesis) codificado como par de frases con el tokenizador de XLM-RoBERTa.

El entrenamiento se realizo sobre HEntailment, un conjunto que agrega cinco fuentes en hebreo (HeQ, QASem, HeSum, HebSummaries y Hebrew-Paraphrase) con 15.000 filas balanceadas por clase. La configuracion reportada es: learning rate 2e-5, batch size 32, hasta 20 epocas, seleccion del mejor checkpoint por macro-F1 en el conjunto de desarrollo y semilla 42. No se menciona uso de RLHF ni DPO; es un entrenamiento supervisado de clasificacion. El articulo asociado (arXiv:2611.37176) estudia la transferencia entre tareas y compara el rendimiento en conjuntos nativos frente a conjuntos traducidos, mostrando una caida notable en estos ultimos.

## Capacidades

- Clasificacion de inferencia de lenguaje natural en hebreo: dado un par (premisa, hipotesis), devuelve entailment, contradiction o neutral.
- Deteccion de implicacion logica y contradiccion entre frases en hebreo.
- Evaluacion de parafrasis y similitud semantica en hebreo (buen rendimiento en Hebrew-Paraphrase).
- Clasificacion de pares en tareas derivadas de resumen y QA (HeSum, HebSummaries, QASem).
- No soporta generacion de texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta vision ni audio.
- Capacidad multilingue limitada: aunque el modelo base es multilingue, el fine-tuning esta orientado a hebreo y el autor declara solo `he` como idioma soportado.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Verificacion de hechos en hebreo: dado un parrafo de una noticia y una afirmacion extraida, el modelo clasifica si la afirmacion se sigue de la premisa (entailment), la contradice o es neutral, util para pipelines de fact-checking automatizado.
- Filtrado de contradicciones en bases de conocimiento: comparar pares de frases de un grafo de conocimiento en hebreo para detectar inconsistencias antes de la fusion de entidades.
- Evaluacion de resumenes en hebreo: usar el modelo para comprobar si cada frase del resumen esta implicada por el documento original, como metrica de fidelidad en sistemas de sumarizacion.
- Deteccion de parafrasis y duplicados: clasificar pares de preguntas o frases como equivalentes semanticas, aprovechando el alto rendimiento en Hebrew-Paraphrase (0,959 de macro-F1).
- Clasificacion de respuestas en sistemas de QA: verificar si una respuesta candidata esta implicada por el contexto recuperado, para descartar respuestas no soportadas.
- Moderacion de contenido y consistencia editorial: detectar afirmaciones que contradicen una politica o un documento de referencia en hebreo.
- Anotacion asistida en investigacion linguistica: pre-etiquetar pares de frases en corpus de hebreo para reducir el coste de anotacion manual, con revision humana posterior.

## Benchmarks y rendimiento

Resultados de macro-F1 en el conjunto de prueba, comparando el checkpoint con semilla 42 (este modelo) con la media y desviacion tipica del articulo sobre las semillas 42, 43 y 44:

| Conjunto de prueba | Este modelo (semilla 42) | Articulo (media ± SD) |
|---|---:|---:|
| HeQ | 0,977 | 0,975 ± 0,004 |
| QASem | 0,916 | 0,907 ± 0,024 |
| HeSum | 0,868 | 0,870 ± 0,013 |
| HebSummaries | 0,819 | 0,826 ± 0,012 |
| Hebrew-Paraphrase | 0,959 | 0,961 ± 0,005 |
| HebNLI (traducido) | 0,400 | 0,419 ± 0,004 |
| LCHAIM (traducido) | 0,312 | 0,324 ± 0,006 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no esta orientado a generacion ni a razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos, mas activaciones y overhead del framework; en la practica unos 3-4 GB.
- VRAM estimada en fp16/bf16: aproximadamente 1,1 GB para pesos, con un total practico de 2-3 GB.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo RTX 3050, RTX 3060, RTX 4060, GTX 1660 Super en fp16).
- GPU recomendadas para produccion: T4, L4, A10G, A100 o H100 para lotes grandes; cualquier GPU moderna con al menos 4 GB es suficiente para inferencia individual.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (TEI) para clasificacion, ONNX Runtime, o exportacion a TorchScript. No se proporcionan pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tratarse de un encoder de 559 millones de parametros, se espera un throughput alto en lote y latencias de decenas de milisegundos por par en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (HeQ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEntailment-xlm-roberta-large (este) | 559 M | hasta 512 tokens (base) | 0,977 | Apache 2.0 | Hugging Face |
| XLM-RoBERTa large sin fine-tuning | 559 M | hasta 512 tokens | no disponible (no es NLI) | MIT | Hugging Face |
| Modelos NLI multilingues genericos (p. ej. base XLM-R) | 278 M | hasta 512 tokens | no disponible | MIT | Hugging Face |

No se dispone en la informacion proporcionada de resultados de otros modelos NLI especificos para hebreo con los que comparar directamente. La comparativa mas fiable es la del propio articulo, que reporta la media sobre semillas del mismo modelo y configuracion.

## Limitaciones y advertencias

- Rendimiento muy bajo en conjuntos traducidos: HebNLI (0,400) y LCHAIM (0,312) de macro-F1, lo que indica que el modelo no generaliza bien a datos traducidos automaticamente desde el ingles. No debe usarse como sustituto de evaluaciones nativas.
- El modelo solo esta entrenado y validado en hebreo; su uso en otros idiomas, aunque el base sea multilingue, no esta garantizado.
- Es un clasificador de pares de frases: no genera texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- Riesgo de sesgo heredado del corpus HEntailment y de XLM-RoBERTa large; no se documentan analisis de sesgo en la model card.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas en pares ambiguos o con negaciones complejas.
- La licencia Apache 2.0 se aplica junto con la del modelo base; conviene revisar ambas antes de uso comercial.
- El checkpoint corresponde a una unica semilla (42); la variabilidad entre semillas reportada en el articulo (hasta ±0,024 en QASem) sugiere que el rendimiento real puede oscilar.
- El repositorio tiene muy pocas descargas (23) y ninguna marca de like, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- No se proporcionan pesos cuantizados ni formatos alternativos; el despliegue requiere conversion manual si se necesita GGUF u ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/HEntailment-xlm-roberta-large
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Articulo (arXiv): https://arxiv.org/abs/2611.37176
- Conjunto de datos HEntailment: https://huggingface.co/datasets/ronke21/HEntailment
- Repositorio de datos en la model card: dataset:ronke21/HEntailment
