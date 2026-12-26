# olaverse/MIST-QG-Instruct-Large-1.0

## Resumen

MIST-QG-Instruct-Large-1.0 es un modelo de 9.409.813.744 parametros desarrollado por olaverse, obtenido mediante ajuste fino con LoRA sobre Qwen/Qwen3.5-9B. Su proposito es generar contenido educativo siguiendo instrucciones estrictas: items de examen a partir de un texto fuente, preguntas de coaching sobre borradores de escritura de estudiantes y cuestionarios de leccion a partir de puntos clave de aprendizaje. La salida se entrega como un unico objeto JSON, lo que facilita su integracion directa en aplicaciones educativas sin postprocesado complejo.

El modelo se distingue de MIST-QG-1.1 (que genera consultas de busqueda para datos de retrieval) por seguir instrucciones explicitas sobre tipo de pregunta, numero de items, dificultad, estilo del enunciado, idioma y audiencia. Incluye capacidades de vision por el modelo base (etiqueta image-text-to-text), aunque la model card se centra en tareas de generacion de texto en JSON. Su relevancia actual radica en que ofrece una alternativa abierta (Apache 2.0) y ligera frente a modelos de mayor tamano para automatizar la creacion de material evaluativo multilingue.

El modelo soporta 22 idiomas declarados, con un rendimiento notablemente superior en ingles y en las principales lenguas europeas y asiaticas. Segun los datos del autor, el 68% de los items de examen generados pasan una verificacion independiente (clave de respuesta confirmada por resolucion ciega, sin ambiguedad, autonomos y en lenguaje natural), frente al 27% de su modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5-9B (ajuste fino LoRA); no se especifica en la informacion disponible si es densa o MoE |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se pueden aplicar cuantizaciones estandar sobre el modelo base) |
| Idiomas soportados | en, ko, it, pt, zh, ja, ru, uk, tr, fr, id, sv, es, fa, ur, de, pl, pcm, ar, nl, af, vi, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 18.8 GB) |

## Arquitectura y entrenamiento

MIST-QG-Instruct-Large-1.0 es un ajuste fino con LoRA (base_model_relation: finetune) de Qwen/Qwen3.5-9B, un modelo multimodal de tipo image-text-to-text con 9.409.813.744 parametros. La arquitectura subyacente corresponde a la familia Qwen3.5, aunque la informacion proporcionada no detalla el numero de capas, dimensiones de atencion ni si emplea mecanismos de atencion lineal, decodificacion especulativa o arquitectura hibrida. El modelo se distribuye como modelo de chat y requiere usar la plantilla de chat del base con el modo de razonamiento desactivado (`enable_thinking=False`), es decir, con las etiquetas think desactivadas.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se indica que los datos de entrenamiento fueron filtrados por Gemma 4 31B, que tambien actua como evaluador de las puntuaciones publicadas. El ajuste se orienta a tres tareas concretas: generacion de items de examen (seleccion multiple de 3 a 5 opciones, verdadero/falso, rellenar huecos, respuesta corta con puntos de correccion y preguntas abiertas), preguntas de coaching sobre borradores de escritura (diagnostico de objetivo, obstaculo y causa-efecto citando el borrador, sin anadir tramas) y cuestionarios de leccion (seleccion unica o multiple, emparejamiento, ordenacion, rellenar huecos y respuesta corta).

## Capacidades

- Generacion de texto y razonamiento en 22 idiomas declarados, con rendimiento destacado en ingles y lenguas europeas y asiaticas principales.
- Generacion de items de examen desde un texto fuente: seleccion multiple (3-5 opciones con una unica correcta), verdadero/falso, rellenar huecos, respuesta corta con puntos de correccion y preguntas abiertas.
- Configuracion de parametros de generacion: numero de items, dificultad, estilo del enunciado (preguntas directas, frases incompletas, "cual NO es", problemas aplicados), idioma y audiencia.
- Generacion de preguntas de coaching de escritura sobre borradores de estudiantes, con diagnostico de objetivo, obstaculo y causa-efecto, y citas del borrador, sin anadir eventos, motivos ni detalles nuevos.
- Generacion de cuestionarios de leccion a partir de puntos clave de aprendizaje, ideas erroneas y palabras clave, con mezcla configurable de tipos de pregunta.
- Cumplimiento estricto de formato JSON: el 98% de las respuestas son un unico objeto JSON sin texto adicional; el numero de items solicitado se respeta en el 96% de las peticiones; la mezcla exacta de tipos de cuestionario se cumple en el 100%.
- Capacidad multimodal de tipo image-text-to-text heredada del modelo base Qwen/Qwen3.5-9B, aunque la model card no detalla tareas concretas de vision.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema transformers.
- Modo de razonamiento desactivable mediante `enable_thinking=False`; la model card recomienda usar siempre thinking off.

## Casos de uso

