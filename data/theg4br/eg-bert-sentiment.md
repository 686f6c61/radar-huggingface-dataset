# theg4br/eg-bert-sentiment

## Resumen

EG-BERT es un modelo de clasificación de sentimiento en arabe egipcio (dialecto `arz`) desarrollado por el usuario theg4br. Se trata de un fine-tuning completo de AraBERT v0.2-base, un transformer encoder BERT preentrenado sobre arabe moderno estandar, adaptado para clasificar resenas de productos en tres clases: negativo, neutro y positivo. El modelo resuelve el problema del analisis de opinion en un dialecto arabe coloquial que difiere notablemente del arabe estandar en lexico, morfologia y ortografia.

Con 135.195.651 parametros, el modelo se mantiene en el rango de BERT-base, lo que lo hace ligero y desplegable en hardware modesto. Su relevancia radica en la escasez de modelos publicos especializados en dialectos arabes y en las metricas reportadas por el autor: 94,21% de accuracy y 94,26% de macro F1 sobre un conjunto de test de 9.900 resenas. El modelo se distribuye con pesos en safetensors, tokenizer y configuracion, y cuenta con un proyecto GitHub asociado que incluye servicio de inferencia FastAPI y empaquetado Docker.

La ventana de contexto efectiva es de 62 tokens, fijada durante el entrenamiento y la inferencia, lo que limita su uso a resenas cortas o fragmentos de texto. El modelo requiere un preprocesado externo especifico mediante `ArabertPreprocessor` con `keep_emojis=True`, un detalle critico que no se aplica automaticamente en el pipeline estandar de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (AraBERT v0.2-base) |
| Parametros totales | 135.195.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 62 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes GGUF u otras) |
| Idiomas soportados | arabe (`ar`) y arabe egipcio (`arz`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de AraBERT v0.2-base, un BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) preentrenado sobre un corpus arabe a gran escala. Sobre esta base se anade una cabeza de clasificacion de secuencias con tres etiquetas de salida (0 = negative, 1 = neutral, 2 = positive) y se realiza un fine-tuning completo de todos los parametros con perdida de entropia cruzada.

El entrenamiento utiliza el dataset Egyptian Reviews Dataset (publicado en Kaggle por engalaagabr y replicado en el Hub como `theg4br/egyptian-reviews`). Tras eliminar textos duplicados exactos, se aplica un split estratificado 80/10/10 con semilla 42: 79.198 resenas de entrenamiento, 9.900 de validacion y 9.900 de test. La configuracion es AdamW con learning rate 2e-5, weight decay 0,01, batch size 16, scheduler lineal con 10% de warmup y cuatro epocas. Se restaura el checkpoint con mejor macro F1 en validacion, que corresponde a la epoca 2. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un fine-tuning supervisado clasico.

Una innovacion operativa destacable es el uso obligatorio de `ArabertPreprocessor` con `keep_emojis=True` y truncado a 62 tokens para replicar el servicio de inferencia del proyecto. Este preprocesado normaliza el texto arabe (eliminacion de diacriticos, normalizacion de alef, etc.) y conserva emojis, que aportan senal de sentimiento. El pipeline estandar de Transformers o el widget del Hub no aplican este preprocesado automaticamente, lo que puede degradar las predicciones si se usan sin el.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) para texto en arabe egipcio.
- Procesamiento de resenas cortas de productos y servicios, con truncado a 62 tokens.
- Manejo de emojis como senal de sentimiento gracias a `keep_emojis=True` en el preprocesado.
- Salida de probabilidades por clase mediante softmax, permitiendo umbrales de confianza configurables.
- Integracion con el ecosistema Transformers (`AutoModelForSequenceClassification`, `AutoTokenizer`).
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada a arabe y arabe egipcio; no se documenta rendimiento en otros dialectos.

## Casos de uso

