# subedg1/bmo-biomarker-detector

## Resumen

bmo-biomarker-detector es un clasificador de texto basado en BiomedBERT-large (Microsoft, preentrenado sobre PubMed) que determina si una medida de resultado (outcome measure) o un criterio de elegibilidad registrado en ClinicalTrials.gov describe un biomarcador. Lo desarrolla el usuario subedg1 para el UNLV Biomarker Observatory (BMO), un proyecto que rastrea los biomarcadores registrados en ensayos clínicos activos de intervención en enfermedad de Alzheimer (EA).

El modelo actúa como primer filtro en un flujo de trabajo de anotación experta: en lugar de revisar manualmente todas las líneas registradas, el experto solo lee las que el clasificador marca como posibles biomarcadores. Se trata de un ajuste fino de BiomedBERT-large con una pequeña capa de clasificación sobre el token `[CLS]`, entrenado con 1.559 medidas de resultado y 5.987 líneas de criterios de elegibilidad anotadas por expertos del BMO.

Su relevancia radica en que reduce drásticamente el coste de curación de datos clínicos: con 341 medidas de resultado retenidas, detectó los 109 biomarcadores sin falsos negativos y solo 1 falso positivo sobre 232 líneas no biomarcador. Al ser un modelo BERT de 335 millones de parámetros, puede ejecutarse en CPU (aproximadamente 0,7 segundos por outcome en un núcleo) sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BiomedBERT-large, encoder transformer) con capa de clasificación sobre `[CLS]` |
| Parametros totales | 335.143.938 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por la arquitectura BERT; no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | microsoft/BiomedNLP-BiomedBERT-large-uncased-abstract |
| Tamano del repositorio | 2,7 GB |
| Descargas | 44 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de BiomedBERT-large (Microsoft), un encoder transformer BERT-large preentrenado sobre resumenes y textos biomedicos de PubMed. Sobre la representacion del token `[CLS]` se anade una pequena capa de clasificacion binaria que predice si el texto describe un biomarcador (probabilidad >= 0,5 se etiqueta como *Biomarker*).

El ajuste fino se realizo con dos conjuntos de datos anotados por expertos del BMO. Por un lado, 1.900 medidas de resultado procedentes de 234 ensayos intervencionistas de Alzheimer (564 biomarcadores, 29,7%), divididas por ensayo: 1.559 de 187 ensayos para entrenamiento y 341 de 47 ensayos reservados para test. Por otro lado, 5.987 lineas de criterios de elegibilidad (373 biomarcadores, 6,2%) de 268 ensayos adicionales anotados linea a linea en 2026; se excluyeron 35 lineas sobre concentraciones de farmaco o anticuerpos antifarmaco porque su definicion difiere en esas anotaciones. Los datos anotados no son publicos, aunque el texto de los ensayos si esta disponible en ClinicalTrials.gov. No se menciona uso de RLHF ni DPO, dado que es un clasificador supervisado. El texto se pasa a minusculas y se limpia igual que en los datos de entrenamiento.

## Capacidades

- Clasificacion binaria de texto biomedico: decide si una medida de resultado o un criterio de elegibilidad describe un biomarcador.
- Procesamiento de lineas individuales extraidas de ClinicalTrials.gov (titulo y descripcion unidos por un espacio para outcomes; una linea por criterio para elegibilidad).
- Inferencia en CPU sin GPU (aproximadamente 0,7 segundos por outcome en un nucleo).
- Interfaz de uso mediante un script `predict.py` descargado del repositorio, con la clase `BiomarkerDetector` y el metodo `predict`.
- Salida con etiqueta, probabilidad e indicador booleano `is_biomarker`.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento multi-paso; es un clasificador puro.

## Casos de uso

- Cribado previo de medidas de resultado en ensayos clinicos de Alzheimer: el modelo marca las lineas que probablemente describen biomarcadores para que un experto revise solo esas, reduciendo el volumen de lectura manual.
- Priorizacion de criterios de elegibilidad en registros de ensayos: con 5.987 lineas de entrada, el clasificador identifica el 6,2% sospechoso de ser biomarcador y evita revisar el resto.
- Construccion de bases de datos curadas de biomarcadores de Alzheimer: integrado en pipelines ETL que extraen texto de ClinicalTrials.gov y almacenan las lineas aprobadas tras revision experta.
- Monitorizacion de nuevos registros de ensayos: alerta a un analista cuando un ensayo recien registrado incluye medidas de resultado o criterios que el modelo marca como biomarcadores.
- Apoyo a la revision sistematica academica: acelera el triaje de literatura de ensayos antes de la anotacion de un investigador.
- Analisis de tendencias en I+D de Alzheimer: al clasificar grandes volumenes de registros, permite cuantificar cuantos ensayos incorporan biomarcadores y de que tipo.
- Despliegue en entornos con restricciones de hardware: al ejecutarse en CPU, puede correr en servidores sin GPU o en portatiles para prototipos de herramientas de anotacion.

## Benchmarks y rendimiento

| Test | Lineas de biomarcador | Perdidas | Falsos positivos | Lineas marcadas |
|---|---|---|---|---|
| Medidas de resultado retenidas (341 outcomes, 47 ensayos), test directo | 109 | 0 | 1 de 232 | 110 (32%) |
| Criterios de elegibilidad de 268 ensayos anotados posteriormente (5.987 lineas), validacion cruzada | 373 | 33 (8,8%) | 33 de 5.614 (0,6%) | 6,2% |
| Medidas de resultado de los mismos 268 ensayos (2.361 lineas), validacion cruzada | 780 | 45 (5,8%) | 74 de 1.581 (4,7%) | 34% |

