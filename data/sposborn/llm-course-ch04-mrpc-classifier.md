# Sposborn/llm-course-ch04-mrpc-classifier

## Resumen

`Sposborn/llm-course-ch04-mrpc-classifier` es un clasificador de pares de frases para la tarea de identificacion de parafrasis (paraphrase identification) del benchmark GLUE MRPC. Lo publica el usuario Sposborn como artefacto didactico del capitulo 4 del curso de LLM de Hugging Face, y parte del modelo base `distilbert/distilbert-base-uncased`, sobre el que se ha realizado un ajuste fino supervisado.

El modelo resuelve una tarea binaria: dado un par de frases en ingles, predecir si ambas expresan el mismo contenido semantico. Con 66.955.010 parametros, es un modelo pequeno (unos 255 millones de parametros menos que BERT-base) que puede ejecutarse en CPU o en GPUs de consumo muy modestas, lo que lo hace util como linea base y como pieza de pipelines de deduplicacion o similitud textual.

Su relevancia es acotada: no es un modelo de proposito general sino un experimento reproducible de fine-tuning. Resulta interesante para desarrolladores que quieran ver un flujo completo de entrenamiento con padding dinamico y Accelerate, y para quien necesite un clasificador ligero de parafrasis en ingles con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base-uncased) |
| Parametros totales | 66.955.010 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; DistilBERT base soporta hasta 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 0,3 GB) |
| Libreria | Transformers |
| Pipeline | Text-classification |
| Modelo base | distilbert/distilbert-base-uncased |
| Dataset de ajuste | nyu-mll/glue (configuracion MRPC) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de la familia DistilBERT, obtenido por destilacion de conocimiento desde `bert-base-uncased` con 6 capas en lugar de 12 y sin embeddings de tipo de token. Sobre la cabeza de clasificacion se ha realizado un ajuste fino supervisado para la tarea MRPC de GLUE, que consiste en clasificar pares de frases como parafrasis o no parafrasis.

Segun la model card, el entrenamiento empleo padding dinamico y la libreria Accelerate. No se documentan hiperparametros (learning rate, epochs, batch size), composicion exacta del dataset de entrenamiento ni si se aplico validacion cruzada o tecnicas de regularizacion adicionales. Tampoco se indica si hubo etapas de RLHF o DPO, lo cual es esperable en un clasificador de este tipo.

## Capacidades

- Clasificacion binaria de pares de frases en ingles: determina si dos oraciones son parafrasis.
- Generacion de logits y probabilidades por clase, util para umbralizar decisiones en produccion.
- Inferencia ligera en CPU y GPU de consumo reducido gracias a sus ~67 millones de parametros.
- Compatible con los pipelines de Transformers (`text-classification`) y con Text Embeddings Inference segun los tags del Hub.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles, ya que el modelo base es `uncased` en ingles.

## Casos de uso

- Deduplicacion de FAQs o bases de conocimiento: el clasificador permite agrupar preguntas equivalentes formuladas de forma distinta, reduciendo entradas redundantes en un corpus en ingles.
- Deteccion de preguntas duplicadas en foros o sistemas de ticketing: dado un par de preguntas, el modelo estima la probabilidad de que sean equivalentes para sugerir respuestas ya existentes.
- Agrupacion de noticias o titulares: se usaría como filtro previo antes de un clustering semantico mas costoso, descartando pares claramente no equivalentes.
- Limpieza de datasets de entrenamiento: identificar pares de ejemplos etiquetados como parafrasis para detectar duplicados o fugas entre train y test.
- Linea base en investigacion sobre similitud textual: sirve como referencia rapida y reproducible frente a modelos mas grandes (BERT-base, RoBERTa) en tareas de parafrasis.
- Componente didactico en formacion tecnica: reproduce el flujo del capitulo 4 del curso de LLM de Hugging Face (carga del dataset GLUE MRPC, padding dinamico, entrenamiento con Accelerate y evaluacion con accuracy y F1).
- Clasificacion previa en pipelines RAG: filtrar si una consulta nueva coincide con alguna pregunta ya indexada antes de lanzar una busqueda vectorial completa.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Paraphrase Identification | GLUE MRPC | Accuracy | 0,7181 |
| Paraphrase Identification | GLUE MRPC | F1 | 0,825 |

No se han publicado en la informacion disponible resultados comparativos adicionales (por ejemplo, MMLU, HumanEval o GSM8K), que por otro lado no aplican a un clasificador de pares de frases.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 para los ~67 millones de parametros; aproximadamente 0,3 GB en pesos safetensors tal como se publican.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; funciona tambien en CPU con latencias de decenas de milisegundos por par de frases.
- Cabe en GPU de consumo: si, incluidas GTX 1050/1660, RTX 3060, RTX 4060 y superiores; tambien en Apple Silicon y en CPU moderna.
- Opciones de despliegue: pipelines de Transformers, Text Embeddings Inference (tag `text-embeddings-inference` en el Hub) y servidores compatibles con la API de inferencia. No se publican variantes GGUF ni configuraciones para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MRPC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sposborn/llm-course-ch04-mrpc-classifier | 66.955.010 | No disponible (hasta 512 en DistilBERT) | Accuracy 0,7181; F1 0,825 (declarados) | Apache 2.0 | Hugging Face Hub |
| distilbert/distilbert-base-uncased | ~66,9 M (modelo base, no ajustado a MRPC) | 512 tokens | No disponible en informacion | Apache 2.0 | Hugging Face Hub |
| BERT-base-uncased ajustado a GLUE MRPC (referencia general) | ~110 M | 512 tokens | No disponible en informacion | Apache 2.0 | Hugging Face Hub |
| Modelos de parafrasis tipo RoBERTa-large ajustados a MRPC | ~355 M | 512 tokens | No disponible en informacion | MIT / Apache 2.0 segun variante | Hugging Face Hub |

Los datos de rendimiento de los modelos comparables no figuran en la informacion proporcionada, por lo que la comparativa queda limitada a parametros, contexto y licencia.

## Limitaciones y advertencias

- Solo soporta ingles; las frases en otros idiomas produciran predicciones sin significado.
- El modelo se ajusto a un dataset academico de ~3.700 pares de frases (MRPC), insuficiente para generalizar a dominios muy distintos como texto legal, medico o tecnico.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de falsos positivos y negativos en la clasificacion, especialmente con pares de frases muy cortas o ambiguas.
- Los datos de benchmark estan marcados como no verificados (`verified: false`), por lo que conviene reevaluarlos antes de usarlos en produccion.
- No se documentan hiperparametros ni detalles del split de entrenamiento, lo que limita la reproducibilidad completa del experimento.
- Al ser un modelo pequeno con 6 capas, su capacidad para capturar relaciones semanticas complejas es menor que la de modelos mas grandes; se recomienda usarlo como filtro previo o linea base.
- No existen variantes cuantizadas publicadas; para uso en dispositivos muy restringidos habria que generarlas manualmente.
- Descargas y likes en el Hub son 0, lo que indica que es un artefacto didactico sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sposborn/llm-course-ch04-mrpc-classifier
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE MRPC: https://huggingface.co/datasets/nyu-mll/glue
- Curso de LLM de Hugging Face (capitulo 4): https://huggingface.co/learn/llm-course/chapter4
- Documentacion de Accelerate: https://huggingface.co/docs/accelerate
