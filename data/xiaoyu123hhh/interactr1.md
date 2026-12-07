# xiaoyu123hhh/InterActR1

## Resumen

InterActR1 es un modelo multimodal (image-text-to-text) orientado a la comprension de interacciones humanas, es decir, la descripcion, explicacion y prediccion de lo que ocurre entre personas en una imagen. Lo desarrolla el autor xiaoyu123hhh en el contexto del proyecto InterActQA, que incluye un benchmark y un conjunto de datos para evaluar modelos de lenguaje y vision (MLLM) en esta tarea. El modelo se apoya en los backbones Qwen2.5-VL de 3B y 7B parametros.

La relevancia del trabajo reside en su enfoque de entrenamiento: primero un ajuste supervisado sobre cadenas de razonamiento ancladas visualmente y despues un refuerzo con group relative policy optimization (GRPO), con una recompensa compuesta que combina precision de la respuesta, formato, anclaje de entidades e consistencia de la interaccion. Este diseno busca mejorar el razonamiento visual en escenarios sociales, no solo la descripcion literal de la imagen.

En el momento de redactar esta ficha, el repositorio de Hugging Face es un marcador de posicion: los pesos no estan publicados y la licencia no esta definida. Por tanto, los datos tecnicos concretos (tamano exacto, contexto, cuantizaciones, benchmarks) no estan disponibles y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL (backbones de 3B y 7B) |
| Parametros totales | 3B y 7B (segun variante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible (los terminos se publicaran con los pesos) |
| Formato de pesos | no disponible (pesos aun no publicados) |

## Arquitectura y entrenamiento

InterActR1 parte de los modelos Qwen2.5-VL de 3B y 7B, que combinan un codificador visual con un modelo de lenguaje para tareas image-text-to-text. Sobre esa base, el entrenamiento se estructura en dos fases: un ajuste supervisado (SFT) sobre cadenas de pensamiento ancladas visualmente, seguido de un refuerzo con GRPO. La funcion de recompensa agrega cuatro senales: precision de la respuesta, formato de la respuesta, anclaje de entidades (grounding) y consistencia de la interaccion.

El objetivo declarado es cubrir tres subtareas de comprension de interacciones humanas: descripcion, explicacion y prediccion. El repositorio incluye implementacion de referencia para entrenamiento y evaluacion, aunque las instrucciones de reproduccion especificas de cada checkpoint se anadiran con la publicacion de los pesos. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto multimodal a partir de imagen y texto (image-text-to-text).
- Razonamiento visual orientado a interacciones humanas: descripcion de la escena social, explicacion de lo que ocurre y prediccion de la evolucion.
- Cadenas de razonamiento ancladas visualmente (grounded chains of thought).
- Anclaje de entidades: identificacion y vinculacion de personas u objetos relevantes en la imagen.
- Entrenamiento con refuerzo (GRPO) para mejorar consistencia y formato de las respuestas.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- Soporte de tool calling, agentes o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de escenas sociales en vigilancia o seguridad: el modelo puede describir y explicar interacciones entre personas en una imagen, apoyandose en el anclaje de entidades para senalar a los implicados.
- Accesibilidad visual: generar descripciones ricas de interacciones humanas para personas con discapacidad visual, yendo mas alla de la mera enumeracion de objetos.
- Investigacion en ciencias sociales y estudios de comportamiento: anotacion asistida de imagenes con interacciones humanas para construir corpus etiquetados.
- Sistemas de asistencia en entornos colaborativos: interpretar imagenes de reuniones o aulas y predecir la dinamica de la interaccion.
- Evaluacion de modelos multimodales: usar el benchmark InterActQA para medir la capacidad de otros MLLM en comprension de interacciones.
- Formacion y simulacion: generar explicaciones y predicciones sobre situaciones sociales representadas en imagenes para entrenamiento de personal.
- Moderacion de contenido: detectar y describir interacciones potencialmente conflictivas en imagenes subidas por usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona el benchmark InterActQA como parte del proyecto, pero no incluye cifras de rendimiento de los checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; como referencia, un backbone Qwen2.5-VL de 3B suele requerir del orden de 7-8 GB en precision reducida y un 7B alrededor de 15-16 GB, aunque no hay datos oficiales para este modelo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamano de backbone, las variantes de 3B podrian caber en GPUs de consumo con cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterActR1 | 3B / 7B | no disponible | Razonamiento sobre interacciones humanas (SFT + GRPO) | no disponible | Pesos no publicados |
| Qwen2.5-VL | 3B / 7B | no disponible en esta ficha | MLLM generalista | no disponible en esta ficha | Publicado |
| Otros MLLM de 3B-7B | variable | variable | Vision-lenguaje general | variable | Publicados |

La comparativa con alternativas concretas no puede completarse con rigor porque no hay datos de rendimiento ni de licencia del modelo en la informacion disponible.

## Limitaciones y advertencias

- Los pesos no estan publicados: el repositorio es un marcador de posicion y no permite su uso.
- La licencia no esta definida; no se concede permiso de uso comercial ni de otro tipo hasta que se publiquen los terminos.
- El modelo esta entrenado y evaluado principalmente en ingles, lo que limita su uso en castellano sin evaluacion adicional.
- Riesgo de alucinacion inherente a los modelos multimodales y de razonamiento: las explicaciones y predicciones sobre interacciones pueden ser plausibles pero incorrectas.
- Posibles sesgos en la interpretacion de interacciones humanas (genero, edad, etnia, contexto cultural) derivados de los datos de entrenamiento, no documentados en la informacion disponible.
- No hay datos publicados sobre robustez, contexto maximo ni comportamiento en produccion.
- El uso en vigilancia o moderacion requiere supervision humana por el riesgo de falsos positivos y sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/xiaoyu123hhh/InterActR1
- Dataset InterActQA: https://huggingface.co/datasets/xiaoyu123hhh/InterActQA
- Repositorio GitHub del proyecto: https://github.com/yuyanrui/InterActQA
- Entrenamiento: https://github.com/yuyanrui/InterActQA/tree/main/training
- Evaluacion: https://github.com/yuyanrui/InterActQA/tree/main/evaluation
