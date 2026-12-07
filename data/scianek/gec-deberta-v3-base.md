# scianek/gec-deberta-v3-base

## Resumen

gec-deberta-v3-base es un modelo encoder-only especializado en correccion gramatical automatica (Grammatical Error Correction, GEC) mediante etiquetado de secuencias (sequence tagging). Lo desarrolla el usuario scianek como parte de una tesis de ingenieria en la Universidad AGH de Cracovia (Facultad de Informatica de Ciencias de la Computacion), centrada en el diagnostico automatizado de transferencia L1 (interferencias del idioma materno en el aprendizaje del ingles). El modelo parte del backbone microsoft/deberta-v3-base y se afina en una sola etapa sobre el corpus destilado cLANG-8.

A diferencia de los enfoques seq2seq clasicos de GEC, este modelo no genera la frase corregida token a token, sino que predice una transformacion de edicion sobre cada token de entrada a partir de un vocabulario cerrado de 5.000 operaciones (mantener, borrar, anadir, reemplazar, transformar). Esta formulacion tipo GECToR reduce el coste de inferencia y permite procesar texto a alta velocidad, con un throughput reportado de 8.145 tokens por segundo.

El modelo cuenta con 187.604.364 parametros, una ventana de entrenamiento de 80 tokens y esta publicado con licencia MIT, lo que facilita su integracion en productos comerciales. Es relevante para desarrolladores que necesitan un corrector gramatical ligero, rapido y desplegable en infraestructura modesta, sin depender de APIs externas ni de modelos generativos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DeBERTa-v3-base) con cabeza de etiquetado de secuencias |
| Parametros totales | 187.604.364 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 80 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone DeBERTa-v3-base, un transformer encoder-only con atencion disentangled y embeddings de posicion relativos, sobre el que se anade una cabeza de clasificacion token a token. La salida es una etiqueta de edicion por token, elegida de un vocabulario de 5.000 transformaciones que incluye las operaciones `$KEEP`, `$DELETE`, `$APPEND_*`, `$REPLACE_*` y `$TRANSFORM_*`. La frase corregida se reconstruye aplicando esas ediciones sobre la entrada original.

El entrenamiento se realizo en una sola etapa sobre el corpus cLANG-8, con aproximadamente 2,4 millones de pares y una `keep_ratio` de 0,1 (proporcion de tokens que se conservan como ejemplos de no-edicion). El schedule combino una epoca en frio con `lr=1e-3` y el encoder congelado, seguida de un afinado calido con `lr=3.0e-5`, batch efectivo de 256, precision `bf16` y `max_length=80`. Se aplico early stopping con paciencia 4 sobre la metrica F0.5 del split de desarrollo de BEA-2019. El pipeline de entrenamiento e inferencia es la libreria gec-tagger del mismo autor.

## Capacidades

- Correccion gramatical en ingles mediante etiquetado de ediciones token a token.
- Deteccion y correccion de errores de ortografia, morfologia, preposiciones, articulos y orden de palabras, dentro del repertorio de 5.000 transformaciones aprendidas.
- Procesamiento por lotes de frases cortas (hasta 80 tokens) con throughput alto (8.145 tok/s reportados).
- Capacidad de generar anotaciones de edicion (que token se modifica y como), utiles para diagnostico y analisis de errores.
- Soporte de inferencia en Python mediante `gec_tagger.Predictor`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ingles; no se documenta soporte para otros idiomas.

## Casos de uso

