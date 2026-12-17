# paulSC70/bioclinicalbert-mtsamples-routing

## Resumen

`paulSC70/bioclinicalbert-mtsamples-routing` es un modelo de clasificacion de texto basado en BERT, obtenido por ajuste fino (fine-tuning) de `emilyalsentzer/Bio_ClinicalBERT` sobre el conjunto de datos publico MTSamples. Su tarea es predecir a cual de nueve especialidades medicas pertenece una nota de transcripcion clinica, es decir, resolver el problema de enrutamiento de documentacion clinica hacia el equipo adecuado (Cardiovascular / Pulmonary, ENT - Otolaryngology, Gastroenterology, General Medicine, Neurology, Obstetrics / Gynecology, Ophthalmology, Orthopedic y Urology).

El modelo tiene 108.317.193 parametros y una ventana de entrada de 512 tokens, heredada de la arquitectura BERT base. Se entrenó sobre 1.304 notas depuradas a partir de las 4.999 originales de MTSamples, con una division estratificada 80/20, y alcanza un 0,893 de accuracy y un 0,902 de macro F1 en el conjunto de test de 261 notas, superando a una linea base de TF-IDF con regresion logistica (0,866 / 0,856). Es relevante como ejemplo reproducible de un pipeline de clasificacion clinica de bajo coste (unos 5 minutos de entrenamiento en un Apple M2 Max) y como pieza de enrutamiento en flujos de trabajo de documentacion medica, siempre con caracter de demo o investigacion y no de uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base) |
| Parametros totales | 108.317.193 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncacion de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT encoder de 12 capas y 768 dimensiones ocultas (BERT base, 108,3 millones de parametros) inicializado desde `emilyalsentzer/Bio_ClinicalBERT`, que a su vez fue preentrenado sobre notas clinicas de MIMIC-III. Sobre esa base se anade una cabeza de clasificacion para 9 clases y se ajusta de forma supervisada con el conjunto MTSamples.

El proceso de depuracion de datos reduce las 4.999 notas y 40 categorias originales a 1.304 notas y 9 especialidades: se eliminan notas sin transcripcion, categorias que son tipos de documento en lugar de especialidades (Discharge Summary, SOAP / Chart / Progress Notes, Letters, Office Notes, Emergency Room Reports, Consult - History and Phy., IME-QME-Work Comp, etc.) y la categoria Surgery por solaparse con casi todas las especialidades; tambien se eliminan transcripciones duplicadas entre especialidades y duplicados exactos, y se conservan solo especialidades con al menos 50 notas. La division es estratificada 80/20 (1.043 de entrenamiento y 261 de test, `random_state=42`), reservando un 15% del entrenamiento (157 notas) como validacion para seleccion de modelo.

El ajuste fino se realizo durante 5 epocas con tasa de aprendizaje 2e-5, tamano de lote 8 y weight decay 0,01, eligiendo la mejor epoca por macro F1 de validacion. Las entradas se truncan a 512 tokens, lo que afecta al 66% de las notas (la mediana es de 691 tokens). No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de texto en 9 clases de especialidad medica a partir de notas de transcripcion clinica.
- Enrutamiento de documentacion clinica hacia el equipo o especialidad correspondiente.
- Salida de probabilidades por clase (mediante `top_k=None` en el pipeline de Transformers o `top_k: 9` en Bumblebee), lo que permite aplicar umbrales de confianza.
- Procesamiento de notas largas y estructuradas, aunque limitado a los primeros 512 tokens.
- Integracion en pipelines de Transformers (Python) y Bumblebee (Elixir/Phoenix).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Enrutamiento de transcripciones medicas: el modelo clasifica una nota clinica en una de las nueve especialidades y permite dirigirla automaticamente al equipo correspondiente, aprovechando que fue entrenado especificamente sobre notas estructuradas de MTSamples.
- Triaje de documentacion en un sistema de gestion clinica: al recibir notas de dictado, se aplica el clasificador con un umbral de confianza y las notas por debajo del umbral se derivan a revision humana, mitigando el problema de entradas fuera de distribucion.
- Clasificacion por lotes en procesos de investigacion: para estudios retrospectivos sobre corpus de transcripciones, el modelo etiqueta automaticamente notas por especialidad con un macro F1 de 0,902 en el conjunto de test.
- Prototipado de aplicaciones en Elixir/Phoenix: el repositorio de demo con Bumblebee permite desplegar un servicio de clasificacion sin salir del ecosistema Elixir.
- Comparacion y evaluacion de pipelines de NLP clinico: sirve como referencia reproducible frente a lineas base clasicas (TF-IDF + regresion logistica, 0,866 de accuracy) en tareas de clasificacion de notas.
- Filtrado previo en sistemas de extraccion de informacion: como primera etapa para separar notas por especialidad antes de aplicar modelos de extraccion o resumen especificos de dominio.
- Educacion y demostraciones: el modelo y su codigo de entrenamiento (5 minutos en Apple M2 Max) permiten ilustrar un flujo completo de fine-tuning de BERT en dominio medico.