- Generacion automatizada de examenes de practica: a partir de un texto academico y una especificacion de tipo, numero y dificultad, el modelo produce items con clave de respuesta, desarrollo y explicacion, listos para insertar en una plataforma de e-learning.
- Correccion formativa asistida en clases de escritura: dado un borrador de estudiante, el modelo genera preguntas abiertas que ayudan al alumno a detectar debilidades sin proponer tramas ni soluciones, con un 20% de preguntas que anaden ideas de trama frente al 59-74% del base sin ajustar.
- Cuestionarios rapidos de repaso por leccion: integrado en un LMS que recibe los puntos clave, ideas erroneas y palabras clave de una unidad didactica y solicita una mezcla concreta de seleccion multiple, emparejamiento, ordenacion y respuesta corta.
- Integracion directa en aplicaciones mediante JSON: el 98% de respuestas son un unico objeto JSON, lo que elimina la necesidad de parsers complejos y permite encadenar la salida a validadores de esquema en backend.
- Generacion multilingue de material evaluativo: con soporte de 22 idiomas, un mismo pipeline puede producir items en ingles, espanol, frances, aleman, portugues, italiano, arabe, chino, japones o coreano desde el mismo contenido fuente.
- Automatizacion de control de calidad editorial: antes de publicar un examen, el modelo puede generar variantes de items por dificultad y estilo para mutualizar el banco de preguntas y reducir items repetitivos.
- Modelado de retroalimentacion en tutores conversacionales: las preguntas con diagnostico de objetivo, obstaculo y causa-efecto se pueden inyectar en prompts de sistema de un tutor que retroalimenta la escritura del alumno con preguntas socraticas.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados por Gemma 4 31B sobre las tareas del ajuste. No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible.

### Tasa de aprobacion de items de examen (verificacion independiente)

| Modelo | Todos los idiomas | Ingles |
|---|---|---|
| MIST-QG-Instruct-Large-1.0 | 68% | 86% |
| Qwen3.5-9B sin ajustar (base) | 27% | no disponible |
| DeepSeek V4 Flash | 70% | 72% |

### Preguntas de coaching sobre borradores de escritura

| Metrica | MIST-QG-Instruct-Large-1.0 | Qwen3.5 sin ajustar | DeepSeek V4 Flash |
|---|---|---|---|
| Preguntas que anaden ideas de trama (menor es mejor) | 20% | 59-74% (rango por variante) | 42% |
| Borradores con al menos tres buenas preguntas con inicio distinto | 69% | no disponible | 61% |

### Cuestionarios de leccion

| Modelo | Tasa de aprobacion de preguntas de cuestionario |
|---|---|
| MIST-QG-Instruct-Large-1.0 | 76% |
| Qwen3.5-27B | 90% |
| Base sin ajustar (MIST-QG de 9B) | 81% |

### Cumplimiento de formato

| Metrica | Valor |
|---|---|
| Respuestas que son un unico objeto JSON sin texto adicional | 98% |
| Numero de items de examen solicitado respetado | 96% |
| Mezcla exacta de tipos de question de cuestionario respetada | 100% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 9.409.813.744 parametros en bf16 se requieren aproximadamente 18,8 GB solo para pesos, lo que deja fuera a GPUs consumer por debajo de 24 GB en precision completa.
- GPU recomendadas: no disponible. La model card muestra un ejemplo con vLLM pero no especifica GPUs objetivo. Por el tamano de pesos, encajan GPUs de 24 GB o mas en bf16 (RTX 3090/4090/A5000, A100 40/80 GB, H100).
- Cabe en consumer GPU: en bf16 no de forma holgada en GPUs de 16 GB; en cuantizacion de 4 bits si cabria en GPUs de 8-12 GB, aunque no se proporcionan pesos cuantizados oficiales ni configuraciones probadas.
- Opciones de despliegue: vLLM (incluido ejemplo en la model card); transformers directamente; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| MIST-QG-Instruct-Large-1.0 | 9.409.813.744 | Qwen/Qwen3.5-9B | no disponible | apache-2.0 | 68% items de examen (86% ingles), 20% coaching con trama, 76% quiz |
| MIST-QG-Instruct-1.0 | 4B (segun model card) | no disponible | no disponible | no disponible | traduccion mas ligera del mismo ajuste; cifras no disponibles |
| Qwen/Qwen3.5-9B (base) | 9.409.813.744 | - | no disponible | no disponible | 27% items de examen, 59-74% coaching con trama, 81% quiz |
| DeepSeek V4 Flash | no disponible | no disponible | no disponible | no disponible | 70% items de examen, 72% en ingles, 42% coaching con trama, 61% borradores con 3 preguntas |
| Qwen3.5-27B | no disponible | - | no disponible | no disponible | 90% de preguntas de cuestionario aprobadas |

## Limitaciones y advertencias

- Rendimiento desigual por idioma: no se recomienda para hindi, bengali, tailandes, tamil, telugu, suajili, amharico, hausa, yoruba, igbo, zulu ni somali, donde menos de la mitad de los items pasan la verificacion.
- Los cuestionarios de leccion son menos precisos que en modelos mas grandes (76% frente al 90% de Qwen3.5-27B y al 81% del base sin ajustar), por lo que se recomienda revisar las respuestas antes de usarlas.
- Todas las puntuaciones proceden de Gemma 4 31B, que tambien filtro los datos de entrenamiento; ningun profesor ni nativo ha revisado muestras todavia. Es necesario verificar las preguntas antes de mostrarselas a estudiantes.
- No es una fuente de hechos: los items evaluan lo que ensena el texto fuente, por lo que hay que proporcionarle material preciso.
- Riesgo de alucinacion: no se reporta explicitamente una tasa, pero el propio modelo esta limitado por la fidelidad al texto fuente; cualquier material con errores se propaga a los items generados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- En produccion conviene desactivar el modo de razonamiento (`enable_thinking=False`) segun la model card, porque el modelo fue entrenado para responder sin cadenas de pensamiento.
- La model card indica que el modelo es compatible con endpoints, pero no se detallan condiciones de servicio del endpoint remoto.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/MIST-QG-Instruct-Large-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo hermano 4B: https://huggingface.co/olaverse/MIST-QG-Instruct-1.0
- Modelo relacionado (MIST-QG-1.1): https://huggingface.co/olaverse/MIST-QG-1.1
- Post de lanzamiento: https://www.olaverselab.com/blog/questions-to-order-introducing-mist-qg-instruct
