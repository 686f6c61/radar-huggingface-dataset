# ufca-llms/Gemma-4-E2B-it-praact-pictogram-id-keyword-all

## Resumen

Gemma-4-E2B-it-praact-pictogram-id-keyword-all es un ajuste fino (finetune) del modelo multimodal google/gemma-4-E2B-it, desarrollado por el grupo ufca-llms. El modelo adapta la arquitectura original de Gemma 4 para una tarea muy concreta: predecir el siguiente pictograma ARASAAC (identificador numerico) a partir de una secuencia de pictogramas previos. Es, por tanto, un modelo especializado en comunicacion aumentativa y alternativa (AAC), no un modelo de proposito general.

La adaptacion sustituye el tokenizador de texto original por un vocabulario de pictogramas y inicializa los embeddings de cada pictograma a partir de la media de los embeddings de sus palabras clave ARASAAC (estrategia `keyword-strategy all`). El entrenamiento se realizo durante cuatro epocas en BF16 sobre los splits del kit inicial de Praact, incluyendo los casos `sister/nun`.

Con 2.497.017.667 parametros reales en safetensors y un repositorio de 5,0 GB, el checkpoint se distribuye bajo licencia Apache 2.0. Su relevancia es acotada pero clara: ofrece una linea base reproducible para sistemas de prediccion de pictogramas en entornos de accesibilidad, con metricas publicadas sobre 1.973 ejemplos de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E2B) |
| Parametros totales | 2.497.017.667 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 en el checkpoint) |
| Idiomas soportados | no disponible (la tarea opera sobre IDs de pictogramas ARASAAC, no sobre texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-E2B-it |
| Tamano del repositorio | 5,0 GB |
| Tarea | Prediccion del siguiente pictograma (pictogram-prediction) |
| Vocabulario | IDs ARASAAC, restringido mediante `pictogram_vocabulary.json` |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer multimodal de la familia Gemma 4 en su variante E2B (aproximadamente 2,5 mil millones de parametros). El ajuste fino no modifica la arquitectura base, sino que reemplaza el tokenizador de texto por un vocabulario de pictogramas ARASAAC. Los embeddings de cada pictograma se inicializan como la media de los embeddings de sus palabras clave ARASAAC, usando la estrategia `all` (es decir, todas las palabras clave asociadas a cada pictograma).

El entrenamiento se ejecuto durante cuatro epocas en precision BF16 sobre los splits del kit inicial de Praact, incluyendo explicitamente los casos `sister/nun`. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO posteriores. La innovacion tecnica principal es la sustitucion del espacio de tokens linguisticos por un espacio de IDs de pictogramas, con decodificacion restringida al vocabulario de pictogramas validos.

## Capacidades

- Prediccion del siguiente pictograma ARASAAC a partir de una secuencia de IDs de pictogramas separados por espacios.
- Puntuacion y ranking de candidatos (top-k) sobre un vocabulario de pictogramas restringido.
- Procesamiento de entrada multimodal heredado del modelo base (pipeline image-text-to-text), aunque la tarea entrenada es la prediccion de pictogramas.
- Generacion restringida al vocabulario de pictogramas definido en `pictogram_vocabulary.json`.
- Soporte de inferencia en CPU y GPU mediante el CLI de Praact (`praact_pictogram_prediction.cli score`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingue en la informacion disponible.

## Casos de uso

- Prediccion de pictogramas en tableros AAC: dado un historial de pictogramas seleccionados por un usuario, el modelo sugiere el siguiente pictograma mas probable, acelerando la comunicacion en entornos de accesibilidad.
- Autocompletado en aplicaciones de comunicacion aumentativa: integrado en una app AAC, el modelo ofrece las 10 mejores sugerencias (top-k=10) para que el usuario elija, reduciendo el numero de pulsaciones necesarias.
- Investigacion en procesamiento de lenguajes de pictogramas: sirve como linea base reproducible con metricas publicadas (Hit@1 a Hit@25, MRR@25) para comparar nuevas estrategias de embedding o de vocabulario.
- Evaluacion de estrategias de inicializacion de embeddings: al usar `keyword-strategy all`, permite comparar frente a otras variantes de inicializacion en la misma tarea y splits.
- Sistemas de apoyo a la lectoescritura con pictogramas: el modelo puede asistir en la construccion de secuencias de pictogramas en materiales educativos o terapias de lenguaje.
- Despliegue en entornos con recursos limitados: con 2,5 mil millones de parametros y soporte de CPU, puede ejecutarse en estaciones de trabajo sin GPU dedicada para prototipos o pruebas.

## Benchmarks y rendimiento

Evaluacion sobre 1.973 ejemplos de test de prediccion del siguiente pictograma etiquetado:

| Metrica | Valor |
|---|---:|
| Hit@1 | 10,29 % |
| Hit@3 | 15,71 % |
| Hit@5 | 19,01 % |
| Hit@10 | 25,24 % |
| Hit@25 | 33,45 % |
| MRR@25 | 0,1482 |

En el ejemplo 766, el objetivo (`sister`, ID ARASAAC 2422) quedo en la posicion 9 del ranking.

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 5 GB solo para pesos (2,5 mil millones de parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda al menos 8-10 GB para GPU.
- En cuantizacion de 8 bits, los pesos ocuparian alrededor de 2,5 GB; en 4 bits, alrededor de 1,25 GB (estimaciones teoricas, no verificadas en la informacion disponible).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); para mayor throughput, A100 o H100.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM en BF16, y con menos en cuantizacion.
- Opciones de despliegue: el CLI propio de Praact (`praact_pictogram_prediction.cli score`); al ser un modelo de transformers, es compatible con librerias estandar de inferencia (vLLM, TGI, llama.cpp) aunque la restriccion de vocabulario de pictogramas requiere el pipeline de Praact.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Inferencia en CPU: soportada explicitamente (`--device cpu`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-praact-pictogram-id-keyword-all | 2.497.017.667 | no disponible | Prediccion de pictogramas ARASAAC | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Multimodal general (image-text-to-text) | no disponible | Hugging Face |
| Otros finetunes de pictogramas de ufca-llms | no disponible | no disponible | Prediccion de pictogramas | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice IDs de pictogramas ARASAAC; no es util para generacion de texto libre ni tareas generales.
- Rendimiento modesto: Hit@1 del 10,29 % y MRR@25 de 0,1482 indican que la prediccion exacta es dificil; debe usarse como sugerencia, no como sustitucion de la eleccion del usuario.
- Sesgos: no documentados en la informacion disponible; al entrenarse sobre los splits de Praact, puede heredar sesgos de ese dataset (posibles desequilibrios en la frecuencia de pictogramas).
- Riesgo de alucinacion: la decodificacion esta restringida al vocabulario de pictogramas, lo que elimina IDs invalidos, pero el ranking puede favorecer pictogramas frecuentes en el dataset.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni los idiomas soportados; la tarea opera sobre IDs, no sobre texto en lenguaje natural.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base google/gemma-4-E2B-it y de los datos ARASAAC para produccion.
- Requiere el pipeline de Praact y el fichero `pictogram_vocabulary.json` para la restriccion de vocabulario; no es un modelo plug-and-play con transformers estandar.
- Fecha de creacion del repositorio: 2026-12-09; con 0 descargas y 0 likes, no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufca-llms/Gemma-4-E2B-it-praact-pictogram-id-keyword-all
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio Praact: https://github.com/ufca-llms/praact-v2/tree/codex-pictogram-prediction/src/praact_pictogram_prediction
- ARASAAC (pictogramas): no disponible en la informacion proporcionada.
