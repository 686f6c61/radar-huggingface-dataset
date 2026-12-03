# rao-studios/Mistral-Multimodal-Embed-1B-mlx-8bit

## Resumen

Mistral-Multimodal-Embed-1B (MLX, 8bit) es una conversion no oficial al formato MLX del modelo mistralai/Mistral-Multimodal-Embed-1B, publicada por rao-studios para su uso en inferencia local sobre hardware Apple Silicon a traves del framework Frigate. El modelo original lo desarrolla Mistral AI y su proposito es generar embeddings conjuntos de texto e imagen en un unico espacio vectorial de 1.024 dimensiones, pensado para tareas de recuperacion imagen-texto (image-text retrieval) y busqueda semantica multimodal.

Se trata de un modelo de 1.241.620.225 parametros (aproximadamente 1,24 mil millones) que combina una torre de texto tipo transformer causal de 14 capas con una torre de vision basada en un ViT de 24 capas. La conversion mantiene la torre de texto en 8 bits mientras que la torre de imagen, el codificador de video y las proyecciones permanecen en bfloat16, tal y como se publicaron originalmente. El repositorio ocupa 1,8 GB.

Su relevancia actual radica en que permite ejecutar un modelo de embeddings multimodales de Mistral AI en equipos de consumo con chip de Apple, sin necesidad de GPU dedicada, manteniendo una paridad casi exacta con el modelo original en PyTorch (coseno medio de 0,99972 en texto y 0,99928 en imagen). La licencia Apache-2.0 facilita su adopcion tanto en investigacion como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: torre de texto causal (14 capas) + torre de vision ViT (24 capas) + codificador temporal de video |
| Parametros totales | 1.241.620.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; los benchmarks se miden a 512 tokens |
| Tipos de cuantizacion | Torre de texto en 8 bits; torre de imagen, codificador de video y proyecciones en bfloat16 |
| Idiomas soportados | Multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), archivo model.safetensors de 1.751 MB |

## Arquitectura y entrenamiento

El modelo es un encoder contrastivo multimodal. La torre de texto es un transformer causal de 14 capas con dimension oculta de 1.792, atencion causal con posiciones rotatorias (RoPE), y el embedding se extrae en el token de fin de secuencia, se proyecta a 1.024 dimensiones y se normaliza en L2. La torre de imagen es un ViT de 24 capas con dimension oculta de 1.024, parches de 14 px, posiciones rotatorias 2D, fusion de parches 2x2 y agregacion por maximo global, proyectada igualmente a 1.024 dimensiones y normalizada en L2. Las imagenes conservan su relacion de aspecto: el lado mas largo se lleva a 448 px y ambos lados se ajustan a multiplos de 28, con remuestreo equivalente a INTER_AREA de OpenCV. El modelo incluye ademas un codificador temporal de video cuyos pesos estan presentes en el archivo, aunque Frigate no los ejecuta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El modelo original emplea un objetivo contrastivo (etiqueta mistral_contrastive) para alinear texto e imagen en un espacio comun. La model card indica que el modelo se dirige a imagenes y videos naturales, quedando fuera de alcance documentos, contenido con mucho OCR y codigo en esta version.

## Capacidades

- Generacion de embeddings de texto en 1.024 dimensiones, sin necesidad de prompts: el texto se embebe tal cual.
- Generacion de embeddings de imagen en el mismo espacio vectorial de 1.024 dimensiones, permitiendo comparacion directa texto-imagen.
- Recuperacion imagen-texto: una descripcion y su imagen quedan proximas en el espacio de embeddings.
- Procesamiento de imagenes con relacion de aspecto variable (lado mas largo a 448 px, lados multiplos de 28).
- Soporte multilingue en la torre de texto.
- Pesos de codificador temporal de video presentes en el archivo, aunque no ejecutables en Frigate.
- No incluye codigo Python del modelo; la implementacion corre a cargo de Frigate en Swift (Sources/mlx_embeddings/MistralContrastive*.swift).
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso, ya que es un modelo de embeddings, no generativo.

## Casos de uso

- Busqueda semantica de imagenes por descripcion textual: indexar un catalogo de fotografias con la torre de imagen y consultar mediante lenguaje natural con la torre de texto, aprovechando el espacio comun de 1.024 dimensiones y la paridad con el modelo original (recall@1 del 82,2 % en Flickr30k).
- Organizacion automatica de fototecas en local: en un Mac con chip Apple, generar embeddings de imagenes y agruparlas por similitud semantica sin enviar datos a la nube, con un consumo de 1,65 GB para ambas torres en memoria.
- Moderacion o filtrado de contenido visual: comparar imagenes entrantes contra un conjunto de referencia de embeddings etiquetados para detectar contenido similar.
- Sistemas de recomendacion visual: calcular similitud entre imagenes o entre imagen y descripcion de producto para sugerir articulos relacionados.
- Anotacion automatica de conjuntos de datos de imagen: emparejar imagenes con descripciones candidatas mediante similitud coseno para preetiquetar datos de entrenamiento.
- Recuperacion multimodal en aplicaciones de escritorio: integrar el embedder en una app macOS mediante Frigate para busqueda de imagenes dentro de una aplicacion nativa, con 12,2 imagenes por segundo en un M4 Max.
- Prototipado e investigacion en entornos sin GPU: validar pipelines de retrieval multimodal en hardware de consumo antes de escalar a infraestructura con GPU, gracias a la paridad numerica con PyTorch.

