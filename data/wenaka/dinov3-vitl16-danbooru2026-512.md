# Wenaka/dinov3-vitl16-danbooru2026-512

## Resumen
Wenaka/dinov3-vitl16-danbooru2026-512 es un punto de control de entrenamiento (training checkpoint) de un modelo de vision transformer ViT-L/16 que continua el preentrenamiento auto-supervisado del DINOv3 ViT-L/16 de Meta sobre el conjunto de datos Wenaka/danbooru2026-512px. Lo desarrolla el usuario Wenaka y no es un modelo final optimizado para produccion, sino un registro del estado de un entrenamiento auto-supervisado en curso.

El backbone tiene 303.129.600 parametros y la arquitectura sigue el esquema DINOv3: destilacion en token de clase con un maestro EMA, perdida iBOT a nivel de parche y regularizacion KoLeo. El pipeline declarado es image-feature-extraction y la longitud de contexto medioambiental no aplica como en un modelo de lenguaje: la entrada es una imagen.

Es relevante porque documenta una adaptacion practica del recetario multi-crop de DINOv3 a una sola GPU sobre un dataset de imagenes de anime (Danbooru2026 a 512 px), con checkpoints publicados por shard completado. No se han publicado resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-L/16 (DINOv3, auto-supervisado) |
| Parametros totales | 303.129.600 (backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen alineada a 512x512 en cuadricula de 16 px) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en punto flotante, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | dinov3-license (licencia DINOv3 de Meta, termino "other") |
| Formato de pesos | PyTorch (`state.pt`), checkpoint completo de entrenamiento de aprox. 4,97 GB |
| Modelo base | facebook/dinov3-vitl16-pretrain-lvd1689m |
| Version del estado | student, teacher EMA, cabezas de proyeccion, momentos AdamW, contadores de paso y RNG |

## Arquitectura y entrenamiento
Se trata de un ViT-L/16 con 16 px de tamano de parche y un backbone de 303,1 millones de parametros, continuado desde el checkpoint facebook/dinov3-vitl16-pretrain-lvd1689m. El objetivo combina destilacion de token de clase DINO desde un maestro EMA, perdida iBOT aplicada a parches ocultos internamente en el estudiante y regularizacion KoLeo. Las cabezas de proyeccion se inicializan para esta ejecucion.

El regimen de entrenamiento usa una sola vista por imagen, sin recortes aleatorios, volteos ni alteraciones de color: el maestro ve la imagen completa y el estudiante ve mascaras internas de tokens iBOT. El preprocesado aplica orientacion EXIF, RGB, composicion de alfa sobre blanco y normalizacion ImageNet; las imagenes se alinean a una cuadricula de 16 px cerca de 512x512 y las menores conservan dimensiones cercanas al original. La receta multi-crop de Meta se adapta a una sola GPU: cada shard se usa completo, grupos pequenos de diferentes relaciones de aspecto comparten una actualizacion de optimizador y el tamano de lote pasa de 8 imagenes por actualizacion a un objetivo de 32 mediante acumulacion de gradientes. Los datos provienen de Wenaka/danbooru2026-512px sin curacion declarada.

## Capacidades
- Extraccion de caracteristicas de imagen (pipeline image-feature-extraction) mediante el backbone ViT-L/16.
- Representaciones auto-supervisadas de alta calidad para similitud semantica, recuperacion y clustering de imagenes.
- Uso como codificador base para tareas de vision descendentes (clasificacion, segmentacion densa, deteccion) tras carga del teacher y eliminacion del prefijo `backbone.`.
- Procesamiento de imagenes con orientacion EXIF y canal alfa (composicion sobre blanco).
- Capacidad multilingue no disponible (no es un modelo de lenguaje).
- No dispone de tool calling, agentes ni generacion de texto.