Las filas segunda y tercera provienen de validacion cruzada agrupada por ensayo (5 folds): cada linea fue puntuada por un modelo que no habia visto su ensayo. En ambas filas se excluyen las lineas de concentracion de farmaco y anticuerpos antifarmaco.

Segun la model card, en la version anterior (entrenada solo con medidas de resultado) el modelo fallaba 60 biomarcadores de elegibilidad (16,1%) con 257 falsos positivos, y 43 biomarcadores de outcome con 95 falsos positivos. Anadir criterios de elegibilidad al entrenamiento redujo aproximadamente a la mitad esos falsos negativos sin coste en outcomes. Tambien se menciona que en el articulo asociado el modelo anterior se comparo con 49 sistemas en los mismos datos de outcome, incluidos modelos de lenguaje ajustados y LLM en zero-shot, y que en los ensayos anotados posteriormente seis de los siete modelos comerciales perdieron aproximadamente el doble de biomarcadores en outcomes.

## Requisitos de hardware

- Inferencia en CPU: aproximadamente 0,7 segundos por outcome en un nucleo de procesador, segun la model card.
- VRAM estimada: no disponible de forma explicita. Por tamano (335 millones de parametros), la inferencia en `bfloat16`/`float16` ronda los 0,7-1 GB de pesos, mas activaciones; en `float32` alrededor de 1,4 GB de pesos. Cualquier GPU consumer reciente (por ejemplo, RTX 3090, RTX 4090, RTX 3060) puede ejecutarlo con holgura.
- GPU profesionales (A100, H100) no son necesarias; aportan throughput alto en lotes grandes.
- Opciones de despliegue: la model card proporciona un script `predict.py` ejecutable con Python, PyTorch, `transformers` y `safetensors`. No se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI; al ser un modelo BERT, puede servirse con `transformers` o con frameworks de inferencia compatibles con BERT.
- Latencia y throughput: solo se documenta el dato de 0,7 segundos por outcome en un nucleo CPU; no hay cifras de throughput para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bmo-biomarker-detector | 335 millones | No disponible | 0 falsos negativos en 109 biomarcadores de outcome (test directo); 8,8% de perdidas en criterios de elegibilidad (CV) | MIT | Hugging Face |
| Modelos comerciales comparados en el articulo (6 de 7) | No disponible | No disponible | Aproximadamente el doble de biomarcadores perdidos en outcomes en los ensayos anotados posteriormente | No disponible | No disponible |
| Version anterior del mismo modelo (solo outcomes) | 335 millones (estimado por el mismo base model, no confirmado) | No disponible | 16,1% de perdidas en elegibilidad y 43 perdidas en outcomes | MIT | Historial del mismo repositorio |
| Los otros 49 sistemas del articulo (LLM zero-shot, modelos ajustados) | No disponible | No disponible | No se detallan cifras salvo la mencion general | No disponible | No disponible |

No se han publicado datos de benchmarks comparativos detallados en la informacion disponible mas alla de las cifras de evaluacion anteriores.

## Limitaciones y advertencias

- Las pruebas cognitivas digitalizadas o computarizadas (Cogstate, CANTAB, NIH Toolbox, medidas de voz o de dispositivos vestibles) son el principal punto debil en outcomes: deben revisarse siempre por un experto, con independencia de la prediccion.
- Los criterios de elegibilidad que describen hallazgos de resonancia magnetica sin nombrar la prueba (infartos, microhemorragias, ictus) suponen aproximadamente la mitad de los falsos negativos restantes en elegibilidad.
- La estimacion de rendimiento en elegibilidad procede de validacion cruzada dentro de ensayos anotados por un mismo grupo y en un mismo periodo, y aun no se ha confirmado en ensayos posteriores.
- Una sola enfermedad (Alzheimer), un solo registro (ClinicalTrials.gov) y un solo grupo de anotacion: el rendimiento en otras enfermedades o registros no se ha probado.
- La definicion operativa de biomarcador sigue a los datos de entrenamiento y cuenta concentracion de farmaco y anticuerpos antifarmaco como biomarcadores en outcomes, lo que puede no coincidir con otras definiciones.
- El modelo es de triaje, no de anotacion: no indica que biomarcador concreto aparece ni su contexto de uso. Un falso negativo no llega al experto, por lo que el flujo debe combinar el cribado con revision humana de lo marcado.
- Riesgo de alucinacion no aplica en el sentido generativo (es un clasificador), pero si el riesgo de falsos negativos y falsos positivos descritos.
- Restricciones de licencia: MIT, con uso comercial permitido; los datos anotados de entrenamiento no se liberan.
- Los textos deben preprocesarse (minusculas y limpieza) igual que en los datos de entrenamiento; el autor recomienda concatenar titulo y descripcion para outcomes y procesar los criterios linea a linea.

## Enlaces

- Hugging Face: https://huggingface.co/subedg1/bmo-biomarker-detector
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-large-uncased-abstract
- Registro de ensayos (fuente de datos): https://clinicaltrials.gov
- UNLV Biomarker Observatory: no disponible (no se proporciona URL en la informacion disponible)
- Articulo asociado: no disponible (se menciona en la model card, pero no se proporciona enlace)
