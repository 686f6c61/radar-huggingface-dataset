# scianek/gec-distilbert-base-cased

## Resumen

gec-distilbert-base-cased es un modelo de correccion gramatical automatica (GEC) desarrollado por scianek como parte de una tesis de ingenieria en la Universidad AGH de Cracovia (Facultad de Informatica de Ciencias). Se trata de un etiquetador de secuencias encoder-only construido sobre DistilBERT-base-cased, afinado en una sola etapa sobre el corpus destilado cLANG-8. El modelo sigue el paradigma GECToR: en lugar de generar la frase corregida token a token, predice transformaciones de edicion sobre la secuencia de entrada.

El modelo aborda el problema de la deteccion y correccion de errores gramaticales en ingles mediante un vocabulario cerrado de 5.000 transformaciones de edicion (etiquetas KEEP, DELETE, APPEND, REPLACE y TRANSFORM). Con 69 millones de parametros, es un modelo notablemente compacto para la tarea, lo que lo hace adecuado para despliegues con recursos limitados y para procesar grandes volumenes de texto a alta velocidad (18.353 tok/s segun la model card).

Su relevancia radica en su eficiencia: obtiene un F0.5 de 61,34 en CoNLL-2014 y 51,09 en BEA-2019 dev con un coste computacional muy inferior al de los modelos generativos de correccion gramatical. Esta disenado especificamente para ingles y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT) con cabeza de etiquetado de secuencias para GECToR |
| Parametros totales | 69.039.756 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con max_length=80) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea DistilBERT-base-cased como backbone encoder-only, sobre el que se anade una cabeza de clasificacion token a token para predecir transformaciones de edicion segun el paradigma GECToR. El vocabulario de ediciones consta de 5.000 transformaciones: KEEP, DELETE, APPEND_*, REPLACE_* y TRANSFORM_*. En lugar de generar texto libre, el modelo etiqueta cada token con la operacion necesaria para corregir la frase, lo que reduce drasticamente el coste de inferencia frente a enfoques seq2seq.

El entrenamiento se realizo en una sola etapa sobre el corpus cLANG-8 destilado (aproximadamente 2,4 millones de pares con keep_ratio=0.1). El schedule consistio en una epoca fria con learning rate 1e-3 y encoder congelado, seguida de un afinado calido con learning rate 3.0e-5, batch efectivo de 256, precision bf16 y longitud maxima de 80 tokens. Se aplico early stopping con paciencia 4 monitorizando el F0.5 en BEA-2019 dev. La herramienta de entrenamiento e inferencia es el paquete gec-tagger del propio autor.

## Capacidades

- Correccion de errores gramaticales en ingles mediante etiquetado de secuencias y transformaciones de edicion.
- Deteccion de errores ortograficos, de puntuacion, de concordancia y de orden de palabras cubiertos por el vocabulario de 5.000 ediciones.
- Inferencia de alta velocidad (18.353 tok/s segun la model card), adecuada para procesamiento por lotes.
- Modelo encoder-only sin generacion autoregresiva: no produce texto libre, solo aplica transformaciones predefinidas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de vision ni audio.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Correccion de textos academicos y profesionales: el modelo puede procesar borradores en ingles y aplicar correcciones gramaticales locales antes de la revision humana, gracias a su bajo coste de inferencia y su velocidad de 18.353 tok/s.
- Preprocesamiento de corpus para entrenamiento de modelos: normalizar errores gramaticales en grandes volumenes de texto ingles antes de usarlos en pipelines de datos, aprovechando el throughput elevado del etiquetador.
- Herramientas de asistencia a la escritura en editores: integrar el modelo como corrector en tiempo real en aplicaciones de escritura en ingles, ya que su tamano de 69 M de parametros permite ejecucion en CPU o GPU de consumo.
- Filtrado de calidad en plataformas de contenido generado por usuarios: detectar y corregir errores en comentarios o publicaciones en ingles de forma automatizada antes de su publicacion.
- Sistemas de ensenanza de ingles como segunda lengua: generar correcciones y sugerencias sobre textos de estudiantes para retroalimentacion formativa, dado que el modelo fue desarrollado en el contexto de diagnostico de transferencia L1.
- Evaluacion de pipelines GEC: servir como baseline ligero y reproducible para comparar con modelos generativos de correccion gramatical en experimentos de investigacion.
- Procesamiento por lotes en entornos con recursos limitados: desplegar en servidores sin GPU dedicada o en contenedores pequenos gracias a los 69 M de parametros y al formato safetensors de 0,3 GB.

## Benchmarks y rendimiento

| Benchmark | Precision | Recall | F0.5 | Throughput |
|---|---|---|---|---|
| CoNLL-2014 (test) (M2) | 73,47 | 36,94 | 61,34 | 18.353 tok/s |
| BEA-2019 (dev) (ERRANT) | 62,65 | 29,39 | 51,09 | 18.353 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (69 M de parametros en bf16/fp32 ocupan aproximadamente 0,14-0,28 GB), mas overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. No requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: el paquete oficial gec-tagger (pip install git+https://github.com/scianek/gec-tagger.git) es la via recomendada. Al ser un modelo de transformers con safetensors, tambien puede cargarse con la libreria transformers y servirse con frameworks de inferencia estandar, aunque la cabeza de etiquetado GECToR requiere logica adicional del paquete gec-tagger.
- Latencia y throughput estimados: 18.353 tok/s segun la model card, lo que equivale a procesar textos cortos en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F0.5 CoNLL-2014 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gec-distilbert-base-cased | 69 M | no disponible (max_length=80 en entrenamiento) | 61,34 | MIT | Hugging Face |
| GECToR BERT-base | ~110 M | 512 | no disponible en la informacion proporcionada | MIT (repo original) | GitHub / Hugging Face |
| GECToR RoBERTa-base | ~125 M | 512 | no disponible en la informacion proporcionada | MIT (repo original) | GitHub / Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado para otros idiomas.
- El recall es bajo (36,94 en CoNLL-2014 y 29,39 en BEA-2019 dev), lo que implica que deja pasar una proporcion significativa de errores; esta orientado a precision.
- El vocabulario de ediciones esta limitado a 5.000 transformaciones; errores que requieran reescrituras fuera de ese conjunto no se corregiran.
- La longitud maxima de entrenamiento es de 80 tokens, por lo que el rendimiento en frases mas largas puede degradarse.
- Al ser un etiquetador de secuencias, no genera texto libre ni explica las correcciones; solo aplica transformaciones.
- Riesgo de correcciones erroneas en contextos ambiguos o en variedades no estandar del ingles.
- No se han publicado analisis de sesgos en la informacion disponible.
- Licencia MIT: permite uso comercial, pero se recomienda verificar las condiciones del corpus cLANG-8 y del modelo base DistilBERT para usos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scianek/gec-distilbert-base-cased
- Repositorio gec-tagger: https://github.com/scianek/gec-tagger
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-cased