- Moderacion de resenas en plataformas de e-commerce: el modelo clasifica automaticamente resenas de productos en egipcio como positivas, neutras o negativas, permitiendo priorizar la atencion al cliente sobre las negativas y detectar patrones de insatisfaccion.
- Analisis de opinion en redes sociales y foros egipcios: integrado en un pipeline de scraping, permite agregar el sentimiento de menciones de marca en dialecto coloquial, donde los modelos entrenados en arabe estandar fallan con frecuencia.
- Monitorizacion de reputacion de marca: procesando lotes de resenas y comentarios, se pueden generar series temporales de sentimiento por producto o categoria para detectar caidas de satisfaccion.
- Enrutamiento de tickets de soporte: las resenas o mensajes negativos con alta confianza pueden dirigirse automaticamente a un equipo de escalado, reduciendo el tiempo de respuesta.
- Etiquetado asistido de datos: el modelo puede pre-anotar grandes volumenes de resenas en egipcio para su posterior revision humana, acelerando la construccion de datasets de sentimiento en dialectos arabes.
- Investigacion en NLP de dialectos arabes: sirve como baseline reproducible para experimentos de clasificacion de sentimiento en `arz`, con metricas documentadas y dataset publico asociado.
- Despliegue en servicios ligeros: su tamano de 135M de parametros permite servirlo en CPU o en GPUs consumer mediante FastAPI y Docker, adecuado para entornos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Validacion (checkpoint seleccionado) | Test reservado |
|---|---|---|
| Accuracy | 94,65% | 94,21% |
| Macro F1 | 94,63% | 94,26% |

Las metricas proceden del notebook original y del historial de entrenamiento del autor, no de una reevaluacion de los pesos subidos al Hub. El conjunto de test contiene 9.900 resenas. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para los pesos (135M parametros x 4 bytes) mas overhead de activaciones, tipicamente por debajo de 2 GB en total.
- Cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para cargas por lotes moderadas.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso individual, cualquier GPU con 4 GB o mas es suficiente.
- Opciones de despliegue: Transformers nativo, FastAPI (incluido en el proyecto GitHub), text-embeddings-inference segun los tags del Hub. No se documentan pesos GGUF, por lo que llama.cpp u Ollama no son opciones directas sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano del modelo, se espera una latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| theg4br/eg-bert-sentiment | 135M | 62 tokens | ar, arz | no disponible | 94,21% accuracy (test propio) |
| aubmindlab/bert-base-arabertv02 (base) | ~136M | 512 tokens | ar | Apache 2.0 (segun modelo base) | No es clasificador de sentimiento; requiere fine-tuning |
| CAMeL-Lab/bert-base-arabic-camelbert-msa | ~110M | 512 tokens | ar | no disponible en esta ficha | Entrenado en arabe estandar, no en dialecto egipcio |
| UBC-NLP/MARBERT | ~163M | 512 tokens | ar (multi-dialecto) | MIT (segun modelo original) | Multidialectal, sin metrica de sentimiento especifica en esta ficha |

La comparativa se limita a modelos base de la familia BERT arabe; no se dispone de datos de benchmarks homogeneos para comparar directamente la tarea de sentimiento en egipcio. El modelo destaca por su especializacion en dialecto `arz` y su contexto reducido de 62 tokens, que es una limitacion frente a los 512 tokens de los modelos base.

## Limitaciones y advertencias

- El contexto maximo es de 62 tokens: cualquier entrada mas larga se trunca, lo que puede perder informacion relevante en resenas extensas.
- Requiere preprocesado externo obligatorio (`ArabertPreprocessor` con `keep_emojis=True`); usarlo sin este paso degrada las predicciones y el pipeline estandar de Transformers no lo aplica.
- La confianza softmax no esta calibrada y no garantiza correccion; no debe usarse como probabilidad fiable sin calibracion previa.
- El rendimiento en otros dialectos arabes, sarcasmo y dominios fuera del corpus de resenas no se ha medido.
- El dataset contiene textos duplicados con etiquetas contradictorias; el preprocesado documentado conserva la primera ocurrencia, lo que puede introducir ruido en etiquetas.
- La licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido; es un riesgo para produccion.
- No se documentan sesgos especificos, pero al entrenarse sobre resenas de productos egipcios puede reflejar sesgos del dominio y del vocabulario coloquial del corpus.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas con alta confianza en entradas ambiguas o fuera de distribucion.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theg4br/eg-bert-sentiment
- Repositorio GitHub del proyecto: https://github.com/theg4br/eg-bert-sentiment
- Modelo base AraBERT v0.2-base: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Dataset preparado en el Hub: https://huggingface.co/datasets/theg4br/egyptian-reviews
- Dataset original en Kaggle: https://www.kaggle.com/datasets/engalaagabr/egyption-reviews-dataset
