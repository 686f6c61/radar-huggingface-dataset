# what-the-sid/tallymem

## Resumen
Tallymem es un modelo de embeddings de texto de 23 millones de parámetros, con vectores de 768 dimensiones, desarrollado por what-the-sid. Está afinado a partir de MongoDB/mdbr-leaf-ir y su único propósito es localizar el hecho almacenado o el mensaje previo que responde a una pregunta en lenguaje natural. Forma parte del proyecto Tallymem, una capa de memoria embebida para aplicaciones y agentes de IA pensada para ejecutarse en CPU.

Su relevancia práctica radica en que un modelo de este tamaño (~23 M de parámetros, 128 tokens de contexto) ofrece resultados competitivos con modelos de embeddings mucho mayores (Qwen3-Embedding-0.6B y 4B) en tareas de recuperación sobre hechos cortos y conversaciones, sin necesidad de GPU ni de PyTorch. Se distribuye en formato ONNX, con versiones en precisión completa (92 MB) y cuantizada a int8 (23 MB), y se integra mediante la librería Tallymem.

El modelo fue publicado en diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en Hugging Face; los resultados reportados provienen únicamente del autor y no han sido reproducidos de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embedding de frases basado en MongoDB/mdbr-leaf-ir); pooling por media de tokens + capa lineal final + normalización a longitud unitaria |
| Parámetros totales | 23 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | FP (model.onnx, 92 MB) e int8 (model_int8.onnx, 23 MB) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, model_int8.onnx) + tokenizer.json + tallymem_model.json |
| Dimensión del embedding | 768 (vectores unitarios) |
| Entrada / salida | input_ids, attention_mask → embedding |
| Librería | ONNX Runtime (sin PyTorch, sin GPU) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
El modelo es un encoder transformer de 23 millones de parámetros derivado por fine-tuning de MongoDB/mdbr-leaf-ir, que a su vez formaba parte de un pipeline de recuperación de información. Cada archivo ONNX recibe `input_ids` y `attention_mask`, calcula la media de los vectores de tokens, aplica la capa lineal final y normaliza el resultado a longitud unitaria para producir un vector de 768 dimensiones. El límite de 128 tokens está registrado en `tallymem_model.json`.

El fine-tuning se realizó durante 8.000 pasos con pérdida contrastiva (negativos in-batch más un negativo duro por ejemplo), batch size de 256, learning rate de 2e-5 y en una única GPU. La mitad de los ejemplos de entrenamiento consistían en pares pregunta-hecho construidos a partir de datasets públicos de hechos; la otra mitad, en preguntas sobre conversaciones multis sesión sintéticas generadas por modelos de lenguaje. LongMemEval y LoCoMo se reservaron exclusivamente para evaluación, y todos los tipos de hecho presentes en el conjunto de test de EntityQuestions fueron excluidos del entrenamiento. El modelo se complementa con la capa de conteo de Tallymem, que se adapta a los datos almacenados sin entrenamiento adicional y permite descartar nombres de hablante al construir la consulta.

## Capacidades
- Generación de embeddings de 768 dimensiones para búsqueda semántica y recuperación.
- Localización de hechos almacenados y mensajes previos a partir de preguntas en lenguaje natural.
- Similitud semántica de frases (pipeline `sentence-similarity`).
- Recuperación sobre conversaciones multiturno cortas (hasta ~490 turnos por conversación en las pruebas reportadas).
- Detección de preguntas sin respuesta en la memoria almacenada: la combinación con Tallymem rechaza el 99,4 % de preguntas sobre hechos nunca guardados en las pruebas de hechos cortos.
- Funcionamiento en CPU mediante ONNX Runtime, sin dependencias de PyTorch ni de GPU.
- Versión int8 con aproximadamente el doble de velocidad por consulta a cambio de una pequeña pérdida de precisión.

## Casos de uso
- **Memoria a largo plazo de agentes de IA**: el modelo permite que un agente recupere hechos aprendidos en sesiones anteriores mediante `mem.add(...)` y `mem.ask(...)`; la capa de conteo de Tallymem lo adapta al contenido almacenado sin reentrenar.
- **Recuperación de hechos en asistentes personales**: para preguntas del tipo "¿qué come Maya?", el modelo encuentra la afirmación relevante en un almacén de unos 600 hechos con una tasa de acierto del 98 % y rechaza preguntas sin evidencia con un 99,4 % de precisión (datos del autor).
- **Sistemas de búsqueda en conversaciones guardadas**: con hasta 128 tokens por consulta y capacidad de manejar ~490 turnos por conversación, sirve para localizar el turno que responde a una pregunta en historiales de chat.
- **Enrutamiento y deduplicación de conocimiento**: los embeddings unitarios de 768 dimensiones permiten detectar duplicados o hechos equivalentes antes de insertarlos en la memoria de la aplicación.
- **Aplicaciones en edge o entornos sin GPU**: al ejecutarse en CPU con ONNX Runtime y ocupar 92 MB (23 MB en int8), se puede desplegar en portátiles, contenedores sin acelerador o dispositivos con recursos limitados.
- **Moderación de disponibilidad de evidencia en RAG**: combinar la puntuación de similitud con la capa Tallymem permite decidir si la memoria contiene evidencia suficiente antes de delegar la respuesta a un LLM.
- **Deduplicación de hechos extraídos por LLM en pipelines de extracción**: al comparar vectores de hechos procedentes de distintas sesiones se detectan afirmaciones repetidas o redundantes.

