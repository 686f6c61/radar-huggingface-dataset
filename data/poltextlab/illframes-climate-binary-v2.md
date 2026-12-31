# poltextlab/illframes-climate-binary-v2

## Resumen

`poltextlab/illframes-climate-binary-v2` es un modelo de clasificación binaria de texto enmarcado (*framing*) sobre el tema del cambio climático, publicado por el grupo de investigación PolTextLab. Se distribuye como un checkpoint de tipo `xlm-roberta` en formato `safetensors`, con 559.892.482 parámetros totales y un repositorio de 2,3 GB, lo que encaja con la arquitectura XLM-RoBERTa base (encoder multilingüe de ~560 M de parámetros).

El modelo resuelve una tarea muy concreta: dado un texto, determinar si pertenece a una determinada categoría de encuadre climático en una clasificación de dos clases. Es relevante para proyectos de análisis de discurso político y comunicación medioambiental, donde se necesita etiquetar grandes corpus multilingües de forma automática y reproducible, en lugar de recurrir a modelos generativos de propósito general.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. No se han publicado en la información disponible ni la licencia, ni los idiomas declarados, ni la *model card* con detalles de entrenamiento o evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, segun el tag `xlm-roberta`) |
| Parametros totales | 559.892.482 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (los checkpoints XLM-RoBERTa base suelen soportar 512 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (solo se publican pesos `safetensors` en precision de entrenamiento) |
| Idiomas soportados | no disponible (la arquitectura base XLM-RoBERTa es multilingue, pero el modelo no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea / pipeline | clasificacion binaria de texto (no declarada en el Hub; inferida del nombre del modelo) |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El tag `xlm-roberta` y el recuento de parámetros (559,9 M) son consistentes con un encoder transformer XLM-RoBERTa base: 12 capas, atencion bidireccional y un vocabulario SentencePiece multilingüe. Sobre ese backbone se añade una cabeza de clasificación, aquí con dos clases de salida según el sufijo `binary` del identificador.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset, el procedimiento de anotación, el uso de *fine-tuning* supervisado, regularización o técnicas de balanceo de clases. Tampoco se documenta si el ajuste se hizo sobre el checkpoint base de XLM-RoBERTa o sobre una variante intermedia, ni si hubo entrenamiento multi-etiqueta previo. Toda esta información debe considerarse no disponible a partir de los datos proporcionados.

## Capacidades

- Clasificación binaria de texto sobre encuadre climático (dos clases de salida).
- Codificación contextual multilingüe potencial, heredada del backbone XLM-RoBERTa, aunque el modelo no declara oficialmente qué idiomas cubre.
- Procesamiento de documentos de longitud moderada (limitado por la ventana del encoder; no confirmada).
- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no tiene modo *thinking*.
- No se documenta soporte de *tool calling*, *function calling* ni uso como agente.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Etiquetado masivo de corpus de prensa: aplicar el clasificador sobre miles de artículos para separar piezas que emplean un encuadre climático concreto frente a las que no, aprovechando la naturaleza encoder del modelo para inferencia por lotes en GPU.
- Monitorización de discurso político: procesar transcripciones parlamentarias o comunicados de partidos y cuantificar la prevalencia de un encuadre climático a lo largo del tiempo, con una etiqueta binaria estable y auditable.
- Investigación en comunicación ambiental: construir series temporales de cobertura climática en distintos medios y países, usando el modelo como anotador automático previo a una validación manual por muestreo.
- Filtrado previo en pipelines de datos: descartar o priorizar documentos antes de pasarlos a un modelo generativo más costoso, reduciendo el coste computacional total del análisis.
- Análisis de redes sociales: clasificar publicaciones y respuestas en torno a políticas climáticas para estudiar polarización o encuadres dominantes en campañas concretas.
- Evaluación comparativa de encuadres entre idiomas: si el backbone multilingüe se ha ajustado de forma cross-lingual, aplicar el mismo clasificador a corpus en varios idiomas para comparar prevalencias sin entrenar un modelo por lengua (requiere validación previa, ya que los idiomas no están declarados).
- Construcción de datasets etiquetados: usar las predicciones del modelo como preetiquetado para acelerar la anotación humana en nuevos proyectos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (559,9 M × 4 bytes), más activaciones y buffers; en la práctica, entre 3 y 4 GB para lotes pequeños.
- En fp16/bf16: alrededor de 1,1 GB de pesos, con un pico total típico de 2 a 3 GB según el tamaño de lote y la longitud de secuencia.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; también en GPUs de 8 GB con lotes moderados.
- Para despliegue en servidor: A100, H100 o L4 son suficientes y quedan sobredimensionadas; el modelo escala bien en paralelismo de datos.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-classification` pipeline, TorchServe, BentoML, Triton Inference Server o exportación a ONNX Runtime para CPU. No hay GGUF ni soporte directo en llama.cpp/Ollama por tratarse de un encoder de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada. En un encoder de 560 M en GPU moderna, es razonable esperar decenas de miles de documentos por minuto con lotes grandes, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poltextlab/illframes-climate-binary-v2 | 559,9 M | no disponible | Clasificacion binaria de encuadre climatico | no disponible | Gated en Hugging Face |
| xlm-roberta-base (backbone de referencia) | ~278 M | 512 tokens | Representaciones multilingues genericas | MIT | Abierto |
| roberta-base | ~125 M | 512 tokens | Representaciones en ingles | MIT | Abierto |
| mDeBERTa-v3-base | ~278 M | 512 tokens | Representaciones multilingues | MIT | Abierto |

La comparación es aproximada: los tres modelos de la tabla son backbones genéricos sin cabeza de clasificación climática, por lo que no son alternativas directas para la tarea. No se conocen en la información proporcionada otros clasificadores públicos de encuadre climático comparables.

## Limitaciones y advertencias

- No se ha publicado información sobre sesgos; al tratarse de un clasificador de encuadre entrenado sobre un corpus concreto, es esperable que herede los sesgos de anotación y de la distribución temática de ese corpus.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la etiqueta binaria, especialmente en textos ambiguos o mixtos.
- La licencia no está declarada en la información disponible: antes de cualquier uso comercial o de redistribución es imprescindible consultar los términos del repositorio gated.
- El acceso está restringido: hay que aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de descargas en CI.
- No se declaran idiomas soportados ni dominio de entrenamiento; el uso fuera del ámbito climático o en lenguas no representadas en el corpus de ajuste puede degradar gravemente el rendimiento.
- La longitud máxima de contexto no está confirmada; textos largos pueden requerir truncado o segmentación, con la consiguiente pérdida de información.
- No se proporcionan métricas de evaluación (F1, exactitud, AUC) ni un conjunto de validación público, por lo que no es posible justificar su uso en producción sin una evaluación propia.
- El modelo no genera explicaciones ni justifica la etiqueta; en contextos donde se requiera trazabilidad argumental habrá que combinarlo con otros componentes.

## Enlaces

- Hugging Face: https://huggingface.co/poltextlab/illframes-climate-binary-v2
- Perfil del autor en Hugging Face: https://huggingface.co/poltextlab
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios de código o demos).
