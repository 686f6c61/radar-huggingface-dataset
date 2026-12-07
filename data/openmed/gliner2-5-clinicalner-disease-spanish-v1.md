# OpenMed/GLiNER2.5-ClinicalNER-Disease-Spanish-v1

## Resumen

OpenMed GLiNER2.5 ClinicalNER Disease Spanish v1 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la extraccion de menciones de enfermedades en texto clinico en espanol. Lo desarrolla OpenMed, organizacion que mantiene mas de 2.300 modelos abiertos orientados a procesamiento de lenguaje clinico y biomedico. El modelo parte del checkpoint multilingue fastino/gliner2.5-multi-v1 y se ha ajustado sobre el corpus DisTEMIST para la tarea concreta de detectar enfermedades y trastornos con offsets de caracteres exactos.

La relevancia practica del modelo esta en su formato de salida: devuelve para cada mencion el texto, la posicion de inicio y fin en caracteres y una puntuacion de confianza, lo que permite anotar historiales clinicos completos sin necesidad de postprocesar alineaciones. Con 287 millones de parametros y licencia Apache-2.0, puede ejecutarse en CPU, lo que reduce la friccion para desplegarlo en entornos sanitarios con restricciones de infraestructura.

El ajuste fino aporta una mejora sustancial respecto al modelo base: 73,26 de F1 frente a 39,07 antes del entrenamiento en el conjunto de evaluacion, una ganancia de 34,2 puntos. El modelo usa una unica etiqueta, "enfermedad o trastorno", que actua como prompt de extraccion, siguiendo el paradigma GLiNER de NER zero-shot guiado por etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (extractor de entidades guiado por etiquetas, base fastino/gliner2.5-multi-v1) |
| Parametros totales | 287.355.159 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo corre en CPU) |
| Idiomas soportados | espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre GLiNER2, una familia de extractores de entidades que reciben como entrada el texto y una o varias etiquetas en lenguaje natural, y devuelven los spans que corresponden a esas etiquetas. En este caso la etiqueta unica es "enfermedad o trastorno", la misma cadena usada durante el entrenamiento. El checkpoint base es fastino/gliner2.5-multi-v1, multilingue, que OpenMed ha ajustado para el dominio clinico espanol.

El ajuste se realizo sobre el corpus DisTEMIST (bigbio/distemist): 452 documentos para entrenamiento, 148 para seleccion de hiperparametros y 150 documentos reservados para la evaluacion final, con 1.723 menciones de enfermedad anotadas por humanos, incluidas las anidadas. La evaluacion se hizo una sola vez sobre ese conjunto reservado y se excluyo el conjunto de test oficial del shared task, por lo que los resultados no son comparables con la tabla de clasificacion oficial. El modelo usa un umbral por defecto de 0,4.

## Capacidades

- Extraccion de menciones de enfermedades y trastornos en texto clinico en espanol, con offsets de caracteres exactos y puntuacion de confianza por entidad.
- Deteccion de entidades anidadas, segun la evaluacion sobre DisTEMIST.
- Procesamiento de notas clinicas completas: el SDK divide el texto en frases (con `sentence_language="es"`) y devuelve offsets sobre el texto original.
- Reconocimiento de abreviaturas clinicas frecuentes en espanol (HTA, DM2, EPOC, entre otras, segun los ejemplos de la model card).
- Ejecucion en CPU y en GPU mediante configuracion explicita (`OpenMedConfig(device="cuda")`).
- Integracion con la libreria `openmed` (version 3.2 o superior con el extra `gliner2`).
- No soporta tool calling, agentes, vision ni audio: es un modelo de token-classification puro.
- Capacidad multilingue limitada al espanol en este ajuste, aunque el checkpoint base sea multilingue.

## Casos de uso

- Anonimizacion y estructuración de historiales clinicos: extraer todas las menciones de enfermedad de una nota para poblar campos estructurados o alimentar un pipeline de codificacion posterior, aprovechando los offsets exactos que permiten sustituir o marcar cada mencion sin ambiguedad.
- Construccion de cohortes retrospectivas: procesar grandes volumenes de informes en espanol en CPU para identificar pacientes con una enfermedad concreta, usando el umbral de confianza como filtro ajustable de precision/recall.
- Sistemas de alerta clinica: detectar diagnosticos mencionados en notas de ingreso y disparar reglas o avisos, con la ventaja de que el modelo se carga una vez y permanece en cache para procesar lotes de notas en bucle.
- Enriquecimiento de bases de datos de investigacion: anotar corpus clinicos en espanol para estudios epidemiologicos o para entrenar otros modelos, con licencia Apache-2.0 que permite uso comercial y redistribucion.
- Preprocesamiento para codificacion CIE-10 o SNOMED: usar los spans extraidos como entrada a un mapeador a terminologias estandar, reduciendo el ruido de los sistemas de matching sobre texto libre.
- Extraccion de comorbilidades en informes de alta: identificar diabetes, insuficiencia renal, fibrilacion auricular u otras condiciones en el mismo documento, como muestra el ejemplo de la model card.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente y en CPU, el modelo permite procesar datos clinicos sin enviarlos a servicios externos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre DisTEMIST, 150 documentos reservados, 1.723 menciones anotadas, coincidencia exacta de span:

