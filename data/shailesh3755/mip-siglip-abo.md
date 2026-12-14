# shailesh3755/mip-siglip-abo

## Resumen

`mip-siglip-abo` es un modelo de visión-lenguaje derivado de `google/siglip-base-patch16-256-multilingual`, afinado por el usuario shailesh3755 para recuperación de imágenes de producto y clasificación de imagen en zero-shot en el dominio del comercio electrónico. El objetivo es encontrar artículos visualmente similares a partir de pares imagen-título, siguiendo la receta que Mercari publicó para su sistema Similar Looks y aplicándola sobre datos públicos.

El modelo parte de la arquitectura SigLIP (Vision Transformer con codificador de texto emparejado y pérdida sigmoidea) con 370.626.050 parámetros y resolución de parche 16 a 256 píxeles. Se ha afinado sobre 263.305 imágenes de Amazon Berkeley Objects con sus títulos (7.864 en japonés y 255.441 en inglés), manteniendo congelados los embeddings de tokens de texto. En la validación de recuperación de imagen del mismo artículo, el R@10 sube de 0,975 en el modelo base a 0,9885 en el afinado.

Su relevancia radica en que demuestra que un ajuste ligero sobre SigLIP multilingüe con datos de catálogo mejora la recuperación de productos sin necesidad de reentrenar el codificador de texto, y publica los vectores de imagen y su proyección PCA a 128 dimensiones para reutilización directa en sistemas de búsqueda visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (Vision Transformer con codificador de texto emparejado, patch 16, 256 px) |
| Parametros totales | 370.626.050 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión-lenguaje, no generativo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP de `google/siglip-base-patch16-256-multilingual`: un codificador de imagen tipo Vision Transformer con parches de 16x16 a resolución 256x256 y un codificador de texto emparejado, entrenados con pérdida sigmoidea sobre pares imagen-texto en lugar de softmax contrastivo. El ajuste fino mantiene congelados los embeddings de tokens de texto y aplica la pérdida sigmoidea de SigLIP con la restricción de que ningún título aparezca dos veces en un mismo batch.

El entrenamiento se realizó sobre 263.305 imágenes de entrenamiento de Amazon Berkeley Objects con sus títulos (7.864 en japonés y 255.441 en inglés), durante 4.114 pasos con batch de 128, 2 épocas, learning rate 1e-05 con scheduler coseno, sobre una Tesla T4. El autor indica que sigue la receta de Mercari para Similar Looks adaptada a datos públicos.

## Capacidades

- Clasificación de imagen en zero-shot (pipeline `zero-shot-image-classification`).
- Recuperación de imágenes visualmente similares (image-similarity) a partir de vectores de imagen.
- Emparejamiento imagen-título en el dominio de producto (comercio electrónico).
- Soporte multilingüe limitado a japonés e inglés en las etiquetas de texto.
- Generación de embeddings de imagen reutilizables (el autor publica vectores y proyección PCA a 128 dimensiones).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda visual en catálogo: indexar los embeddings de imagen de los productos y recuperar los más cercanos a una foto de consulta; el R@10 de 0,9885 en recuperación del mismo artículo lo hace adecuado para motores de búsqueda visual interna.
- Recomendación de "artículos similares" en fichas de producto: dado el vector de la imagen principal, devolver los vecinos más próximos del catálogo, replicando el caso de Similar Looks de Mercari.
- Etiquetado automático de productos: usar la clasificación zero-shot con etiquetas de categoría en inglés o japonés para asignar categorías a imágenes nuevas sin entrenamiento adicional.
- Deduplicación de listados: detectar imágenes casi idénticas entre anuncios distintos comparando vectores en el espacio de 128 dimensiones publicado por el autor.
- Moderación y control de calidad de catálogo: emparejar imagen y título para detectar discrepancias entre la foto y el texto del anuncio.
- Filtrado de imágenes de consulta en atención al cliente: clasificar una foto enviada por el usuario contra un conjunto de categorías predefinidas antes de enrutarla a un agente.

## Benchmarks y rendimiento

| Metrica | Modelo base | Modelo afinado |
|---|---|---|
| Recuperación de imagen del mismo artículo, R@10 (2.000 imágenes principales frente a 5.558 imágenes de esos artículos) | 0,975 | 0,9885 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 370,6 M de parámetros en fp32 el modelo ocupa aproximadamente 1,5 GB de pesos (tamaño del repo), por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor entrenó sobre Tesla T4; para inferencia son suficientes GPUs de consumo como RTX 3060, 4070 o 4090.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-4 GB de VRAM libre según el lote.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), endpoints compatibles según los tags del Hub; no se indica soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shailesh3755/mip-siglip-abo` | 370,6 M | 256 px, patch 16 | R@10 0,9885 en recuperación de mismo artículo (validación propia) | Apache 2.0 | Hugging Face |
| `google/siglip-base-patch16-256-multilingual` | 370,6 M | 256 px, patch 16 | R@10 0,975 en la misma validación | Apache 2.0 | Hugging Face |
| Otros modelos SigLIP afinados para e-commerce | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El ajuste se ha hecho exclusivamente sobre Amazon Berkeley Objects; el rendimiento fuera de ese dominio (otras categorías de producto, otras distribuciones de imagen) no está validado.
- Los idiomas de las etiquetas de texto se limitan a japonés e inglés; el comportamiento con otros idiomas no está documentado.
- Los embeddings de tokens de texto están congelados, por lo que la adaptación al dominio se produce solo en el lado de la imagen y en la proyección compartida.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, razonamiento ni tool calling.
- Riesgo de sesgo heredado del modelo base y de la distribución de Amazon Berkeley Objects (productos, iluminación y fondos típicos de catálogo).
- La licencia Apache 2.0 cubre el modelo, pero los datos de Amazon Berkeley Objects tienen licencia CC BY 4.0 con atribución a Amazon.com; conviene revisar las obligaciones de atribución si se redistribuyen derivados.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/shailesh3755/mip-siglip-abo
- Modelo base: https://huggingface.co/google/siglip-base-patch16-256-multilingual
- Vectores de imagen y PCA a 128 dimensiones: https://huggingface.co/datasets/shailesh3755/mip-abo-vectors
- Amazon Berkeley Objects (dataset): no disponible como enlace en la información proporcionada
