# seekerhuang/hintfork

## Resumen

HintFork es un conjunto de dos adaptadores LoRA para el modelo vision-lenguaje Qwen2.5-VL-7B-Instruct, desarrollados por el usuario seekerhuang. El objetivo es mejorar el razonamiento matemático y visual del modelo base en tareas de geometría y matematicas de nivel preuniversitario, mediante una técnica de entrenamiento que convierte las pistas de un profesor en hipótesis verificables. Se publica como adaptadores (no como modelo completo) que deben aplicarse sobre una revisión fija del modelo base.

La propuesta metodológica es el núcleo del proyecto: en lugar de imitar directamente las respuestas del profesor, el estudiante genera un prefijo de razonamiento y el profesor propone un siguiente paso breve condicionado a premisas visuales adicionales. El estudiante muestrea continuaciones que empiezan por ese paso y continuaciones alternativas, y la diferencia de recompensa indica si el paso ayudó. En inferencia, el estudiante razona solo a partir de la imagen y la pregunta, sin acceso al profesor.

Cada adaptador contiene 40,7 millones de parámetros (rango LoRA 16, alpha 32) aplicados sobre las proyecciones de atención y MLP del modelo de lenguaje y sobre el fusionador visual. El proyecto es relevante para investigadores interesados en destilación de razonamiento multimodal y en el ajuste eficiente de modelos vision-lenguaje de 7B con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformer vision-lenguaje Qwen2.5-VL-7B-Instruct |
| Parametros totales | 40,7 M por adaptador (sobre el modelo base de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos publicados en PyTorch, no GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`adapters.pt`) |

## Arquitectura y entrenamiento

HintFork no es un modelo independiente sino un par de adaptadores LoRA de rango 16 y alpha 32, con 40,7 M de parámetros cada uno, inyectados en las proyecciones de atención y MLP del modelo de lenguaje de Qwen2.5-VL-7B-Instruct y en el fusionador visual (vision merger). El cargador de HintFork aplica los pesos PyTorch sobre una revisión fija del modelo base (commit cc594898137f460bfe9f0759e9844b3ce807cfb5).

El entrenamiento sigue un esquema de destilación con recompensa diferencial: en un prefijo generado por el estudiante, un profesor con premisas visuales adicionales propone un siguiente paso corto; el estudiante muestrea respuestas que comienzan por ese paso y respuestas procedentes de otras continuaciones, y la diferencia de recompensa entre ambos grupos indica si el paso fue útil. Los dos adaptadores se entrenan por separado sobre Geometry3K (`geo`) y MMK12 (`mmk`). La model card menciona refuerzo por aprendizaje (reinforcement-learning) entre las etiquetas, aunque no se detallan hiperparámetros de RL, número de tokens de entrenamiento ni composición exacta del dataset más allá de los dos conjuntos citados.

## Capacidades

- Razonamiento matemático multimodal sobre imágenes: resuelve problemas de geometría y matemáticas preuniversitarias a partir de una imagen y una pregunta.
- Generación de solución paso a paso más respuesta final, con formato de razonamiento explícito.
- Razonamiento visual: interpretación de diagramas, figuras geométricas y anotaciones en imagen.
- Dos especializaciones separadas: `geo` (Geometry3K) y `mmk` (MMK12), seleccionables en carga.
- Inferencia sin profesor: en producción el estudiante razona solo con imagen y pregunta.
- Capacidades heredadas del modelo base Qwen2.5-VL-7B-Instruct (conversación imagen-texto, seguimiento de instrucciones), sujetas a la revisión fijada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado específicamente.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Resolución automática de problemas de geometría: el adaptador `geo` recibe la figura y el enunciado y devuelve solución y respuesta final, adecuado para bancos de ejercicios de Geometry3K.
- Tutoría matemática con imágenes: un sistema educativo puede enviar la foto de un problema de nivel preuniversitario al adaptador `mmk` y obtener un razonamiento paso a paso para mostrar al alumno.
- Evaluación y corrección de exámenes visuales: procesar lotes de problemas con figuras y comparar la respuesta final generada con la solución de referencia mediante el `score` del pipeline.
- Investigación en destilación de razonamiento: replicar el esquema profesor-estudiante con recompensa diferencial sobre otros dominios o datasets, usando el código publicado como base.
- Benchmarking de razonamiento multimodal: usar los adaptadores como línea base especializada en matemáticas visuales frente a MathVerse, MathVista, MathVision, WeMath y HallusionBench.
- Ajuste eficiente con recursos limitados: servir el modelo base de 7B con un adaptador de 40,7 M permite cambiar de especialidad (geo/mmk) sin recargar el modelo completo.
- Prototipado de asistentes STEM sobre imagen: integrar el pipeline de inferencia en una aplicación que reciba capturas de pizarras o apuntes y genere explicaciones.

## Benchmarks y rendimiento

| Adaptador | Dataset de entrenamiento | Precisión ID (%) | Media OOD (%) |
|---|---|---:|---:|
| `geo` | Geometry3K | 50,08 | 57,90 |
| `mmk` | MMK12 | 68,44 | 58,89 |

La precisión ID se mide sobre el split reservado del dataset correspondiente. La media OOD pondera por igual MathVerse, MathVista, MathVision, WeMath y HallusionBench. No se han publicado en la información disponible resultados desglosados por benchmark ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 7B, por lo que en precisión completa (bf16/fp16) requiere del orden de 14-16 GB solo para pesos, más memoria para activaciones y el procesador visual.
- GPU recomendadas: el ejemplo de uso ejecuta la inferencia en una sola GPU con CUDA; se requiere Linux, Python 3.11 y CUDA (rueda `cu128` de PyTorch 2.11.0).
- ¿Cabe en GPU de consumo? No confirmado en la información; por tamaño del modelo base (7B) es plausible en GPUs de 24 GB en cuantización, pero el pipeline publicado usa pesos PyTorch sin cuantización documentada.
- Opciones de despliegue: el proyecto proporciona su propio CLI (`python -m hintfork infer` / `score`), con descarga de modelo, adaptador y datos mediante `hf auth login`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| HintFork (`geo`/`mmk`) | 40,7 M de adaptador sobre base 7B | No disponible | LoRA de razonamiento matemático visual sobre Qwen2.5-VL-7B | Apache 2.0 |
| Qwen2.5-VL-7B-Instruct (base) | 7B | No disponible en la información | Vision-lenguaje generalista | Apache 2.0 (según modelo base) |
| Otros adaptadores LoRA para razonamiento multimodal | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados comparativos numéricos frente a alternativas de la misma categoría, por lo que la comparación cuantitativa se indica como no disponible.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere descargar y aplicar los pesos sobre una revisión concreta del modelo base Qwen2.5-VL-7B-Instruct; usar otra revisión puede invalidar los resultados.
- Rendimiento limitado: precisión ID de 50,08 % en Geometry3K y 68,44 % en MMK12, lo que implica una tasa de error considerable en uso real.
- La evaluación OOD es una media agregada sobre cinco benchmarks; no se publican desgloses, por lo que no se puede conocer el comportamiento en cada tarea concreta.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en pasos intermedios de razonamiento matemático y en la lectura de diagramas.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto fuera del inglés de los datasets de entrenamiento.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre Geometry3K y MMK12, puede heredar los sesgos de distribución de esos conjuntos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datasets de entrenamiento por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado, sin comunidad que reporte problemas.
- El pipeline de referencia exige Linux, Python 3.11 y CUDA, y el acceso a código, pesos y datos requiere autenticación con Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seekerhuang/hintfork
- Código: https://github.com/seekerhuang/HintFork
- Dataset de evaluación ID: https://huggingface.co/datasets/seekerhuang/hintfork-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct/tree/cc594898137f460bfe9f0759e9844b3ce807cfb5
- Instrucciones OOD: https://github.com/seekerhuang/HintFork#ood-inference-and-scoring
