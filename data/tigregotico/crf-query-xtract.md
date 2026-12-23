# TigreGotico/crf-query-xtract

## Resumen

`crf-query-xtract` es un extractor multilingue de terminos de busqueda desarrollado por TigreGotico, pensado para asistentes de voz y sistemas de comprension de consultas. Su funcion es etiquetar, dentro de una frase de usuario, el fragmento minimo que constituye el tema de busqueda (por ejemplo, de "what is the speed of light?" extrae "the speed of light"), y devolver cadena vacia cuando la frase es una orden sin tema ("set volume to fifty").

No es una red neuronal: se compone de un modelo `sklearn_crfsuite.CRF` independiente por idioma, entrenado sobre caracteristicas ortograficas baratas, sin etiquetador POS ni deep learning. Esto lo hace extremadamente ligero (inferencia en milisegundos en CPU) y facil de integrar en pipelines de voz de baja latencia como OVOS.

Cubre once idiomas (ca, da, de, en, es, eu, fr, gl, it, nl, pt) y se distribuye bajo licencia Apache 2.0, con pesos en ficheros `.pkl` por idioma que se descargan desde el repositorio de Hugging Face a traves del paquete `crf_query_xtract`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conditional Random Field (CRF) lineal por idioma, implementado con `sklearn_crfsuite` |
| Parametros totales | no disponible (modelo CRF, no neuronal; los pesos son tablas de transiciones y estados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la frase de entrada; no hay ventana fija documentada) |
| Tipos de cuantizacion | no aplica (modelos discretos en `.pkl`, no cuantizables) |
| Idiomas soportados | ca, da, de, en, es, eu, fr, gl, it, nl, pt (11 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pkl` (pickle de `sklearn_crfsuite`), un fichero `kx_<lang>.pkl` por idioma |

## Arquitectura y entrenamiento

Cada idioma tiene su propio modelo `sklearn_crfsuite.CRF` entrenado de forma independiente. La tokenizacion se realiza con el tokenizador regex `quebra_frases`, y cada token se describe con caracteristicas ortograficas economicas: forma en minusculas, prefijos y sufijos de 2 y 3 caracteres, forma de la palabra (word shape), indicadores de mayusculas y digitos, y los tokens vecinos a distancia ±2, ademas de marcas de inicio y fin de secuencia (BOS/EOS). El modelo predice las etiquetas `O`, `B-KW` e `I-KW`, y los tokens contiguos etiquetados como keyword se concatenan para formar el termino extraido. Un estudio de ablacion determino que las caracteristicas POS de Brill no aportaban precision, por lo que se descartaron.

Los datos de entrenamiento provienen del dataset `TigreGotico/search-term-extraction` (licencia CC-BY-4.0, ya que sus filas de `massive` proceden del corpus MASSIVE de Amazon). El entrenamiento es reproducible mediante el script `train/train_from_dataset.py` del repositorio del paquete. El modelo no incluye un fallback forzado: cuando no etiqueta ningun token como keyword, devuelve cadena vacia.

## Capacidades

- Extraccion del termino de busqueda (search term) a partir de una frase de consulta en once idiomas.
- Etiquetado de secuencias token a token con esquema BIO (`O`, `B-KW`, `I-KW`).
- Rechazo de negativos: devuelve cadena vacia en ordenes sin tema de busqueda (por ejemplo, "set volume to fifty").
- Inferencia en CPU con latencia de milisegundos, apta para pipelines de voz en tiempo real.
- Integracion con el ecosistema OVOS (skills de common-query, DuckDuckGo y Wikipedia).
- No es un clasificador de intenciones: asume que la entrada ya es una consulta de busqueda.

## Casos de uso

- Asistentes de voz con busqueda web: el modelo se coloca entre el clasificador de intenciones y un backend de busqueda (DuckDuckGo, Wikipedia); extrae el termino minimo de la frase del usuario para lanzar la consulta, con latencia de milisegundos en CPU.
- Skills de conocimiento en OVOS: en una skill de preguntas y respuestas, el extractor aisla el tema de la pregunta ("que es la velocidad de la luz" -> "la velocidad de la luz") y lo envia a la base de conocimiento.
- Enrutado de consultas en asistentes domesticos: cuando el usuario emite una orden sin tema ("pon el volumen a cincuenta"), el modelo devuelve cadena vacia y el sistema evita lanzar una busqueda innecesaria.
- Preprocesado de consultas para motores de busqueda internos: se usa para reducir frases conversacionales a su nucleo tematico antes de indexar o consultar un corpus documental.
- Sistemas de dictado o transcripcion con intencion de busqueda: tras la transcripcion de voz, se extrae el termino para abrir una busqueda en el navegador o en una app.
- Filtrado de entradas en pipelines de datos: al procesar registros de conversaciones multilingues, se identifica que turnos contienen una consulta con tema y cuales son meras ordenes.
- Prototipado rapido de interfaces de consulta multilingues: al ser un modelo CRF sin dependencias de GPU, permite desplegar un extractor funcional en once idiomas en un contenedor pequeno.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre el split gold del dataset de entrenamiento. La metrica principal es el subconjunto in-scope (enunciados que contienen termino de busqueda): coincidencia exacta del termino completo y F1 por token, ademas de la tasa de rechazo de negativos (neg-reject) en el resto.

| Idioma | Exact match | F1 | Neg-reject |
|---|---|---|---|
| ca | 0.81 | 0.91 | 0.88 |
| da | 0.82 | 0.93 | 0.90 |
| de | 0.76 | 0.90 | 0.88 |
| en | 0.77 | 0.90 | 0.86 |
| es | 0.76 | 0.91 | 0.85 |
| eu | 0.48 | 0.71 | 0.99 |
| fr | 0.81 | 0.92 | 0.89 |
| gl | 0.83 | 0.95 | 0.97 |
| it | 0.76 | 0.89 | 0.83 |
| nl | 0.82 | 0.93 | 0.89 |
| pt | 0.79 | 0.90 | 0.89 |

El euskera (`eu`) es el punto debil, con datos de entrenamiento escasos: exact match de 0.48 y F1 de 0.71, aunque con un rechazo de negativos de 0.99.

## Requisitos de hardware

- VRAM: no requiere GPU; los modelos CRF en `.pkl` se ejecutan en CPU.
- GPU recomendadas: no aplica; no hay dependencia de CUDA.
- Cabe en cualquier equipo consumer: portatiles, Raspberry Pi y contenedores pequenos, dado que el repositorio ocupa 0.0 GB y los ficheros son tablas de pesos discretas.
- Opciones de despliegue: paquete Python `crf_query_xtract` (`pip install crf_query_xtract`), con carga via `SearchtermExtractorCRF.from_pretrained("en")`; descarga y cachea `kx_<lang>.pkl` desde Hugging Face. Tambien admite `repo_id` personalizado o ruta local.
- Latencia y throughput: inferencia en milisegundos en CPU segun la model card; no se publican cifras exactas de throughput.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, las alternativas tipicas a un extractor de terminos de busqueda serian modelos NER o de token classification basados en transformers (por ejemplo, variantes de BERT multilingue afinadas para extraccion de keywords), pero no se dispone de datos de rendimiento de esas alternativas en la informacion proporcionada para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crf-query-xtract | no disponible (CRF) | no disponible | F1 0.71-0.95 segun idioma | Apache 2.0 | Hugging Face + PyPI |
| Alternativas transformer para extraccion de keywords | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El euskera (`eu`) rinde claramente peor que el resto (exact match 0.48, F1 0.71) por falta de datos de entrenamiento.
- No es un clasificador de intenciones: asume que la entrada ya es una consulta de busqueda; usarlo como detector de intencion daria resultados incorrectos.
- Entrenado en gran medida con datos templados y plateados (etiquetados por LLM); la model card remite al dataset card para advertencias de procedencia.
- No tiene fallback forzado: si no etiqueta ningun token como keyword, devuelve cadena vacia, lo que puede producir falsos negativos en frases con tema implicito.
- Los modelos se distribuyen como ficheros `.pkl` (pickle); cargar pickles de origen no confiable conlleva riesgos de seguridad, por lo que conviene verificar la procedencia del repositorio.
- Licencia Apache 2.0 en el modelo, pero el dataset de entrenamiento es CC-BY-4.0 por incluir filas de MASSIVE; revisar atribuciones si se redistribuye.
- No se documentan sesgos especificos ni tasas de alucinacion (al no ser un modelo generativo, no alucina texto, pero puede etiquetar mal el termino).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TigreGotico/crf-query-xtract
- Paquete `crf_query_xtract`: https://github.com/TigreGotico/crf_query_xtract
- Dataset de entrenamiento: https://huggingface.co/datasets/TigreGotico/search-term-extraction
- Corpus MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
