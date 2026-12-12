# UkrainianCatholicUniversity/rukopys-eval

## Resumen

RUKOPYS evaluation code es el conjunto de herramientas de evaluacion que respalda el RUKOPYS Leaderboard, un ranking publico de sistemas de OCR de pagina completa sobre documentos manuscritos en ucraniano. Lo desarrolla la Ukrainian Catholic University y se publica como repositorio de codigo en Hugging Face bajo licencia CC BY 4.0, el mismo identificador que el dataset RUKOPYS al que acompana. No es un modelo de aprendizaje automatico entrenado, sino infraestructura de evaluacion: scripts de inferencia, normalizacion, puntuacion y reproduccion de resultados.

El problema que resuelve es la falta de una evaluacion estandarizada y reproducible para OCR de escritura manuscrita en ucraniano. El repositorio define una metrica oficial de competicion (version v1.1), un protocolo de inferencia uniforme (una peticion por pagina, imagen de 1568 px de lado largo, sin system prompt ni herramientas) y runners para modelos comerciales (Anthropic, Gemini en Vertex AI, OpenAI) y modelos abiertos servidos con vLLM o con un servidor compatible con la API de OpenAI.

Es relevante para investigadores y equipos que quieran comparar sistemas de OCR sobre el split `test` publico de RUKOPYS con criterios homogeneos, y para quienes necesiten reproducir exactamente las cifras publicadas en el leaderboard a partir de las respuestas en bruto almacenadas en el dataset de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de codigo de evaluacion, no un modelo neuronal) |
| Parametros totales | no aplica |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (los runners admiten `--max-tokens` hasta 65000 en los ejemplos publicados) |
| Tipos de cuantizacion | no aplica (los modelos evaluados se sirven segun su propio formato) |
| Idiomas soportados | ucraniano (dominio del dataset RUKOPYS) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no aplica (el repositorio contiene scripts Python, no pesos) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su arquitectura es un pipeline de evaluacion compuesto por modulos con responsabilidades separadas: `kaggle_metric.py` implementa la metrica oficial de la competicion (v1.1), `rukopys_normalize.py` convierte la respuesta del modelo en una lista de regiones `[{bbox, type, text}]`, `prompts.py` define el prompt unico con dos formatos de caja (pixeles o fracciones), `data.py` carga el split desde el Hub y prepara la imagen exacta que se envia, y `score.py` calcula metricas globales y por fuente.

Los runners cubren dos vias: `run_api.py` para Anthropic, Gemini (Vertex AI) y OpenAI, y `run_vllm.py` para modelos abiertos detras de un servidor compatible con OpenAI. Se incluye `hf_openai_server.py` para servir modelos con transformers (usado solo con Gemma 4 12B a 1120 tokens de imagen) y `ocr_page_runner.py` para modelos de OCR especializados (Chandra, dots.mocr) con su propio prompt de layout y division en lineas. El protocolo fija una peticion por pagina, imagen JPEG de calidad 92 con 1568 px de lado largo, sin system prompt, herramientas ni ejemplos; los tamanos alternativos son 2048 px, nativo (hasta 16.8 MP con `--max-model-len 65536` en vLLM) y, para Gemini, 2560 px con `media-resolution ultra_high`. La variante de prompt por modelo se elige sobre `dev_pages.txt` (48 paginas de entrenamiento), nunca sobre test. Los modelos abiertos usan decodificacion greedy sin razonamiento o el muestreo de su model card con razonamiento; los modelos de API usan los valores por defecto del proveedor. La metrica se define como `0.15·DetF1 + 0.05·ClassAcc + 0.30·(1 − RegionCER) + 0.50·(1 − PageCER)`. La version v1.1 (desde 2026-11-24) amplia la normalizacion de LaTeX a Unicode a las regiones `handwritten`, `printed` y `annotation`, no solo a `formula` y `table`, y resuelve LaTeX anidado por completo.

## Capacidades

- Evaluacion estandarizada de OCR de pagina completa sobre el split `test` publico de RUKOPYS (dataset revision `50b4cdc0`, v3.0).
- Puntuacion con metrica oficial de competicion v1.1, con desglose global y por fuente.
- Runners para modelos comerciales: Anthropic (incluido control de `thinking: disabled` y niveles de esfuerzo `low`, `medium`, `high`, `budget:<tokens>`), Gemini en Vertex AI y OpenAI.
- Runners para modelos abiertos servidos con vLLM o cualquier servidor compatible con la API de OpenAI.
- Soporte de modelos de OCR especializados con prompt de layout propio y division de bloques en lineas (Chandra, dots.mocr).
- Reintento unico ante respuestas sin regiones parseables y re-peticion de fallos de infraestructura, con reanudacion que omite paginas ya completadas.
- Reproduccion exacta de todas las cifras publicadas a partir de las respuestas en bruto del dataset de resultados.
- Script `reproduce.sh` con el comando exacto de servidor y ejecucion de cada run publicado.

