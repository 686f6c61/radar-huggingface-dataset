# radagon213/flatlay-brand-encoder

## Resumen

Flat-lay brand encoder es una familia de dos codificadores de imagen derivados de SigLIP2 y Marqo-FashionSigLIP, ajustados por radagon213 para una tarea muy concreta: agrupar y emparejar prendas de vestir fotografías de tipo flat-lay (prenda extendida sobre fondo plano) según su marca comercial, incluso cuando la marca no ha aparecido en el entrenamiento. El modelo resuelve el problema de open-set brand clustering y few-shot brand matching, es decir, identificar a qué marca pertenece una prenda con entre una y cinco imágenes de referencia.

La relevancia técnica del modelo no está en su tamaño, sino en el protocolo de entrenamiento: se usa exclusivamente la identidad de marca como etiqueta (con pérdidas ArcFace y SupCon) y se eliminan deliberadamente los logotipos como atajo, entrenando con pares de la misma imagen original y una versión con los logos difuminados. Esto fuerza al encoder a aprender señales de estilo, corte, materiales y patrones en lugar de depender del logo.

Se publican dos variantes: `siglip2-so400m-ft12` (428M parámetros, 512 dimensiones de embedding, ~68 img/s en TITAN RTX fp16, 43.0 de accuracy 5-shot en test 128-way sin logos) y `fashionsiglip-ft6` (93M parámetros, ~1000 img/s, 28.5 de accuracy 5-shot). La licencia es research-only, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (SigLIP2 / SigLIP), codificador de imagen con embedding L2-normalizado |
| Parametros totales | 428M (`siglip2-so400m-ft12`); 93M (`fashionsiglip-ft6`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada 576×768 flat-lay, padding a cuadrado blanco) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se asume fp16 en inferencia) |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | Research-only (non-commercial research use only) |
| Formato de pesos | Safetensors |
| Dimension de embedding | 512 |
| Modelo base | google/siglip2-so400m-patch14-378; Marqo/marqo-fashionSigLIP |
| Libreria | open_clip (open_clip_torch>=3.2) |
| Tamano del repo | 1.1 GB |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

Ambas variantes son codificadores de imagen tipo ViT derivados de SigLIP2 y de Marqo-FashionSigLIP. El ajuste fino es parcial: en `siglip2-so400m-ft12` se entrenan los últimos 12 de 27 bloques del transformer; en `fashionsiglip-ft6` se entrenan los últimos 6 bloques. La salida es un embedding de 512 dimensiones L2-normalizado, adecuado para similitud coseno.

El entrenamiento usa identidad de marca como única etiqueta, combinando ArcFace (margen angular para separar clases) y SupCon (aprendizaje contrastivo supervisado). Para evitar que el modelo aprenda el logotipo como atajo, cada ítem se presenta en dos versiones: la foto original y una copia con los logos difuminados, muestreadas aleatoriamente durante el entrenamiento. El dataset son 72.8k flat-lays frontales de cinco tipos de prenda, procedentes de dos storefronts de Farfetch, con nombres de marca normalizados a 2.140 marcas. El split es por marca: 1.927 marcas / 54k ítems en train, 85 / 6.7k en validación (selección de modelo) y 128 / 12k en test.

## Capacidades

- Extracción de embeddings de imagen de prendas flat-lay (512 dimensiones, L2-normalizados).
- Open-set brand clustering: agrupa prendas de marcas no vistas en entrenamiento.
- Few-shot brand matching (1 a 5 disparos): construye un prototipo por marca como media de los embeddings de soporte y clasifica por similitud coseno.
- Emparejamiento y recuperación de imágenes (image retrieval) por identidad de marca o colección.
- Robustez parcial a la ausencia de logotipos, gracias al entrenamiento con versiones logo-removed.
- Evaluación estándar en episodios N-way k-shot (5-way 5-shot: 84.9; 20-way 5-shot: 66.7).
- No soporta texto, tool calling, agentes ni otras capacidades multimodales más allá de la codificación de imagen.

## Casos de uso

- Agrupación de catálogo por marca: dado un conjunto de fotos flat-lay sin metadatos, el modelo genera embeddings y un clustering (por ejemplo, k-means o HDBSCAN) para proponer agrupaciones de marca, útil para auditar catálogos de marketplace.
- Verificación de atribución de marca: con 5 imágenes de referencia por marca, se calcula el prototipo y se compara por coseno cada nueva prenda, permitiendo detectar listados mal etiquetados o falsificaciones de atribución.
- Deduplicación y organización de inventario: agrupar ítems del mismo diseño o colección dentro de un almacén de imágenes, usando la similitud de embedding para reducir duplicados.
- Búsqueda visual interna (visual search): indexar un catálogo con embeddings de 512 dimensiones y servir búsquedas por similitud para encontrar prendas de la misma marca o estilo.
- Análisis de surtido y tendencias: agrupar por marca y tipo de prenda para medir presencia de marcas en un retailer o comparar colecciones entre temporadas.
- Detección de marcas no catalogadas (open-set): al no requerir que la marca esté en el conjunto de entrenamiento, permite descubrir marcas nuevas o emergentes en un flujo de imágenes.
- Preprocesado para pipelines de recomendación: usar los embeddings como features de entrada para modelos de recomendación o ranking de moda.

