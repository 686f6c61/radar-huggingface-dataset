# olaverse/MIST-QG-Instruct-1.0

## Resumen

MIST-QG-Instruct-1.0 es un modelo de generacion de texto de 4B de parametros desarrollado por olaverse, obtenido mediante un fine-tune LoRA sobre Qwen/Qwen3.5-4B. Su proposito es especializarse en generacion de preguntas: a partir de material didactico produce items de examen (opcion multiple, verdadero/falso, rellenar huecos, respuesta corta y preguntas abiertas) y, a partir de borradores de estudiantes, genera preguntas de coaching de escritura sin proponer tramas. El modelo devuelve siempre un objeto JSON, lo que facilita su integracion directa en aplicaciones educativas.

Segun los metadatos del Hub, el modelo tiene 4.539.265.536 parametros y un tamano de repositorio de 9,1 GB. Su relevancia actual radica en que cubre una tarea muy concreta (generacion de preguntas con control de tipo, numero, dificultad, estilo y idioma) donde el modelo base sin ajustar falla en el cumplimiento de formato y en la calidad de los items.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr, sv, es, pt, de, it, nl, ru, pl, uk, tr, ar, fa, hi, bn, ur, id, vi, th, zh, ja, ko, ta, te, sw, am, ha, yo, ig, zu, so, af, pcm |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4B de parametros, y se ajusta mediante LoRA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que los datos de entrenamiento fueron filtrados por Gemma 4 31B y que las evaluaciones tambien se realizaron con ese modelo.

La model card menciona que el modelo debe usarse como chat model con la plantilla de chat y con la funcionalidad de razonamiento desactivada (etiquetas think desactivadas, `enable_thinking=False`), junto con un system prompt que describa la tarea y el formato JSON esperado. Se ofrecen helpers en Python para construir exactamente los prompts con los que fue entrenado.

## Capacidades

- Generacion de items de examen a partir de un texto fuente: opcion multiple (3-5 opciones), verdadero/falso, rellenar huecos, respuesta corta con puntos de correccion y preguntas abiertas.
- Control de parametros de generacion: tipo de pregunta, numero de items, dificultad, estilo del enunciado (preguntas directas, frases incompletas, "cual NO", problemas aplicados), idioma y audiencia.
- Generacion de preguntas de coaching sobre borradores de escritura: diagnostico breve de objetivo, obstaculo y relacion causa-efecto, con citas del borrador y preguntas abiertas que no anaden eventos, motivos ni detalles.
- Generacion de quizzes de leccion a partir de puntos clave, ideas erroneas y palabras clave: opcion multiple (una o varias respuestas), emparejamiento, ordenacion, rellenar huecos y respuesta corta.
- Salida en JSON: el 95% de las respuestas son un unico objeto JSON sin texto adicional.
- Soporte multilingue en mas de 30 idiomas, con mejor rendimiento en ingles y en las principales lenguas europeas y asiaticas.
- No se menciona soporte de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Generacion de examenes de practica para docentes: el modelo recibe un texto de material didactico y produce items de opcion multiple, verdadero/falso o respuesta corta con clave de respuestas y explicacion, ajustando numero y dificultad. Es adecuado porque el 92% de las peticiones respetan el numero de items solicitado y el 59% de los items superan una verificacion independiente.
- Plataformas de quizzes de leccion: a partir de puntos clave e ideas erroneas de una leccion, genera mezclas de opcion multiple, emparejamiento, ordenacion y rellenar huecos con la mezcla exacta solicitada (98% de acierto en la mezcla de tipos).
- Coaching de escritura para estudiantes: a partir de un borrador, genera preguntas abiertas sobre las partes debiles sin proponer tramas. Solo el 20% de sus preguntas de coaching anaden una idea de trama, frente al 59-74% del modelo base sin ajustar.
- Integracion en aplicaciones educativas mediante JSON: la salida en un unico objeto JSON permite volcarla directamente en una app sin postprocesado complejo.
- Generacion multilingue de material de evaluacion: soporta mas de 30 idiomas, con buen rendimiento en ingles, frances, espanol, portugues, sueco, chino, japones y ruso.
- Sistemas de evaluacion automatizada: el modelo puede generar bancos de preguntas de diferentes dificultades y estilos de enunciado para alimentar plataformas de evaluacion adaptativa.
- Asistencia a profesores en la creacion de material: genera items con explicacion y puntos de correccion, reduciendo el tiempo de preparacion de examenes.

