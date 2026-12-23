# shiwano/sam2-gguf

## Resumen

`shiwano/sam2-gguf` es una conversión a formato GGUF de SAM 2.1 Hiera Tiny, el modelo de segmentación de imágenes y vídeo desarrollado por Meta (Facebook Research). El repositorio, publicado por el usuario shiwano, no entrena un modelo nuevo: cuantiza y empaqueta los pesos originales de `facebook/sam2.1-hiera-tiny` para que puedan ejecutarse en `imaging.cpp`, un runtime en C/C++ orientado a modelos de imagen.

La relevancia de esta conversión es de despliegue: permite ejecutar segmentación promptable (con puntos o cajas como indicación) y seguimiento de objetos en vídeo en entornos ligeros, sin depender de PyTorch ni de CUDA obligatoria. Los ficheros GGUF ocupan 82,8 MiB (imagen) y 103,5 MiB (vídeo), lo que facilita su distribución y su uso en máquinas con recursos limitados.

El modelo base tiene aproximadamente 37 millones de parámetros según los metadatos del Hub y se distribuye bajo licencia Apache 2.0. La conversión mantiene los pesos lineales y convolucionales en F16, dejando sesgos, parámetros de normalización y embeddings posicionales en F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera (vision transformer jerárquico) y cabezas de segmentación de máscaras; variante de vídeo con memory attention y memory encoder |
| Parametros totales | 37.033.024 (metadatos del Hub, modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen de 1024 × 1024 según la expansión del embedding posicional |
| Tipos de cuantizacion | F16 (pesos lineales y convolucionales en F16; sesgos, normalización y embeddings posicionales en F32) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: imagen y vídeo) |

## Arquitectura y entrenamiento

El modelo base es SAM 2.1 (Segment Anything Model 2), presentado en el artículo arXiv:2408.00714 de Nikhila Ravi et al. (Meta, 2024). SAM 2 es un modelo de segmentación promptable que combina un codificador de imagen basado en Hiera con un mecanismo de memoria que permite propagar máscaras a lo largo de fotogramas de vídeo. La variante Hiera Tiny es la más pequeña de la familia SAM 2.1.

Esta conversión no ha realizado entrenamiento adicional: es una cuantización del checkpoint `sam2.1_hiera_tiny.pt` (commit `de431c4` de `facebook/sam2.1-hiera-tiny`). El fichero de vídeo añade a la arquitectura de imagen el memory attention, el memory encoder, los object pointers, los object scores y la selección multi-máscara. Los detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Segmentación de imágenes promptable mediante puntos y cajas como indicación.
- Generación de máscaras de segmentación (`image.segment` en imaging.cpp).
- Segmentación y seguimiento de vídeo (`video.segment`), con propagación de un sujeto hacia delante y reinicio del seguimiento mediante una caja en un fotograma concreto.
- Selección multi-máscara en la variante de vídeo.
- Procesamiento de entradas de imagen de 1024 × 1024 (embedding posicional expandido).
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multilingües: es un modelo exclusivamente visual.

## Casos de uso

- Segmentación interactiva de imágenes en herramientas de edición: el usuario indica un punto o una caja sobre un objeto y el modelo devuelve la máscara, gracias a los prompts de punto y caja que soporta el GGUF de imagen.
- Seguimiento de objetos en vídeo: el GGUF de vídeo propaga un sujeto seleccionado en el fotograma 0 a lo largo de toda la secuencia, adecuado para anotación automática de vídeo o análisis de movimiento.
- Preprocesado en pipelines de visión por computador: generar máscaras de forma local y ligera (82,8 MiB en F16) antes de pasos posteriores de clasificación o detección.
- Herramientas de anotación de datasets: acelerar el etiquetado de máscaras por píxel en imágenes y vídeos con indicaciones mínimas del anotador.
- Despliegue en entornos sin GPU o con recursos limitados: al ejecutarse en imaging.cpp con pesos F16 de pequeño tamaño, es viable en CPU y en máquinas de gama baja.
- Aplicaciones de recorte y eliminación de fondo: segmentar el sujeto indicado con un punto para generar recortes o fondos transparentes de forma local.
- Análisis de vídeo con reinicio de seguimiento: la opción `--rebox` permite corregir la trayectoria del sujeto en un fotograma intermedio, útil en escenas con oclusiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los ficheros F16 ocupan 82,8 MiB (imagen) y 103,5 MiB (vídeo), por lo que la huella de pesos es inferior a 1 GB y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: CLI de `imaging.cpp` (`imaging-cli`), con soporte de `image.segment` y `video.segment`; para vídeo requiere `ffmpeg` y `ffprobe` instalados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/sam2-gguf (SAM 2.1 Hiera Tiny, GGUF) | 37.033.024 | Imagen 1024 × 1024 | Segmentación de imagen y vídeo promptable | Apache 2.0 | GGUF para imaging.cpp |
| facebook/sam2.1-hiera-tiny (original) | 37.033.024 | Imagen 1024 × 1024 | Segmentación de imagen y vídeo promptable | Apache 2.0 | PyTorch (.pt), Hugging Face |
| Otras variantes SAM 2.1 (Hiera Small/Base/Large) | no disponible | Imagen 1024 × 1024 | Segmentación de imagen y vídeo promptable | Apache 2.0 | PyTorch, Hugging Face |

La comparativa se limita a variantes de la misma familia; no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización F16 del modelo original: puede haber diferencias numéricas menores frente al checkpoint en precisión completa, aunque no se documentan métricas de degradación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El modelo es exclusivamente de segmentación visual: no procesa texto ni responde a instrucciones en lenguaje natural.
- El seguimiento en vídeo está limitado a un sujeto por secuencia según la documentación del CLI (`--track` con un punto o una caja).
- Requiere `ffmpeg` y `ffprobe` para el procesamiento de vídeo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la atribución a Meta Platforms y el cumplimiento de la licencia del modelo base.
- No se han publicado datos de sesgos, tasas de error ni comportamiento en dominios específicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/sam2-gguf
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Checkpoint base (commit): https://huggingface.co/facebook/sam2.1-hiera-tiny/tree/de431c4043854a71d8101e17995dfe596bf101a5
- Repositorio SAM 2 (Meta): https://github.com/facebookresearch/sam2
- Runtime imaging.cpp: https://github.com/shiwano/imaging.cpp
- Artículo SAM 2: https://arxiv.org/abs/2408.00714
- Vídeo de demostración SAM 2: https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/notebooks/videos/bedroom.mp4