## Benchmarks y rendimiento

Resultados reportados en la model card (test, logos eliminados; accuracy media por marca sobre 5 sorteos de soporte):

| Modelo (test, sin logos) | 1-shot | 5-shot | NMI | ARI | Pair AUC | 5-shot con logos |
|---|---:|---:|---:|---:|---:|---:|
| DINOv2-L (frozen) | 9.5 | 11.9 | 28.5 | – | 60.7 | 11.9 |
| FashionSigLIP (frozen) | 13.0 | 25.6 | 33.5 | – | 73.7 | 28.4 |
| fashionsiglip-ft6 | 14.9 | 28.5 | 37.8 | 7.7 | 73.5 | 30.8 |
| SigLIP2-SO400M (frozen) | 16.2 | 30.9 | 37.6 | – | 77.3 | 39.1 |
| siglip2-so400m-ft12 | 24.9 | 43.0 | 49.9 | 16.7 | 84.4 | 49.0 |

Niveles de azar: 128-way accuracy 0.8%, pair AUC 50, NMI ~12.5, ARI 0. Episodios estándar para `siglip2-so400m-ft12`: 5-way 5-shot 84.9; 20-way 5-shot 66.7.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 1.1 GB; en fp16, `siglip2-so400m-ft12` (428M parámetros) requiere aproximadamente 1 GB de pesos más overhead de activaciones; `fashionsiglip-ft6` (93M) cabe holgadamente en menos de 1 GB.
- GPU recomendadas: TITAN RTX (medición oficial: ~68 img/s para la variante SO400M, ~1000 img/s para la variante 93M en fp16). Cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4090 y similares; la variante de 93M es especialmente ligera.
- Opciones de despliegue: el código oficial usa `open_clip_torch>=3.2`, `torch`, `safetensors`, `huggingface_hub` y `pillow`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de imagen).
- Latencia y throughput: ~68 img/s (SO400M, TITAN RTX fp16) y ~1000 img/s (93M, TITAN RTX fp16). No se reportan latencias por imagen individuales.

## Comparativa con modelos similares

| Modelo | Parametros | Embedding | 5-shot (128-way, sin logos) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| siglip2-so400m-ft12 | 428M | 512 | 43.0 | Research-only | Hugging Face |
| fashionsiglip-ft6 | 93M | 512 | 28.5 | Research-only | Hugging Face |
| SigLIP2-SO400M (frozen) | ~400M | – | 30.9 | Apache-2.0 | Hugging Face |
| FashionSigLIP (frozen) | ~93M | – | 25.6 | Apache-2.0 | Hugging Face |
| DINOv2-L (frozen) | ~300M | – | 11.9 | Apache-2.0 (uso general) | Hugging Face |

La ventaja del ajuste fino es clara frente a los modelos base congelados: +12.1 puntos en 5-shot sobre SigLIP2-SO400M y +17.4 sobre FashionSigLIP. El coste es una licencia restringida a investigación.

## Limitaciones y advertencias

- Entrenado con el catálogo de un único retailer (Farfetch, lujo/diseñador, solo flat-lays frontales); se espera una brecha de dominio en otros retailers, fotos sobre modelo o tomas de detalle.
- Sin logotipos, la mayoría de errores confunden marcas del mismo nicho (por ejemplo, plumas de lujo o denim premium); las marcas grandes y diversas son las más difíciles.
- 19 marcas de test tienen una línea hermana en train (por ejemplo, `moncler` frente a `moncler grenoble`); excluirlas eleva la accuracy de test a 45.3, lo que indica cierta confusión entre líneas hermanas.
- Licencia research-only: no se permite uso comercial de los pesos. Las imágenes de entrenamiento son © Farfetch y las marcas respectivas, usadas solo para investigación; no se incluyen imágenes ni metadatos de producto.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos en el emparejamiento de marcas cuando las prendas son visualmente similares.
- No dispone de capacidades de texto, tool calling ni agentes; es exclusivamente un encoder de imagen.
- El preprocesado asume flat-lays 3:4 a 576×768 y rellena a cuadrado blanco; otras relaciones de aspecto pueden degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/radagon213/flatlay-brand-encoder
- Código: https://github.com/DaixuanLi/flatlay-brand-encoder
- Modelo base SigLIP2: https://huggingface.co/google/siglip2-so400m-patch14-378
- Modelo base Marqo-FashionSigLIP: https://huggingface.co/Marqo/marqo-fashionSigLIP
