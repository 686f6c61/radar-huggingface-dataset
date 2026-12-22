# SIRIS-Lab/acty2de

## Resumen

ACTY2DE es un clasificador de texto basado en RoBERTa, desarrollado por SIRIS-Lab, que predice el tipo de organizacion (26 etiquetas posibles) a partir de su nombre o de un texto descriptivo. El modelo parte de SIRIS-Lab/affilgood-affilroberta y se ha afinado sobre el conjunto de datos SIRIS-Lab/actytode, orientado a la desambiguacion y clasificacion de afiliaciones institucionales en publicaciones cientificas.

Con 124,6 millones de parametros (arquitectura encoder tipo RoBERTa base) y pesos en safetensors, el modelo resuelve una tarea concreta de normalizacion de metadatos: distinguir entre universidades, institutos de investigacion, hospitales, administraciones publicas, empresas, ONG, museos, etc. Su relevancia practica reside en pipelines de analisis bibliometrico y enriquecimiento de registros cientificos, donde la clasificacion fiable del tipo de institucion es un paso previo a la agregacion y el analisis.

La model card reporta una exactitud de 0,8118 y un F1 ponderado de 0,8032 en el conjunto de test, aunque el F1 macro (0,4697) refleja un desequilibrio importante entre clases. El modelo solo declara soporte para ingles y su licencia es un marcador de posicion ("unspecified-training-data-license") que debe revisarse antes de un uso publico o comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer, base) |
| Parametros totales | 124.665.626 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; los modelos RoBERTa base suelen usar 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | other / unspecified-training-data-license (marcador de posicion; revisar derechos del dataset upstream) |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multi-clase (26 etiquetas) |
| Modelo base | SIRIS-Lab/affilgood-affilroberta |
| Dataset de entrenamiento | SIRIS-Lab/actytode |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo RoBERTa afinado para clasificacion de secuencias. Se parte del checkpoint SIRIS-Lab/affilgood-affilroberta, que a su vez deriva de la familia RoBERTa, y se anade una cabeza de clasificacion con 26 salidas correspondientes a las etiquetas de tipo de organizacion. La configuracion del modelo almacena los mapeos `id2label` y `label2id`.

El entrenamiento se realizo sobre el dataset SIRIS-Lab/actytode, con 17.121 ejemplos de entrenamiento, 2.141 de validacion y 2.141 de test. La columna de entrada es `text` y el objetivo es una etiqueta de cadena codificada como entero. Las 26 etiquetas cubren: archive_library, association, company, education_primary, education_secondary, education_vocational, foundation, government_international, government_local, government_national, government_regional, healthcare_hospital, healthcare_network, healthcare_non_hospital_care, higher_education_institution, higher_education_network, individual, innovation_intermediary, learned_society, museum, ngo, research_facility, research_group, research_institute, research_network y unknown. No se detallan en la informacion disponible hiperparametros, numero de epocas, funcion de perdida ni si hubo tecnicas adicionales como data augmentation o class weighting.

## Capacidades

- Clasificacion de texto multi-clase en 26 categorias de tipo de organizacion.
- Prediccion a partir de nombres de institucion o textos descriptivos breves (por ejemplo, "Institut Pasteur").
- Salida con etiqueta predicha y puntuacion de confianza mediante la pipeline `text-classification` de Transformers.
- Uso directo con `transformers.pipeline` y con la libreria `transformers`.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de pensamiento.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Normalizacion de afiliaciones en bases bibliograficas: clasificar el nombre de la institucion de un autor (por ejemplo, "Max Planck Institute") en la etiqueta correcta (research_institute) para agregar y analizar produccion cientifica por tipo de entidad.
- Enriquecimiento de registros de financiacion: etiquetar entidades beneficiarias de proyectos como government_national, foundation o company para segmentar carteras de financiacion.
- Limpieza de directorios institucionales: asignar tipo a entradas de un listado de organizaciones (museos, hospitales, universidades) y detectar registros marcados como unknown que requieran revision manual.
- Construccion de grafos de colaboracion: usar la etiqueta de tipo de organizacion como atributo de nodo en redes de coautoría para analizar patrones de colaboracion entre sector publico, academia y empresa.
- Sistemas de recomendacion de convocatorias: filtrar y sugerir ayudas o programas segun el tipo de organizacion (por ejemplo, distinguir education_vocational de higher_education_institution).
- Analisis de sesgo institucional en publicaciones: medir la proporcion de articulos firmados por hospitales, ONG o empresas frente a universidades e institutos de investigacion en un corpus dado.
- Preprocesado en pipelines de extraccion de entidades: combinar este clasificador con modelos de reconocimiento de entidades para resolver el tipo de organizacion mencionada en textos cientificos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test (2.141 ejemplos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,8118 |
| F1 macro | 0,4697 |
| F1 ponderado | 0,8032 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. La diferencia entre F1 macro y F1 ponderado indica un fuerte desequilibrio de clases: las categorias frecuentes se predicen bien, mientras que las clases raras tienen un rendimiento bajo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos mas overhead de activaciones; en fp16/bf16, alrededor de 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- GPU recomendadas: no requiere GPU de datacenter; A100 o H100 solo serian utiles para procesar grandes volumenes en lote.
- Opciones de despliegue: `transformers` (pipeline), servidores de inferencia compatibles con modelos de clasificacion como TGI o vLLM (soporte de encoders limitado), y exportacion a ONNX para despliegue en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos por ejemplo en GPU consumer.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte arquitectura y tamano con la familia RoBERTa base (125 millones de parametros), pero no se han publicado comparativas frente a otros clasificadores de tipo de organizacion.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIRIS-Lab/acty2de | 124,7 M | no disponible | Clasificacion de tipo de organizacion (26 clases) | other (marcador de posicion) | Hugging Face |
| SIRIS-Lab/affilgood-affilroberta | no disponible | no disponible | Modelo base de afiliaciones | no disponible | Hugging Face |
| RoBERTa base | 125 M | 512 tokens (tipico) | Representaciones generales | MIT | Hugging Face |

## Limitaciones y advertencias

- Las etiquetas provienen de un flujo de anotacion automatizado y pueden contener errores.
- Los nombres ambiguos y las clases poco frecuentes son dificiles de clasificar, como refleja el F1 macro de 0,4697.
- Las metricas se midieron sobre una particion aleatoria del propio dataset, no sobre organizaciones obtenidas de forma independiente, por lo que pueden sobreestimar el rendimiento en dominios nuevos.
- Soporte limitado al ingles; el rendimiento en otros idiomas no esta documentado.
- La licencia es un marcador de posicion ("unspecified-training-data-license"): es necesario verificar los derechos de redistribucion del dataset upstream y sustituir los metadatos de licencia antes de cualquier publicacion o uso comercial.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en entradas ambiguas.
- El modelo no genera texto ni mantiene conversaciones; su uso esta restringido a clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SIRIS-Lab/acty2de
- Modelo base: https://huggingface.co/SIRIS-Lab/affilgood-affilroberta
- Dataset de entrenamiento: https://huggingface.co/datasets/SIRIS-Lab/actytode
