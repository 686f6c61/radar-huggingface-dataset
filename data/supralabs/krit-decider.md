# SupraLabs/Krit-Decider

## Resumen

Krit-Decider (denominado Krit-150M en la model card) es un modelo de decision de primera generacion de SupraLabs, presentado como un "system-one decision model". Su tarea principal es puntuar un conjunto de respuestas candidatas para un estado y una pregunta dados, devolviendo una puntuacion por opcion; la opcion con mayor puntuacion es la prediccion. Es un modelo de clasificacion multiple-choice y token-classification, no un generador de texto libre.

Se construye sobre el backbone SupraLabs/Supra2.5-Ultra-Base (familia Qwen3) al que se anade una cabeza de decision Clef. Segun los metadatos del Hub, los pesos suman 173.444.864 parametros, mientras que la model card indica 175.402.244 parametros para el conjunto backbone mas cabeza. El contexto declarado es de 12.288 tokens, e incluye el estado, las instrucciones y todas las opciones candidatas en una unica pasada.

Su relevancia radica en el enfoque: en lugar de generar respuestas y evaluarlas, puntua directamente todas las opciones disponibles en un solo paso. La model card ejemplifica su uso con una peticion bancaria y una lista de 77 intenciones, donde el modelo devuelve una puntuacion por cada intento. El entrenamiento se realizo con soporte de Unsloth sobre aproximadamente 3,6 millones de muestras, estimadas en unos 150.000 millones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3 con cabeza de decision Clef (arquitectura en `joint_head_config.json`) |
| Parametros totales | 173.444.864 segun metadatos del Hub; 175.402.244 segun la model card (backbone + cabeza Clef) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 12.288 tokens (estado, instrucciones y todas las opciones) |
| Tipos de cuantizacion | No disponible; la model card indica desactivar la carga en 4 bits para inferencia con FastDecisionModel |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` para el backbone, `joint_head.safetensors` para la cabeza de decision) |

## Arquitectura y entrenamiento

El modelo combina un backbone Qwen3 derivado de SupraLabs/Supra2.5-Ultra-Base con una cabeza de decision Clef entrenada especificamente para puntuar opciones candidatas. La inferencia se realiza con un runtime compatible con Clef, como Unsloth con soporte de FastDecisionModel: se carga con `FastDecisionModel.from_pretrained`, se fija `max_seq_length` a 12288 y se desactiva la carga en 4 bits. Al metodo `FastDecisionModel.predict` se le pasan el modelo, el tokenizer, el estado y las preguntas; cada pregunta se define con un nombre, un tipo (`choice`), instrucciones y un mapeo de IDs unicos a etiquetas de texto en `criteria`. El ID devuelto se traduce de vuelta a la etiqueta correspondiente.

El entrenamiento utilizo aproximadamente 3,6 millones de muestras, estimadas en unos 150.000 millones de tokens, con ayuda de Unsloth. No se detalla la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion de referencia se ejecuto con backbone en BF16 y cabeza en FP32 sobre CUDA. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Puntuacion de opciones candidatas en tareas de clasificacion multiple-choice: devuelve una puntuacion por cada opcion y selecciona la de mayor valor.
- Clasificacion de intenciones en dominios con muchas etiquetas: la model card cita un caso de 77 intenciones en banca.
- Clasificacion de emociones con etiquetas como sadness, joy, love, anger, fear o surprise.
- Clasificacion de toxicidad con dos opciones (Kind / Rude).
- Resolucion de tareas de razonamiento logico presentadas como conjuntos de opciones (evaluado sobre logi_glue).
- Aritmetica presentada como seleccion entre opciones (evaluado sobre ArithMark 3.0).
- Procesamiento de estado, instrucciones y todas las opciones en un contexto de 12.288 tokens en una sola pasada.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision, audio ni generacion de texto libre.

## Casos de uso

- Enrutamiento de intenciones en atencion al cliente: dado un mensaje del usuario y un catalogo de intenciones (por ejemplo, 77 en banca), el modelo puntua cada intencion y la de mayor puntuacion determina el flujo a seguir. Es adecuado porque gestiona listas amplias de etiquetas dentro de un unico contexto de 12.288 tokens.
- Clasificacion de emociones en textos cortos: se pasa el texto como estado y las etiquetas emocionales como criterios; el modelo devuelve la etiqueta mas probable. Util para moderacion o analisis de opinion con un unico modelo de ~173 M de parametros.
- Moderacion de contenido basica: con dos opciones (Kind / Rude), el modelo puntua cada entrada para decidir si requiere revision. La model card advierte de su comportamiento sesgado hacia Rude en el split de validacion de toxi-text-3M.
- Seleccion entre respuestas en sistemas de preguntas y respuestas: el modelo puede puntuar respuestas candidatas generadas por otro sistema y elegir la mejor, actuando como reranker en un pipeline de dos etapas.
- Evaluacion de razonamiento logico en pipelines de investigacion: logi_glue presenta cada problema con opciones; el modelo permite obtener una linea base de seleccion multiple sin generacion autoregresiva.
- Clasificacion en dominios con etiquetas definidas por el usuario: cualquier tarea de seleccion entre opciones (categorias de soporte, tipos de documento, niveles de prioridad) puede formularse con el esquema `instructions` + `criteria` sin reentrenamiento, mientras el numero de opciones quepa en 12.288 tokens.
- Aritmetica de opcion multiple en entornos educativos: ArithMark 3.0 se presenta como seleccion entre opciones; el modelo ofrece un punto de partida para evaluar seleccion aritmetica, aunque su rendimiento es cercano al azar.

## Benchmarks y rendimiento

Datos publicados en la model card (cada ejemplo cuenta una vez; la exactitud es la fraccion de opciones de mayor puntuacion que coinciden con la respuesta de referencia):

| Benchmark | Split | Ejemplos | Exactitud | Azar esperado |
|---|---|---:|---:|---:|
| dair-ai/emotion | Validacion | 2.000 | 39,45 % | 16,67 % |
| PolyAI/banking77 | Test, 77 etiquetas | 3.080 | 57,37 % | 1,30 % |
| logicreasoning/logi_glue | Test, 24 subconjuntos | 98.429 | 38,18 % | 34,45 % |
| ArithMark 3.0 | Train (unico split disponible) | 1.000 | 27,70 % | 25,00 % |
| FredZhang7/toxi-text-3M | Validacion en ingles | 6.792 | 39,63 % | 50,00 % |

Notas de la model card sobre el benchmark de logica: la media con igual peso por subconjunto fue del 39,55 % frente al 32,87 % del azar. Seis subconjuntos carecian de opciones utilizables; para ellos se uso como lista compartida de candidatos el conjunto de respuestas de referencia distintas del split, lo que hace el resultado dependiente de las etiquetas y altera la tarea original. Los 18 subconjuntos con opciones proporcionadas obtuvieron un 49,24 % sobre 66.721 ejemplos, frente a un 46,14 % del azar. En toxicidad, el modelo predijo Rude en 6.262 de los 6.792 ejemplos; predecir siempre Kind obtendria un 66,14 % en ese split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 173.444.864 parametros, una carga en BF16 rondaria los 347 MB solo en pesos, a lo que hay que sumar la cabeza de decision (la evaluacion de referencia uso cabeza en FP32) y las activaciones para un contexto de hasta 12.288 tokens.
- La model card indica desactivar la carga en 4 bits al usar FastDecisionModel; no se recomienda cuantizar a 4 bits para este flujo aunque Unsloth lo soporte.
- GPU recomendadas: no disponible. La evaluacion de referencia se realizo en CUDA con backbone BF16 y cabeza FP32; con este tamano el modelo deberia caber en GPU de consumo actuales (por ejemplo, RTX 4090) siempre que la longitud de secuencia se ajuste al contexto requerido.
- Opciones de despliegue: runtime compatible con Clef, como Unsloth con soporte de FastDecisionModel (`FastDecisionModel.from_pretrained`, `predict`). El loader estandar de Transformers lee el backbone Qwen3 desde `model.safetensors`, pero la puntuacion de decisiones requiere ademas `joint_head.safetensors` y `joint_head_config.json`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la informacion proporcionada, por lo que la comparativa no esta disponible. Como referencia interna, el propio modelo consigna sus resultados frente al azar esperado en cada benchmark (ver la seccion de benchmarks), que es la unica linea base documentada por el autor.

## Limitaciones y advertencias

- Riesgo de alucinacion no aplicable en el sentido habitual: el modelo no genera texto libre, sino que puntua opciones candidatas predefinidas. La exactitud depende de que la respuesta correcta este en la lista de opciones.
- Sesgo de prediccion en toxicidad: predijo Rude en 6.262 de 6.792 ejemplos (92,2 %), muy por debajo del 66,14 % que obtendria predecir siempre Kind. No debe usarse en produccion para moderation sin recalibracion.
- Rendimiento debil en aritmetica: 27,70 % frente a un 25,00 % de azar en ArithMark 3.0.
- Rendimiento debil en logica: 38,18 % frente a 34,45 % de azar en logi_glue; en seis subconjuntos la evaluacion cambio la tarea original al construir listas compartidas de candidatos.
- Solo ingles: los tags y la model card declaran `language: en`. No hay soporte multilingue documentado.
- Limite de contexto de 12.288 tokens que debe cubrir estado, instrucciones y todas las opciones; catalogos muy grandes de etiquetas pueden agotar la ventana.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia. No se documentan restricciones adicionales.
- Inferencia: requiere el runtime Clef/FastDecisionModel para puntuar decisiones; el loader estandar de Transformers solo carga el backbone. La carga en 4 bits debe desactivarse.
- Riesgo de sobreajuste a los dominios de entrenamiento: las tareas disponibles se centran en clasificacion de emociones, intenciones bancarias, logica, aritmetica y toxicidad, y no hay evidencia de generalizacion a otros dominios con muchas etiquetas.
- Codigo de ejemplo: la model card no incluye snippet de inferencia completo; los parametros pasados a `FastDecisionModel.predict` (modelo, tokenizer, estado, preguntas) estan descritos en texto.
- Discrepancia de parametros: 173.444.864 segun metadatos del Hub frente a 175.402.244 segun la model card; conviene verificar con los archivos reales.
- Tamanos y cifras de entrenamiento aproximados: el autor indica "approximately 3.6M samples" y "approximating upto ~150B tokens", sin detallar composicion del dataset ni si hubo RLHF/DPO.

## Enlaces

- Hugging Face: https://huggingface.co/SupraLabs/Krit-Decider
- Modelo base: https://huggingface.co/SupraLabs/Supra2.5-Ultra-Base
- Datasets de evaluacion citados:
  - https://huggingface.co/datasets/dair-ai/emotion
  - https://huggingface.co/datasets/PolyAI/banking77
  - https://huggingface.co/datasets/logicreasoning/logi_glue
  - https://huggingface.co/datasets/FredZhang7/toxi-text-3M
- Paper, blog, repositorio o demo oficiales: no disponibles en la informacion proporcionada.
