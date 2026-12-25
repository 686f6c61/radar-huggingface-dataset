# sch-dev5737/mossy-distilkobert

## Resumen

mossy-distilkobert es un fork del modelo monologg/distilkobert publicado por el usuario sch-dev5737 en Hugging Face. Se trata de un modelo de lenguaje basado en la arquitectura DistilBERT orientado al coreano, con 28.404.034 parametros y formato de pesos safetensors. La model card es minima: unicamente declara el modelo base, la licencia apache-2.0 y la revision de origen (`4a1fd77263770962fa9d846fc672da47f4da9eaa`).

El modelo no anade informacion sobre tareas de ajuste fino, datos de entrenamiento ni evaluaciones. Su relevancia es limitada: se trata de un repositorio recien creado (24 de diciembre de 2026) con 0 descargas y 0 likes, sin pipeline declarado. Para evaluar el modelo conviene remitirse al repositorio original monologg/distilkobert, ya que este fork no documenta cambios respecto a el.

Dado que no se dispone de datos especificos del fork, las especificaciones que aparecen a continuacion se basan en las caracteristicas conocidas del modelo base DistilKoBERT de monologg y en los metadatos del Hub; cualquier dato no confirmado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilacion de BERT) |
| Parametros totales | 28.404.034 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el modelo base esta orientado al coreano |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tambien pytorch) |

## Arquitectura y entrenamiento

La arquitectura corresponde a DistilBERT, un transformer encoder obtenido mediante destilacion de conocimiento de un modelo BERT de referencia. DistilKoBERT, el modelo base, aplica esta tecnica sobre un modelo BERT coreano (KoBERT) para reducir el numero de capas y parametros manteniendo buena parte del rendimiento. El fork hereda esta arquitectura sin que la informacion disponible indique cambios en la misma.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se documenta si el fork ha aplicado ajuste fino adicional o si es una copia directa del modelo base en la revision indicada (4a1fd77263770962fa9d846fc672da47f4da9eaa).

## Capacidades

- Codificacion de texto (encoder): genera representaciones contextuales, no texto libre autorregresivo.
- Clasificacion de secuencias y etiquetado de tokens (NER, POS) mediante cabezas de clasificacion.
- Preguntas y respuestas extractivas, si se le anade una cabeza de QA.
- Similitud semantica y recuperacion de embeddings.
- Orientacion al idioma coreano segun el modelo base; el soporte multilingue no esta confirmado.
- No dispone de tool calling, modo agente ni razonamiento multi-paso, al ser un encoder DistilBERT.
- No dispone de capacidades de vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Clasificacion de texto en coreano: el modelo puede ajustarse con una cabeza lineal para tareas de moderacion de contenido, analisis de sentimiento o categorizacion de tickets, aprovechando su tamano reducido y su arquitectura de encoder.
- Reconocimiento de entidades nombradas (NER): el etiquetado de tokens permite extraer entidades en textos coreanos para sistemas de extraccion de informacion o indexado documental.
- Busqueda semantica y recuperacion: los embeddings del encoder sirven para construir indices vectoriales y sistemas de recuperacion en corpus coreanos.
- Preguntas y respuestas extractivas: con una cabeza de QA, el modelo localiza respuestas en parrafos de documentos, util en asistentes de consulta sobre bases documentales.
- Filtrado de spam y deteccion de toxicidad: ajuste fino para clasificar mensajes en plataformas de atencion al cliente o foros.
- Preprocesado para pipelines de IA: como encoder ligero para generar representaciones de entrada de sistemas de recomendacion o clustering de documentos.
- Prototipado rapido en entornos con recursos limitados: su tamano (28,4 millones de parametros) permite iterar en CPU o GPU de consumo sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 57 MB solo para pesos (28,4 M parametros x 2 bytes), mas activaciones y cabezas de clasificacion; el uso total depende del tamano de batch y longitud de secuencia.
- VRAM estimada en fp32: aproximadamente 114 MB para pesos.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4090) e incluso en CPU para inference relativamente rapida.
- No es necesario hardware de datacenter: no se recomienda A100/H100 para este modelo salvo por procesado de lotes masivos.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, exportacion a otros runtimes; vLLM, llama.cpp y Ollama no son las opciones habituales para un encoder DistilBERT.
- Latencia y throughput estimados: no disponibles; el rendimiento dependera del hardware y del tamano de secuencia (hasta 512 tokens en DistilBERT base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mossy-distilkobert | 28,4 M | no disponible (hasta 512 en el base) | apache-2.0 | Fork sin documentacion adicional |
| monologg/distilkobert | ~28 M | hasta 512 tokens | apache-2.0 | Modelo base, con model card mas completa |
| monologg/kobert | ~92 M | hasta 512 tokens | MIT (segun el repo original) | BERT coreano completo; mayor coste pero mayor capacidad |
| KLUE-BERT base | 110 M | hasta 512 tokens | BSD-3 (segun repositorio) | Encoder coreano mas grande y evaluado en benchmarks KLUE |

## Limitaciones y advertencias

- La model card no documenta el entrenamiento, datos ni evaluaciones del fork; esto limita la confianza en su comportamiento en produccion.
- Al ser un fork sin descargas ni comunidad, no hay evidencia de repeticion de resultados del modelo base.
- Riesgo de alucinacion no aplica de forma directa al ser un encoder, pero si al usarse con cabezas de generacion o QA: las respuestas pueden ser incorrectas o inventadas.
- El modelo base esta orientado al coreano; el soporte de castellano no esta garantizado.
- La licencia apache-2.0 permite uso comercial sin restricciones relevantes, siempre que se respete la atribucion y las condiciones de la licencia.
- No se recomienda su uso directo en produccion sin validar en un conjunto de evaluacion propio y verificar su equivalencia con monologg/distilkobert.
- La ausencia de pipeline declarado en el Hub sugiere que no se ha configurado una tarea de inferencia estandar; puede requerir carga manual y definicion de cabezas.

## Enlaces

- Hugging Face: https://huggingface.co/sch-dev5737/mossy-distilkobert
- Modelo base: https://huggingface.co/monologg/distilkobert
- Revision de origen: 4a1fd77263770962fa9d846fc672da47f4da9eaa (referenciada en la model card)
