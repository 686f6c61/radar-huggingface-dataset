# vivtrea/xlmr-large-uk-persuasion-techniques-pl-translated

## Resumen

`vivtrea/xlmr-large-uk-persuasion-techniques-pl-translated` es un modelo de clasificación de texto multi-etiqueta basado en `FacebookAI/xlm-roberta-large` (559,9 millones de parámetros) afinado para detectar y clasificar 25 técnicas de persuasión en frases parlamentarias en ucraniano. Lo desarrollan Andrii Hovorov, Iryna Svyrydenko y Roman Pempus en el marco del proyecto de curso "Detecting and Classifying Persuasion Techniques in Ukrainian Parliamentary Texts" (UCU NLP 2026), como adaptación al ucraniano de la Subtarea 2 del shared task SlavicNLP 2025.

El modelo resuelve un problema concreto de análisis político-computacional: etiquetar automáticamente fragmentos de discurso parlamentario según una taxonomía de 25 técnicas agrupadas en seis categorías (ataque a la reputación, justificación, distracción, simplificación, llamada a la acción y redacción manipuladora). Se entrenó sobre 2.236 frases parlamentarias polacas con etiquetas humanas traducidas automáticamente al ucraniano con el LLM Lapa en cuantización de 4 bits, y se presenta como el mejor clasificador de técnicas del proyecto en los tres conjuntos de test evaluados.

