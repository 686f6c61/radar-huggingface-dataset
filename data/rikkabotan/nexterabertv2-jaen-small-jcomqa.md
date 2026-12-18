# RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa

## Resumen

NexteraBERTv2-JaEn-small-jcomqa es un modelo encoder de tipo multiple-choice desarrollado por RikkaBotan, un investigador independiente japones. Se trata de un fine-tuning del encoder bilingue NexteraBERTv2-JaEn-small (85,8 millones de parametros) sobre el conjunto de datos JComQA, integrado en el benchmark japones JGLUE, para resolver tareas de comprension del lenguaje con formato de eleccion multiple.

El modelo parte de un encoder preentrenado con arquitectura NexteraBERT v2 (con un mixer denominado BGM2S) y se ajusta con 8.939 ejemplos de entrenamiento durante 2 epocas, alcanzando un 84,45 % de accuracy y un 80,57 de MCC en el split de test. Su relevancia radica en que ofrece una solucion ligera (85,8 M de parametros, repositorio de 0,3 GB) para tareas de seleccion de respuesta en japones e ingles, con soporte para cuantizacion GGUF mediante el proyecto NexteraBERTv2.cpp, lo que facilita su despliegue en entornos con recursos limitados.

La licencia de los pesos es CC BY-SA 4.0, condicionada por el dataset JGLUE (JCommonsenseQA), mientras que el codigo del modelo y el encoder preentrenado son MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERT v2 (transformer encoder con mixer BGM2S) |
| Parametros totales | 85.824.017 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud maxima durante el fine-tuning) |
| Tipos de cuantizacion | GGUF (disponible en repositorio separado NexteraBERTv2-JaEn-small-jcomqa-gguf) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); MIT (codigo del modelo y encoder preentrenado) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en el encoder NexteraBERT v2 en su variante small, una arquitectura de tipo transformer encoder que incorpora un mixer propio denominado BGM2S, con un kernel opcional para CPU incluido en el repositorio (`bgm_kernels.py`). Sobre este encoder preentrenado se anade una cabeza de tarea para clasificacion multiple-choice, gestionada mediante `AutoModelForMultipleChoice` con `trust_remote_code=True`.

El fine-tuning se realizo sobre el dataset JComQA de JGLUE, con 8.939 ejemplos de entrenamiento. La receta emplea una tasa de aprendizaje de 5e-5, 2 epocas, tamano de lote de 32, weight decay de 0,01, optimizador AdamW con beta = (0,9, 0,98), schedule de decaimiento lineal con un 5 % de warm-up, longitud maxima de 64 tokens y semilla 19. La seleccion del modelo se baso en la mejor puntuacion media de validacion, conservando la ultima epoca. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo encoder de clasificacion.

## Capacidades

- Clasificacion multiple-choice en japones e ingles: el modelo puntua opciones candidatas para una pregunta dada y selecciona la mas probable.
- Comprension del lenguaje natural en tareas de sentido comun y conocimiento general (JCommonsenseQA).
- Inferencia bilingue japones-ingles gracias al preentrenamiento del encoder base.
- Integracion con la libreria `transformers` mediante `AutoTokenizer` y `AutoModelForMultipleChoice` (requiere `trust_remote_code=True`).
- Exportacion y cuantizacion a GGUF a traves de NexteraBERTv2.cpp, basado en ggml.
- No dispone de generacion de texto libre, tool calling, capacidades de agente ni vision: es un modelo encoder de clasificacion.
- No se menciona modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Evaluacion de comprension lectora en japones: el modelo puede puntuar opciones de respuesta en examenes o cuestionarios de sentido comun, aprovechando su entrenamiento especifico en JComQA para tareas de seleccion multiple.
- Sistemas de preguntas y respuestas con opciones cerradas: en un asistente que presente varias respuestas candidatas, el modelo actua como reranker para elegir la mas adecuada en funcion de la pregunta.
- Clasificacion de intenciones con opciones predefinidas: en un chatbot con un conjunto cerrado de intenciones, el modelo puntua cada candidata y selecciona la mas probable, con un coste computacional muy bajo (85,8 M de parametros).
- Filtrado y moderacion de contenido con categorias: dado un texto y un conjunto de etiquetas, el modelo puede asignar la categoria mas probable en tareas de clasificacion supervisada.
- Evaluacion academica automatizada: correccion de preguntas tipo test en japones o ingles, donde el modelo compara la respuesta del estudiante con las opciones disponibles.
- Despliegue en entornos con recursos limitados: gracias a su tamano reducido y a la disponibilidad de cuantizacion GGUF, puede ejecutarse en CPU o en GPUs de gama baja para tareas de clasificacion en produccion.
- Benchmarking y comparacion de encoders: sirve como referencia para medir el rendimiento de encoders ligeros bilingues en tareas JGLUE.

## Benchmarks y rendimiento

| Split | Metrica | Puntuacion |
|---|---|---|
| test | accuracy | 84,45 |
| test | MCC | 80,57 |

La model card del encoder base NexteraBERTv2-JaEn-small reporta 83,38 para JComQA, correspondiente a la accuracy media de test de los cinco modelos de la validacion cruzada de 5 folds. El repositorio actual contiene la misma configuracion entrenada una vez mas sobre todos los 8.939 ejemplos de entrenamiento. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (85,8 M de parametros en fp32 ocupan aproximadamente 343 MB; en fp16, unos 172 MB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso GPUs integradas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; cuantizacion GGUF mediante NexteraBERTv2.cpp (basado en ggml); no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jcomqa | 85,8 M | 64 tokens | Multiple-choice (JComQA) | CC BY-SA 4.0 | Hugging Face + GGUF |
| NexteraBERTv2-JaEn-small (base) | 85,8 M | No disponible | Encoder preentrenado | MIT (codigo) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado sobre JComQA (japones), su comportamiento en otros dominios o idiomas puede degradarse.
- Riesgo de alucinacion: al ser un modelo de clasificacion multiple-choice, no genera texto libre, por lo que el riesgo de alucinacion se limita a la seleccion incorrecta de opciones.
- Limitaciones de contexto: la longitud maxima durante el fine-tuning fue de 64 tokens, lo que restringe el uso a preguntas y opciones cortas.
- Restricciones de licencia: los pesos estan bajo CC BY-SA 4.0, lo que exige atribucion y compartir igual en obras derivadas; el codigo del modelo y el encoder preentrenado son MIT.
- Caveat para produccion: es necesario pasar `trust_remote_code=True` al cargar el modelo, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo antes de desplegarlo.
- El modelo no soporta generacion de texto, tool calling ni capacidades de agente; su uso esta restringido a tareas de clasificacion multiple-choice.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Version GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcomqa-gguf
- GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