| Modelo | Umbral | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| OpenMed GLiNER2.5 ClinicalNER Disease Spanish v1 | 0,4 | 74,53 | 72,03 | 73,26 |
| fastino/gliner2.5-multi-v1 (antes del ajuste) | 0,7 | 38,14 | 40,05 | 39,07 |

Comparativa interna de los modelos de enfermedad en espanol de OpenMed, mismos documentos de entrenamiento y test:

| Modelo | Parametros | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| OpenMed GLiNER2.5 ClinicalNER Disease Spanish v1 | 287M | 74,53 | 72,03 | 73,26 |
| OpenMed mmBERT ClinicalNER Disease Spanish Base v1 | 308M | 67,11 | 73,07 | 69,96 |

El ajuste de OpenMed anade 34,2 puntos de F1 (intervalo de confianza del 95%: +31,1 a +37,1, bootstrap pareado sobre 142 grupos de documentos de la misma publicacion). A umbral identico de 0,5, las puntuaciones son 73,08 para este modelo y 36,01 antes del ajuste.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 287M de parametros; en fp16 ocupa aproximadamente 0,6 GB y en fp32 alrededor de 1,2 GB, sin contar overhead del runtime. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU; en GPU, cualquier tarjeta con al menos 2 GB de memoria libre es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales, e incluso en CPU.
- Opciones de despliegue: SDK `openmed` (`pip install -U "openmed[gliner2]"`), con soporte de dispositivo CPU o CUDA via `OpenMedConfig`. Otros runtimes no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card indica ejecucion en CPU y cache del modelo entre llamadas, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (DisTEMIST, held-out) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| OpenMed GLiNER2.5 ClinicalNER Disease Spanish v1 | 287M | no disponible | 73,26 (umbral 0,4) | Apache-2.0 | Hugging Face, SDK openmed |
| OpenMed mmBERT ClinicalNER Disease Spanish Base v1 | 308M | no disponible | 69,96 | no disponible | Hugging Face |
| fastino/gliner2.5-multi-v1 | no disponible | no disponible | 39,07 (umbral 0,7) | no disponible | Hugging Face |

La comparativa se limita a los modelos reportados en la model card. No se dispone de datos de otros extractores NER clinicos en espanol para contrastar.

## Limitaciones y advertencias

- Evaluacion no comparable con el leaderboard oficial de DisTEMIST: se uso un conjunto reservado propio y no el test oficial del shared task.
- El modelo solo detecta una categoria ("enfermedad o trastorno"); no extrae medicamentos, procedimientos, sintomas ni otras entidades clinicas.
- Entrenado exclusivamente en espanol; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion de spans: como todo extractor, puede generar menciones espurias o fragmentadas, especialmente con umbrales bajos. El umbral por defecto de 0,4 se eligio en validacion y conviene recalibrarlo por dominio.
- El F1 de 73,26 implica un margen de error apreciable en produccion; para uso clinico real se recomienda revision humana o umbrales conservadores.
- No se documentan sesgos especificos ni la composicion demografica del corpus DisTEMIST en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero no se ofrece garantia alguna sobre el modelo.
- No apto como dispositivo medico ni para decision clinica autonoma sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/GLiNER2.5-ClinicalNER-Disease-Spanish-v1
- Organizacion OpenMed: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete OpenMed en PyPI: https://pypi.org/project/openmed/
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
- Modelo alternativo OpenMed mmBERT: https://huggingface.co/OpenMed/mmBERT-ClinicalNER-Disease-Spanish-Base-v1
- Dataset DisTEMIST: https://huggingface.co/datasets/bigbio/distemist
- Paper GLiNER2 (arxiv:2508.01630): https://arxiv.org/abs/2508.01630
- Paper GLiNER (arxiv:2507.18546): https://arxiv.org/abs/2507.18546
- OpenMed en X: https://x.com/OpenMed_AI
