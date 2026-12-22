# shiwano/dinov2-gguf

## Resumen

`shiwano/dinov2-gguf` es una conversión al formato GGUF del codificador de imágenes ViT-S/14 de DINOv2 Small, originalmente publicado por Meta bajo el identificador `facebook/dinov2-small`. El modelo no genera texto ni etiquetas: produce un vector de embedding de 384 dimensiones por imagen, normalizado en L2, extraído del token CLS final. La conversión está pensada específicamente para el runtime [imaging.cpp](https://github.com/shiwano/imaging.cpp), una implementación en C++/GGML orientada a la extracción de características visuales en local.

El interés de esta ficha radica en que permite ejecutar un backbone visual de referencia (ViT-S/14, 21,6 millones de parámetros) sin depender de PyTorch ni de un stack de Python, algo relevante para pipelines de búsqueda por similitud, deduplicación de imágenes o indexación vectorial en entornos con recursos limitados. El repositorio incluye únicamente el archivo `dinov2-small-f16.gguf`, con pesos lineales y convolucionales en F16 y el resto de tensores en F32.

La relevancia actual es acotada: se trata de una conversión de nicho con 33 descargas y sin métricas publicadas, pero sirve como ejemplo de portabilidad de modelos de visión a GGUF y como alternativa ligera frente a CLIP o SigLIP cuando solo se necesita un embedding visual de calidad razonable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/14 (Vision Transformer, patch size 14, DINOv2) |
| Parametros totales | 21.628.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224 × 224 tras resize del lado corto a 256 px y center crop) |
| Tipos de cuantizacion | F16 para pesos lineales y convolucionales; F32 para el resto de tensores |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `dinov2-small-f16.gguf`) |
| Dimension del embedding | 384 (token CLS, normalizado L2, float32) |
| Modelo base | facebook/dinov2-small (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`) |
| Runtime objetivo | imaging.cpp (arquitectura `dinov2-small`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer pequeño (ViT-S/14) entrenado por Meta con el método DINOv2, que combina auto-destilación con objetivos de discriminación de instancias y parches a gran escala sobre datos de imagen sin supervisión. El resultado es un codificador que produce representaciones visuales densas y transferibles sin necesidad de fine-tuning supervisado.

La conversión realizada por `shiwano` aplica varias transformaciones sobre el checkpoint original: fusiona las proyecciones query, key y value en una sola matriz, remuestrea la rejilla posicional de 37 × 37 a 16 × 16 mediante interpolación bicúbica y elimina el token de máscara. Los pesos lineales y convolucionales se almacenan en F16, mientras que el resto de tensores permanece en F32. El script de conversión (`scripts/convert/dinov2.py`) requiere PyTorch, NumPy y safetensors, y toma como entrada el `model.safetensors` original.

## Capacidades

- Extracción de embeddings de imagen de 384 dimensiones (token CLS normalizado en L2).
- Búsqueda y ranking de imágenes por similitud coseno o producto escalar frente a un vector de consulta.
- Agrupación y deduplicación de imágenes en función de la distancia entre embeddings.
- Indexación vectorial para sistemas de recuperación visual.
- Ejecución en C++ mediante imaging.cpp, sin dependencias de Python en inferencia.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto.
- No dispone de modo thinking ni de salida en lenguaje natural.

## Casos de uso

- Búsqueda visual por similitud: indexar un catálogo de imágenes con embeddings de 384 dimensiones y recuperar las más cercanas a una consulta mediante producto escalar descendente, tal como describe la model card.
- Deduplicación de datasets de imágenes: calcular el embedding de cada fichero y agrupar aquellos con similitud coseno por encima de un umbral para eliminar copias o variantes casi idénticas antes de entrenar.
- Clasificación por vecino más cercano: usar los embeddings como características congeladas y entrenar un clasificador ligero (k-NN o regresión logística) sobre un conjunto pequeño de imágenes etiquetadas.
- Filtrado de contenido en pipelines de ingesta: comparar cada imagen entrante contra un conjunto de referencia de imágenes no deseadas y descartar las que superen un umbral de similitud.
- Detección de near-duplicates en moderación de contenido o control de calidad de catálogos de e-commerce, donde el coste de ejecutar un ViT-S/14 en C++ es bajo.
- Extracción de características en dispositivos sin GPU o con Python restringido: al compilarse con imaging.cpp, el modelo puede integrarse en binarios nativos para procesar lotes de imágenes en servidores ligeros.
- Prototipado de sistemas de recomendación visual: usar el embedding como representación base antes de sustituirlo por un modelo mayor si la calidad no es suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación, clasificación lineal ni comparativas con otros modelos; únicamente documenta el proceso de conversión, los hashes SHA-256 y el uso mediante `imaging-cli`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 45-90 MB para los pesos en F16/F32 (21,6 M de parámetros), más el espacio de activaciones para una entrada de 224 × 224, que es reducido.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe holgadamente en GPU de consumo (GTX 1050, RTX 3050, RTX 4060, etc.) y también en CPU.
- Opciones de despliegue: imaging.cpp (runtime objetivo, con `imaging-cli -m dinov2-small-f16.gguf -i input.png -o output`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que esos runtimes están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/dinov2-gguf (ViT-S/14) | 21,6 M | 384 | 224 × 224 | Apache 2.0 | GGUF para imaging.cpp |
| facebook/dinov2-small (original) | 21,6 M | 384 | 224 × 224 | Apache 2.0 | safetensors, PyTorch/Transformers |
| facebook/dinov2-base | 86 M | 768 | 224 × 224 | Apache 2.0 | safetensors, PyTorch/Transformers |
| CLIP ViT-B/32 | ~151 M | 512 | 224 × 224 | MIT (según checkpoint) | safetensors, ONNX, GGUF en algunos ports |

La comparativa se limita a modelos de la misma familia y a CLIP como referencia de embedding visual; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo ni de robustez para esta conversión concreta.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero los embeddings pueden producir falsos positivos en búsqueda por similitud si el umbral no está calibrado.
- El modelo solo procesa imágenes; no acepta texto ni consultas multimodales.
- La entrada está fijada a un resize del lado corto a 256 px y center crop de 224 × 224, lo que puede perder información en imágenes con relaciones de aspecto extremas.
- La conversión elimina el token de máscara y remuestrea la rejilla posicional, por lo que los embeddings pueden diferir ligeramente de los obtenidos con el checkpoint original de PyTorch.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución a Meta Platforms y a los autores de DINOv2.
- El repositorio tiene un tamaño de 0,0 GB y solo 33 descargas; no hay garantía de mantenimiento ni de soporte por parte del autor.
- El runtime imaging.cpp es un proyecto independiente; la compatibilidad futura con versiones del GGUF no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/shiwano/dinov2-gguf
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Checkpoint original: https://huggingface.co/facebook/dinov2-small/blob/ed25f3a31f01632728cabb09d1542f84ab7b0056/model.safetensors
- Repositorio imaging.cpp: https://github.com/shiwano/imaging.cpp
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Implementación original: https://github.com/facebookresearch/dinov2
- Transformers (referencia v4.57.3): https://github.com/huggingface/transformers/tree/v4.57.3/src/transformers/models/dinov2
