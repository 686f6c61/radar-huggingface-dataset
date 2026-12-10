# RhizomeResearch/siglip2-vitso400m16-384

## Resumen

SigLIP 2 (ViT-so400m, patch 16, resolución 384) es un codificador de imágenes vision-language desarrollado originalmente por Google Research, publicado en el paper arXiv:2502.14786. El modelo combina el preentrenamiento imagen-texto con pérdida sigmoide característico de SigLIP con técnicas adicionales de captioning, autodestilación y predicción enmascarada, lo que mejora la comprensión semántica, la localización y la calidad de las representaciones densas. Esta ficha concreta corresponde a una conversión independiente realizada por RhizomeResearch para su librería Meristax.

El checkpoint alojado en este repositorio no es el modelo original de Google, sino una conversión de los pesos de `google/siglip2-so400m-patch16-384` al formato de parámetros JAX/Equinox de Meristax, almacenados como safetensors. Con 413 millones de parámetros y un tamaño de repo de 1,7 GB, se trata de un codificador visual puro (sin torre de texto) orientado a extracción de características de imagen.

Su relevancia radica en que permite utilizar los pesos de SigLIP 2 en el ecosistema JAX/Equinox a través de Meristax, una librería de modelos multimodales, manteniendo la licencia Apache 2.0 del modelo upstream. Es útil para tareas de clasificación zero-shot, recuperación imagen-texto, segmentación y otras aplicaciones que requieran embeddings visuales de alta calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), variante SigLIP 2 so400m, patch 16, resolución 384 |
| Parámetros totales | 413.018.352 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (codificador de imagen, sin contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors; la librería permite cargar con `dtype=` alternativo) |
| Idiomas soportados | no disponible (codificador visual; el modelo upstream SigLIP 2 es multilingüe) |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo SigLIP 2 en la variante so400m (aproximadamente 400 millones de parámetros en el encoder), con patch size 16 y resolución de entrada 384×384. SigLIP 2 extiende el preentrenamiento imagen-texto con pérdida sigmoide de SigLIP original añadiendo objetivos de captioning, autodestilación y predicción enmascarada, lo que produce mejores representaciones densas y capacidades de localización. Esta conversión concreta contiene únicamente el codificador de imagen, no la torre de texto.

Los pesos fueron convertidos desde el checkpoint original de Google al layout de parámetros JAX/Equinox de Meristax y almacenados como safetensors. La conversión se realizó a partir de un archivo de Equimo 0.2.3, con verificación SHA-256 del archivo fuente. No se dispone de información detallada sobre el número de tokens de entrenamiento ni la composición exacta del dataset en la información proporcionada; dichos detalles figuran en el paper original (arXiv:2502.14786).

## Capacidades

- Extracción de características visuales (image feature extraction) a partir de imágenes de entrada.
- Generación de embeddings visuales aptos para recuperación imagen-texto y búsqueda semántica.
- Clasificación zero-shot cuando se combina con embeddings de texto del modelo SigLIP 2 completo.
- Localización y representaciones densas mejoradas respecto a SigLIP original, según el paper upstream.
- Capacidades multilingües heredadas del modelo upstream SigLIP 2 (no verificables en esta conversión, que solo contiene el encoder visual).
- Soporte de tool calling / function calling: no aplica (no es un modelo generativo de texto).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidad especial: integración nativa con JAX/Equinox mediante Meristax, con verificación de integridad SHA-256 al cargar.

## Casos de uso

- Búsqueda visual y recuperación imagen-texto: usar los embeddings del encoder para indexar un catálogo de imágenes y recuperar las más relevantes ante una consulta, combinándolo con un encoder de texto SigLIP 2 compatible.
- Clasificación zero-shot de imágenes: calcular similitud entre embeddings de imagen y embeddings de texto de las clases candidatas para clasificar sin entrenamiento específico.
- Moderación de contenido visual: generar embeddings de imágenes entrantes y compararlos con prototipos de categorías no deseadas para filtrar contenido automáticamente.
- Segmentación y localización de objetos: aprovechar las representaciones densas mejoradas de SigLIP 2 para tareas de detección o segmentación aguas abajo con cabeceras ligeras.
- Sistemas de recomendación visual: indexar imágenes de producto y calcular similitud entre ellas para sugerir artículos visualmente relacionados.
- Preprocesamiento en pipelines multimodales: usar el encoder como extractor de características congelado dentro de un pipeline mayor de visión-lenguaje en JAX, aprovechando la carga verificada y el soporte de aceleradores de Meristax.
- Investigación en representaciones visuales: servir como backbone congelado para experimentos de probing y evaluación de calidad de embeddings en el ecosistema JAX/Equinox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los resultados del modelo upstream (`google/siglip2-so400m-patch16-384`) figuran en el paper arXiv:2502.14786, pero no se reproducen aquí al no estar incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en precisión completa (fp32) para los 413 millones de parámetros; alrededor de 0,85 GB en bf16/fp16. La activación y el batch añaden consumo adicional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en bf16; A100, H100 o RTX 4090 para mayor throughput y batches grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4070 y superiores, así como en GPUs con 6-8 GB en bf16.
- Opciones de despliegue: Meristax (JAX/Equinox) de forma nativa; el modelo upstream puede desplegarse con frameworks de inferencia estándar de Hugging Face, aunque esta conversión concreta está pensada para Meristax.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / patch | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitso400m16-384 (esta ficha) | 413 M | 384 / 16 | no aplica | Apache 2.0 | Hugging Face (conversión JAX/Equinox) |
| google/siglip2-so400m-patch16-384 | ~400 M (encoder) | 384 / 16 | no aplica | Apache 2.0 | Hugging Face (original, framework PyTorch) |
| google/siglip-so400m-patch14-384 | ~400 M (encoder) | 384 / 14 | no aplica | Apache 2.0 | Hugging Face |
| google/siglip2-base-patch16-256 | ~90 M (encoder) | 256 / 16 | no aplica | Apache 2.0 | Hugging Face |

La comparación de rendimiento entre estas variantes no está disponible en la información proporcionada; los datos comparativos figuran en el paper de SigLIP 2.

## Limitaciones y advertencias

- Esta conversión contiene únicamente el codificador de imagen; no incluye la torre de texto, por lo que no puede usarse por sí sola para tareas imagen-texto completas sin un encoder de texto compatible.
- Al ser una conversión independiente, no es una release oficial de Google y no implica respaldo de los autores originales.
- La licencia Apache 2.0 se hereda del modelo upstream y puede cambiar; conviene verificar los términos actuales antes de su uso en producción.
- Riesgo de sesgos: los sesgos del dataset de entrenamiento original de SigLIP 2 se trasladan a esta conversión; no se dispone de un análisis específico de sesgos en la información proporcionada.
- Riesgo de alucinación: no aplica directamente al ser un encoder, pero los embeddings pueden producir similitudes engañosas en dominios alejados de la distribución de entrenamiento.
- Limitaciones de idioma: el encoder visual no procesa texto; las capacidades multilingües dependen del encoder de texto emparejado.
- Requiere la librería Meristax y el ecosistema JAX/Equinox; no es directamente compatible con pipelines estándar de PyTorch sin conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria de esta conversión concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitso400m16-384
- Modelo upstream: https://huggingface.co/google/siglip2-so400m-patch16-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Código de Google Research (big_vision): https://github.com/google-research/big_vision
- Archivo fuente de la conversión (Equimo): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
