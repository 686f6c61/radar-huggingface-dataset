# ufca-llms/Qwen2.5-3B-Instruct-praact-pictogram-id-keyword-all

## Resumen

Qwen2.5-3B-Instruct-praact-pictogram-id-keyword-all es un ajuste fino del modelo Qwen2.5-3B-Instruct de Alibaba Qwen, publicado por el grupo ufca-llms. El modelo se ha reentrenado para una tarea muy concreta: predecir el siguiente pictograma ARASAAC (identificado por su ID numerico) a partir de una secuencia de pictogramas previos. Forma parte del pipeline Praact, orientado a la comunicacion aumentativa y alternativa (CAA/AAC).

La adaptacion sustituye el tokenizador original de texto por un vocabulario de pictogramas y inicializa los embeddings de cada pictograma como la media de los embeddings de sus palabras clave ARASAAC (estrategia `--keyword-strategy all`). El entrenamiento se realizo durante cuatro epocas en BF16 sobre los splits del kit de inicio de Praact, incluyendo los casos `sister/nun`.

Es relevante porque demuestra una aplicacion practica de un LLM de 3.000 millones de parametros a un dominio especializado y de bajo recurso como la prediccion de pictogramas para usuarios de CAA, con un vocabulario cerrado y restricciones de decodificacion sobre el vocabulario de pictogramas. El checkpoint tiene 2.802.907.136 parametros y un tamano de repositorio de 5,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino del base Qwen2.5-3B-Instruct |
| Parametros totales | 2.802.907.136 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el checkpoint se distribuye en BF16) |
| Idiomas soportados | no disponible; la tarea opera sobre IDs de pictogramas ARASAAC, no sobre texto libre |
| Licencia | qwen-research (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,6 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tarea | Prediccion del siguiente pictograma ARASAAC (clasificacion sobre vocabulario cerrado) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2 (transformer decoder-only denso de 3.000 millones de parametros) y conserva la estructura del Qwen2.5-3B-Instruct. La innovacion principal esta en la interfaz de entrada y salida: el tokenizador original se reemplaza por uno que opera sobre IDs de pictogramas, y los embeddings de pictogramas se inicializan como la media de los embeddings de sus palabras clave ARASAAC (estrategia `--keyword-strategy all`). De este modo se aprovecha el conocimiento del modelo base sobre el significado de las palabras asociadas a cada pictograma.

El entrenamiento consistio en cuatro epocas en BF16 sobre los splits del kit de inicio de Praact, incluyendo los casos `sister/nun`. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO especificas para este ajuste. La inferencia se realiza mediante un scorer del pipeline Praact que restringe las predicciones al vocabulario definido en `pictogram_vocabulary.json`, lo que convierte la generacion en una clasificacion sobre un conjunto cerrado de pictogramas.

## Capacidades

- Prediccion del siguiente pictograma ARASAAC a partir de una secuencia de IDs de pictogramas separados por espacios.
- Clasificacion sobre un vocabulario cerrado de pictogramas, con decodificacion restringida mediante `pictogram_vocabulary.json`.
- Puntuacion de candidatos con top-k configurable (por ejemplo, `--top-k 10`).
- Integracion en el pipeline Praact mediante el modulo `praact_pictogram_prediction.cli score`.
- Ejecucion en CPU o GPU segun el parametro `--device`.
- No se documentan en la informacion proporcionada capacidades de generacion de texto libre, codigo, matematicas, vision, tool calling, agentes, modo thinking ni audio para este checkpoint.

## Casos de uso

- Prediccion de siguiente pictograma en tableros de CAA: dado un historial de pictogramas seleccionados por un usuario, el modelo puntua y ordena los candidatos mas probables para acelerar la comunicacion.
- Autocompletado en interfaces de comunicacion aumentativa: el scorer devuelve un top-k de pictogramas que la interfaz puede mostrar como sugerencias, reduciendo el numero de pulsaciones necesarias.
- Investigacion en modelado de secuencias de pictogramas: el checkpoint sirve como linea base reproducible para experimentos de prediccion sobre el corpus Praact.
- Evaluacion comparativa de estrategias de inicializacion de embeddings: la variante `keyword-all` permite contrastar con otras estrategias de inicializacion sobre el mismo pipeline.
- Prototipado de sistemas de ayuda a la escritura con pictogramas: el modelo puede integrarse en herramientas que traduzcan secuencias de pictogramas en sugerencias contextualizadas.
- Docencia y experimentacion con ajuste fino de LLMs en dominios de bajo recurso: el checkpoint ejemplifica como adaptar un modelo de 3B a un vocabulario cerrado y especializado.
- Despliegue local en entornos con recursos limitados: al ser un modelo de 3B en BF16, puede ejecutarse en CPU o en GPUs de gama consumer para pruebas y demos.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test etiquetado de prediccion del siguiente pictograma, con 1.973 ejemplos evaluables. La metrica principal reportada es MRR@25 = 0,1726.

| Metrica | Resultado |
|---|---:|
| Hit@1 | 11,96% |
| Hit@3 | 19,72% |
| Hit@5 | 23,26% |
| Hit@10 | 28,43% |
| Hit@25 | 36,64% |
| MRR@25 | 0,1726 |

En el ejemplo 766, el pictograma objetivo (`sister`, ID ARASAAC 2422) quedo en la posicion 2 del ranking. No se han publicado en la informacion disponible resultados comparativos con otros modelos en esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 5,6 GB de pesos mas overhead de activaciones y cache; se recomienda al menos 8-10 GB de VRAM para comodidad en GPU.
- En cuantizacion de 8 bits, la huella de pesos baja aproximadamente a 2,8-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones a partir del numero de parametros, no verificadas en la informacion proporcionada).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti/4060 Ti en adelante); A100, H100 o L40S para despliegues con mayor concurrencia.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM en BF16, y en GPUs de 4-6 GB con cuantizacion.
- Ejecucion en CPU: soportada explicitamente por el CLI (`--device cpu`), adecuada para pruebas y demos con baja concurrencia.
- Opciones de despliegue: el pipeline Praact (`praact_pictogram_prediction.cli score`); al ser un checkpoint de `transformers` con pesos safetensors, es compatible con las herramientas habituales de la libreria. No se documentan en la informacion proporcionada integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de modelos comparables en esta tarea especifica dentro de la informacion proporcionada. A continuacion se compara con el modelo base y con la variante de referencia del pipeline, cuando los datos estan disponibles.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct-praact-pictogram-id-keyword-all | 2.802.907.136 | no disponible | Prediccion de pictogramas ARASAAC | qwen-research | Hugging Face (ufca-llms) |
| Qwen/Qwen2.5-3B-Instruct | 3B (aprox.) | no disponible en la informacion proporcionada | Generacion de texto general | qwen-research | Hugging Face (Qwen) |
| Otras variantes Praact | no disponible | no disponible | Prediccion de pictogramas | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en predecir IDs de pictogramas ARASAAC; no debe esperarse de el generacion de texto libre ni capacidades generales del Qwen2.5-3B-Instruct original.
- El rendimiento es modesto: Hit@1 del 11,96% y MRR@25 de 0,1726 sobre 1.973 ejemplos; en produccion debe combinarse con otras senales o presentarse como sugerencias top-k, no como decision unica.
- La licencia `qwen-research` (etiquetada como `other` en Hugging Face) impone restricciones; conviene revisar el fichero LICENSE antes de cualquier uso comercial.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web, puede heredar sesgos presentes en las representaciones de las palabras clave ARASAAC.
- La cobertura linguistica y cultural de los pictogramas ARASAAC y de sus palabras clave puede limitar la calidad de las predicciones en contextos no representados en el corpus de entrenamiento.
- El vocabulario de salida esta restringido a `pictogram_vocabulary.json`; cualquier pictograma fuera de ese vocabulario no podra predecirse.
- No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset, lo que dificulta evaluar la robustez fuera de los splits de Praact.
- El checkpoint es reciente (creado en diciembre de 2026) y cuenta con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufca-llms/Qwen2.5-3B-Instruct-praact-pictogram-id-keyword-all
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Pipeline Praact (repositorio): https://github.com/ufca-llms/praact-v2/tree/codex-pictogram-prediction/src/praact_pictogram_prediction
- ARASAAC (pictogramas): no se proporciona enlace en la informacion disponible
