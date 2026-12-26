# olaverse/MIST-QG-Instruct-1.0

## Resumen

MIST-QG-Instruct-1.0 es un modelo de generacion de preguntas desarrollado por olaverse, un fine-tune LoRA de Qwen/Qwen3.5-4B (4.539 millones de parametros totales) orientado a la creacion de items de examen, cuestionarios de leccion y preguntas de coaching de escritura. Su proposito es convertir material docente en preguntas estructuradas (opcion multiple, verdadero/falso, rellenar huecos, respuesta corta y preguntas abiertas) ajustandose a instrucciones explicitas de tipo, numero, dificultad, estilo de enunciado, idioma y publico objetivo.

A diferencia de MIST-QG-1.1, que genera consultas de busqueda para datos de recuperacion, esta version sigue instrucciones de formato y responde siempre con un objeto JSON unico, lo que facilita su integracion directa en aplicaciones educativas. El modelo es multimodal en entrada (tag image-text-to-text), con pipeline text-generation, y soporta mas de veinte idiomas segun los metadatos.

Su relevancia actual reside en la combinacion de tamano contenido (4B), licencia Apache 2.0 permisiva y una salida JSON muy estable (95% de respuestas con un unico objeto JSON limpio, 92% con el numero exacto de items solicitado y 98% con la mezcla exacta de tipos de pregunta), lo que lo hace adecuado para despliegue en produccion con costes moderados de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen/Qwen3.5-4B, tag qwen3_5) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se detallan cuantizaciones publicadas) |
| Idiomas soportados | en, nl, pt, ru, id, tr, it, fr, ja, ar, vi, zh, es, uk, pcm, sv, af, fa, ko, de, y multilingue; los metadatos listan ademas pl, hi, bn, ur, th, ta, te, sw, am, ha, yo, ig, zu, so |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA sobre Qwen/Qwen3.5-4B, un modelo base de aproximadamente 4,54B parametros con capacidades de entrada imagen-texto segun los tags del Hub. La model card no detalla la arquitectura interna del base (atencion, capas, dimensiones) ni el numero de tokens de entrenamiento empleados en el fine-tune.

El entrenamiento se apoya en datos filtrados por Gemma 4 31B, que tambien actua como evaluador de las puntuaciones publicadas. No se menciona el uso de RLHF ni DPO en la informacion disponible. La especializacion se centra en tres tareas: generacion de items de examen a partir de un texto fuente, generacion de preguntas de coaching sobre borradores narrativos de estudiantes sin anadir tramas, y generacion de cuestionarios de leccion a partir de puntos clave, ideas erroneas y palabras clave. Se recomienda usar la plantilla de chat con las etiquetas think desactivadas (enable_thinking=False) y un system prompt que defina la tarea y el esquema JSON.

## Capacidades

- Generacion de items de examen: opcion multiple (3 a 5 opciones), verdadero/falso, rellenar huecos, respuesta corta con puntos de correccion y preguntas abiertas, con numero, dificultad y estilo de enunciado configurables (preguntas directas, frases incompletas, "cual NO es", problemas aplicados).
- Generacion de preguntas de coaching de escritura: diagnostico breve de objetivo, obstaculo y causa-efecto citando el borrador, con preguntas abiertas que no anaden eventos, motivos ni detalles.
- Generacion de cuestionarios de leccion: opcion multiple (una o varias respuestas), emparejamiento, ordenacion, rellenar huecos y respuesta corta, con mezcla controlada por el usuario.
- Salida estructurada en JSON: un unico objeto JSON por respuesta, sin texto adicional alrededor en el 95% de los casos.
- Capacidades multilingues amplias: mas de veinte idiomas en los metadatos, aunque el rendimiento es desigual y no se recomienda para un conjunto de idiomas concretos (ver limitaciones).
- Capacidades de generacion de texto y conversacion (pipeline text-generation, tag conversational).
- Entrada multimodal imagen-texto segun los tags del Hub (image-text-to-text), aunque la model card no detalla tareas de vision.

## Casos de uso

- Generacion automatica de examenes de practica para plataformas educativas: el modelo recibe un texto docente y devuelve items en JSON con clave de respuestas y explicaciones, listos para insertarse en el LMS sin postprocesado extenso.
- Creacion de bancos de preguntas para profesores de secundaria: con control de numero, dificultad y estilo de enunciado, permite generar variantes de un mismo tema en lote para distintos niveles.
- Cuestionarios de refuerzo en aplicaciones de aprendizaje adaptativo: el modelo puede recibir puntos clave e ideas erroneas de una leccion y devolver una mezcla controlada de opcion multiple, emparejamiento y respuesta corta.
- Feedback de escritura en herramientas para aulas: el modelo genera preguntas abiertas de coaching sobre borradores de alumnos sin sugerir tramas, lo que encaja en herramientas de revision guiada.
- Localizacion de material de evaluacion: la salida JSON con el campo de idioma solicitado facilita generar versiones en espanol, frances, aleman y otros idiomas europeos con llamadas independientes.
- Pipelines de generacion masiva de contenido educativo con vLLM: la estabilidad de formato (95% JSON limpio) reduce la necesidad de validadores y reintentos en produccion.
- Asistentes de estudio integrados en aplicaciones de chat: al ser un modelo de chat con plantilla estandar de transformers, puede desplegarse tras una interfaz conversacional para que el estudiante pida ejercicios sobre un tema.

