# olive-torp/little-bert-base-cased

## Resumen

`olive-torp/little-bert-base-cased` es un fork del modelo `google-bert/bert-base-cased` publicado por el usuario olive-torp en Hugging Face. Se trata de un encoder Transformer de tipo BERT en su variante *base* y con distinción de mayúsculas y minúsculas (*cased*), con 108.932.934 parámetros y pesos disponibles en formatos PyTorch, TensorFlow, JAX y safetensors. La model card es mínima: únicamente declara el modelo base, la revisión de origen y la licencia Apache 2.0, sin documentar cambios respecto al original.

El modelo hereda las capacidades del BERT base original: representaciones contextuales de texto para tareas de comprensión (clasificación de secuencias, etiquetado de tokens, respuesta a preguntas extractiva y *fill-mask*). No es un modelo generativo ni un modelo de chat, y no incluye cabeza de clasificación específica ni ajuste fino supervisado para una tarea concreta.

Su relevancia es limitada salvo para quien necesite una copia del BERT base con pesos replicados en el Hub. Al no haber descargas ni *likes*, ni documentación de diferencias, debe tratarse como un espejo del checkpoint oficial y no como una mejora del mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder Transformer) |
| Parametros totales | 108.932.934 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (valor estandar de google-bert/bert-base-cased; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo base se entrena principalmente con textos en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

La arquitectura es la de `google-bert/bert-base-cased`: un encoder Transformer bidireccional con 12 capas, 12 cabezas de atencion y dimensión oculta de 768, equivalente a unos 110 millones de parametros. El checkpoint se ha duplicado sin cambios documentados en la model card; el unico dato adicional es la revisión del modelo base (`cd5ef92a9fb2f889e972770a36d4ed042daf221e`). Los formatos publicados (PyTorch, TensorFlow, JAX y safetensors) son los habituales del repositorio original.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del corpus, procesos de RLHF o DPO, ni innovaciones tecnicas en este fork. Cualquier descripcion del entrenamiento corresponde al modelo original de Google, no a este repositorio.

## Capacidades

- Generacion de texto: no disponible. Es un encoder, no un modelo autoregresivo.
- Comprension de texto: clasificacion de secuencias, etiquetado de tokens, respuesta a preguntas extractiva y *fill-mask* sobre representaciones contextuales.
- Razonamiento y matematicas: no disponible como tales; solo mediante ajuste fino y tareas especificas.
- Codigo: no disponible.
- Vision: no disponible (hay variantes separadas como BERT multimodales, pero no es el caso aquí).
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo base es principalmente en ingles.
- Capacidades especiales: ninguna declarada.

## Casos de uso

- Clasificacion de sentimiento o tema en resenas y tickets: se añade una cabeza lineal sobre el vector `[CLS]` y se ajusta con un conjunto etiquetado. El modelo base ofrece una representacion robusta y es rapido en inferencia.
- Etiquetado de entidades nombradas (NER) en documentos: utilizando `AutoModelForTokenClassification`, es un punto de partida estandar para extraccion de entidades sin necesidad de entrenar desde cero.
- Respuesta a preguntas extractiva sobre corpus documentales: con `AutoModelForQuestionAnswering` y una ventana de hasta 512 tokens, sirve para busqueda de respuestas en manuales y bases de conocimiento.
- Clasificacion de documentos legales o administrativos: ajuste fino sobre un corpus interno para categorizar formularios, contratos o expedientes.
- *Fill-mask* para prototipado de sustitucion de palabras: útil en pruebas de completado contextual o en experimentos academicos de representacion semantica.
- Modelo encodificador para tareas de *sentence similarity* y *semantic search* si se combina con pooling y ajuste fino, o como encoder de un pipeline de recuperacion de documentos.
- Base para destilacion: al ser un modelo de 108 M de parametros, puede emplearse como *teacher* o como punto de partida para distilar versiones mas pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en FP32: aproximadamente 0,5 GB de pesos (108,9 M de parametros). En FP16, unos 0,25 GB.
- VRAM para ajuste fino: depende del tamano de lote y de la tarea; con lote pequeno y 512 tokens suele requerir entre 2 y 4 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB; funciona sobradamente en tarjetas consumer como RTX 3050, RTX 3060, RTX 4060 o similares.
- Cabe en consumer GPU y en CPU, aunque el rendimiento es mayor en GPU.
- Opciones de despliegue: vLLM no aplica (modelo encoder), pero se puede servir con PyTorch, Hugging Face `transformers`, ONNX Runtime, TorchScript o optimizadores de inferencia de CPU como ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| olive-torp/little-bert-base-cased | 108,9 M | 512 (heredado del base) | Apache 2.0 | Hub, fork sin documentacion |
| google-bert/bert-base-cased | ~110 M | 512 | Apache 2.0 | Hub oficial, documentado |
| roberta-base | ~125 M | 512 | MIT | Hub oficial, documentado |
| distilbert-base-cased | ~66 M | 512 | Apache 2.0 | Hub oficial, version destilada |

La diferencia principal con `google-bert/bert-base-cased` es que este fork no documenta cambios, no tiene descargas y no aporta mejoras conocidas. En benchmarks, la model card no da datos; los valores estandar del BERT base original en MMLU, GLUE, SQuAD y similares no figuran en la informacion disponible para este repositorio.

## Limitaciones y advertencias

- No es un modelo generativo: no genera texto libre ni mantiene conversaciones.
- Sesgos: hereda los sesgos del corpus de entrenamiento de `google-bert/bert-base-cased`; no documentados en este fork.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion, pero la respuesta a preguntas extractiva puede devolver fragmentos incorrectos si el contexto no contiene la respuesta.
- Idioma: no disponible; el modelo base esta entrenado principalmente en ingles, por lo que su rendimiento en castellano es limitado sin ajuste.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y distribucion del aviso de licencia.
- Caveat de produccion: al ser un fork sin documentacion, se recomienda verificar los pesos contra el repositorio oficial `google-bert/bert-base-cased` antes de usarlo en produccion. No hay mantenimiento, descargas ni *likes*.
- No hay informacion sobre cuantizacion, versiones ONNX, fichas de seguridad o evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/olive-torp/little-bert-base-cased
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
