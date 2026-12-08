# OpenDCAI/Omni-Edu-Pro-4B

## Resumen

Omni-Edu-Pro-4B es un modelo multimodal de tipo image-text-to-text desarrollado por OpenDCAI, orientado especificamente al ambito educativo K-12 (ensenanza primaria y secundaria). Se construye mediante un ajuste fino con optimizacion de politica proximal (PPO) sobre el modelo base OmniEdu-4B, utilizando el dataset Omni-Edu-Pro. El resultado es un modelo de 4.539 millones de parametros que combina capacidades de resolucion de problemas academicos con razonamiento pedagogico y diagnostico del aprendizaje.

El modelo forma parte de una familia de tres tamanos (4B, 9B y 27B) que comparten la misma clase de implementacion `Qwen3_5ForConditionalGeneration`, lo que indica una arquitectura derivada de la familia Qwen 3.5 con capacidad de procesamiento conjunto de texto e imagen. Su propuesta de valor no se limita a resolver ejercicios: incorpora anclaje curricular (conectar preguntas y conceptos con estandares y prerequisitos), razonamiento diagnostico (identificar misconceptions y lagunas de comprension) y soporte pedagogico (feedback dirigido, preguntas guia y andamiaje).

Es relevante ahora porque cubre un nicho poco atendido por los modelos generalistas: la tutoria automatica con fundamento curricular y capacidad de analisis del error, no solo la generacion de respuestas correctas. La licencia Apache 2.0 y su tamano contenido (4B) lo hacen desplegable en infraestructura modesta, lo que facilita su adopcion en herramientas de asistencia docente e investigacion educativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, derivada de Qwen 3.5) |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos oficiales); otras cuantizaciones no documentadas en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la clase `Qwen3_5ForConditionalGeneration`, lo que lo situa en la estirpe de los transformers multimodales de Qwen 3.5, capaces de procesar entradas de texto e imagen de forma conjunta. El pipeline declarado es image-text-to-text, y la model card especifica que debe usarse tanto la clase multimodal como el processor incluso para conversaciones exclusivamente de texto. El repositorio contiene los pesos completos en precision BF16 (9,1 GB).

El entrenamiento parte del modelo OmniEdu-4B y aplica un ajuste fino con PPO (optimizacion de politica proximal) sobre el dataset Omni-Edu-Pro. Se trata, por tanto, de un refinamiento por aprendizaje reforzado orientado a alinear el comportamiento del modelo con objetivos pedagogicos: resolucion de problemas K-12, anclaje curricular, diagnostico de errores y generacion de retroalimentacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas adicionales de SFT o DPO. La model card indica que el chat template debe formatearse con `enable_thinking=False`.

## Capacidades

- Competencia por asignaturas: resolucion de problemas de nivel K-12 en multiples materias y formatos de entrada, incluyendo texto e imagen.
- Anclaje curricular: conexion de preguntas, conceptos y soluciones con estandares curriculares y prerequisitos.
- Razonamiento diagnostico: identificacion de misconceptions y lagunas en la comprension del estudiante.
- Soporte pedagogico: generacion de feedback dirigido, preguntas guia, explicaciones y andamiaje progresivo.
- Procesamiento multimodal: aceptacion de imagenes junto al texto (por ejemplo, fotografias de enunciados de examen) mediante el processor.
- Conversacion multi-turno: formato de chat con roles de usuario y asistente.
- Control de modo de razonamiento: soporte de la opcion `enable_thinking` del template, con recomendacion de mantenerla desactivada.
- Despliegue compatible con API OpenAI mediante vLLM, segun el repositorio del proyecto.

## Casos de uso

- Tutoria automatica de matematicas: el modelo resuelve ejercicios de nivel K-12 y, ademas, explica el procedimiento paso a paso y detecta el error conceptual del alumno, lo que permite construir un tutor conversacional que no solo da la respuesta correcta sino que guia el aprendizaje.
- Correccion de examenes con imagen: gracias a su capacidad image-text-to-text, un docente puede fotografiar un examen manuscrito o impreso y obtener la resolucion, la identificacion de errores y una propuesta de retroalimentacion, reduciendo el tiempo de correccion.
- Diagnostico de lagunas de aprendizaje: el modelo puede analizar las respuestas de un estudiante y mapear los fallos a prerequisitos curriculares concretos, generando un perfil de dificultades util para planes de refuerzo personalizados.
- Asistencia a la planificacion docente: a partir de un estandar curricular, el modelo puede generar secuencias de preguntas guia, ejercicios de andamiaje y explicaciones alternativas adaptadas al nivel del curso.
- Generacion de material didactico multiformato: produccion de explicaciones, preguntas de practica y soluciones comentadas a partir de enunciados en texto o imagen, integrable en plataformas de e-learning.
- Investigacion educativa: el modelo sirve como base para experimentos sobre razonamiento pedagogico, analisis de misconceptions y evaluacion automatica de tutoria, dado que su licencia Apache 2.0 permite uso academico y comercial sin restricciones.
- Despliegue en infraestructura modesta: con 4,54B de parametros, puede servirse mediante vLLM con una unica GPU de gama alta o media-alta, lo que lo hace viable para pilotos en centros educativos o startups EdTech.

