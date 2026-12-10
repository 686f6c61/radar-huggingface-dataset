# RhizomeResearch/siglip2-vitl16-384

## Resumen

SigLIP 2 ViT-L/16 a 384 píxeles es un codificador de imágenes vision-language desarrollado originalmente por Google Research y redistribuido aquí por RhizomeResearch como conversión al ecosistema Meristax (JAX/Equinox). El modelo procede de `google/siglip2-large-patch16-384` y constituye el codificador visual de la familia SigLIP 2, que extiende el preentrenamiento imagen-texto con pérdida sigmoide de SigLIP incorporando objetivos de captioning, auto-destilación y predicción enmascarada. El resultado son representaciones semánticas más ricas, mejor localización espacial y features densas de mayor calidad.

La relevancia de esta conversión concreta es de infraestructura: permite cargar los pesos originales de Google en un stack JAX puro mediante la librería Meristax, sin dependencias de PyTorch. Esto interesa a equipos que entrenan o despliegan pipelines multimodales sobre TPU o aceleradores con JAX, donde el ecosistema de codificadores visuales de calidad era más limitado.

El checkpoint contiene 303,7 millones de parámetros en formato safetensors (1,2 GB), procesa imágenes a 384x384 con parches de 16x16 y se distribuye bajo licencia Apache 2.0, la misma del modelo upstream. Es un codificador de features, no un modelo generativo: su salida son embeddings visuales utilizables para búsqueda, clasificación, retrieval o como torre visual de sistemas más amplios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16), codificador de imágenes SigLIP 2 |
| Parametros totales | 303.688.704 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 384x384) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin variantes GGUF/INT8 oficiales) |
| Idiomas soportados | no disponible en la información proporcionada (el paper upstream describe preentrenamiento multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamaño Large con parches de 16x16 y resolución de entrada 384x384, es decir, 24x24 = 576 tokens visuales por imagen más el token de clase. La familia SigLIP 2, descrita en el paper arXiv:2502.14786, parte del preentrenamiento imagen-texto con pérdida sigmoide de SigLIP y añade tres componentes: preentrenamiento basado en captioning (generación de descripciones), auto-destilación para preservar capacidades del modelo previo y predicción enmascarada sobre las features. Estos objetivos mejoran simultáneamente la comprensión semántica global, la localización (bounding boxes) y la calidad de las features densas, que son las que se suelen usar en segmentación y tareas pixel-level.

Los detalles concretos de composición del dataset, número de tokens de entrenamiento e hiperparámetros no están disponibles en la información proporcionada; el paper upstream los documenta. Esta conversión concreta fue realizada por RhizomeResearch a partir de un archivo Equimo 0.2.3 y almacenada en el layout de parámetros JAX/Equinox de Meristax. La carga verifica cada fichero descargado contra su digest SHA-256, construye la arquitectura sin asignar pesos aleatorios y permite especificar `dtype=` y `device=` para cargar directamente en otra precisión o en acelerador. El modelo espera ejemplos no batcheados; el batching se realiza con `jax.vmap`.

## Capacidades

- Extracción de features visuales: produce embeddings de imagen de 384x384 listos para retrieval, clasificación o clustering.
- Comprensión semántica imagen-texto: hereda el alineamiento imagen-texto del preentrenamiento SigLIP 2, útil para zero-shot classification y búsqueda cross-modal.
- Localización y features densas: los objetivos de predicción enmascarada del paper mejoran la calidad de las representaciones espaciales, aprovechables en detección y segmentación.
- Capacidades multilingües: el paper upstream describe preentrenamiento multilingüe; el alcance exacto por idioma no está disponible en la información proporcionada.
- Integración JAX nativa: compatible con `jax.jit`, `jax.vmap`, sharding y entrenamiento diferenciable dentro de pipelines JAX.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es exclusivamente un codificador visual.

## Casos de uso

- Búsqueda visual y retrieval multimodal: indexar un catálogo de imágenes con los embeddings del codificador y recuperar por similitud coseno, o combinar con un codificador de texto SigLIP 2 para búsqueda texto-a-imagen. La calidad de features densas del modelo ayuda en consultas con objetos pequeños o composiciones complejas.
- Clasificación zero-shot de imágenes: calcular similitud entre el embedding de la imagen y embeddings de etiquetas textuales, sin entrenamiento adicional. Útil para taxonomías cambiantes o dominios con pocos datos etiquetados.
- Torre visual de sistemas vision-language: usar el codificador como extractor congelado o afinable dentro de un pipeline JAX que alimente un decoder de texto, aprovechando que los pesos ya están en formato Equinox.
- Moderación de contenido visual: clasificar imágenes por categorías mediante embeddings y un clasificador ligero entrenado encima, con la ventaja de que el backbone no requiere GPU de gran VRAM.
- Segmentación y detección asistida: extraer features densas por parche para tareas de segmentación semántica o como inicialización de cabezas de detección, gracias a las mejoras de localización de SigLIP 2.
- Preprocesado en pipelines de datos a gran escala: ejecutar el codificador sobre lotes de imágenes en TPU con `jax.vmap` y sharding para generar embeddings offline que alimenten sistemas de recomendación o deduplicación.
- Investigación en representaciones visuales: punto de partida para estudiar transferencia, probing lineal o fine-tuning con el stack JAX, sin necesidad de migrar a PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paper upstream (arXiv:2502.14786) reporta métricas para la familia SigLIP 2, pero no se incluyen en la información proporcionada y no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en FP32 para los pesos; alrededor de 0,6-0,8 GB en BF16/FP16. El pico de memoria durante el forward depende del tamaño de lote y de la resolución, pero con 576 tokens por imagen es contenido.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequeños; RTX 3060/4060 en adelante funcionan sin problema. Para throughput alto, A100, H100 o TPU v4/v5e son las opciones naturales dado el stack JAX.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 20xx en adelante, incluso integradas con suficiente memoria compartida para lotes pequeños).
- Opciones de despliegue: Meristax (JAX/Equinox) es la vía oficial de este checkpoint. No hay variantes GGUF ni soporte documentado en llama.cpp, Ollama, vLLM o TGI en la información proporcionada. Para servir en producción se puede envolver con un servidor JAX propio o exportar a otros formatos, aunque esto último no está documentado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / parche | Contexto visual | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitl16-384 (este) | 303,7 M | 384 / 16 | 576 tokens | Apache 2.0 | safetensors JAX | Hugging Face |
| google/siglip2-large-patch16-384 | ~303 M | 384 / 16 | 576 tokens | Apache 2.0 | safetensors PyTorch | Hugging Face (oficial) |
| google/siglip2-base-patch16-256 | ~93 M | 256 / 16 | 256 tokens | Apache 2.0 | safetensors PyTorch | Hugging Face (oficial) |
| openai/clip-vit-large-patch14-336 | ~428 M (visual) | 336 / 14 | 576 tokens | MIT (pesos) | safetensors PyTorch | Hugging Face |