## Casos de uso
- Recuperacion de imagenes por similitud: extraer el embedding del teacher sobre una base de imagenes de anime y construir un indice vectorial para busqueda por vecino mas cercano.
- Clustering y deduplicacion de un corpus ilustrado: agrupar imagenes por personaje o estilo usando distancias en el espacio de caracteristicas del ViT-L/16.
- Etiquetado y clasificacion asistida: usar los embeddings congelados como entrada a un clasificador ligero (por ejemplo, etiquetas de contenido o estilo) cuando no se dispone de suficientes datos etiquetados.
- Fine-tuning de tareas densas: servir de backbone inicial para segmentacion o deteccion de objetos en dominios con ilustracion, reduciendo el coste frente a entrenar desde cero.
- Investigacion sobre aprendizaje auto-supervisado: reanudar el entrenamiento desde el ultimo directorio `checkpoints/data-NNNN/` verificado para reproducir o extender el proceso en una sola GPU.
- Analisis de composicion y relaciones de aspecto: el preprocesado con alineacion a 512 px y gestion de EXIF permite encajar imagenes heterogeneas del dataset sin transformaciones aleatorias.
- Filtrado y moderacion asistida: con validacion humana, usar los embeddings para detectar agrupaciones de contenido sensible, dado que el dataset no esta curado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; un backbone de 303 M de parametros en precision completa ocupa aproximadamente 1,2 GB solo en pesos, y los checkpoints completos de entrenamiento ocupan aprox. 4,97 GB en disco.
- GPU recomendadas: no especificadas; el entrenamiento se adapta a una sola GPU con acumulacion de gradientes.
- Cabida en GPU de consumo: no disponible; un modelo de 303 M de parametros y entrada 512x512 es manejable en GPU de consumo con precaucion, pero no se han publicado mediciones.
- Opciones de despliegue: carga PyTorch con `torch.load(path, weights_only=True, map_location="cpu", mmap=True)`; el teacher se extrae de las entradas `teacher` con claves `backbone.` y se carga en DINOv3ViTModel. No se documentan integraciones con vLLM, llama.cpp u Ollama (son de modelos de lenguaje).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wenaka/dinov3-vitl16-danbooru2026-512 | 303,1 M | ViT-L/16 auto-supervisado (checkpoint) | Imagen alineada a 512x512 | dinov3-license | Hugging Face, 0 descargas |
| facebook/dinov3-vitl16-pretrain-lvd1689m | no disponible en esta informacion | ViT-L/16 auto-supervisado | Imagen | dinov3-license (segunda fuente) | Hugging Face, modelo base |
| Otros ViT-L auto-supervisados (DINOv2, CLIP) | no disponible en esta informacion | ViT | Imagen | no disponible | no disponible |

## Limitaciones y advertencias
- No hay evaluaciones publicadas; no se puede afirmar calidad ni rendimiento en ninguna tarea.
- Es un checkpoint de entrenamiento intermedio, no un modelo final; los pesos del student pueden estar parcialmente convergidos.
- El dataset fuente no esta curado y puede contener material sensible o adulto; los checkpoints no incluyen imagenes ni metadatos por imagen.
- La licencia es DINOv3 License ("other"), con posible impacto en uso comercial; deben revisarse los terminos de LICENSE.md antes de produccion.
- Los archivos deben cargarse solo si estan verificados (`weights_only=True`, PyTorch actual) y resumirse desde el ultimo directorio completo; cargar un shard parcial puede corromper la reanudacion.
- El recetario de entrenamiento (una vista, perdida single-view, adaptacion a una GPU) es especifico del proyecto y no equivale al entrenamiento original de DINOv3.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Wenaka/dinov3-vitl16-danbooru2026-512
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Dataset: https://huggingface.co/datasets/Wenaka/danbooru2026-512px
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Repositorio DINOv3 de Meta: https://github.com/facebookresearch/dinov3
- Licencia: https://huggingface.co/Wenaka/dinov3-vitl16-danbooru2026-512/blob/main/LICENSE.md