## Benchmarks y rendimiento

La model card incluye resultados declarados por el autor para la familia completa. La columna correspondiente a este modelo es la de 4B (etiquetada como OmniEdu-4B-Pro). Los valores son porcentajes, salvo LongTutor-T, que usa escala 1-5.

| Metrica | Omni-Edu-Pro-4B | Omni-Edu-Pro-9B | Omni-Edu-Pro-27B |
|---|---:|---:|---:|
| K12-Bench EM | 60,26% | 61,41% | 64,53% |
| K12-Bench F1 | 73,28% | 75,17% | 77,63% |
| MathFish Acc. | 84,61% | 84,20% | 86,60% |
| EDUMATH MaC | 88,00% | 92,39% | 93,50% |
| GAOKAO-Bench Full | 90,87% | 93,73% | 97,40% |
| EXAMS-V | 61,63% | 67,00% | 69,71% |
| MDK12-Bench Full | 58,82% | 62,07% | 67,76% |
| MathTutor-S | 93,37% | 88,95% | 90,06% |
| MathTutor-SH | 93,62% | 87,23% | 91,49% |
| MathTutor Overall | 92,33% | 91,01% | 92,76% |
| TutorBench | 51,07% | 53,16% | 59,69% |
| LongTutor-E | 67,45% | 68,30% | 78,41% |
| LongTutor-T | 2,34 | 2,55 | 2,96 |

Destaca que el modelo de 4B supera a los modelos mayores en MathTutor-S, MathTutor-SH y MathTutor Overall, y queda cerca en MathFish, mientras que pierde terreno en tareas de conocimiento amplio (GAOKAO-Bench, MDK12-Bench) y en tutoria conversacional larga (LongTutor, TutorBench). El model-index oficial no contiene entradas adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 16-24 GB para contextos moderados.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090 (24 GB) tambien es viable.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion adicional no documentada oficialmente, potencialmente en GPUs de 12-16 GB.
- Opciones de despliegue: transformers (clase `Qwen3_5ForConditionalGeneration` con `AutoProcessor`), vLLM con API compatible con OpenAI (ejemplo en el repositorio del proyecto). Soporte de llama.cpp, Ollama o TGI no documentado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-Edu-Pro-4B | 4,54B | no disponible | Tutoria K-12 multimodal con PPO | Apache 2.0 | Hugging Face |
| Omni-Edu-Pro-9B | no disponible | no disponible | Tutoria K-12 multimodal con PPO | Apache 2.0 | Hugging Face |
| Omni-Edu-Pro-27B | no disponible | no disponible | Tutoria K-12 multimodal con PPO | Apache 2.0 | Hugging Face |
| OmniEdu-4B (base) | 4B | no disponible | Modelo educativo base | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada, por lo que la comparativa se limita a la propia familia del modelo.

## Limitaciones y advertencias

- La model card indica explicitamente que las soluciones y el material instruccional generados deben ser revisados antes de usarse con estudiantes; no debe desplegarse como tutor autonomo sin supervision.
- Riesgo de alucinacion en contenidos curriculares y en la identificacion de misconceptions: no se documentan tasas de error ni mecanismos de verificacion.
- Idiomas soportados no declarados; el entrenamiento parece centrado en el sistema educativo chino (GAOKAO, EDUMATH), lo que puede limitar su adecuacion al curriculo espanol o europeo.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para conversaciones largas o documentos extensos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o robustez.
- El rendimiento en tutoria conversacional larga (LongTutor-T: 2,34 sobre 5) es bajo, lo que sugiere dificultades para mantener interacciones pedagogicas extendidas.
- La licencia Apache 2.0 permite uso comercial, pero el autor restringe el uso previsto a investigacion educativa, asistencia docente y aplicaciones de apoyo al aprendizaje.
- Requiere una version reciente de transformers con soporte para Qwen 3.5 y el uso obligatorio de la clase multimodal y el processor, incluso en conversaciones de solo texto.
- El template de chat debe configurarse con `enable_thinking=False`; no se detalla el comportamiento si se activa el modo de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-4B
- Modelo base: https://huggingface.co/lhpku20010120/Omni-Edu-4B
- Paper: https://arxiv.org/abs/2609.23088
- Pagina del proyecto: https://haolpku.github.io/Omni-Edu/
- Repositorio GitHub: https://github.com/haolpku/Omni-Edu
- Dataset: https://huggingface.co/datasets/lhpku20010120/Omni-Edu-Pro
- Coleccion de modelos: https://huggingface.co/collections/OpenDCAI/omniedu-pro
- Documentacion de Qwen3.5 en transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
- Ejemplo de despliegue con vLLM: https://github.com/haolpku/Omni-Edu#2-serve-an-openai-compatible-api-with-vllm