## Casos de uso

- Benchmarking de proveedores de OCR en la nube: comparar Gemini, Claude y modelos de OpenAI sobre el mismo conjunto de paginas manuscritas ucranianas con un protocolo identico, eliminando diferencias de prompt, resolucion o parametros de muestreo.
- Evaluacion de modelos abiertos autoalojados: servir un modelo con vLLM y ejecutar `run_vllm.py` para obtener una puntuacion directamente comparable con las de la API, util para decidir entre despliegue propio y servicio externo.
- Reproduccion de resultados publicados: re-puntuar un parquet de predicciones con `score.py` sin llamadas a API, lo que permite auditar cifras del leaderboard o verificar el efecto de cambios en la metrica.
- Investigacion en OCR de escritura manuscrita: usar el protocolo y la metrica como referencia metodologica en publicaciones sobre reconocimiento de texto en documentos historicos o administrativos en cirilico.
- Validacion de pipelines internos de digitalizacion: adaptar los runners para medir un sistema propio contra el split de test y comparar el desglose por fuente con el de los sistemas del leaderboard.
- Analisis de sensibilidad a resolucion y razonamiento: repetir runs con `--size 1568`, `--size 2048`, `--size 0` y distintos niveles de `--reasoning` para cuantificar el impacto de cada variable en PageCER y RegionCER.
- Seleccion de prompt para OCR especializado: emplear `dev_pages.txt` y las variantes de `prompts.py` como marco para elegir configuracion sin contaminar el conjunto de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite al leaderboard y al dataset de resultados (`rukopys-leaderboard-results`) para las cifras de los sistemas evaluados, pero la informacion proporcionada no incluye valores numericos concretos.

## Requisitos de hardware

- No aplica para el repositorio en si: los scripts de puntuacion (`score.py`, `kaggle_metric.py`) se ejecutan en CPU con dependencias de Python instaladas via `requirements.txt`.
- Los runners de API (`run_api.py`) solo requieren conectividad de red y credenciales (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY` o `GOOGLE_APPLICATION_CREDENTIALS` con `GOOGLE_CLOUD_PROJECT`).
- Los runners de modelos abiertos (`run_vllm.py`) requieren una GPU con VRAM suficiente para el modelo elegido; el repositorio no especifica valores de VRAM, throughput ni latencia.
- `hf_openai_server.py` sirve modelos con transformers, pensado para casos concretos como Gemma 4 12B a 1120 tokens de imagen.
- Para el tamano nativo de imagen se recomienda `--max-model-len 65536` en vLLM, lo que incrementa los requisitos de memoria de la cache KV.
- Opciones de despliegue documentadas: vLLM y servidor compatible con la API de OpenAI; no se mencionan llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No disponible. El repositorio es infraestructura de evaluacion, no un modelo, por lo que no existe una categoria de modelos comparables directa. Como alternativas funcionales cabria considerar otros frameworks de evaluacion de OCR, pero la informacion proporcionada no incluye ninguno con el que establecer una comparacion con datos verificables.

## Limitaciones y advertencias

- El alcance linguistico se limita al ucraniano y al dominio de documentos manuscritos de RUKOPYS; los resultados no son extrapolables a otros idiomas o tipos documentales sin revalidacion.
- Las cifras de modelos de API pueden variar con el tiempo aunque el nombre del modelo no cambie, de modo que nuevas ejecuciones dan resultados cercanos pero no identicos a los publicados.
- Claude Opus 5.5 y Fable no pueden ejecutarse sin razonamiento: la opcion `off` termina con error en esos modelos.
- La metrica cambio a v1.1 el 2026-11-24, lo que afecta a la comparabilidad de runs anteriores; el changelog de `kaggle_metric.py` y el de resultados documentan el efecto.
- Una respuesta sin regiones parseables recibe un unico reintento y, si vuelve a fallar, la pagina se puntua como vacia, lo que puede penalizar modelos con formatos de salida poco estables.
- El repositorio no incluye pesos ni modelos; no sirve por si solo para realizar OCR, solo para evaluarlo.
- La licencia CC BY 4.0 exige atribucion en usos derivados, incluido el uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UkrainianCatholicUniversity/rukopys-eval
- Leaderboard: https://huggingface.co/spaces/UkrainianCatholicUniversity/rukopys-leaderboard
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Resultados y respuestas en bruto: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys-leaderboard-results