## Benchmarks y rendimiento
Los resultados proceden exclusivamente del autor y se midieron en CPU.

**LongMemEval (small), 470 preguntas con respuesta, ~490 turnos cada una** (porcentaje de preguntas cuyo turno de evidencia está en los primeros k resultados):

| Modelo | Top 5 | Top 10 |
|---|---|---|
| BM25 | 79,6 | 86,2 |
| MongoDB/mdbr-leaf-ir (modelo de partida) | 72,8 | 86,2 |
| Qwen3-Embedding-0.6B | 91,5 | 96,0 |
| Qwen3-Embedding-4B | 89,1 | 95,7 |
| Este modelo en solitario | 88,7 | 96,6 |
| Tallymem con este modelo | 91,3 | 96,6 |
| Tallymem con `model_int8.onnx` | 90,6 | 96,4 |

**LoCoMo, 1.531 preguntas con evidencia** (porcentaje con toda la evidencia en el top 30):

| Modelo | Evidencia completa en top 30 |
|---|---|
| MongoDB/mdbr-leaf-ir | 70,6 |
| Qwen3-Embedding-0.6B | 71,8 |
| Qwen3-Embedding-4B | 68,8 |
| Este modelo en solitario | 64,5 |
| Tallymem con este modelo | 76,4 |

**Hechos cortos** (12.126 hechos de EntityQuestions en almacenes de ~600): Tallymem con este modelo acierta el hecho correcto el 98 % de las veces y rechaza el 99,4 % de las preguntas sobre hechos nunca almacenados.

## Requisitos de hardware
- **VRAM**: no requiere GPU; la inferencia se diseña para CPU. En GPU, la huella sería del orden de decenas o centenas de MB (92 MB de pesos en FP o 23 MB en int8), aunque no se han publicado cifras.
- **GPU recomendadas**: no disponible (el modelo está pensado para ejecutarse en CPU con ONNX Runtime).
- **GPU de consumo**: no aplica; el diseño no depende de GPU. Cabe en cualquier equipo con ONNX Runtime instalado.
- **Opciones de despliegue**: ONNX Runtime directamente o a través de la librería Tallymem (`Memory(model="path/to/folder")`). Para usar la versión int8 basta con dejar solo `model_int8.onnx` en la carpeta del modelo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no se publican cifras absolutas. El autor indica que la versión int8 es "aproximadamente el doble de rápida por pregunta" que la versión en precisión completa, y que la cuantización reduce los pesos de 92 MB a 23 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LongMemEval Top 10 | LoCoMo top 30 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tallymem (este modelo + capa Tallymem) | 23 M | 128 tokens | 96,6 | 76,4 | Apache 2.0 | ONNX, HF + GitHub |
| MongoDB/mdbr-leaf-ir (modelo base) | no disponible | no disponible | 86,2 | 70,6 | no disponible | Hugging Face |
| Qwen3-Embedding-0.6B | ~0,6 B | no disponible en la información | 96,0 | 71,8 | no disponible | Hugging Face |
| Qwen3-Embedding-4B | ~4 B | no disponible en la información | 95,7 | 68,8 | no disponible | Hugging Face |

## Limitaciones y advertencias
- **Solo inglés**: el modelo no está entrenado ni evaluado para otros idiomas.
- **Dominio restringido**: entrenado y probado con hechos cortos y mensajes de chat; no se han probado catálogos de productos, documentos largos ni código.
- **Sensible al formato de la conversación**: en LoCoMo, el modelo en solitario empeora respecto a su base (64,5 frente a 70,6) porque los nombres de hablante al inicio de cada turno confunden la recuperación; es la capa Tallymem la que los desactiva al construir la consulta, lo que exige usar el modelo dentro de ese pipeline para obtener el 76,4.
- **Preguntas reformuladas**: las preguntas parafraseadas de forma laxa suelen colocar el hecho correcto primero, pero con una puntuación de similitud baja, lo que afecta a umbrales fijos.
- **Ventana de 128 tokens**: las consultas o hechos más largos deben truncarse, con la consiguiente pérdida de información.
- **Riesgo de alucinación**: al ser un modelo de recuperación no genera texto; el riesgo de respuestas incorrectas depende del LLM que consuma los hechos recuperados. La combinación con Tallymem reduce falsos positivos (99,4 % de rechazo en hechos nunca almacenados), lo que mitiga una de las fuentes de error.
- **Validación independiente ausente**: todos los números proceden del autor; no hay reproducciones por terceros y el repositorio tiene 0 descargas y 0 likes en el momento de la ficha.
- **Licencia**: Apache 2.0, la misma del modelo base, por lo que el uso comercial está permitido con las obligaciones habituales de atribución.
- **Ecosistema**: la integración documentada principal es la librería Tallymem; no hay soporte documentado para servidores de inferencia habituales.

## Enlaces
- Hugging Face: https://huggingface.co/what-the-sid/tallymem
- Modelo base: https://huggingface.co/MongoDB/mdbr-leaf-ir
- Repositorio Tallymem: https://github.com/what-the-sid/tallymem
- Conjunto de evaluación LongMemEval: no disponible en la información proporcionada
- Conjunto de evaluación LoCoMo: no disponible en la información proporcionada
- Benchmark EntityQuestions: no disponible en la información proporcionada
