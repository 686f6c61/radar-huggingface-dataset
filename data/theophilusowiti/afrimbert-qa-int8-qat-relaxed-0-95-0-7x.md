# theophilusowiti/AfrimBert-QA-int8-qat-relaxed-0.95-0.7x

## Resumen

AfrimBert-QA-int8-qat-relaxed-0.95-0.7x es una variante experimental de un modelo BERT afinado para question answering extractivo (extractive QA) sobre AfriQuAD, un conjunto de datos de preguntas y respuestas en lenguas africanas. Lo publica el usuario theophilusowiti en Hugging Face y deriva del checkpoint theophilusowiti/AfrimBert-QA-int8-qat, que a su vez es una version cuantizada a int8 con entrenamiento consciente de cuantizacion (QAT). El modelo resuelve la tarea de localizar el fragmento exacto de un texto que responde a una pregunta dada, devolviendo las posiciones de inicio y fin del span.

La particularidad de esta variante es una atenuacion post-cuantizacion aplicada sobre siete tensores de sesgo (bias) de las claves de atencion (attention self key bias) de las capas 0 a 7 del encoder BERT. Se conserva el 95 por ciento de los valores superiores y se escala el resto por un factor de 0,7, mientras se protegen los parametros de la cabeza de salida qa_outputs. Segun la model card, esta manipulacion mejora marginalmente las metricas respecto al checkpoint original: EM pasa de 49,51 por ciento a 49,65 por ciento y F1 de 58,70 por ciento a 58,94 por ciento sobre la particion completa de evaluacion de AfriQuAD.

El modelo es relevante para quienes trabajan en NLP de bajo recurso para lenguas africanas y buscan soluciones ligeras (repo de 0,2 GB) desplegables en entornos con recursos limitados. No obstante, se trata de un artefacto de investigacion con muy poca documentacion: no se declara licencia, no se listan idiomas soportados y no hay descargas ni interacciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) con cabeza extractiva de QA |
| Parametros totales | no disponible (repo de 0,2 GB, coherente con un BERT base cuantizado a int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los modelos BERT base suelen limitarse a 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | int8 con QAT (entrenamiento consciente de cuantizacion); pesos en safetensors |
| Idiomas soportados | no disponible (etiquetado como african-languages, sin listado explicito) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carga mediante utilidad propia quant_utils.load_quantized_model) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT, un transformer encoder bidireccional, con una cabeza de question answering extractivo que predice dos logits por token (inicio y fin del span respuesta). Sobre esta base se aplico cuantizacion a int8 con QAT, es decir, el proceso de entrenamiento o ajuste tuvo en cuenta la cuantizacion para minimizar la perdida de precision. El checkpoint fuente fue afinado sobre el dataset amidblue/AfriQuAD, orientado a lenguas africanas.

La innovacion de esta variante concreta no esta en el entrenamiento sino en el post-procesado: se identifican los tensores de sesgo de las claves de atencion en las ocho primeras capas del encoder, se conserva el 95 por ciento de los valores con mayor magnitud y se escalan los restantes por 0,7. Los parametros de la cabeza qa_outputs quedan protegidos de la atenuacion. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO (en QA extractivo no es habitual). La model card solo reporta la evaluacion sobre la particion completa de AfriQuAD con max_samples=None.

## Capacidades

- Question answering extractivo: dado un contexto y una pregunta, devuelve el fragmento exacto del contexto que responde a la pregunta.
- Prediccion de posiciones de inicio y fin del span respuesta mediante la cabeza qa_outputs.
- Operacion en precision int8, lo que reduce el uso de memoria frente al modelo en punto flotante.
- Etiquetado para lenguas africanas (african-languages), aunque no se detalla que idiomas concretos cubre.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documenta generacion de texto libre: es un modelo discriminativo de extraccion, no generativo.
- Capacidades multilingues: no confirmadas mas alla de la etiqueta generica de lenguas africanas.

## Casos de uso

