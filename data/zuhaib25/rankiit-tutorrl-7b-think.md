# Zuhaib25/rankiit-tutorrl-7b-think

## Resumen

TutorRL-7B-think es un ajuste fino de Qwen/Qwen2.5-7B-Instruct desarrollado por el equipo de investigación de la ETH Zurich (repositorio eth-lre) en el marco del proyecto *From Problem-Solving to Teaching Problem-Solving*. A diferencia de un modelo orientado a resolver problemas, este variante está alineado para actuar como tutor de matemáticas: guía al estudiante mediante preguntas socráticas, estructura el razonamiento y, cuando resulta pedagógicamente útil, retiene la solución final en lugar de entregarla directamente.

El modelo se entrena con aprendizaje por refuerzo (GRPO) sobre un entorno sintético de aula multi-turno, sin necesidad de datos etiquetados por humanos. Esta publicación corresponde al checkpoint subido por el usuario Zuhaib25 con el identificador rankiit-tutorrl-7b-think, derivado del modelo original eth-nlped/TutorRL-7B-think. Cuenta con 7.615.616.512 parámetros en formato safetensors, licencia Apache 2.0 y una ventana de contexto heredada de la familia Qwen2.5.

Su relevancia actual reside en la creciente demanda de modelos educativos que no se limiten a dar respuestas correctas, sino que modelen el proceso de aprendizaje. La variante "think" incorpora contenido de razonamiento oculto delimitado por etiquetas think, lo que permite separar el razonamiento interno de la respuesta pedagógica visible al estudiante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2, un transformer decoder-only denso de 7.6 mil millones de parámetros. Sobre esta base se aplica un ajuste fino con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization) en un entorno sintético de aula multi-turno. El dataset declarado es SynthLabsAI/Big-Math-RL-Verified, utilizado para construir las interacciones de tutoría. El proceso no requiere anotación humana: la recompensa se diseña a partir de principios pedagógicos (andamiaje del razonamiento, uso de preguntas socráticas, retención estratégica de la solución final).

La innovación principal es el enfoque de alineamiento pedagógico sin datos etiquetados, descrito en el paper arXiv:2505.15607. La variante "think" permite generar contenido de razonamiento oculto entre etiquetas think antes de producir la respuesta visible, lo que facilita separar el proceso interno de la interacción con el estudiante. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto conversacional orientada a tutoría matemática.
- Diálogo socrático multi-turno: formula preguntas guía en lugar de dar la solución directa.
- Andamiaje del razonamiento: descompone problemas en pasos manejables para el estudiante.
- Retención estratégica de la solución final cuando resulta pedagógicamente beneficioso.
- Modo de razonamiento oculto mediante etiquetas think, que separa el proceso interno de la respuesta visible.
- Soporte de plantilla de chat (apply_chat_template) para conversaciones con roles.
- Capacidades matemáticas heredadas de Qwen2.5-7B-Instruct, reorientadas hacia la enseñanza.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Tutoría interactiva de matemáticas: el modelo gestiona diálogos multi-turno con un estudiante, guiándole mediante preguntas en lugar de resolver el ejercicio, lo que encaja con su alineamiento pedagógico por GRPO.
- Generación de diálogos socráticos para investigación educativa: permite producir corpus de interacciones tutor-estudiante para estudiar alineamiento pedagógico de LLMs sin necesidad de anotación humana.
- Asistente de refuerzo en plataformas de aprendizaje: se integra como capa de apoyo que ofrece pistas graduadas y verifica la comprensión del alumno antes de avanzar.
- Formación de docentes: genera ejemplos de cómo estructurar el andamiaje de un problema matemático, útil en materiales de capacitación.
- Evaluación de razonamiento matemático: la variante think permite inspeccionar el proceso interno del modelo separado de la respuesta final, útil para auditar la calidad del razonamiento.
- Investigación en alineamiento con RL: sirve como referencia reproducible del framework PedagogicalRL para experimentos con GRPO en dominios educativos.
- Prototipos de chatbots educativos: base para productos de tutoría que requieran un tono pedagógico y no meramente resolutivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 18-20 GB.
- Cuantización a 8 bits: en torno a 8 GB de VRAM; cuantización a 4 bits: en torno a 4-5 GB, aunque los tipos exactos no se detallan en la información disponible.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo con cuantización (RTX 3060 12 GB en 4 bits, RTX 4090 en fp16).
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se confirma disponibilidad de GGUF en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TutorRL-7B-think | 7,6 B | no disponible | Tutor matemático con RL (GRPO) | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (según modelo base) | Asistente generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B-Instruct | 7,6 B | 4.096 tokens (según modelo base) | Resolución de matemáticas | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5-Math-7B-Instruct es especialmente relevante: mientras este último está optimizado para resolver problemas, TutorRL-7B-think está optimizado para enseñar a resolverlos. No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar la diferencia de rendimiento.

## Limitaciones y advertencias

- Modelo especializado en tutoría matemática; su rendimiento en tareas generales puede degradarse respecto al Qwen2.5-7B-Instruct original.
- Riesgo de alucinación en pasos matemáticos intermedios, especialmente si el estudiante introduce premisas erróneas.
- No se documentan los sesgos conocidos del modelo en la información disponible; al heredar de Qwen2.5, puede arrastrar sesgos del corpus original.
- Idiomas soportados no confirmados; el entrenamiento parece centrado en inglés según la model card, por lo que el rendimiento en castellano no está garantizado.
- Ventana de contexto no confirmada en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la model card enlaza una licencia adicional del repositorio PedagogicalRL; conviene revisar ambas antes de desplegar en producción.
- El identificador del repositorio (Zuhaib25/rankiit-tutorrl-7b-think) difiere del modelo original (eth-nlped/TutorRL-7B-think) citado en la model card; verificar la procedencia antes de usar en producción.
- El modo think requiere parsear las etiquetas think para separar razonamiento interno de respuesta visible; un manejo incorrecto puede filtrar contenido interno al usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/Zuhaib25/rankiit-tutorrl-7b-think
- Modelo original citado: https://huggingface.co/eth-nlped/TutorRL-7B-Instruct (referenciado como eth-nlped/TutorRL-7B-think en la model card)
- Paper: https://arxiv.org/abs/2505.15607
- Repositorio del proyecto: https://github.com/eth-lre/PedagogicalRL
- Licencia del framework: https://github.com/eth-lre/PedagogicalRL/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/SynthLabsAI/Big-Math-RL-Verified
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
