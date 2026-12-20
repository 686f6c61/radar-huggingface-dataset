# yanouch3/opentowork-email-classifier

## Resumen

OpenToWork email classifier es un modelo de clasificación de texto derivado de almanach/camembertv2-base (CamemBERT v2, 112 M de parámetros) y ajustado completamente por yanouch3 para clasificar en 7 categorías los correos que recibe una persona que busca empleo: acuse de recibo, rechazo, invitación a entrevista, oferta, petición de información, aproximación de reclutador y otros. Es el modelo que alimenta la función de clasificación de correos de OpenToWork, una aplicación local de seguimiento de candidaturas.

El modelo se distribuye en formato GGUF (cuantización Q8_0, 121.920.480 bytes) para ejecutarse con llama.cpp en CPU, con un consumo aproximado de 300 MB de memoria para el proceso completo de `llama-server` y unos 250 ms por correo en 4 núcleos de un Intel Core i3-10100F. Su relevancia radica en que demuestra un caso de uso muy concreto (automatización de la gestión de candidaturas) con un modelo pequeño, licencia MIT y ejecución completamente local, sin necesidad de GPU ni de enviar correos personales a servicios externos.

La versión 2 (diciembre de 2026) incorpora entrenamiento con esbozos estructurales de correos reales del buzón de un candidato, sin usar el texto real, y mejora la detección de aproximaciones de reclutadores (del 60 % al 90 % en el conjunto de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (CamemBERT v2) con cabeza de clasificación de secuencia (`RobertaForSequenceClassification`) |
| Parametros totales | 111.604.999 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (el modelo trunca a los 511 primeros más el último) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | Frances (principal), ingles |
| Licencia | MIT |
| Formato de pesos | GGUF (`opentowork-email-classifier-q8_0.gguf`, 121.920.480 bytes, SHA-256 `ee35d8e09bc712b1e1e164b7a0af2cd42ed5367bbd6a182a22365c4788bf3e27`) |

## Arquitectura y entrenamiento

El modelo parte de almanach/camembertv2-base, un encoder RoBERTa de 112 M de parámetros con vocabulario WordPiece con distinción de mayúsculas, y se ajusta completamente con una cabeza de clasificación de secuencia. El archivo GGUF conserva la cabeza de clasificación (tensores `cls.*`) y las etiquetas (`bert.classifier.output_labels`), de modo que la inferencia requiere extraer el vector crudo con `--pooling cls` y aplicar después la cabeza `softmax(W2 · tanh(W1 · h + b1) + b2)`.

El entrenamiento se realizó exclusivamente con correos sintéticos: unos 5.300 correos en francés e inglés generados por un modelo de lenguaje local, de los cuales unos 3.400 provienen de especificaciones variadas (etiqueta, remitente, tono, longitud, formato, incluidos volcados HTML a texto con enlaces de seguimiento) y unos 2.000, nuevos en la versión 2, a partir de esbozos estructurales de correos reales (etiqueta, idioma, longitud, tono y elementos presentes), sin que el texto real se usara para generar ni para entrenar. Los correos generados que compartían secuencias de palabras, nombres de corresponsales o números largos con los reales fueron descartados. El modelo espera una entrada concreta: texto con cabeceras `From:` y `Subject:`, cuerpo, y enlaces sustituidos por `[lien: <dominio>]`; además, debe tokenizarse con el tokenizador propio de llama.cpp, no con el de Hugging Face.

## Capacidades

- Clasificación de correos de candidatura en 7 etiquetas: `accuse_reception`, `refus`, `entretien`, `proposition`, `demande_info`, `approche` y `autre`.
- Extracción de características (feature extraction) mediante el vector de la cabeza `cls` expuesto por llama.cpp.
- Funcionamiento en francés e inglés, con el francés como idioma principal.
- Inferencia en CPU con llama.cpp, sin dependencia de GPU.
- Salida de probabilidades por etiqueta mediante el script `classify_email.py` incluido en el repositorio.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión ni modo de pensamiento.

## Casos de uso

- Clasificación automática de la bandeja de entrada de un candidato: el modelo etiqueta cada correo entrante en una de las 7 categorías para que la aplicación OpenToWork sugiera un cambio de estado de la candidatura, con 512 tokens de contexto suficientes para el asunto y el cuerpo de un correo típico.
- Seguimiento local de candidaturas sin subir datos personales a la nube: al ejecutarse con llama.cpp en CPU y unos 300 MB de memoria, permite procesar el buzón completo en un equipo doméstico manteniendo los correos en local.
- Detección de aproximaciones de reclutadores no solicitadas: la versión 2 detecta el 90 % de las aproximaciones en el conjunto de 2026 (frente al 60 % de la versión 1), lo que permite separar oportunidades proactivas de respuestas a candidaturas enviadas.
- Priorización de entrevistas y ofertas: al distinguir `entretien` y `proposition` del resto, la aplicación puede destacar los correos que requieren acción inmediata del candidato.
- Filtrado de acuses de recibo y recordatorios de ATS: permite archivar automáticamente los correos de confirmación de recepción y reducir el ruido en la bandeja, aunque los recordatorios de sistemas de seguimiento de candidaturas son un caso débil conocido.
- Integración en un pipeline de procesamiento por lotes: el script `classify_email.py` y la API `/embedding` de `llama-server` permiten clasificar miles de correos históricos para reconstruir el historial de candidaturas de un usuario.
- Prototipado de asistentes de búsqueda de empleo en francés: como modelo MIT de 112 M de parámetros, sirve como componente de clasificación en aplicaciones más amplias de gestión de candidaturas o de análisis de correo profesional.

## Benchmarks y rendimiento

| Conjunto | Version 1 | Version 2 |
|---|---|---|
| 343 correos sintéticos reservados (exactitud) | 98,5 % | 99,1 % |
| 46 correos reales etiquetados a mano (exactitud) | 95,7 % | 95,7 % |
| 1.155 correos reales recibidos en 2026 (acuerdo con un modelo local mayor) | 94,3 % | 97,6 % |

El modelo publicado es el mejor de tres ejecuciones de entrenamiento (semillas 7, 11 y 23), seleccionado sobre estos mismos conjuntos; las tres ejecuciones obtienen 89,1 %, 91,3 % y 95,7 % en los 46 correos reales, y 97,1 %, 96,4 % y 97,6 % en el conjunto de 2026. Las mediciones se hicieron con el archivo Q8_0 en llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el proceso `llama-server` completo ocupa unos 300 MB de memoria, incluido el modelo.
- GPU recomendadas: no aplica; llama.cpp puede descargar capas a GPU si está disponible, con latencia menor que en CPU.
- Cabe en cualquier equipo consumer: en 4 núcleos de un Intel Core i3-10100F procesa un correo en unos 250 ms.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling cls`, o `llama-embedding --pooling rank --embd-normalize -1`), más el script `classify_email.py` (`pip install gguf numpy`).
- Latencia y throughput estimados: unos 250 ms por correo en CPU de 4 núcleos; sensiblemente menor con descarga a GPU. No se han publicado cifras de throughput para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanouch3/opentowork-email-classifier | 112 M | 512 tokens | Clasificación de correos de candidatura (7 clases) | MIT | GGUF en Hugging Face |
| almanach/camembertv2-base | 112 M | 512 tokens | Modelo base de lenguaje en francés (encoder) | MIT | Hugging Face |
| Modelos de clasificación de correo genéricos | no disponible | no disponible | Clasificación genérica de correo | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparación con CamemBERT v2 base es únicamente arquitectónica, ya que este último no está ajustado para la tarea de clasificación de correos de candidatura.

## Limitaciones y advertencias

- Entrenado para correos de candidatura en francés (inglés posible); otros correos caen en `autre` como mucho.
- Puede equivocarse: OpenToWork solo sugiere un cambio de estado que el usuario aplica o ignora.
- Casos débiles conocidos: invitaciones a entrevista y peticiones de información en correos reales, rechazos que pueden confundirse con una aproximación de reclutador, y recordatorios de sistemas de seguimiento de candidaturas para completar una solicitud.
- Las etiquetas del conjunto de 2026 provienen de un modelo de lenguaje que también filtró los datos de entrenamiento, por lo que parte del acuerdo puede ser sesgo compartido; además, la mayoría de esos correos son `autre`, y las entrevistas, peticiones de información y ofertas son demasiado raras para medirse.
- Los 46 correos reales son un conjunto optimista: el generador se mejoró después de revisar los errores en ellos.
- Los correos reales provienen de un único candidato y son privados; solo se usaron para evaluación.
- La conversión de esta arquitectura (RoBERTa con vocabulario WordPiece con mayúsculas) a GGUF requirió un parche local del conversor de llama.cpp; el archivo resultante carga en compilaciones oficiales de llama.cpp.
- La inferencia exige un preprocesado estricto (formato de cabeceras, sustitución de enlaces por dominio y tokenización con llama.cpp) y truncado a 512 tokens (511 primeros más el último); desviarse de este formato degrada la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanouch3/opentowork-email-classifier
- Modelo base: https://huggingface.co/almanach/camembertv2-base
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
