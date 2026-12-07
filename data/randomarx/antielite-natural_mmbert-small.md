# RandomArx/antielite-natural_mmbert-small

## Resumen

RandomArx/antielite-natural_mmbert-small es un clasificador de texto afinado para detectar "antielitismo" (antielite), una dimension concreta del discurso populista, en publicaciones de redes sociales. Lo desarrolla el usuario RandomArx y parte del modelo base jhu-clsp/mmBERT-small, un transformer encoder multilingüe de pequeno tamano. El modelo se distribuye como un repositorio con multiples subcarpetas, cada una correspondiente a un experimento de fine-tuning distinto (conjunto de entrenamiento y semilla).

La relevancia del modelo es metodologica: implementa un esquema de "matched budget" en el que todos los conjuntos de entrenamiento tienen el mismo numero total de publicaciones (fijado por el idioma con menos posts) y cada idioma conserva su proporcion natural de ejemplos positivos. Esto permite comparar de forma justa el rendimiento entre idiomas y entre configuraciones sin que el desequilibrio en el volumen de datos por idioma contamine los resultados. El conjunto de prueba es siempre el conjunto de test completo.

La tarea es clasificacion binaria de secuencias: la etiqueta 1 corresponde a antielite. No se dispone de informacion sobre el numero de parametros exacto, la licencia ni los idiomas cubiertos en la informacion proporcionada, mas alla de que el entrenamiento involucra 25 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT multilingue, base jhu-clsp/mmBERT-small) |
| Parametros totales | no disponible (modelo base "small", cifra exacta no indicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el entrenamiento cubre 25 idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato estandar de transformers; no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de jhu-clsp/mmBERT-small, un encoder transformer multilingue de tipo BERT de tamano reducido, adaptado como clasificador de secuencias mediante una cabeza de clasificacion binaria. La innovacion principal no esta en la arquitectura sino en el diseno experimental del entrenamiento: el esquema matched-budget iguala el numero total de publicaciones en cada conjunto de entrenamiento al del idioma con menos posts, y cada idioma mantiene su cuota natural de ejemplos positivos, simulando un muestreo aleatorio de ese tamano etiquetado en ese idioma.

El repositorio contiene multiples subcarpetas con el patron `<training set>_s<seed>/`, donde el conjunto de entrenamiento es `all` (los 25 idiomas) o un idioma concreto (por ejemplo, `english`), y la semilla varia entre 42 y 46. Cada subcarpeta incluye su propio README con la tasa de aprendizaje y los detalles del run. El entrenamiento y el early stopping usan unicamente las muestras igualadas, mientras que la evaluacion se realiza sobre el conjunto de test completo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador).

## Capacidades

- Clasificacion binaria de texto: distingue contenido antielite (etiqueta 1) del resto (etiqueta 0).
- Deteccion de una dimension especifica del discurso populista en publicaciones de redes sociales.
- Multilingue en entrenamiento: cubre 25 idiomas, con runs especificos por idioma y un run agregado (`all`).
- Evaluacion reproducible: cinco semillas por configuracion (42-46) para medir varianza.
- Integracion sencilla con transformers mediante `AutoModelForSequenceClassification` y subcarpetas.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Monitorizacion de discurso politico en redes sociales: el clasificador etiqueta publicaciones como antielite o no antielite, lo que permite cuantificar la presencia de esta dimension populista en corpus de plataformas sociales a lo largo del tiempo.
- Investigacion comparada entre idiomas: gracias al diseno matched-budget y a los runs por idioma, se puede analizar si el modelo detecta antielitismo de forma consistente en distintos idiomas con volumenes de datos equiparables.
- Moderacion de comunidades: un pipeline puede usar el modelo como filtro de primera pasada para marcar contenido potencialmente polarizante y derivarlo a revision humana.
- Analisis de campanas electorales: procesar grandes volumenes de mensajes de candidatos y simpatizantes para medir la retorica contra las elites en distintos periodos.
- Estudios academicos de comunicacion: replicar o comparar resultados entre semillas y configuraciones de entrenamiento, aprovechando que el repositorio incluye cinco semillas por run.
- Construccion de datasets etiquetados: usar las predicciones como preetiquetado para anotacion humana posterior en nuevos corpus, reduciendo el coste de etiquetado manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un modelo "small" de tipo BERT, es previsible que quepa en GPU de consumo con pocos GB, pero no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente si, dado el tamano reducido del modelo base, aunque no se confirma.
- Opciones de despliegue: transformers (carga directa con `AutoModelForSequenceClassification` y `subfolder`); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomArx/antielite-natural_mmbert-small | no disponible (base small) | no disponible | Clasificacion antielite | no disponible | Hugging Face |
| jhu-clsp/mmBERT-small (modelo base) | no disponible (small) | no disponible | Encoder multilingue general | no disponible | Hugging Face |
| Clasificadores BERT multilingues genericos | variable | variable | Clasificacion de texto | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un clasificador binario de una dimension concreta (antielite); no genera texto ni razona, por lo que no debe emplearse fuera de su tarea.
- Riesgo de falsos positivos y negativos: la definicion operativa de "antielite" depende del etiquetado del dataset de entrenamiento, que no se documenta en detalle.
- El desequilibrio de datos entre idiomas puede afectar al rendimiento en idiomas con pocos ejemplos, aunque el esquema matched-budget mitiga parcialmente el problema.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- No se documentan sesgos conocidos, pero al entrenarse sobre discurso politico en redes sociales es probable que herede sesgos del corpus y de las anotaciones.
- El repositorio contiene multiples subcarpetas; es imprescindible indicar el `subfolder` correcto al cargar el modelo, o se producira un error.
- No hay informacion sobre la longitud maxima de secuencia soportada, lo que puede afectar a publicaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/antielite-natural_mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