## Benchmarks y rendimiento

La model card incluye graficos de benchmarks (bench_exam.png, bench_story.png, bench_oak.png) que comparan MIST-QG-Instruct (azul oscuro) con sus modelos base sin ajustar (azul claro). Los datos numericos disponibles en el texto son:

| Metrica | MIST-QG-Instruct-1.0 | Modelo base sin ajustar |
|---|---|---|
| Items de examen que superan verificacion independiente | 59% (84% en ingles) | 37% |
| Preguntas de coaching que anaden una idea de trama | 20% | 59-74% |
| Borradores con al menos tres buenas preguntas con inicios distintos | 71% | no disponible |
| Respuestas que son un unico objeto JSON sin texto alrededor | 95% | no disponible |
| Peticiones con el numero exacto de items solicitado | 92% | no disponible |
| Mezcla exacta de tipos de pregunta en quizzes | 98% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 4B de parametros en precision completa (fp16) requiere aproximadamente 9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2,5-3 GB, aunque estos valores no estan confirmados en la model card.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible, aunque por tamano (4B) es plausible en GPUs consumer con suficiente VRAM; no confirmado en la documentacion.
- Opciones de despliegue: la model card incluye un ejemplo de uso con vLLM (`from vllm import LLM, SamplingParams`). No se mencionan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIST-QG-Instruct-1.0 | 4B | no disponible | 59% items verificados (84% en ingles) | apache-2.0 | Hugging Face |
| MIST-QG-Instruct-Large-1.0 | 9B | no disponible | no disponible | no disponible | Hugging Face (olaverse) |
| MIST-QG-1.1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (olaverse) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 37% items verificados | no disponible | Hugging Face |

La model card menciona dos modelos hermanos de olaverse: MIST-QG-Instruct-Large-1.0 (9B) y MIST-QG-1.1, este ultimo orientado a generar consultas de busqueda para datos de entrenamiento de recuperacion, no a seguir instrucciones. No se dispone de datos comparativos detallados de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Mejor rendimiento en ingles y en las principales lenguas europeas y asiaticas (frances, espanol, portugues, sueco, chino, japones y ruso). En yoruba, igbo, hausa, suajili, zulu y amharico menos de la mitad de los items superan la verificacion, y en hindi, tamil, telugu, bengali y thai el modelo ajustado no supera al base cuando escribe su propio pasaje de revision.
- Todas las puntuaciones provienen de Gemma 4 31B, que tambien filtro los datos de entrenamiento. Ningun profesor ni hablante nativo ha revisado una muestra; se recomienda revisar las preguntas antes de mostrarlas a estudiantes.
- No es una fuente de hechos: los items evaluan lo que ensena la fuente, por lo que hay que proporcionar material preciso.
- Riesgo de alucinacion: no se menciona explicitamente, pero al ser un modelo generativo de preguntas sobre material fuente, existe riesgo de errores factuales si el material de entrada es incorrecto o incompleto.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con atribucion y sin restricciones copyleft.
- Caveat de produccion: la model card indica que el modelo debe usarse con la plantilla de chat, con el razonamiento desactivado (etiquetas think desactivadas) y con un system prompt que describa la tarea y el formato JSON; no hacerlo puede degradar el cumplimiento de formato.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/MIST-QG-Instruct-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo hermano grande: https://huggingface.co/olaverse/MIST-QG-Instruct-Large-1.0
- Modelo hermano MIST-QG-1.1: https://huggingface.co/olaverse/MIST-QG-1.1
