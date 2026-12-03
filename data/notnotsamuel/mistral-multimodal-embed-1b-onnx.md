# notnotsamuel/mistral-multimodal-embed-1B-ONNX

## Resumen

Mistral Multimodal Embed 1B ONNX es la exportación a formato ONNX del modelo de embeddings multimodales mistralai/Mistral-Multimodal-Embed-1B, publicada por el usuario notnotsamuel. El modelo original, desarrollado por Mistral AI y apodado internamente Clipstral, proyecta texto, imágenes y vídeo a un espacio vectorial compartido de 1.024 dimensiones, lo que permite tareas de recuperación cruzada entre modalidades (texto-imagen, texto-vídeo) mediante similitud coseno sobre embeddings L2-normalizados.

La relevancia de esta ficha concreta reside en el formato: se distribuyen los grafos ONNX de los tres codificadores (texto, visión y vídeo) en tres precisiones (FP16, INT8 e INT4), lo que habilita inferencia en CPU con ONNX Runtime, en Node.js con Transformers.js v4.3.2 e incluso en navegador (Chrome con backend WebAssembly). Es una vía práctica para desplegar búsqueda multimodal sin depender de GPUs ni de frameworks de Python en producción.

El repositorio ocupa 4,7 GB e incluye scripts de inferencia (`inference.py`, `inference.mjs`), tokenizador, requisitos y un archivo de validación de resultados. La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es feature-extraction.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders multimodales (texto, visión, vídeo) exportados a grafos ONNX; basados en el modelo Mistral-Multimodal-Embed-1B |
| Parametros totales | 1B (según el nombre del modelo base; desglose por encoder no disponible) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, INT8 e INT4 (MatMulNBits con bloques de 32 valores y activaciones float32) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`); lista concreta de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con sidecars `.onnx.data`) |
| Dimension de embedding | 1.024 (float32, L2-normalizado) |
| Resolucion de imagen | Múltiplos de 28 en alto y ancho; por defecto 448 px en el lado largo con redimensionado OpenCV que preserva aspecto |
| Tamano del repositorio | 4,7 GB |

## Arquitectura y entrenamiento

El modelo base Mistral-Multimodal-Embed-1B combina codificadores de texto y visión en una arquitectura de tipo CLIP (de ahí el nombre Clipstral), con un tercer codificador de vídeo que consume la rejilla de parches (`patch_grid`) producida por el codificador de visión. Cada modalidad genera un vector de 1.024 dimensiones en un espacio compartido y normalizado L2, lo que permite comparar directamente texto, imágenes y clips de vídeo con producto escalar o similitud coseno.

La exportación ONNX replica fielmente los grafos originales. El codificador de texto recibe `input_ids` y `attention_mask` (int64, padding a la derecha, con token EOS obligatorio en cada fila) y emite `text_embeds`. El codificador de visión recibe `pixel_values` RGB normalizados en float32 con forma `[batch, 3, alto, ancho]` y devuelve `image_embeds` más un `patch_grid` de forma `[batch, alto/28, ancho/28, 1024]`. El codificador de vídeo toma los `patch_grid` de los fotogramas de un clip en orden cronológico y produce `video_embeds` de forma `[1, 1024]`. En las variantes INT8 e INT4, la convolución de parches permanece en float32 y la tabla de consulta usa INT8 por filas. No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings de texto en un espacio compartido de 1.024 dimensiones, útiles para búsqueda semántica y recuperación.
- Generación de embeddings de imagen con rejilla de parches exportada, habilitando recuperación imagen-texto y texto-imagen.
- Generación de embeddings de vídeo a partir de secuencias de fotogramas, con agregación de un clip completo en un único vector.
- Recuperación multimodal cruzada (texto-imagen, imagen-texto, texto-vídeo, vídeo-texto) mediante similitud en el espacio compartido.
- Soporte multilingüe declarado mediante la etiqueta `multilingual` del repositorio.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Ejecución en Node.js mediante Transformers.js v4.3.2 con el fallback de encoder genérico de `AutoModel`.
- Ejecución en navegador (Chrome probado) con backend WebAssembly e INT4.
- Extracción de características (`feature-extraction`) como tarea principal del pipeline.
- No se documentan capacidades de generación de texto, razonamiento, tool calling ni agentes; es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica multilingüe en corpus documentales: indexar pasajes como embeddings de texto de 1.024 dimensiones y recuperar por similitud coseno; el soporte multilingüe permite consultas en castellano sobre documentos en otros idiomas.
- Búsqueda visual en catálogos de producto: generar `image_embeds` de las fotos de catálogo y `text_embeds` de las consultas de los usuarios para recuperación texto-imagen en tiempo real, desplegable en CPU con la variante INT8.
- Moderación y deduplicación de contenido audiovisual: calcular embeddings de vídeo de clips cortos y detectar duplicados o contenido casi idéntico comparando vectores normalizados.
- Sistemas de recomendación multimodal: combinar embeddings de texto (descripciones), imagen (miniaturas) y vídeo (tráilers) en un mismo espacio para puntuar la afinidad entre ítems y perfiles de usuario.
- Búsqueda dentro de vídeo por descripción textual: extraer fotogramas, obtener sus `patch_grid` con el codificador de visión y agregarlos con el codificador de vídeo para indexar clips consultables por lenguaje natural.
- Aplicaciones web sin backend pesado: usar la variante INT4 con Transformers.js en el navegador para búsqueda local de imágenes o notas sin enviar datos a un servidor, aprovechando el backend WebAssembly.
- Clasificación zero-shot de imágenes: comparar el embedding de una imagen con embeddings de etiquetas textuales para asignar categorías sin entrenamiento adicional.
- Enriquecimiento de pipelines de datos: generar embeddings en lote con ONNX Runtime en entornos sin GPU (CI, contenedores ligeros, funciones serverless) para alimentar índices vectoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card del modelo base para evaluación y citas, y menciona un archivo `VALIDATION.md` con comparaciones de salidas entre precisiones, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de CPU; para GPU, el tamaño del modelo base es de 1B parámetros (aproximadamente 2 GB en FP16, 1 GB en INT8 y 0,5 GB en INT4 para los pesos, sin contar activaciones ni el codificador de visión).
- GPU recomendadas: no especificadas; cualquier GPU con suficiente memoria para 1B parámetros en la precisión elegida. Una RTX 4090, A100 o H100 ejecutarían el modelo con holgura, pero la exportación está orientada a CPU y WebAssembly.
- Cabe en GPU de consumo: sí, en cualquiera con al menos 2-4 GB de VRAM en FP16, y en integradas o CPU en INT8/INT4.
- Opciones de despliegue: ONNX Runtime (Python, CPU execution provider), Transformers.js v4.3.2 en Node.js y en navegador con backend WebAssembly. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de embeddings en ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card advierte que ONNX Runtime puede promover operadores FP16 internamente en CPU, lo que afecta al rendimiento.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de embeddings multimodales, por lo que no es posible establecer una comparativa rigurosa con alternativas como CLIP, SigLIP o E5-V sin inventar cifras.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto ni razona; no debe evaluarse como un LLM.
- Sesgos conocidos: no documentados en la información disponible; al heredar del modelo base de Mistral AI, puede arrastrar los sesgos de sus datos de entrenamiento, no especificados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recuperación puede devolver resultados poco relevantes si los embeddings no discriminan bien en dominios muy especializados.
- Limitaciones de contexto e idioma: la longitud máxima de secuencia de texto no está documentada; la lista concreta de idiomas soportados tampoco. El soporte multilingüe es una etiqueta, no una garantía verificada.
- Restricciones de preprocesado: el texto requiere padding a la derecha y token EOS en cada fila; las imágenes deben tener alto y ancho múltiplos de 28 y un batch de visión comparte una única resolución; el codificador de vídeo espera los `patch_grid` en orden cronológico.
- Dependencia de archivos sidecar: cada `.onnx` necesita su `.onnx.data` en el mismo directorio; un empaquetado incorrecto rompe la carga en ONNX Runtime.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de copyright y verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Repositorio con pocas descargas (40) y ningún like en el momento de la consulta: no es una exportación oficial de Mistral AI, sino de un tercero; para producción conviene validar las salidas contra el modelo base usando `VALIDATION.md`.
- El fallback de `AutoModel` en Transformers.js emite una advertencia de arquitectura, señal de que el grafo no está tipado de forma nativa para esa librería.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/notnotsamuel/mistral-multimodal-embed-1B-ONNX
- Modelo base: https://huggingface.co/mistralai/mistral-multimodal-embed-1B
- Revisión del código fuente usada en la exportación: https://huggingface.co/mistralai/mistral-multimodal-embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Resultados de validación (referenciados en la model card): `VALIDATION.md` dentro del repositorio
- Transformers.js: https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2/dist/transformers.js
