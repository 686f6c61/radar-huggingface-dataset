# RhizomeResearch/siglip2-vitb16-384

## Resumen

siglip2-vitb16-384 es una conversión a JAX/Equinox de los pesos del codificador de imagen de Google SigLIP 2, en su variante base con parches de 16x16 y resolución de 384 píxeles. Lo publica RhizomeResearch como parte de Meristax, una biblioteca de modelos multimodales escrita en JAX y Equinox. No es un modelo nuevo: es una reimplementación de infraestructura de `google/siglip2-base-patch16-384`, orientada a quien quiera ejecutar el encoder visual de SigLIP 2 dentro del ecosistema JAX en lugar de PyTorch.

El modelo resuelve extracción de características visuales: convierte una imagen en un vector de embedding (y, en su variante densa, en un mapa de características por parche) alineado con el espacio semántico de SigLIP 2. Es útil como bloque de visión en pipelines multimodales, para búsqueda y recuperación de imágenes, clasificación zero-shot, segmentación guiada por texto o como encoder congelado en sistemas de visión-lenguaje.

La relevancia es de nicho pero clara: el ecosistema JAX carecía de conversiones cuidadas y verificables de los encoders SigLIP 2. Meristax valida cada fichero descargado contra su SHA-256 y reconstruye la arquitectura sin asignar pesos aleatorios primero, lo que reduce el consumo de memoria en la carga. El checkpoint pesa 344,4 MB, tiene 86.088.960 parámetros y se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base), parches 16x16, resolución 384x384 |
| Parametros totales | 86.088.960 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible; pesos en safetensors, con opción de cargar en otra precisión mediante `dtype=` |
| Idiomas soportados | no disponible en la model card; el paper de SigLIP 2 describe entrenamiento multilingüe |
| Licencia | Apache 2.0 (heredada de SigLIP 2, no la licencia propia de Meristax) |
| Formato de pesos | safetensors (layout de parámetros JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer base con parches de 16x16 y entrada de 384x384 píxeles, el codificador de imagen de SigLIP 2. SigLIP 2 parte del preentrenamiento imagen-texto con pérdida sigmoide de SigLIP y lo amplía con preentrenamiento basado en captioning, autodestilación y predicción enmascarada, lo que mejora la comprensión semántica, la localización y la calidad de las características densas. El checkpoint aquí publicado contiene únicamente el encoder de imagen, no el encoder de texto ni la cabeza de proyección conjunta.

Sobre el entrenamiento original no hay cifras en la información disponible: la model card no detalla número de tokens, composición del dataset ni si hubo RLHF o ajuste por preferencias, y remite al paper (arXiv:2502.14786) para esos datos. La conversión a Meristax se realizó desde un archivo de Equimo 0.2.3 del repositorio `poiretclement/equimo`, con SHA-256 verificado, y los pesos se reorganizaron al layout de parámetros de JAX/Equinox. La API espera un ejemplo sin batch y requiere `jax.vmap` para procesar lotes.

## Capacidades

- Extracción de características visuales: genera embeddings de imagen a partir de entradas de 384x384.
- Características densas por parche, adecuadas para tareas de localización y segmentación.
- Alineación imagen-texto heredada de SigLIP 2, que habilita clasificación zero-shot y búsqueda imagen-texto si se combina con el encoder de texto correspondiente.
- Comprensión semántica mejorada respecto a SigLIP 1 gracias al preentrenamiento con captioning y autodestilación.
- Ejecución en JAX con JIT, diferenciación automática y aceleración en TPU/GPU.
- Carga con verificación de integridad SHA-256 y sin asignación previa de pesos aleatorios.
- No incluye generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un encoder visual.

## Casos de uso

- Búsqueda y recuperación de imágenes: indexar un corpus con los embeddings de 384 dimensiones del ViT-Base y servir búsquedas por similitud vectorial; el tamaño del modelo permite indexar millones de imágenes con coste de inferencia bajo.
- Clasificación zero-shot: emparejar los embeddings de imagen con embeddings de texto de las etiquetas candidatas para clasificar sin entrenamiento específico, útil en taxonomías que cambian con frecuencia.
- Segmentación y localización guiada por texto: usar las características densas por parche para generar mapas de relevancia y alimentar cabezas de segmentación.
- Bloque de visión en sistemas visión-lenguaje: congelar el encoder y conectarlo a un decoder de lenguaje en JAX, aprovechando que todo el grafo es diferenciable de extremo a extremo.
- Detección de duplicados y near-duplicates en catálogos de imágenes: comparar embeddings para deduplicar datasets de entrenamiento o catálogos de producto.
- Moderación de contenido visual: clasificación zero-shot o con una cabeza lineal ligera sobre los embeddings para filtrar categorías de imagen en pipelines de ingestión.
- Investigación en JAX: servir como encoder de referencia para experimentos de alineación multimodal, con pesos verificados y reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de ImageNet, retrieval ni segmentación para esta conversión, y no se deben extrapolar los números del paper de SigLIP 2 sin verificación, ya que esta conversión no reporta una evaluación propia.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 344 MB de pesos más activaciones; en bf16/fp16, aproximadamente 172 MB de pesos. Con lotes grandes, las activaciones dominan el consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes moderados; A100/H100 para throughput alto o lotes muy grandes. También es viable en TPU al ser JAX.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, incluso con lotes amplios.
- Opciones de despliegue: la librería Meristax sobre JAX; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / parche | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitb16-384 | 86,1 M | 384 / 16 | JAX + Equinox (Meristax) | Apache 2.0 | Hugging Face, conversion no oficial |
| google/siglip2-base-patch16-384 | 86,1 M (aprox.) | 384 / 16 | PyTorch (transformers) | Apache 2.0 | Hugging Face, release oficial |
| google/siglip-base-patch16-384 (SigLIP 1) | ~93 M | 384 / 16 | PyTorch | Apache 2.0 | Hugging Face, release oficial |
| openai/clip-vit-base-patch32 | ~86 M (vision) | 224 / 32 | PyTorch | MIT | Hugging Face, release oficial |

La diferencia principal frente a `google/siglip2-base-patch16-384` es el framework: misma arquitectura y mismos pesos de origen, distinto runtime. Frente a SigLIP 1, SigLIP 2 incorpora captioning, autodestilación y predicción enmascarada, con mejoras reportadas en el paper en localización y características densas. Frente a CLIP, SigLIP 2 usa pérdida sigmoide en lugar de softmax contrastivo y resolución de entrada mayor.

## Limitaciones y advertencias

- Es una conversión independiente, no una release oficial de Google; no hay aval implícito de los autores originales.
- Solo incluye el encoder de imagen: no hay encoder de texto ni cabeza de proyección, por lo que las tareas imagen-texto requieren emparejar con el componente de texto correspondiente.
- La licencia es Apache 2.0 heredada de SigLIP 2; los términos pueden cambiar upstream y conviene revisar la versión vigente antes de uso comercial. Los ficheros LICENSE y NOTICE del repo recogen las condiciones y la atribución.
- Riesgo de sesgos heredados del dataset de preentrenamiento original, no documentados en esta model card.
- Sin benchmarks propios publicados: no hay garantía de que la conversión reproduzca exactamente las métricas del modelo original.
- La API espera entradas sin batch; usar `jax.vmap` es responsabilidad del usuario y un uso incorrecto puede degradar el rendimiento.
- El ecosistema de despliegue es limitado: no hay integración con servidores de inferencia estándar para modelos de lenguaje.
- Sin información sobre idiomas soportados en la model card; las capacidades multilingües del paper aplican al par imagen-texto completo, no a este encoder aislado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitb16-384
- Modelo base upstream: https://huggingface.co/google/siglip2-base-patch16-384
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio de referencia de Google Big Vision: https://github.com/google-research/big_vision
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio Equimo usado en la conversión: https://huggingface.co/poiretclement/equimo