- Busqueda de respuestas en documentacion corporativa en lenguas africanas: el modelo localiza el pasaje exacto que responde a una consulta dentro de un documento, util para construir motores de busqueda extractiva sobre corpus locales.
- Atencion al cliente sobre FAQs: dado un articulo de ayuda y la pregunta del usuario, el modelo devuelve el fragmento relevante, lo que permite respuestas citadas y verificables sin generacion libre.
- Extraccion de informacion en formularios y contratos: localizar campos concretos (fechas, nombres, importes) en textos estructurados o semiestructurados en idiomas africanos.
- Sistemas de lectura comprensiva para evaluacion educativa: responder preguntas sobre textos escolares en lenguas locales, con la ventaja de que la respuesta es un span literal del texto fuente.
- Despliegue en entornos con recursos limitados: al ser un modelo int8 de 0,2 GB, puede ejecutarse en CPU o en GPUs de gama baja, lo que facilita su uso en servidores modestos o dispositivos edge.
- Componente en pipelines RAG (retrieval-augmented generation): actuar como extractor o reranker de spans sobre los documentos recuperados, aportando la respuesta literal antes de pasarla a un modelo generativo.
- Investigacion en NLP de bajo recurso: servir como baseline cuantizado para comparar tecnicas de atenuacion post-cuantizacion sobre lenguas africanas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre la particion completa de evaluacion de AfriQuAD (max_samples=None):

| Variante | EM | F1 | StartCos | EndCos |
|---|---|---|---|---|
| int8_qat_raw | 49,51% | 58,70% | 1,0000 | 1,0000 |
| int8_qat_relaxed_0.95_0.7x | 49,65% | 58,94% | 1,0000 | 1,0000 |

La variante atenuada mejora en 0,14 puntos porcentuales el EM y en 0,24 puntos el F1 respecto al checkpoint int8 QAT sin atenuar. No se aportan comparaciones con otros modelos ni resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que ademas no aplican a un modelo extractivo de QA.

## Requisitos de hardware

- VRAM estimada: muy reducida; el repo ocupa 0,2 GB, por lo que la inferencia en int8 cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no requiere A100 ni H100. Una RTX 4090 o una T4 son mas que suficientes y quedarian infrautilizadas.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050 en adelante, integradas modernas incluidas).
- Opciones de despliegue: la model card proporciona una utilidad propia (quant_utils.load_quantized_model) que requiere descargar el snapshot y anadir la ruta a sys.path; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, aunque al ser safetensors podria intentarse la carga con transformers si la cuantizacion es compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, se puede situar frente a:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AfrimBert-QA-int8-qat-relaxed-0.95-0.7x | no disponible (int8, ~0,2 GB) | no disponible | no disponible | Hugging Face, 0 descargas |
| AfrimBert-QA-int8-qat (checkpoint fuente) | no disponible | no disponible | no disponible | Hugging Face |
| BERT base multilingue (referencia generica) | ~110 M | 512 tokens | Apache 2.0 (habitual) | Amplia |

No se han publicado comparaciones directas de rendimiento con alternativas en la informacion disponible.

## Limitaciones y advertencias

- Solo realiza QA extractivo: no genera texto, no razona de forma multi-paso y no responde si la respuesta no esta literalmente en el contexto.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; riesgo legal en produccion.
- Idiomas no listados: la etiqueta african-languages es generica y no permite saber que lenguas cubre realmente ni con que calidad.
- Documentacion minima: sin numero de parametros, contexto maximo, tokens de entrenamiento ni composicion del dataset.
- Modelo experimental de investigacion: la atenuacion de sesgos de atencion es una manipulacion ad hoc; su robustez fuera de AfriQuAD no esta validada.
- Riesgo de alucinacion estructural bajo (devuelve spans literales), pero puede seleccionar spans incorrectos o irrelevantes cuando la pregunta es ambigua o el contexto no contiene la respuesta.
- Sesgos: no documentados; al entrenarse sobre AfriQuAD, heredara los sesgos de ese corpus y de las lenguas representadas.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de su comportamiento en produccion.
- La carga requiere codigo personalizado (quant_utils), lo que complica la integracion con stacks estandar y aumenta el riesgo de dependencias fragiles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theophilusowiti/AfrimBert-QA-int8-qat-relaxed-0.95-0.7x
- Checkpoint fuente: https://huggingface.co/theophilusowiti/AfrimBert-QA-int8-qat
- Dataset AfriQuAD: https://huggingface.co/datasets/amidblue/AfriQuAD
- Perfil del autor: https://huggingface.co/theophilusowiti