## Benchmarks y rendimiento

Los datos publicados en la model card provienen de evaluaciones realizadas por Gemma 4 31B como evaluador. Se presentan las cifras clave:

| Metrica | MIST-QG-Instruct-1.0 | Base sin ajustar (Qwen3.5) | DeepSeek V4 Flash | Qwen3.5-27B |
|---|---|---|---|---|
| Items de examen que pasan la comprobacion independiente (global, todas las lenguas) | 59% | 37% | 70% | no disponible |
| Items de examen que pasan la comprobacion (ingles) | 84% | no disponible | 72% | no disponible |
| Preguntas de coaching que anaden idea de trama | 20% | 59-74% | 42% | no disponible |
| Borradores con al menos tres preguntas buenas con inicios distintos | 71% | no disponible | 61% | no disponible |
| Respuestas con un unico objeto JSON limpio | 95% | no disponible | no disponible | no disponible |
| Requests con el numero exacto de items solicitado | 92% | no disponible | no disponible | no disponible |
| Mezcla exacta de tipos de pregunta en cuestionarios | 98% | no disponible | no disponible | no disponible |
| Preguntas de cuestionario que pasan la comprobacion | 70% | no disponible | no disponible | 90% |

Nota: la model card menciona graficas comparativas (bench_exam.png, bench_story.png, bench_oak.png) con la leyenda "MIST-QG-Instruct en azul oscuro, bases sin ajustar en azul claro y otros modelos en gris", pero los valores numericos completos de esas graficas no estan disponibles en el texto proporcionado. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos safetensors en precision completa (bfloat16), un modelo de 4,54B requiere del orden de 9-11 GB de VRAM (solo pesos), tal como sugiere el tamano del repo (9,1 GB). Con cuantizacion de 8 bits seria del orden de 5-6 GB y con 4 bits del orden de 3-4 GB, aunque no hay cuantizaciones publicadas en el repositorio.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en produccion y alto throughput; RTX 4090 (24 GB) para inferencia local en precision completa.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM en bfloat16 (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y presumiblemente en tarjetas de 8 GB si se aplica cuantizacion, aunque no hay cuantizaciones oficiales publicadas.
- Opciones de despliegue: vLLM (la model card incluye un ejemplo completo con LLM y SamplingParams), transformers; llama.cpp, Ollama o TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIST-QG-Instruct-1.0 | 4,54B | no disponible | 59% items de examen validos; 20% coaching con trama | Apache 2.0 | Hugging Face (olaverse) |
| MIST-QG-Instruct-Large-1.0 | 9B | no disponible | no disponible en esta informacion | no disponible | Hugging Face (olaverse) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | 37% items de examen validos; 59-74% coaching con trama | no disponible | Hugging Face |
| DeepSeek V4 Flash | no disponible | no disponible | 70% items de examen validos; 42% coaching con trama | no disponible | no disponible |
| Qwen3.5-27B | 27B | no disponible | 90% preguntas de cuestionario validas | no disponible | Hugging Face |

## Limitaciones y advertencias

- Cobertura idiomatica desigual: no se recomienda su uso en polaco, hindi, bengali, urdu, tailandes, tamil, telugu, swahili, amharico, hausa, yoruba, igbo, zulu ni somali, ya que menos de la mitad de los items generados pasan la comprobacion en esos idiomas.
- Los cuestionarios de leccion son menos precisos que en modelos mas grandes: solo el 70% de las preguntas pasan la comprobacion frente al 90% de Qwen3.5-27B; se recomienda revisar las respuestas antes de usarlos.
- Las evaluaciones estan realizadas por un modelo (Gemma 4 31B), que tambien filtro los datos de entrenamiento; no hay revision humana por parte de profesores ni de hablantes nativos, por lo que es necesario revisar las preguntas antes de mostrarselas a estudiantes.
- No es una fuente de hechos: los items evaluan lo que ensena el material fuente, por lo que es imprescindible proporcionar material preciso.
- Riesgo de alucinacion inherente a los modelos de generacion de texto, agravado en tareas de evaluacion donde una clave de respuestas incorrecta puede pasar desapercibida sin revision.
- La model card no detalla la longitud de contexto soportada, lo que limita la planificacion de tareas con textos fuente extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y distribucion de modificaciones bajo los terminos de la licencia; no se indican restricciones adicionales en la informacion disponible.
- El modelo debe usarse con las etiquetas think desactivadas (enable_thinking=False); no activar el modo de razonamiento si se espera la salida JSON limpia.
- El tag image-text-to-text no viene acompanado de descripcion de capacidades de vision en la model card; comprobar antes de asumir entrada de imagenes en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-QG-Instruct-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Hermano mayor (9B): https://huggingface.co/olaverse/MIST-QG-Instruct-Large-1.0
- Modelo relacionado de busqueda: https://huggingface.co/olaverse/MIST-QG-1.1
- Blog de lanzamiento: https://www.olaverselab.com/blog/questions-to-order-introducing-mist-qg-instruct
