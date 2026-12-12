# scifi10/tinyclip-vit-8m16-text-3m-yfcc15m

## Resumen

TinyCLIP ViT-8M-16-Text-3M-YFCC15M es un modelo de visión-lenguaje de tipo CLIP (Contrastive Language-Image Pre-training) que empareja un codificador de imágenes ViT y un codificador de texto dentro de un espacio latente compartido. Lo desarrolla el autor de Hugging Face `scifi10` como espejo (mirror) byte a byte del modelo original `wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M`, redistribuido bajo licencia MIT. El nombre codifica sus componentes: ViT con 8 millones de parámetros y patch de 16 píxeles para la torre visual, y un codificador de texto de 3 millones de parámetros.

El modelo pertenece a la familia TinyCLIP, una línea de destilación de CLIP orientada a reducir drásticamente el coste computacional manteniendo la utilidad para tareas de retrieval imagen-texto y clasificación zero-shot. Con 23.446.290 parámetros totales y un repositorio de 0,1 GB, está pensado para entornos con recursos muy limitados, prototipado rápido y experimentos de investigación.

Su relevancia es acotada: se trata de un artefacto de investigación declarado como "teacher asset" para experimentos multimodales offline, no para serving en producción. No hay métricas publicadas en la información disponible, y el número de descargas y likes es cero, lo que indica que es un mirror reciente sin tracción en la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP (ViT para imagen + transformer para texto) |
| Parámetros totales | 23.446.290 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema CLIP estándar de dos torres: un Vision Transformer (ViT) con patch de 16 píxeles y aproximadamente 8 millones de parámetros que codifica la imagen, y un codificador de texto de aproximadamente 3 millones de parámetros que codifica la descripción. Ambas torres proyectan sus salidas a un espacio latente común y se entrenan con un objetivo contrastivo de similitud coseno entre pares imagen-texto.

El sufijo "YFCC15M" del nombre indica que el preentrenamiento se realizó sobre el subconjunto de 15 millones de pares imagen-texto del dataset YFCC (Yahoo Flickr Creative Commons). La información disponible no detalla el número exacto de tokens, la composición del corpus ni si hubo etapas de ajuste fino adicionales. El modelo es un mirror de un checkpoint TinyCLIP original; no se aportan detalles sobre la innovación de destilación concreta empleada por la familia TinyCLIP más allá de lo que sugiere el nombre.

## Capacidades

- Representación conjunta imagen-texto en un espacio latente compartido.
- Clasificación zero-shot de imágenes mediante prompts de texto.
- Búsqueda y retrieval imagen-texto (text-to-image e image-to-text).
- Extracción de embeddings visuales y textuales para pipelines de similitud.
- Capacidad multilingüe: no disponible (no se especifica en la información).
- Tool calling / function calling: no soportado (no es un modelo generativo de instrucciones).
- Razonamiento multi-paso o agentes: no aplica.
- Generación de texto libre: no soportada; el codificador de texto produce embeddings, no texto.

## Casos de uso

- Clasificación zero-shot de imágenes en prototipos: se construyen prompts de texto por clase y se compara el embedding de la imagen con cada uno; adecuado por su huella mínima de 23M de parámetros.
- Búsqueda semántica en galerías de imágenes pequeñas: indexar embeddings visuales y recuperar por consulta textual, útil en entornos con poca VRAM.
- Filtrado y etiquetado automático de datasets de investigación: preetiquetar pares imagen-texto antes de un etiquetado humano o de un modelo mayor.
- Evaluación de técnicas de destilación: al ser un checkpoint TinyCLIP, sirve como referencia o "teacher asset" en experimentos de compresión de modelos multimodales.
- Detección de alineación imagen-texto: puntuar la coherencia entre una imagen y su descripción para control de calidad de datasets.
- Prototipado educativo de arquitecturas CLIP: su tamaño reducido permite ejecutar el pipeline completo en CPU o en GPU de gama baja para docencia e investigación.
- Componente de retrieval en sistemas de recomendación visual de bajo coste: generar embeddings de ítems y consultas para búsqueda aproximada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23,4M de parámetros ≈ 94 MB de pesos); en fp16, aproximadamente 47 MB.
- GPU recomendadas: cualquier GPU moderna, incluida NVIDIA T4, RTX 3060 o superiores; también es viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU y CPU.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers, ONNX Runtime; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI (no aplica a un modelo CLIP).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyCLIP ViT-8M-16-Text-3M-YFCC15M (este) | 23,4M | no disponible | MIT | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | ~151M | 77 tokens de texto | MIT | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | ~428M | 77 tokens de texto | MIT | Hugging Face |
| SigLIP base | ~203M | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a datos de tamaño y licencia; no se dispone de métricas de rendimiento de este checkpoint para contrastar con las alternativas.

## Limitaciones y advertencias

- Modelo de investigación declarado explícitamente como no destinado a serving en producción.
- Sin métricas publicadas: no hay evidencia de rendimiento en MMLU, ImageNet zero-shot ni retrieval, por lo que su calidad real es desconocida.
- Al ser un mirror, cualquier problema del checkpoint original se hereda sin cambios.
- Sesgos: no documentados, pero los datasets tipo YFCC suelen arrastrar sesgos demográficos y geográficos.
- Riesgo de alucinación: no aplica a generación de texto, pero sí a falsos positivos en clasificación y retrieval.
- Idiomas: no se especifica qué lenguas cubre el codificador de texto; probablemente inglés por el origen YFCC.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del checkpoint original y de los datos de entrenamiento.
- Longitud de contexto del codificador de texto no disponible; no se recomienda para textos largos.
- Cero descargas y cero likes: sin validación comunitaria ni issues reportados.

## Enlaces

- Hugging Face: https://huggingface.co/scifi10/tinyclip-vit-8m16-text-3m-yfcc15m
- Modelo original: https://huggingface.co/wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M
- Repositorio TinyCLIP (referencia de la familia): no disponible en la información proporcionada
- Paper de TinyCLIP: no disponible en la información proporcionada
- Dataset YFCC15M: no disponible en la información proporcionada
