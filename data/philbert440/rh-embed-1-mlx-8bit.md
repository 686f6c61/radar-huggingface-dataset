# philbert440/rh-embed-1-MLX-8bit

## Resumen

`rh-embed-1-MLX-8bit` es una cuantización de 8 bits en formato MLX del modelo de embeddings `philbert440/rh-embed-1`, un embedder multimodal (texto e imagen) de aproximadamente 0,85 mil millones de parámetros desarrollado por el usuario philbert440 y distribuido bajo licencia Apache-2.0. Su propósito es generar representaciones vectoriales densas de 1024 dimensiones para tareas de recuperación y memoria de agentes, incluyendo la indexación conjunta de contenido textual y visual.

El modelo base se apoya en la arquitectura Qwen3.5 (según la etiqueta `qwen3_5` de la model card) y se publica a través de la librería MLX, lo que lo orienta específicamente a la inferencia en Apple Silicon. La cuantización emplea cuantización afín de 8 bits con `group_size=64`, preservando las capas de normalización y los pesos sensibles, con un peso medio de 9,389 bits por peso y un tamaño total en disco de 974 MB.

La relevancia de esta ficha radica en que se trata de un artefacto muy reciente (publicado en diciembre de 2026), con cero descargas y sin benchmarks públicos, pero con una verificación de paridad explícita frente a la referencia en PyTorch FP32: coseno medio de 0,999795 en texto y 0,997135 en visión multimodal. Es, por tanto, una opción interesante para pipelines de búsqueda semántica y memoria de agentes que se ejecuten localmente en Mac con chip Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (etiqueta `qwen3_5`), multimodal texto + visión |
| Parámetros totales | 852.985.920 (~0,85 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit afín MLX, `group_size=64`, 9,389 bpw medios |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 18 archivos, 974,0 MB |

## Arquitectura y entrenamiento

El modelo se presenta como un embedder multimodal que combina una torre de visión con un modelo de lenguaje para producir un estado oculto del último token, normalizado en L2, de 1024 dimensiones. La model card etiqueta el modelo como `qwen3.5`, lo que sugiere que el backbone lingüístico deriva de la familia Qwen3.5, aunque no se detalla la configuración exacta de capas, cabezas de atención ni la dimensión oculta. Tampoco se especifican los datos de entrenamiento: no hay información sobre el número de tokens, la composición del corpus, ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica destacable es la incorporación de embeddings Matryoshka, que permiten truncar el vector de 1024 dimensiones a 512 o 256 dimensiones manteniendo la coherencia semántica, lo que facilita el almacenamiento y la búsqueda en índices vectoriales de menor coste. La cuantización MLX de 8 bits conserva explícitamente las normas y los pesos sensibles, y el autor reporta una paridad casi perfecta con la referencia FP32 en texto (coseno mínimo 0,999743), ligeramente inferior en visión (0,997135). La verificación se realizó en vivo con `mlx-vlm` sobre entradas de texto e imagen.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones, con normalización L2 del estado oculto del último token.
- Embeddings multimodales: procesa imágenes mediante una torre de visión y las proyecta al mismo espacio vectorial que el texto.
- Soporte de truncamiento Matryoshka a 512 y 256 dimensiones para recuperación aproximada.
- Recuperación semántica y búsqueda por similitud coseno en corpus mixtos texto-imagen.
- Memoria de agentes: el modelo se presenta como "Agent Memory Embedder", orientado a indexar y recuperar recuerdos de agentes conversacionales.
- Inferencia en Apple Silicon mediante MLX y `mlx-vlm`, con carga directa desde Hugging Face.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni modo de pensamiento; es un modelo de extracción de características, no un modelo generativo de instrucciones.

## Casos de uso

- Búsqueda semántica local en Mac: indexar documentación técnica y recuperar fragmentos por similitud coseno usando el vector de 1024 dimensiones, aprovechando la paridad casi exacta con FP32 para no degradar la calidad de recuperación.
- Memoria de agentes conversacionales: almacenar turnos de conversación como embeddings y recuperar contexto relevante en cada nueva interacción, con truncamiento Matryoshka a 256 dimensiones para reducir el tamaño del índice en memoria.
- Recuperación multimodal de capturas y diagramas: indexar imágenes de documentación junto a su texto asociado en un mismo espacio vectorial, permitiendo consultas textuales que devuelvan figuras relevantes.
- Deduplicación de contenido: calcular similitud entre documentos o imágenes para detectar duplicados en pipelines de ingesta de datos, con umbrales calibrados sobre la paridad reportada.
- Clasificación zero-shot por prototipos: comparar embeddings de consultas contra vectores prototipo de cada clase para etiquetar tickets o correos sin entrenamiento adicional.
- Prototipado rápido en portátiles Apple: desplegar un servicio de embeddings en un MacBook con MLX sin GPU dedicada, usando el modelo de 974 MB como alternativa ligera a embedders de mayor tamaño.
- RAG sobre bases de datos técnicas: indexar esquemas, migraciones y consultas SQL (el ejemplo de la model card menciona `PRAGMA journal_mode=WAL`) para asistentes que recuperan sentencias relevantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible. La model card solo reporta métricas de paridad frente a la referencia FP32:

| Métrica | `rh-embed-1-MLX-8bit` | Referencia |
|---|---|---|
| Tamaño en disco | 974,0 MB (18 archivos) | no disponible |
| Paridad coseno texto 1024d (media) | 0,999795 | FP32 PyTorch |
| Paridad coseno texto 1024d (mínimo) | 0,999743 | FP32 PyTorch |
| Paridad coseno visión multimodal 1024d | 0,997135 | FP32 PyTorch |
| Bits por peso medios | 9,389 | 16 (BF16) |

## Requisitos de hardware

- VRAM/RAM estimada: unos 1,0 GB para los pesos en 8 bits, más el overhead de activaciones y del procesador de visión; en la práctica, menos de 2 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada; el modelo está empaquetado para MLX y no para CUDA.
- Cabe en cualquier Mac con al menos 8 GB de memoria unificada; también en iPhone/iPad compatibles con MLX, aunque no se documenta soporte móvil.
- Despliegue: `mlx-vlm` (verificado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante. Para esas plataformas existe la familia GGUF del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| `rh-embed-1-MLX-8bit` | ~0,85 B | no disponible | Sí (texto + visión) | Apache-2.0 | MLX safetensors 8-bit |
| `philbert440/rh-embed-1` (BF16) | ~0,85 B | no disponible | Sí | Apache-2.0 | safetensors / SentenceTransformers |
| `philbert440/rh-embed-1-GGUF` | ~0,85 B | no disponible | Sí | Apache-2.0 | GGUF (f16, q8_0, q6_k, q5_k_m, q4_k_m + mmproj) |
| `philbert440/rh-embed-1-MLX-4bit` | ~0,85 B | no disponible | Sí | Apache-2.0 | MLX safetensors 4-bit |

No se dispone de datos de rendimiento comparativo frente a otros embedders de la misma categoría (por ejemplo, modelos de la familia Qwen3-Embedding o BGE-M3), por lo que la comparación se limita a las variantes del propio autor.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior.
- Al ser un modelo de embeddings, no genera texto ni sigue instrucciones; no debe usarse como LLM conversacional.
- Riesgo de alucinación no aplicable en sentido estricto, pero sí riesgo de recuperaciones irrelevantes si el corpus de indexación difiere del dominio de entrenamiento, que no se documenta.
- No se publican datos de entrenamiento, sesgos ni evaluaciones de equidad; no hay evidencia sobre sesgos demográficos o culturales.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y su revisión fijada (`eff5d10...`) deben citarse y verificarse; el autor no ofrece garantías.
- El artefacto tiene cero descargas y fue publicado muy recientemente, por lo que no cuenta con validación independiente de la comunidad.
- La cuantización de 8 bits introduce una degradación mínima en texto pero algo mayor en visión (coseno 0,997135); para tareas visuales sensibles conviene evaluar la variante BF16.
- Dependencia de MLX limita el despliegue a hardware Apple; para CUDA o CPU hay que recurrir a la variante GGUF.
- No se especifica la longitud de contexto máxima, lo que impide planificar el chunking de documentos largos con garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/rh-embed-1-MLX-8bit
- Modelo base BF16: https://huggingface.co/philbert440/rh-embed-1
- Variante GGUF: https://huggingface.co/philbert440/rh-embed-1-GGUF
- Variante MLX 4-bit: https://huggingface.co/philbert440/rh-embed-1-MLX-4bit
- Companion Memory Worker: https://huggingface.co/philbert440/rivet-1
- Página del proyecto: https://rivethub.ai/rh-embed-1.html
