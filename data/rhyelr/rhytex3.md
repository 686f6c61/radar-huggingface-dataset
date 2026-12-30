# Rhyelr/rhytex3

## Resumen

Rhytex3 es una familia de modelos de lenguaje de tamano reducido derivados de SmolLM2 de HuggingFaceTB, publicada por el usuario Rhyelr bajo licencia Apache 2.0. Incluye dos variantes de pesos cuantizados en formato F16: una de 134,5 millones de parametros (derivada de SmolLM2-135M-Instruct) y otra de 361,8 millones (derivada de SmolLM2-360M-Instruct), ambas con una ventana de contexto de 8.192 tokens. El autor las distribuye como archivos GGUF compatibles con Ollama.

El proyecto se presenta como una modificacion de los pesos originales mediante lo que el autor denomina "weight-space programming", seguida de un ajuste fino sobre ejemplos de conversacion, instrucciones, aritmetica, problemas de palabras y memoria, y una mezcla posterior con los pesos originales. El objetivo es corregir fallos de los modelos base (repeticion, seguimiento de instrucciones deficiente, aritmetica debil) manteniendo el tamano reducido para su despliegue en entornos con pocos recursos.

La relevancia actual es limitada y experimental: se trata de un modelo de autor individual, con 380 descargas en el Hub y sin validacion externa. Los datos de rendimiento provienen exclusivamente de pruebas propias del autor sobre conjuntos pequenos, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de SmolLM2) |
| Parametros totales | 134.515.008 (variante 135M); 361,8 M (variante 360M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | F16 (unico formato publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para Ollama (plantilla de chat ChatML, token de fin de turno `<|im_end|>`) |

## Arquitectura y entrenamiento

Rhytex3 mantiene la arquitectura transformer densa de SmolLM2, sin modificaciones estructurales conocidas. El proceso descrito por el autor consta de tres fases: una intervencion en el espacio de pesos ("weight-space programming") con el objetivo de corregir comportamientos defectuosos del modelo base; un ajuste fino sobre ejemplos escritos por script para el proyecto en las categorias de chat, instrucciones, aritmetica, problemas de palabras y memoria (en la variante 360M se anaden ademas pares de pregunta-respuesta); y una mezcla final con los pesos originales para amortiguar el olvido catastrofico. La variante 360M se selecciono automaticamente durante el entrenamiento en una GPU en la nube.

Los datos de entrenamiento incluyen pares de pregunta-respuesta procedentes de TriviaQA, Natural Questions, GSM8K y SmolTalk, con licencias abiertas (Apache 2.0 o similares), y respuestas de preservacion generadas por los propios modelos base. No se especifica el numero total de tokens de entrenamiento ni la existencia de fases de RLHF o DPO. Segun el autor, todos los pesos fueron modificados respecto a los modelos originales.

## Capacidades

- Generacion de texto conversacional en ingles, con mejoras declaradas en saludos, agradecimientos y despedidas.
- Seguimiento de instrucciones sencillas, con una mejora reportada por el autor de 3/10 a 9/10 en la variante 135M y de 5/10 a 7/10 en la 360M.
- Aritmetica basica, con mejora reportada de 2/16 a 15/16 (135M) y de 10/16 a 16/16 (360M).
- Resolucion de problemas de palabras, con mejora reportada de 3/10 a 10/10 en la variante 135M y de 1/10 a 10/10 en la 360M.
- Memoria de turnos anteriores de la conversacion dentro de la ventana de 8.192 tokens (mejora reportada de 6/8 a 8/8 en 135M y de 4/8 a 7/8 en 360M).
- Formato de chat ChatML con token de fin de turno especifico, lo que facilita la integracion con servidores compatibles con OpenAI.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Chatbot ligero en el borde: la ventana de 8.192 tokens y el tamano de 135M permiten ejecutar un asistente conversacional en CPU o en GPUs de gama baja, con respuestas en ChatML integrables en aplicaciones locales.
- Prototipado rapido de interfaces conversacionales: el formato GGUF y la compatibilidad con Ollama permiten levantar un endpoint de chat en minutos para probar flujos de conversacion multi-turno sin infraestructura dedicada.
- Filtrado y clasificacion de texto corto: con una huella de menos de 1 GB en F16, puede desplegarse como componente embebido para tareas de enrutamiento o etiquetado simple en pipelines locales.
- Educacion y pruebas de concepto de ajuste fino: al derivar de SmolLM2 y usar Apache 2.0, es un punto de partida comodo para experimentos academicos sobre tecnicas de edicion de pesos en espacios de parametros pequenos.
- Evaluacion de tecnicas de "weight-space programming": el propio autor lo presenta como demostracion de una tecnica de reparacion de pesos, por lo que resulta util como referencia reproducible en investigacion sobre modificacion de modelos pequenos.
- Juguete de investigacion para memoria conversacional: las pruebas reportadas sobre recuerdo de mensajes previos lo hacen adecuado para estudiar el comportamiento de la memoria a corto plazo en modelos de menos de 400M de parametros.

## Benchmarks y rendimiento

El autor publica sus propias pruebas comparativas frente a los modelos SmolLM2 originales tal como se distribuyen en Ollama, con respuestas greedy y las mismas preguntas:

| Prueba | smollm2:135M | rhytex3:135M | smollm2:360M | rhytex3:360M |
|---|---|---|---|---|
| Conversacion (saludos, gracias, despedidas, sentimientos) | 11 de 16 | 14 de 16 | 11 de 16 | 13 de 16 |
| Recuerda un mensaje anterior | 6 de 8 | 8 de 8 | 4 de 8 | 7 de 8 |
| Instrucciones | 3 de 10 | 9 de 10 | 5 de 10 | 7 de 10 |
| Aritmetica | 2 de 16 | 15 de 16 | 10 de 16 | 16 de 16 |
| Problemas de palabras | 3 de 10 | 10 de 10 | 1 de 10 | 10 de 10 |
| Datos factuales | 11 de 16 | 8 de 16 | 10 de 16 | 14 de 16 |
| Respuestas atascadas en repeticion (de 18, menor es mejor) | 2 | 0 | 1 | 1 |

Advertencias del propio autor: las pruebas son pequenas y plantean preguntas cortas; los ejemplos de entrenamiento incluyen el mismo tipo de preguntas que las pruebas con otras formulaciones; la variante 135M pierde recall factual frente al original; la comparacion con el modelo original no es del todo equivalente porque su build de Ollama incluye un system prompt integrado y los modelos Rhytex3 se ejecutan sin el (sin ese prompt, el SmolLM2-360M original tambien obtiene 14 de 16 en hechos, por lo que el 360M empata en esa categoria en lugar de superarla). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 270 MB para la variante 135M en F16 y unos 720 MB para la 360M en F16; con cuantizaciones adicionales (Q8, Q4) no publicadas podria reducirse a decenas o cientos de megabytes.
- Ejecucion en CPU: viable en cualquier equipo moderno, dado que el repositorio completo ocupa 1,5 GB y cada modelo cabe en memoria RAM convencional.
- GPU: no requiere GPU dedicada; en GPU cabe en cualquier tarjeta actual, incluidas GTX 1060, RTX 3050, RTX 4090, A100 o H100, aunque el modelo esta muy por debajo de la capacidad de estas ultimas.
- Despliegue: Ollama es la via oficial documentada (`ollama run rhyel/rhytex3:135M` o `:360M`). Al ser GGUF, puede servirse tambien con llama.cpp y, previsiblemente, con Technitium u otros servidores GGUF compatibles; no se documenta soporte de vLLM, TGI ni TensorRT-LLM.
- Latencia y throughput: no disponibles; al tratarse de modelos de 135M y 360M en F16, el coste por token es muy bajo tanto en CPU como en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (pruebas propias del autor / referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rhytex3 135M | 134,5 M | 8.192 | 14/16 conversacion, 15/16 aritmetica, 9/10 instrucciones (suite del autor) | Apache 2.0 | GGUF en Ollama y Hugging Face |
| SmolLM2-135M-Instruct | 135 M | 8.192 | 11/16 conversacion, 2/16 aritmetica, 3/10 instrucciones (misma suite) | Apache 2.0 | Original de HuggingFaceTB, muy extendido |
| Rhytex3 360M | 361,8 M | 8.192 | 13/16 conversacion, 16/16 aritmetica, 7/10 instrucciones (suite del autor) | Apache 2.0 | GGUF en Ollama y Hugging Face |
| SmolLM2-360M-Instruct | 360 M | 8.192 | 11/16 conversacion, 10/16 aritmetica, 5/10 instrucciones (misma suite) | Apache 2.0 | Original de HuggingFaceTB, muy extendido |

Comparacion con modelos de otros linajes (Qwen2.5-0.5B-Instruct, Gemma 2 2B, Llama 3.2 1B): no disponible en la informacion proporcionada, ya que no se han publicado evaluaciones frente a estos modelos.

## Limitaciones y advertencias

- El autor advierte explicitamente de que los modelos inventan detalles sobre temas abiertos y no deben confiarse para hechos, matematicas ni codigo.
- Solo soportan ingles; no hay garantia de comportamiento en castellano ni en otros idiomas.
- La variante 135M pierde recall factual frente a su modelo base (8/16 frente a 11/16), segun las pruebas del autor.
- Las mejoras reportadas se miden en conjuntos pequenos con preguntas cortas, y los datos de entrenamiento comparten categorias con las pruebas, por lo que hay un riesgo claro de sobreajuste a la evaluacion.
- La comparacion con los modelos base no es completamente justa: el original en Ollama lleva un system prompt integrado que Rhytex3 no incluye.
- No se documenta soporte de tool calling ni function calling, ni capacidades de vision o audio.
- El modelo no ha sido validado de forma independiente; el repositorio tiene 0 likes y 380 descargas, y no existe publicacion tecnica adicional.
- En produccion se recomienda tratarlo como modelo experimental y validarlo contra las tareas concretas antes de desplegarlo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets usados (TriviaQA, Natural Questions, GSM8K, SmolTalk) si el uso es sensible, aunque el autor los declara de licencias abiertas.

## Enlaces

- Hugging Face: https://huggingface.co/Rhyelr/rhytex3
- Repositorio base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion disponible.
