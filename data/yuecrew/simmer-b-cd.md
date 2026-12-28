# YueCrew/simmer-b-cd

## Resumen

Simmer-B CD (`YueCrew/simmer-b-cd`) es un codificador dual video-texto desarrollado por YueCrew y presentado en el paper "Simmer: A Scalable Pretraining Recipe for Video-Text Encoders" (NeurIPS 2026). Su tarea principal es el recuperacion cero-shot de video y texto (video-text retrieval): dado un vídeo y una colección de frases, calcula similitudes en un espacio latente compartido para ordenar los pares más plausibles, y viceversa.

El modelo se entrena en dos fases: preentrenamiento sobre subtítulos sintéticos de vídeos de InternVid y una fase de cooldown con subtítulos de Molmo2-Cap. La arquitectura combina un codificador de imagen congelado SigLIP2-B/16-256 (no incluido en el repositorio, descargado por el código) y un codificador de texto basado en Gemma 3 270M modificado mediante entrenamiento, junto con el módulo que proyecta ambos a un espacio común y un módulo de agregación temporal sobre frames de vídeo.

El interés práctico del modelo radica en que, con unos 350 millones de parámetros totales y 1,4 GB de pesos en safetensors, ofrece un recuperador vídeo-texto ligero desplegable en hardware modesto, con una puntuación media de R@1 de 57,1 en siete benchmarks estándar de recuperación. La licencia es Apache 2.0 salvo los tensores del codificador de texto (`text.encoder.*`), sujetos a los términos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual video-texto; imagen SigLIP2-B/16-256 congelado + codificador de texto Gemma 3 270M modificado |
| Parametros totales | 350.048.770 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0, excepto los tensores `text.encoder.*` (Gemma Terms of Use) |
| Formato de pesos | safetensors |

Otros metadatos relevantes: framework de entrenamiento/inferencia JAX (tag `jax`), tamaño del repositorio 1,4 GB, pipeline `no disponible`, descargas 6 y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

Simmer-B CD es un codificador dual de tipo contraste. La rama de imagen utiliza SigLIP2-B/16-256, congelado durante todo el proceso, que se descarga desde su publicación oficial; el repositorio no incluye esos pesos. La rama de texto parte de Gemma 3 270M, que se ajusta durante el entrenamiento (los tensores `text.encoder.*`). El vídeo se procesa como 16 frames a 256x256 píxeles según el ejemplo de uso de la model card, y los embeddings de vídeo y de texto se comparan mediante la función `similarity`, que devuelve una matriz de puntuaciones del tipo [n vídeos, m frases].

El entrenamiento sigue una receta en dos etapas descrita en el paper: un preentrenamiento a gran escala sobre subtítulos sintéticos generados para vídeos de `OpenGVLab/InternVid` y una fase de cooldown sobre subtítulos de `allenai/Molmo2-Cap`. La model card no detalla el número de tokens de entrenamiento, la composición exacta de los subtítulos sintéticos ni si se emplearon técnicas de alineación adicionales (RLHF, DPO u otras). El código de entrenamiento e inferencia se publica en el repositorio GitHub de YueCrew.

## Capacidades

- Recuperación texto a vídeo: dado un texto, ordena un conjunto de vídeos candidatos por similitud en el espacio multimodal.
- Recuperación vídeo a texto: dado un vídeo, ordena un conjunto de frases candidatas.
- Cálculo de similitudes por lotes entre N vídeos y M textos (`model.similarity(video, text)`).
- Procesamiento de vídeo como secuencia de 16 frames a resolución 256x256.
- Inferencia en JAX a través de la librería `simmer` (funciones `load_model`, `load_video`, `embed_video` y `embed_text`).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión de imagen fija fuera del pipeline de vídeo, audio ni modo de razonamiento.
- No se dispone de información sobre capacidades multilingües más allá del uso de un codificador de texto basado en Gemma 3 270M.

## Casos de uso

