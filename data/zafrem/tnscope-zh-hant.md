# zafrem/tnscope-zh-hant

## Resumen

tnscope-zh-hant es un clasificador de texto en chino tradicional desarrollado por el usuario zafrem como parte del proyecto tnscope, una herramienta de moderacion de contenido. Se trata de un fine-tuning de `hfl/chinese-roberta-wwm-ext`, un modelo BERT de 102 millones de parametros, especializado en la deteccion de lenguaje toxico y discursos de odio. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors y ONNX, lo que facilita su despliegue en pipelines de inferencia tanto en Python como en entornos optimizados.

El modelo esta disenado como un filtro de primera pasada de bajo coste: su funcion es marcar texto para revision humana, no bloquear contenido de forma automatica. Esta orientacion practica lo hace relevante para equipos que necesitan prefiltrar grandes volumenes de texto en chino tradicional antes de aplicar revision manual o modelos mas costosos. Con 102 millones de parametros y una ventana de contexto limitada (la propia de RoBERTa, en torno a 512 tokens), es un modelo ligero que puede ejecutarse en CPU o en GPU de gama consumer.

La ficha se basa en la informacion disponible en Hugging Face y la model card del autor. No se han publicado resultados de benchmarks ni metricas de evaluacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (RoBERTa-wwm-ext), transformer encoder |
| Parametros totales | 102.269.186 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (arquitectura RoBERTa, tipicamente 512 tokens) |
| Tipos de cuantizacion | ONNX y safetensors; cuantizaciones adicionales no disponibles |
| Idiomas soportados | chino (zh), con variante tradicional |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Pipeline | text-classification |
| Modelo base | hfl/chinese-roberta-wwm-ext |
| Tamano del repositorio | 0.5 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `hfl/chinese-roberta-wwm-ext`, un BERT entrenado por HFL (Hugging Face Language) con enmascaramiento de palabras completas (whole word masking) sobre corpus en chino. La arquitectura es un transformer encoder estandar de 12 capas y 102 millones de parametros, orientado a tareas de clasificacion de secuencias. El modelo se exporta tambien a ONNX para inferencia optimizada.

Segun la model card, el entrenamiento se realizo sobre el conjunto de datos COLD (Apache 2.0), convertido a chino tradicional mediante OpenCC. Los conjuntos de test nunca se utilizaron para entrenamiento ni para seleccion de hiperparametros. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un clasificador de este tipo). El autor indica que las etiquetas de los datos publicos de entrenamiento son mas amplias que el objetivo de tnscope (difamacion y odio), por lo que el modelo tambien marca lenguaje soez generico.

## Capacidades

- Clasificacion de texto para deteccion de toxicidad, discurso de odio y lenguaje ofensivo en chino tradicional.
- Funciona como filtro de primera pasada para marcar contenido susceptible de revision humana.
- Salida de clasificacion binaria o por categorias segun el esquema de etiquetas de tnscope (no se detalla el numero exacto de clases en la informacion disponible).
- Procesamiento de texto en chino tradicional, con cobertura derivada del modelo base `hfl/chinese-roberta-wwm-ext`.
- Integracion con la libreria transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta tool calling, generacion de texto, razonamiento multi-paso ni capacidades multimodales: es un clasificador, no un modelo generativo.

## Casos de uso

- Moderacion de comentarios en foros y redes sociales: el modelo actua como filtro inicial que marca mensajes potencialmente toxicos en chino tradicional para que un moderador humano los revise, reduciendo el volumen de texto que llega a revision manual.
- Prefiltrado en plataformas de contenido generado por usuarios: se integra en el pipeline de ingesta para etiquetar publicaciones antes de su publicacion, permitiendo priorizar la revision de los casos marcados.
- Revision de resenas y opiniones de productos: detecta lenguaje ofensivo o difamatorio en resenas de comercio electronico antes de su publicacion o agregacion.
- Analisis de conversaciones de atencion al cliente: identifica mensajes abusivos de usuarios para derivarlos a equipos especializados o para activar protocolos de proteccion del personal.
- Investigacion academica sobre toxicidad en chino: sirve como baseline ligero para estudios de deteccion de discurso de odio, dado su bajo coste de ejecucion y su licencia permisiva Apache 2.0.
- Integracion en pipelines de CI/CD para moderacion de contenido en aplicaciones con backend en Python, mediante la libreria transformers o la exportacion ONNX para entornos sin GPU.
- Monitorizacion de comunidades en tiempo real: al ser un modelo de 102 millones de parametros, puede ejecutarse en CPU y procesar lotes de texto con latencia baja en comparacion con modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se guardaron resultados con este modelo y que las cifras de la evaluacion `gold_test` (un conjunto pequeno generado por IA sin revision de hablantes nativos) no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4-0.8 GB en FP32 para 102 millones de parametros; en FP16 o int8 se reduce a unos 0.2-0.4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, con amplio margen, en cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: transformers (Python), ONNX Runtime, text-embeddings-inference, y despliegue via endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo BERT de 102 millones de parametros, el throughput en CPU suele ser de cientos a miles de textos por segundo en lotes pequenos, aunque este dato no esta confirmado por el autor.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa del mismo modelo base, cualquier fine-tuning de `hfl/chinese-roberta-wwm-ext` para clasificacion comparte la misma arquitectura de 102 millones de parametros y ventana de contexto. No se dispone de datos de rendimiento de alternativas para comparar en esta ficha.

## Limitaciones y advertencias

- Las etiquetas del conjunto de entrenamiento publico (COLD) son mas amplias que el objetivo de tnscope (difamacion y odio), por lo que el modelo tambien marca lenguaje soez generico.
- El modelo comete errores en ambas direcciones (falsos positivos y falsos negativos), especialmente en textos cortos o ambiguos.
- Los resultados de evaluacion disponibles provienen de una unica ejecucion y de un conjunto `gold_test` generado por IA sin revision de hablantes nativos, por lo que su fiabilidad es limitada.
- No debe usarse como unica base para tomar acciones contra una persona; su uso previsto es el filtrado de primera pasada con revision humana posterior.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del conjunto de datos COLD y del modelo base `hfl/chinese-roberta-wwm-ext`.
- El modelo solo cubre chino (variante tradicional); no se garantiza su comportamiento en otros idiomas o en chino simplificado.
- Al ser un clasificador BERT, no genera texto ni mantiene conversaciones; cualquier uso que requiera razonamiento generativo debe combinarse con otro modelo.

## Enlaces

- Hugging Face: https://huggingface.co/zafrem/tnscope-zh-hant
- Repositorio del proyecto tnscope: https://github.com/zafrem/tnscope
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext
