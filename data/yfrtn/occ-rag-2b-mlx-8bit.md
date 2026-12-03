# yfrtn/OCC-RAG-2B-MLX-8bit

## Resumen

OCC-RAG-2B-MLX-8bit es una conversión a formato MLX de 8 bits del modelo occ-ai/OCC-RAG-2B, un modelo de 2.000 millones de parámetros afinado a partir de Qwen3.5-2B para responder preguntas de forma fiel sobre documentos recuperados. Lo publica el usuario yfrtn en Hugging Face, mientras que el modelo original y su entrenamiento corresponden al equipo de OCC AI. El repositorio solo cambia el formato de los pesos para que el modelo pueda ejecutarse en Macs con Apple Silicon mediante mlx-lm u oMLX.

El modelo resuelve un problema concreto de los sistemas RAG: obligar al modelo a contestar únicamente a partir de los pasajes proporcionados, citar los identificadores de los pasajes utilizados y devolver la etiqueta `UNANSWERABLE` cuando la respuesta no está en el contexto. Para ello emplea un chat template específico con un argumento `documents` y genera primero un razonamiento delimitado por etiquetas think y después una respuesta en JSON con los campos `status`, `sources`, `answer` y `full_answer`.

La relevancia de esta conversión es práctica: reduce los pesos a unos 2,0 GB, mantiene una ventana de contexto de 262.144 tokens según la configuración del modelo y permite desplegar un modelo de QA fiel sobre documentos en equipos de consumo con chip de Apple, sin GPU dedicada. La licencia es Apache 2.0, igual que la del modelo original. El modelo está pensado para texto (la torre de visión se descarta en la conversión) y declara soporte de inglés y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (arquitectura `qwen3_5`), conversión MLX; torre de visión descartada (solo texto) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (según configuración del modelo) |
| Tipos de cuantizacion | 8 bits, tamaño de grupo 64 (8,5 bits por peso); el original está en bfloat16 |
| Idiomas soportados | Inglés y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); existe GGUF oficial del modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Qwen3.5 con 1.881.825.088 parámetros, afinado desde Qwen3.5-2B por el equipo de OCC AI mediante un proceso de mid-training sintético descrito en el artículo *Trust the Context, Not the Weights: Faithful Multi-Hop QA via Synthetic Mid-Training* (EMNLP 2026 System Demonstrations). El objetivo del entrenamiento es que el modelo dependa del contexto recuperado en lugar de sus pesos paramétricos, de ahí el título del paper. Esta conversión concreta no reentrena nada: solo transforma los pesos de bfloat16 a MLX de 8 bits con `mlx_lm convert` (el incluido en oMLX), con tamaño de grupo 64, lo que da 8,5 bits por peso y un repositorio de unos 2,0 GB.

La innovación principal no está en la arquitectura sino en el formato de interacción: el chat template recibe un argumento `documents` con los pasajes y el modelo fue entrenado con tokens de fuente dedicados, por lo que pegar los pasajes en el mensaje de usuario funciona peor. La generación sigue un esquema de razonamiento previo (etiquetas think) seguido de una salida JSON estructurada con estado, fuentes citadas y respuesta. Se recomienda decodificación greedy (temperatura 0). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento extractivo orientado a QA sobre documentos.
- Question answering fiel: responde solo con los pasajes proporcionados y cita los identificadores de los pasajes utilizados.
- Abstención explícita: devuelve `UNANSWERABLE` cuando la respuesta no está en el contexto, en lugar de inventarla.
- Salida estructurada en JSON con campos `status`, `sources`, `answer` y `full_answer`.
- Modo de razonamiento previo delimitado por etiquetas think antes de la respuesta final.
- Soporte multilingüe limitado a inglés y ruso (el ruso está verificado de forma empírica por el autor de la conversión, aunque el entrenamiento original reporta benchmarks solo en inglés).
- Manejo de contexto largo: ventana de 262.144 tokens, útil para introducir muchos pasajes en una sola consulta.
- Capacidad de responder preguntas contrafactuales cuando el pasaje se ha editado (por ejemplo, cambiar "tres años" por "cinco años" y responder "cinco años").
- No soporta visión (torre descartada), ni tool calling ni function calling según la información disponible.

## Casos de uso

- Asistencia legal sobre normativa: el modelo responde preguntas sobre artículos concretos de códigos y leyes citando el artículo utilizado; el autor de la conversión lo probó con el Código Civil, el Código de Matrimonio y Familia, la ley de contabilidad y la ley de veterinaria de Kazajistán, con 12 de 12 respuestas correctas en una prueba reducida.
- Pipeline RAG completo en producción: combinado con chunking por artículos y búsqueda híbrida (BM25 + EmbeddingGemma), alcanzó 20 de 24 respuestas correctas sobre el Código Laboral de Kazajistán en la prueba del autor, con 5 de 5 trampas correctamente marcadas como `UNANSWERABLE`.
- Atención al cliente sobre base documental: al devolver `UNANSWERABLE` cuando no hay respuesta en los pasajes, evita respuestas inventadas en consultas fuera de alcance, lo que reduce el riesgo de información errónea en atención automatizada.
- Despliegue local en Mac: con unos 2,0 GB de pesos en 8 bits, puede ejecutarse en un Mac con Apple Silicon mediante mlx-lm u oMLX sin GPU dedicada, adecuado para prototipos, demos y uso personal.
- Verificación de citas documentales: la salida JSON con `sources` permite auditar qué pasaje respalda cada respuesta, útil en flujos de revisión humana o en sistemas que exigen trazabilidad.
- Extracción de datos concretos de contratos o normativa: preguntas directas sobre plazos, edades, fechas o cuantías se responden citando el artículo; el autor advierte que los números escritos con palabras son un punto débil y conviene revisarlos contra el artículo citado.
- Evaluación de pipelines de recuperación: como el modelo es el mismo en todas las pruebas del benchmark del autor, sirve para medir el efecto del chunking y del motor de búsqueda sobre la calidad final, aislando la variable de recuperación.

## Benchmarks y rendimiento

El autor de la conversión no reporta benchmarks estándar (MMLU, HumanEval, GSM8K) y el modelo original solo publica benchmarks en inglés según la model card. Los datos disponibles son pruebas empíricas del autor de la conversión:

| Prueba | Contexto | Resultado |
|---|---|---|
| Comprobación rápida en ruso (12 preguntas) | Artículos de leyes de Kazajistán, 2-3 pasajes por pregunta | 12/12 correctas (5 hechos directos, 3 comprensión lectora, 3 trampas `UNANSWERABLE`, 1 contrafactual) |
| Código Laboral RK, pipeline A (chunks de 1500 caracteres + BM25) | 24 preguntas + 5 trampas | 14/24 correctas, 1 incorrecta, 5/5 trampas |
| Código Laboral RK, pipeline B (chunks por artículo + BM25) | 24 preguntas + 5 trampas | 13/24 correctas, 1 incorrecta, 5/5 trampas |
| Código Laboral RK, pipeline C (chunks por artículo + BM25 + EmbeddingGemma) | 24 preguntas + 5 trampas | 20/24 correctas, 1 incorrecta, 5/5 trampas |
| Código Laboral RK, pipeline D (chunks por artículo + solo EmbeddingGemma) | 24 preguntas + 5 trampas | 20/24 correctas, 2 incorrectas, 5/5 trampas |
| Código Penal (parte especial) y Código Tributario RK, artículo correcto + 4 distractores | 38 preguntas (29 hechos, 7 trampas, 2 contrafactuales) | 37/38 correctas |
| Código Penal y Código Tributario RK, BM25 sobre todos los artículos | 36 preguntas | 35/36 correctas |

El autor indica que la versión MLX de 8 bits y el GGUF Q4_K_M oficial dieron respuestas prácticamente idénticas en sus pruebas. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 2,0 GB para los pesos en 8 bits, más la memoria para el contexto y la caché KV; con contexto de 262.144 tokens el consumo de caché puede ser elevado y conviene limitar la longitud efectiva en producción.
- Hardware objetivo: Macs con Apple Silicon (M1, M2, M3, M4 y posteriores) mediante mlx-lm u oMLX; el formato MLX no está pensado para GPUs NVIDIA.
- GPU dedicadas: no aplica para este formato; para GPUs NVIDIA habría que usar el modelo original en bfloat16 o el GGUF oficial.
- Cabe en GPU de consumo: en el ecosistema Apple, sí; en GPUs de consumo NVIDIA habría que recurrir a otras conversiones (GGUF) del modelo base.
- Opciones de despliegue: mlx-lm y oMLX para este repositorio; llama.cpp con el GGUF oficial de occ-ai; el modelo original en bfloat16 para otros entornos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCC-RAG-2B-MLX-8bit (este) | ~1,88 mil millones | 262.144 tokens | QA fiel sobre documentos con citas y abstención, en formato MLX 8 bits | Apache 2.0 | Hugging Face, formato MLX |
| occ-ai/OCC-RAG-2B (original) | ~1,88 mil millones | 262.144 tokens | Mismo modelo en bfloat16 | Apache 2.0 | Hugging Face |
| occ-ai/OCC-RAG-2B-GGUF | ~1,88 mil millones | 262.144 tokens | Mismo modelo en GGUF para llama.cpp | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (modelo base) | ~2 mil millones | No disponible | Modelo generalista de texto | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara inglés y ruso; no hay garantía de calidad en castellano ni en otros idiomas.
- Punto débil documentado: los números escritos con palabras. El autor reporta un caso en el que respondió "20 horas" cuando el texto decía "ciento veinte", y dos ocasiones en las que tomó una norma vecina con un plazo distinto; conviene verificar las cifras contra el artículo citado.
- Es cauteloso con preguntas amplias: por ejemplo, "¿cuántos días de vacaciones tengo?" devuelve `UNANSWERABLE` si el código lista varios tipos de permiso; funciona mejor con preguntas específicas.
- Riesgo de alucinación reducido pero no nulo: el entrenamiento está orientado a la abstención y en las pruebas del autor acertó 19 de 19 trampas, pero no hay garantía fuera de ese dominio.
- Los pasajes deben pasarse por el argumento `documents` del chat template; pegarlos en el mensaje de usuario funciona peor porque el modelo se entrenó con tokens de fuente dedicados.
- Se recomienda decodificación greedy (temperatura 0); no se documenta el comportamiento con muestreo.
- La conversión descarta la torre de visión: el modelo es solo texto.
- Los benchmarks del autor son pruebas reducidas sobre legislación de Kazajistán y no constituyen una evaluación exhaustiva; los contextos largos con muchos pasajes y el razonamiento multiartículo en ruso no se probaron.
- Licencia Apache 2.0, que permite uso comercial, pero el autor recomienda revisar la salida antes de usarla en documentos oficiales.
- El repositorio tiene pocas descargas (48) y ningún like en el momento de la consulta, lo que indica adopción muy limitada.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/yfrtn/OCC-RAG-2B-MLX-8bit
- Modelo original: https://huggingface.co/occ-ai/OCC-RAG-2B
- GGUF oficial: https://huggingface.co/occ-ai/OCC-RAG-2B-GGUF
- Código y paper del modelo: https://github.com/optimal-cognitive-core/OCC-RAG
- Pipeline de evaluación kz-law-rag: https://github.com/YFrtn/kz-law-rag