- Búsqueda semántica en archivos audiovisuales: indexar los embeddings de vídeo de una videoteca y recuperar clips a partir de consultas en lenguaje natural gracias al espacio latente compartido entre vídeo y texto.
- Moderación de contenido: comparar vídeos subidos con frases que describan contenido prohibido y usar las puntuaciones de similitud como señal de clasificación previa a revisión humana.
- Etiquetado automático de clips: para cada vídeo, recuperar los subtítulos candidatos con mayor similitud procedentes de un banco de frases predefinido y generar metadatos o etiquetas de forma escalable.
- Construcción de datasets de recuperación: filtrar pares vídeo-texto de baja calidad en corpus como InternVid o Molmo2-Cap descartando los que obtienen similitudes bajas con el codificador.
- Sistemas de recomendación de vídeo basados en texto: extraer el embedding de la descripción de la preferencia del usuario y emparejarlo con los embeddings de los vídeos candidatos sin necesidad de un modelo de lenguaje generativo.
- Prototipado en investigación: evaluar recetas de preentrenamiento vídeo-texto mediante los benchmarks de recuperación cero-shot de la model card (ActivityNet, DiDeMo, LSMDC, MSR-VTT, MSVD, VATEX, YouCook2).
- Recuperación en dispositivos o entornos con recursos limitados: los 350 millones de parámetros y el formato safetensors de 1,4 GB permiten ejecutar el codificador en GPUs de consumo para tareas de búsqueda por lotes.

## Benchmarks y rendimiento

Resultados publicados en la model card: recuperación cero-shot, R@1. La media sobre todos los conjuntos de datos y ambas direcciones es 57,1.

| | ActivityNet | DiDeMo | LSMDC | MSR-VTT | MSVD | VATEX | YouCook2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Texto a vídeo | 66,6 | 70,7 | 36,2 | 55,1 | 57,3 | 76,1 | 28,2 |
| Vídeo a texto | 59,3 | 66,1 | 31,7 | 54,4 | 81,8 | 89,9 | 26,1 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial. Con 350 millones de parámetros en fp16 se puede estimar del orden de 1,5 GB de pesos; en bf16/fp32 el requisito será mayor, y hay que añadir la memoria del codificador de imagen SigLIP2-B/16-256, que se descarga aparte.
- GPU recomendadas: no disponibles en la documentación; al ser un modelo pequeño, cabría razonablemente en GPUs de consumo como RTX 4090, aunque no hay confirmación oficial.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos (1,4 GB en disco), aunque no está verificado en la model card.
- Opciones de despliegue: según la model card y los tags, la librería oficial `simmer` en JAX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (tampoco extienden inferencia a encoders de este tipo en la documentación publicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card y los metadatos no proporcionan comparativas cuantitativas con otros codificadores vídeo-texto (por ejemplo, CLIP multilingüe, SigLIP 2 vídeo o UMT), por lo que no se incluyen cifras comparadas.

## Limitaciones y advertencias

- El codificador de imagen SigLIP2-B/16-256 no está incluido en el repositorio; el código lo descarga externamente, lo que añade dependencias y pasos adicionales en el despliegue.
- Licencia mixta: Apache 2.0 no se aplica a los tensores `text.encoder.*`, que provienen de Gemma 3 270M y quedan sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; hay que revisar esas restricciones antes de usar comercialmente el modelo.
- El uso de datos de InternVid y Molmo2-Cap implica exponerse a los sesgos y limitaciones de los vídeos y subtítulos de origen y a los de sus generadores sintéticos.
- No se documentan la longitud de contexto ni el número de frames máximo distinto de 16 en el ejemplo; puede limitar la agregación temporal en vídeos largos.
- No hay datos sobre idiomas soportados ni sobre rendimiento en castellano; la evaluación publicada es en benchmarks en inglés (MSR-VTT, MSVD, VATEX, LSMDC, etc.).
- La licencia y los datos de rendimiento están sujetos a una publicación en NeurIPS 2026; el paper aún está pendiente (" coming soon").
- Como codificador de recuperación, no genera texto: la salida se limita a embeddings y puntuaciones de similitud, y las aplicaciones generativas requieren combinarlo con otro modelo.
- Riesgo de alucinación no aplica directamente (no es generativo), pero sí existe el riesgo de falsos positivos y negativos en la recuperación por sesgo del dataset de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YueCrew/simmer-b-cd
- Colección de modelos Simmer en Hugging Face: https://huggingface.co/collections/YueCrew/simmer-6b2d9165d9826b02a579b862
- Código en GitHub: https://github.com/YueCrew/simmer
- Términos de uso de Gemma: https://gemma.ai/resources/terms
- Política de usos prohibidos de Gemma: https://gemma.ai/resources/prohibited-use/
- Dataset InternVid: https://huggingface.co/datasets/OpenGVLab/InternVid
- Dataset Molmo2-Cap: https://huggingface.co/datasets/allenai/Molmo2-Cap
- Paper: no disponible (marcado como "coming soon" en la model card).
