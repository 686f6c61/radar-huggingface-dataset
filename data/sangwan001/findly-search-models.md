# sangwan001/findly-search-models

## Resumen

`findly-search-models` es un repositorio espejo que contiene el paquete de modelos ONNX Runtime para Android del sistema Aves Smart Search. No es un modelo entrenado por el autor del repositorio, sino una copia byte a byte de los artefactos convertidos del modelo OpenCLIP ViT-B/32 entrenado sobre LAION-2B (variante `laion2b_s34b_b79k`). El repositorio lo publica el usuario sangwan001 bajo licencia MIT y su función es servir como espejo reproducible de los ficheros ONNX ya cuantizados que usa la aplicación Aves.

El modelo subyacente es un CLIP de dos torres (imagen y texto) con arquitectura ViT-B/32 para la rama visual y un transformer de texto con tokenizador BPE de OpenAI CLIP. Produce embeddings de 512 dimensiones L2-normalizados que permiten clasificación zero-shot de imágenes mediante comparación con prompts de texto. El paquete está exportado a ONNX Runtime y cuantizado dinámicamente, lo que lo hace apto para ejecución en dispositivos móviles Android sin GPU dedicada.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un artefacto de despliegue para búsqueda visual y clasificación zero-shot en el borde. Resulta útil para quien necesite reproducir exactamente el pipeline de Aves o reutilizar un CLIP ViT-B/32 en formato ORT para aplicaciones móviles con requisitos de tamaño reducido (unos 164 MB de pesos en total).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres: ViT-B/32 (imagen) + transformer de texto con tokenizador BPE de OpenAI CLIP |
| Parametros totales | no disponible (ViT-B/32, del orden de 150M en el modelo original; el paquete incluye dos ficheros ORT separados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens para la rama de texto |
| Tipos de cuantizacion | cuantizacion dinamica aplicada durante la exportacion a ONNX Runtime (no se detalla el esquema exacto en la model card) |
| Idiomas soportados | no disponible (el tokenizador BPE de CLIP esta orientado a ingles) |
| Licencia | MIT para los artefactos del modelo; el codigo upstream de Aves es BSD-3-Clause |
| Formato de pesos | ONNX Runtime (`.ort`), mas vocabulario BPE en `.txt.gz` |
| Dimension del embedding | 512, L2-normalizado |
| Entrada de imagen | RGB, 224x224 tras recorte central con redimensionado del lado corto |
| Tamano del repo | 0.2 GB |
| Ficheros del paquete | `image.ort` (96.259.920 bytes), `text.ort` (67.919.656 bytes), `bpe_simple_vocab_16e6.txt.gz` (1.356.917 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es OpenCLIP ViT-B/32 entrenado sobre LAION-2B con la configuracion `laion2b_s34b_b79k`. La rama visual es un Vision Transformer con parches de 32x32 y la rama de texto es un transformer que procesa hasta 77 tokens con el tokenizador BPE de OpenAI CLIP. Ambas ramas proyectan a un espacio comun de 512 dimensiones, lo que permite calcular similitud coseno entre embeddings de imagen y de texto para clasificacion zero-shot o recuperacion multimodal.

El entrenamiento original se realizo sobre pares imagen-texto de LAION-2B mediante objetivo contrastivo. La model card no aporta detalles sobre numero exacto de tokens, composicion del dataset ni si hubo etapas de ajuste fino adicionales. La conversion a ONNX Runtime con cuantizacion dinamica la realizo el proyecto upstream Aves, no el autor de este espejo; el repositorio se limita a replicar los tres ficheros con sus hashes SHA-256 fijados para garantizar reproducibilidad.

## Capacidades

- Clasificacion zero-shot de imagenes mediante comparacion con etiquetas de texto arbitrarias.
- Generacion de embeddings de imagen (512 dimensiones, L2-normalizados) para busqueda visual y similitud.
- Generacion de embeddings de texto (512 dimensiones) en el mismo espacio latente que las imagenes.
- Recuperacion imagen-texto y texto-imagen (retrieval multimodal).
- Ejecucion en ONNX Runtime, orientada a dispositivos Android y entornos sin GPU.
- No soporta tool calling ni function calling.
- No es un modelo generativo de texto ni soporta razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de audio ni de vision mas alla de la codificacion de imagen.
- Soporte multilingue: no disponible; el tokenizador BPE de CLIP esta pensado para ingles.

## Casos de uso

- Busqueda visual en aplicaciones moviles: indexar embeddings de imagenes en el dispositivo y recuperar por similitud con una consulta de texto, aprovechando el formato ORT y el tamano reducido del paquete.
- Clasificacion zero-shot de fotos en Android: etiquetar imagenes con categorias definidas en tiempo de ejecucion sin reentrenar, usando la rama de texto para generar los prototipos de clase.
- Moderacion o filtrado de contenido en el borde: comparar imagenes contra prompts de texto de categorias sensibles antes de subirlas a un servidor, con inferencia local.
- Organizacion automatica de galerias: agrupar fotos por similitud semantica calculando embeddings y aplicando clustering sobre los vectores de 512 dimensiones.
- Deduplicacion y near-duplicate detection: detectar imagenes casi identicas comparando embeddings normalizados con umbral de similitud coseno.
- Preanotacion de datasets: generar etiquetas candidatas zero-shot para acelerar el etiquetado humano en pipelines de vision por computador.
- Prototipado rapido de funciones de busqueda multimodal: validar la viabilidad de un producto de busqueda por texto sobre un catalogo de imagenes antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de ImageNet zero-shot, retrieval ni latencia. El modelo original OpenCLIP ViT-B/32 LAION-2B tiene resultados publicados en su propia model card y en el paper de OpenCLIP, pero no se reproducen aqui al no estar en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa unos 164 MB en disco; en inferencia CPU el consumo de RAM es del orden de unos cientos de MB segun el runtime.
- GPU recomendadas: no requiere GPU; esta pensado para CPU y para aceleracion NNAPI en Android mediante ONNX Runtime.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles de gama media.
- Opciones de despliegue: ONNX Runtime (Python, C++, Java/Kotlin para Android), con posibles aceleradores NNAPI o XNNPACK.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El modelo esta dividido en dos ficheros (`image.ort` y `text.ort`), lo que permite cargar solo la rama necesaria segun el caso de uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Embedding | Licencia | Formato |
|---|---|---|---|---|---|
| findly-search-models (este) | ViT-B/32 (~150M, no confirmado) | 77 tokens | 512 | MIT | ONNX Runtime cuantizado |
| OpenCLIP ViT-B/32 LAION-2B (original) | ~150M | 77 tokens | 512 | MIT | safetensors / PyTorch |
| OpenAI CLIP ViT-B/32 | ~150M | 77 tokens | 512 | MIT | PyTorch |
| SigLIP Base | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

La comparativa con SigLIP u otros CLIP modernos no puede completarse con rigor porque la informacion proporcionada no incluye sus especificaciones. La diferencia principal de este repositorio frente al OpenCLIP original es el formato: ONNX Runtime cuantizado y dividido en dos ficheros, listo para movil, frente a pesos PyTorch/safetensors.

## Limitaciones y advertencias

- El tokenizador de texto es el BPE de OpenAI CLIP, orientado a ingles; el rendimiento en castellano u otros idiomas puede degradarse notablemente.
- Es un modelo contrastivo, no generativo: no produce texto, no razona y no soporta agentes ni tool calling.
- Riesgo de sesgo heredado de LAION-2B: los pares imagen-texto de LAION pueden contener sesgos demograficos y culturales que se reflejan en los embeddings.
- La cuantizacion dinamica puede introducir una perdida de precision respecto al modelo original en formato flotante; la model card no cuantifica esa degradacion.
- El repositorio es un espejo, no el proyecto upstream; para soporte, issues o actualizaciones conviene acudir al repositorio Aves Smart Search original.
- La licencia MIT cubre los artefactos del modelo, pero el codigo de la aplicacion Aves es BSD-3-Clause y no esta incluido aqui.
- No se especifican limitaciones de contexto mas alla de los 77 tokens de la rama de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sangwan001/findly-search-models
- Modelo upstream Aves Smart Search: https://huggingface.co/sliderforthewin/aves-smart-search
- Revision concreta del upstream: https://huggingface.co/sliderforthewin/aves-smart-search/tree/505b7504cf51b7d2cb641febb019955b04878df9/openclip-vitb32-laion2b-v1
- OpenCLIP LAION ViT-B/32 s34B b79K: https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K