- Correccion de textos academicos en ingles: el modelo puede integrarse en un corrector previo a la entrega de ensayos o articulos, detectando errores de preposiciones y articulos frecuentes en hablantes no nativos, gracias a su entrenamiento sobre cLANG-8.
- Diagnostico de transferencia L1 en plataformas de aprendizaje de idiomas: al devolver las ediciones aplicadas, permite clasificar el tipo de error y asociarlo al idioma materno del estudiante, que es el objetivo original de la tesis.
- Preprocesado de datasets en ingles: normalizacion gramatical de corpus de texto (reseñas, foros, redes sociales) antes de entrenar otros modelos, con coste de inferencia bajo por su naturaleza encoder-only.
- Corrector en editores y herramientas de escritura: integracion en plugins de correctores ligeros que necesitan latencia baja y no pueden depender de APIs de terceros, dado su tamano de 187 M de parametros y licencia MIT.
- Filtrado de calidad en pipelines de datos: deteccion de frases con errores gramaticales para descartar o marcar contenido de baja calidad en la construccion de datasets de entrenamiento.
- Correccion en sistemas de atencion al cliente basados en texto: limpieza de mensajes de usuario antes de pasarlos a un modelo generativo o a un motor de busqueda, reduciendo ruido en la entrada.
- Investigacion en GEC: linea base reproducible para comparar enfoques de sequence tagging frente a seq2seq, con metricas publicadas sobre CoNLL-2014 y BEA-2019.

## Benchmarks y rendimiento

| Benchmark | Precision | Recall | F0.5 | Throughput |
|---|---|---|---|---|
| CoNLL-2014 (test), metrica M2 | 74,57 | 41,72 | 64,43 | 8.145 tok/s |
| BEA-2019 (dev), metrica ERRANT | 64,97 | 36,28 | 56,10 | 8.145 tok/s |

Los datos proceden de la model card del autor. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB solo para pesos (187,6 M de parametros), mas activaciones y overhead; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- En bf16 o fp16: aproximadamente 0,4 GB de pesos, con margen amplio para lotes grandes.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el modelo no requiere aceleradores de gama alta y funciona tambien en CPU para volumenes moderados.
- Cabe en GPU consumer y en entornos sin GPU, aunque el throughput de 8.145 tok/s reportado probablemente se midio en GPU.
- Opciones de despliegue: la libreria oficial gec-tagger (basada en PyTorch/Transformers); al ser un modelo de Transformers con safetensors, puede servirse con Text Generation Inference no aplica (no es generativo), pero si con un servidor de inferencia propio basado en Transformers, ONNX Runtime o TorchScript.
- Latencia y throughput: 8.145 tokens por segundo segun la model card; la latencia por frase depende del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scianek/gec-deberta-v3-base | 187,6 M | 80 tokens | Sequence tagging (GECToR) | MIT | Hugging Face |
| Grammarly (propietario) | no disponible | no disponible | no disponible | propietaria | API comercial |
| GECToR (original, roberta-base) | ~125 M | 512 tokens (entrenamiento tipico) | Sequence tagging | MIT (codigo) | GitHub / checkpoints |
| T5-base afinado para GEC | ~220 M | 512 tokens | Seq2seq | Apache 2.0 (base) | Hugging Face |

La comparacion con GECToR original y con variantes T5 se basa en caracteristicas generales de la familia; no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta (80 tokens): frases largas deben dividirse, lo que puede romper dependencias gramaticales entre segmentos.
- Solo ingles: no corrige texto en castellano ni en otros idiomas.
- El recall es bajo (41,72 en CoNLL-2014 y 36,28 en BEA-2019): el modelo es conservador y deja pasar muchos errores, priorizando precision.
- Vocabulario de ediciones cerrado a 5.000 transformaciones: errores que requieran una edicion fuera de ese repertorio no se corregiran.
- Riesgo de sobrecorreccion en texto ya correcto, derivado del sesgo hacia la aplicacion de ediciones aprendidas del corpus.
- Entrenado sobre cLANG-8, un corpus destilado y con `keep_ratio=0,1`; puede estar sesgado hacia los tipos de error y registros presentes en ese corpus (aprendices de ingles, texto de examenes).
- No es un modelo generativo: no produce explicaciones ni justifica las correcciones mas alla de las etiquetas de edicion.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base microsoft/deberta-v3-base antes de un despliegue comercial.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de las metricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scianek/gec-deberta-v3-base
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Repositorio de la libreria gec-tagger: https://github.com/scianek/gec-tagger