## Benchmarks y rendimiento

Resultados en el conjunto de test (261 notas):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Linea base de clase mas frecuente | 0,199 | 0,037 |
| TF-IDF + regresion logistica | 0,866 | 0,856 |
| Este modelo | 0,893 | 0,902 |

Rendimiento por especialidad en el conjunto de test:

| Especialidad | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Cardiovascular / Pulmonary | 0,92 | 0,92 | 0,92 | 52 |
| ENT - Otolaryngology | 0,88 | 0,93 | 0,90 | 15 |
| Gastroenterology | 0,77 | 0,94 | 0,85 | 35 |
| General Medicine | 0,76 | 0,65 | 0,70 | 40 |
| Neurology | 0,92 | 0,86 | 0,89 | 14 |
| Obstetrics / Gynecology | 0,96 | 0,96 | 0,96 | 24 |
| Ophthalmology | 0,94 | 1,00 | 0,97 | 15 |
| Orthopedic | 0,97 | 0,93 | 0,95 | 41 |
| Urology | 1,00 | 0,96 | 0,98 | 25 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en precision completa (el repositorio ocupa 0,4 GB en safetensors); en FP16 o cuantizacion de 8 bits el consumo se reduce por debajo de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe en GPU de consumo como GTX 1660, RTX 3060 o superiores, y tambien en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna; el entrenamiento de referencia se hizo en un Apple M2 Max con MPS en unos 5 minutos.
- Opciones de despliegue: pipeline de Transformers (Python), Bumblebee (Elixir/Phoenix), y en general cualquier runtime compatible con BERT en safetensors (ONNX Runtime, TorchServe, etc.). No se documentan opciones GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Bio_ClinicalBERT fine-tuned) | 108,3 M | 512 tokens | Accuracy 0,893 / Macro F1 0,902 | MIT | Hugging Face |
| TF-IDF + regresion logistica | no aplica | no aplica | Accuracy 0,866 / Macro F1 0,856 | no disponible | Linea base del propio estudio |
| Linea base de clase mas frecuente | no aplica | no aplica | Accuracy 0,199 / Macro F1 0,037 | no disponible | Linea base del propio estudio |
| `emilyalsentzer/Bio_ClinicalBERT` (base) | 108,3 M | 512 tokens | no disponible (no clasifica especialidades sin fine-tuning) | MIT | Hugging Face |

## Limitaciones y advertencias

- Entradas cortas o en texto libre estan fuera de distribucion: todas las notas de entrenamiento son transcripciones largas y estructuradas; una nota de dos frases en lenguaje natural puede no superar el 22% de confianza en ninguna clase. Se recomienda umbral de confianza y derivacion a revision humana.
- Truncacion a 512 tokens: solo se leen los primeros 512 tokens, por lo que se ignora contenido tardio en notas largas (el 66% de las notas supera ese limite; la mediana es de 691 tokens).
- Ruido en las etiquetas: General Medicine describe quien escribio la nota, mientras que el resto de etiquetas describen el tema; muchas notas de General Medicine con contenido gastrointestinal se predicen como Gastroenterology (8 de 28 errores de test).
- Conjunto de datos pequeno (1.304 notas) de transcripciones de muestra; el rendimiento sobre documentacion clinica real es desconocido.
- Hereda los sesgos de Bio_ClinicalBERT (preentrenado con notas clinicas de MIMIC-III) y de MTSamples.
- Restriccion de uso: el autor indica explicitamente que es para demos e investigacion, no para uso clinico.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero la advertencia de no uso clinico del autor debe respetarse.
- Solo soporta ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulSC70/bioclinicalbert-mtsamples-routing
- Modelo base: https://huggingface.co/emilyalsentzer/Bio_ClinicalBERT
- Codigo de entrenamiento: https://github.com/paulsullivanjr/mtsamples-routing
- Aplicacion de demo (Elixir/Phoenix + Bumblebee): https://github.com/paulsullivanjr/routing_demo
- Conjunto de datos MTSamples (Kaggle, CC0): https://www.kaggle.com/datasets/tboyle10/medicaltranscriptions