Su relevancia radica en que documenta de forma transparente el rendimiento real de un clasificador de propaganda en un idioma de recursos medios, incluyendo las métricas modestas y las limitaciones conocidas, lo que lo convierte en una referencia útil para quienes trabajan en detección de desinformación y retórica política en lenguas eslavas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 559.916.057 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens del modelo base; entrenamiento y uso recomendado con `max_length=256` |
| Tipos de cuantizacion | No disponible (el repo publica pesos safetensors en fp32; admite cuantización estándar post-entrenamiento) |
| Idiomas soportados | Ucraniano (`uk`); el modelo base XLM-RoBERTa es multilingüe (100 idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño del repo: 2,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-large`, un encoder transformer de 24 capas y 559,9 millones de parámetros, y le añade una cabeza de clasificación con 25 salidas independientes activadas por sigmoide (una por técnica). Se entrenó con longitud máxima de 256 tokens, learning rate de 1,5e-5, batch size de 8 con acumulación de gradiente de 2, durante 8 épocas en fp32 sobre una GPU T4 de Kaggle.

Los datos provienen de `data/PL/train.csv` del repositorio SlavicNLP/SlavicPersuasionTechniques (Piskorski et al., LREC 2026): 2.809 fragmentos parlamentarios polacos con etiquetas humanas, traducidos al ucraniano con `lapa-llm/lapa-v0.1.3-instruct` en 4 bits. Se utilizó una submuestra estratificada de 2.236 filas (semilla 42), dividida 90/10 en 2.012 filas de entrenamiento y 224 de validación. Solo alrededor del 4 % de los pares frase-técnica son positivos, con frecuencias muy desiguales: desde Loaded Language y Repetition (las más frecuentes) hasta Whataboutism y Causal Oversimplification (apenas unos ejemplos).

La innovación técnica principal es el tratamiento del fuerte desbalance: se empleó entropía cruzada binaria ponderada, asignando a los positivos de cada técnica un peso de raíz cuadrada de (n_neg / n_pos), recortado al intervalo [1, 10]. Con BCE sin ponderar, los modelos aprendían a predecir ninguna técnica. La mejor época se seleccionó por micro F1 de validación con umbral 0,3 (época 7, micro F1 de validación 0,276).

## Capacidades

- Clasificación multi-etiqueta de 25 técnicas de persuasión en frases en ucraniano, con una probabilidad independiente por técnica (sigmoide).
- Taxonomía estructurada en seis grupos: Attack on Reputation (`Name_Calling-Labeling`, `Guilt_by_Association`, `Doubt`, `Appeal_to_Hypocrisy`, `Questioning_the_Reputation`), Justification (`Flag_Waving`, `Appeal_to_Authority`, `Appeal_to_Popularity`, `Appeal_to_Fear-Prejudice`, `Appeal_to_Values`), Distraction (`Straw_Man`, `Whataboutism`, `Red_Herring`, `Appeal_to_Pity`), Simplification (`Causal_Oversimplification`, `False_Dilemma-No_Choice`, `Consequential_Oversimplification`, `False_Equivalence`), Call (`Slogans`, `Conversation_Killer`, `Appeal_to_Time`) y Manipulative Wording (`Loaded_Language`, `Obfuscation-Vagueness-Confusion`, `Exaggeration-Minimisation`, `Repetition`).
- Funciona también como detector binario de presencia de al menos una técnica (F1 de 0,771 en el test polaco traducido con umbral 0,3).
- Umbral configurable: el modelo expone `config.label_thresholds` con umbrales por técnica, aunque el autor recomienda un umbral único de 0,3.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Análisis de discurso parlamentario: procesar transcripciones de sesiones (por ejemplo, ParlaMint-UA) frase a frase para cuantificar la presencia de técnicas persuasivas por orador, partido o debate, usando el modo detector binario (F1 0,771) cuando solo interesa si hay manipulación.
- Monitorización de propaganda en medios: filtrar artículos o declaraciones políticas en ucraniano y marcar fragmentos con técnicas como Loaded Language o Appeal to Fear-Prejudice para revisión humana posterior.
- Investigación en ciencias políticas y comunicación: construir series temporales de uso de técnicas retóricas en corpus parlamentarios, aprovechando las etiquetas por grupo (micro F1 de grupo de 0,451 en el test polaco traducido).
- Moderación de contenido y fact-checking asistido: priorizar fragmentos sospechosos en colas de revisión editorial, con umbral elevado para reducir falsos positivos.
- Etiquetado asistido para anotadores humanos: pre-anotar corpus en ucraniano con las técnicas más frecuentes (Loaded Language, Repetition) para acelerar la anotación manual, que es costosa y con baja concordancia entre anotadores.
- Análisis comparado polaco-ucraniano: al estar entrenado sobre datos polacos traducidos, permite estudiar la transferencia de taxonomías de persuasión entre lenguas eslavas y comparar resultados con el modelo original en polaco.
- Pipeline de seguimiento electoral: integrar el clasificador en un sistema que procese declaraciones de candidatos en tiempo casi real y genere alertas por uso creciente de técnicas de simplificación o llamada a la acción.

## Benchmarks y rendimiento

Test polaco (460 frases con etiquetas humanas, traducidas al ucraniano con Lapa; aparecen las 25 técnicas):

| Umbrales | Micro F1 | Macro F1 | Micro P | Micro R | Group micro F1 | Group macro F1 | Como detector, F1 |
|---|---|---|---|---|---|---|---|
| 0,3 para todas | 0,258 | 0,200 | 0,176 | 0,484 | 0,451 | 0,365 | 0,771 |
| Ajustados por técnica | 0,227 | 0,175 | 0,161 | 0,383 | 0,441 | 0,363 | 0,766 |

Mismo modelo con umbral 0,3 en los tres conjuntos de test (macro F1 calculado sobre las técnicas presentes en cada conjunto):

| Conjunto de test | Micro F1 | Macro F1 | Group micro F1 |
|---|---|---|---|
| Test polaco traducido (460) | 0,258 | 0,200 | 0,451 |
| ParlaMint-UA gold, adjudicado por 2 anotadores (150; aparecen 16 técnicas) | 0,189 | 0,156 | 0,346 |
| Corpus de persuasión UA, documentos reservados (345; aparecen 23 técnicas) | 0,146 | 0,127 | 0,247 |

Referencia del shared task: el baseline XLM-R alcanzó micro / macro F1 de 0,24 / 0,10 en polaco (nivel de párrafo, texto original), y los mejores sistemas polacos, 0,42 / 0,32.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,2 GB en fp32 (559,9 M de parámetros), aproximadamente 1,1 GB en fp16/bf16 y en torno a 0,6 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una T4 (la usada en entrenamiento) o una RTX 3060/4090 son suficientes. En CPU es viable para lotes pequeños, con latencia mayor.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (GTX 1660, RTX 3050 en adelante).
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-embeddings-inference` (etiqueta del repo), endpoints de Hugging Face, y exportación a ONNX o cuantización con `optimum` para CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `vivtrea/xlmr-large-uk-persuasion-techniques-pl-translated` | 559,9 M | 512 (uso a 256) | 25 técnicas de persuasión, ucraniano | Micro F1 0,258 / macro 0,200 (test polaco traducido) | No disponible | Hugging Face, 50 descargas |
| Baseline XLM-R del shared task (SlavicNLP 2025) | Similar (XLM-R) | 512 | Técnicas de persuasión, polaco | Micro F1 0,24 / macro 0,10 (nivel párrafo) | No disponible | Referencia en la documentación del shared task |
| Mejores sistemas polacos del shared task | No disponible | No disponible | Técnicas de persuasión, polaco | Micro F1 0,42 / macro 0,32 | No disponible | Shared task SlavicNLP 2025 |

No se dispone de datos de otros clasificadores de persuasión en ucraniano comparables en la información proporcionada.

## Limitaciones y advertencias

- Sobrepredice: genera unas 2,2 técnicas por frase con umbral 0,3, frente a 0,8 en las etiquetas gold. Para obtener etiquetas más precisas hay que subir el umbral.
- Las técnicas raras casi nunca se reconocen: F1 cercano a 0 para Whataboutism, Causal Oversimplification, Consequential Oversimplification, False Equivalence y Guilt by Association.
- Entrenado sobre texto traducido: el rendimiento cae en habla ucraniana real (micro F1 de 0,189 en ParlaMint-UA gold y 0,146 en el corpus UA reservado). La concordancia humana en técnicas es de por sí baja (micro F1 de 0,48 entre los dos anotadores del proyecto).
- Opera a nivel de frase sin contexto: no modela el discurso circundante, lo que limita la detección de técnicas que dependen del hilo argumental.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- El modelo base XLM-RoBERTa puede heredar sesgos de sus datos de preentrenamiento; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí hay riesgo de falsos positivos y negativos en la clasificación, especialmente en las técnicas infrarrepresentadas.
- El conjunto de validación es muy pequeño (224 filas), por lo que los umbrales por técnica almacenados en `config.label_thresholds` son poco fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivtrea/xlmr-large-uk-persuasion-techniques-pl-translated
- Código del proyecto: https://github.com/vivtrea/2026_NLP_Course_Project_Detecting_Persuasion_UKRParlTexts (notebook `classification/classification_pl_translated_2236.ipynb`)
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/vivtrea/persuasion-detection-uk (clasificador A)
- Repositorio del shared task: https://github.com/SlavicNLP/SlavicPersuasionTechniques (Piskorski et al., LREC 2026)
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo de traducción usado: `lapa-llm/lapa-v0.1.3-instruct`