La comparación con el checkpoint oficial de Google es directa: mismos pesos y licencia, distinto runtime (JAX frente a PyTorch). Frente a SigLIP 2 Base, este modelo ofrece más capacidad a costa de un mayor coste computacional. Frente a CLIP ViT-L/14, SigLIP 2 incorpora objetivos de entrenamiento adicionales que mejoran localización y features densas, aunque la comparación cuantitativa no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un codificador de features, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgos heredados del dataset de preentrenamiento imagen-texto de Google, que no está documentado en la información proporcionada. Puede amplificar estereotipos en clasificación zero-shot.
- La calidad de las features densas y de localización depende de la resolución de entrada; a 384x384 los objetos muy pequeños pueden perder detalle.
- El soporte multilingüe del paper upstream no se detalla por idioma en la información disponible; conviene validar el comportamiento en el idioma objetivo antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que los términos pueden cambiar upstream y que esta conversión no es una release oficial de Google ni implica endorsement.
- Dependencia del ecosistema Meristax y JAX/Equinox: no hay soporte documentado en PyTorch, llama.cpp, vLLM u Ollama, lo que limita su integración en stacks convencionales.
- Alucinación no aplica en sentido generativo, pero sí pueden aparecer falsos positivos en clasificación zero-shot por desalineación entre el vocabulario de etiquetas y la distribución de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitl16-384
- Modelo upstream: https://huggingface.co/google/siglip2-large-patch16-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio Big Vision (Google Research): https://github.com/google-research/big_vision
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia upstream de referencia: https://huggingface.co/google/siglip2-base-patch16-256