## Benchmarks y rendimiento

Resultados de recuperacion de texto (nDCG@10, 512 tokens) comparados con voyage-4-nano:

| Modelo | scifact | nfcorpus | germanquad | alloprof | Media |
|---|---|---|---|---|---|
| voyage-4-nano @1024 (bf16) | 0,729 | 0,390 | 0,952 | 0,543 | 0,653 |
| voyage-4-nano @1024 (8 bits, Frigate) | 0,728 | 0,390 | 0,951 | 0,542 | 0,653 |
| Mistral-Multimodal-Embed-1B (fp32) | 0,458 | 0,112 | 0,723 | 0,237 | 0,383 |
| Mistral-Multimodal-Embed-1B (8 bits, Frigate) | 0,457 | 0,114 | 0,723 | 0,241 | 0,384 |

Paridad de texto (nDCG@10, 512 tokens), PyTorch fp32 frente a esta conversion:

| Dataset | Upstream (PyTorch, fp32) | Esta conversion (Frigate/MLX) |
|---|---|---|
| scifact | 0,4584 | 0,4573 |
| nfcorpus | 0,1121 | 0,1141 |
| germanquad | 0,7235 | 0,7231 |
| alloprof | 0,2368 | 0,2406 |

Coseno medio frente a los vectores upstream: 0,99972 (minimo 0,99750), sin valores no finitos.

Paridad de imagen (Flickr30k, split de test de 1.000 imagenes y 5.000 descripciones, keep_ratio a 448 px), recall@1 en porcentaje:

| Direccion | Upstream (PyTorch, fp32) | Esta conversion (Frigate/MLX) |
|---|---|---|
| La descripcion encuentra su imagen | 82,3 | 82,2 |
| La imagen encuentra una de sus descripciones | 95,5 | 95,7 |

Coseno medio de los vectores de imagen frente a upstream: 0,99928 (minimo 0,98871). La torre de imagen en float32 iguala a upstream a 1,00000; la diferencia se debe a la aritmetica bfloat16.

Rendimiento en Apple M4 Max (128 GB) mediante FrigateEmbedder:

| Metrica | Valor |
|---|---|
| Torre de texto en memoria | 0,84 GB |
| Pico durante embedding de texto (lotes de 8, hasta 512 tokens) | 2,31 GB |
| Huella maxima del proceso | 1,94 GB |
| Documentos por segundo (SciFact, 5.183 abstracts) | 15 |
| Ambas torres en memoria | 1,65 GB |
| Pico durante embedding de imagenes (lotes de 4) | 3,01 GB |
| Imagenes por segundo (Flickr30k test, 1.000) | 12,2 |

## Requisitos de hardware

- VRAM/ memoria unificada estimada: 0,84 GB para la torre de texto y 1,65 GB para ambas torres; pico de 2,31 GB embebiendo texto y 3,01 GB embebiendo imagenes.
- Hardware objetivo: Apple Silicon con MLX; las mediciones publicadas corresponden a un Apple M4 Max con 128 GB de memoria unificada.
- No se proporcionan datos para GPU NVIDIA o AMD; el formato MLX esta disenado para Apple Silicon, por lo que en otras plataformas habria que usar el modelo original en PyTorch.
- Cabe holgadamente en cualquier Mac con chip Apple Silicon de gama media o alta; el requisito de memoria es modesto (por debajo de 4 GB en pico).
- Opciones de despliegue: Frigate (unica via documentada, con FrigateEmbedder en Swift). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15 documentos por segundo en SciFact y 12,2 imagenes por segundo en Flickr30k test sobre M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B (esta conversion) | 1,24 mil millones | no disponible (evaluado a 512 tokens) | Embeddings multimodales texto-imagen | Apache-2.0 | MLX via Frigate |
| voyage-4-nano | no disponible | no disponible (evaluado a 512 tokens) | Embeddings de texto | no disponible | Incluido en Frigate |
| mistralai/Mistral-Multimodal-Embed-1B | 1,24 mil millones | no disponible | Embeddings multimodales texto-imagen | Apache-2.0 | PyTorch, Hugging Face |

En recuperacion de texto puro, voyage-4-nano supera claramente a este modelo (media nDCG@10 de 0,653 frente a 0,384), lo que confirma que el modelo de Mistral esta orientado a imagenes y video, no a documentos textuales. Frente al modelo upstream en PyTorch, esta conversion ofrece una paridad practicamente identica con la ventaja de ejecutarse en hardware Apple.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por Mistral AI.
- Rendimiento limitado en recuperacion de texto: media nDCG@10 de 0,384 frente a 0,653 de voyage-4-nano; el propio autor advierte que documentos, contenido con mucho OCR y codigo quedan fuera de alcance.
- Solo ejecutable mediante Frigate en Apple Silicon; no hay codigo Python del modelo incluido y no se documenta soporte para otros runtimes.
- El codificador de video no se ejecuta en Frigate pese a que sus pesos estan presentes.
- La torre de texto en 8 bits y la torre de imagen en bfloat16 introducen pequenas desviaciones frente a fp32 (coseno minimo de 0,98871 en imagen).
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la similitud coseno puede producir falsos positivos en retrieval con contenido fuera de dominio.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser multilingue y entrenado con datos web, es probable que herede sesgos de esos datos.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse LICENSE.txt y NOTICE.txt con la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rao-studios/Mistral-Multimodal-Embed-1B-mlx-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Repositorio Frigate: https://github.com/rao-studios/Frigate
