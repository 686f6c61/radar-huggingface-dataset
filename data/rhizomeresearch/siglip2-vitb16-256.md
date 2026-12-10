# RhizomeResearch/siglip2-vitb16-256

## Resumen

SigLIP 2 ViT-B/16 a 256 píxeles es el codificador de imágenes del modelo SigLIP 2 de Google, convertido al formato de la librería Meristax (JAX/Equinox) por RhizomeResearch. SigLIP 2 extiende el preentrenamiento imagen-texto con pérdida sigmoide de SigLIP añadiendo preentrenamiento basado en captioning, autodestilación y predicción enmascarada, lo que mejora la comprensión semántica, la localización y la calidad de las características densas. Este checkpoint concreto corresponde a la variante base con parches de 16x16 y resolución de entrada de 256x256 píxeles.

El repositorio contiene únicamente los pesos del codificador visual (no el codificador de texto ni la torre multimodal completa), empaquetados como safetensors en el layout de parámetros de Meristax. Con 85.843.200 parámetros y un tamaño de repo de 0,3 GB, es un modelo ligero orientado a extracción de características visuales, no a generación.

Su relevancia radica en que ofrece una implementación nativa en JAX/Equinox de un codificador SigLIP 2, lo que facilita su uso en pipelines de investigación basados en JAX (entrenamiento diferenciable, vmap, integración con aceleradores TPU/GPU) sin depender de PyTorch. Es una conversión independiente, no una release oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) base, parches 16x16, resolución 256x256 |
| Parametros totales | 85.843.200 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precisión original; se puede cargar con `dtype=` en Meristax) |
| Idiomas soportados | no disponible (codificador visual; el modelo SigLIP 2 original es multilingüe en su torre de texto, no incluida aquí) |
| Licencia | Apache 2.0 (heredada de SigLIP 2) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer base con tamaño de parche 16 y resolución de entrada 256x256, correspondiente al codificador de imágenes de `google/siglip2-base-patch16-256`. SigLIP 2 parte del preentrenamiento imagen-texto con pérdida sigmoide de SigLIP y lo amplía con tres componentes: preentrenamiento basado en captioning (generación de descripciones), autodestilación y predicción enmascarada. Según la model card, estas técnicas mejoran la comprensión semántica, la localización y la calidad de las características densas frente a SigLIP original.

Los pesos de este repositorio se obtuvieron convirtiendo un archivo de Equimo 0.2.3 al layout de parámetros JAX/Equinox de Meristax y almacenándolos como safetensors. La carga verifica cada archivo descargado contra su digest SHA-256. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; esos datos corresponden al paper original de SigLIP 2 (arXiv:2502.14786), no a esta conversión.

## Capacidades

- Extracción de características visuales: genera embeddings de imagen a partir de entradas de 256x256 píxeles, adecuados para tareas de retrieval, clasificación lineal y clustering.
- Características densas: al estar basado en SigLIP 2, proporciona features de mapa (por parche) útiles para segmentación y localización, no solo un vector global.
- Comprensión semántica imagen-texto: los embeddings son comparables con embeddings de texto del SigLIP 2 original (torre de texto no incluida en este repo), lo que permite búsqueda imagen-texto si se dispone del codificador textual correspondiente.
- Ejecución en JAX/Equinox: soporta `jax.vmap` para lotes, carga con `dtype=` y `device=` para precisión o acelerador alternativos.
- No incluye: generación de texto, tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo thinking. Es exclusivamente un codificador visual.

## Casos de uso

- Búsqueda y recuperación multimodal: indexar un corpus de imágenes con los embeddings del codificador y realizar búsqueda por similitud contra embeddings de texto del SigLIP 2 original, aprovechando la alineación imagen-texto del preentrenamiento.
- Clasificación de imágenes con pocas etiquetas: usar los embeddings como features congeladas y entrenar un clasificador lineal encima, útil cuando no hay presupuesto para fine-tuning completo.
- Segmentación y localización densa: explotar las características por parche para tareas de detección de objetos o segmentación semántica con cabezas ligeras, gracias a la mejora de features densas de SigLIP 2.
- Filtrado y moderación de contenido visual: calcular embeddings de imágenes entrantes y compararlos contra prototipos de categorías para detección de contenido no deseado en pipelines de ingestión.
- Investigación en JAX: integrar el codificador en pipelines diferenciables de JAX/Equinox para experimentos de investigación (destilación, adaptación de dominio, probing) sin salir del ecosistema JAX.
- Preprocesamiento para sistemas RAG multimodales: convertir imágenes de documentos en vectores para almacenarlos en una base vectorial y recuperarlos junto con texto en un sistema de preguntas y respuestas sobre documentos.
- Deduplicación y clustering de imágenes: agrupar imágenes visualmente similares en grandes colecciones usando la similitud de sus embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 343,4 MB en precisión original; en FP32 la inferencia requiere del orden de 1-2 GB de VRAM incluyendo activaciones para lotes pequeños, y menos en FP16/BF16. Cifra orientativa, no proporcionada por el autor.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; RTX 3060/4060 en adelante son suficientes. Para lotes grandes o entrenamiento de cabezas, A100/H100 o TPU son adecuadas por el soporte nativo de JAX.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs de consumo actuales, dado su tamaño reducido.
- Opciones de despliegue: Meristax (JAX/Equinox) es la vía nativa; no se documentan exports a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / parche | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitb16-256 (este) | 85,8 M | 256 / 16 | no aplica | Apache 2.0 | Hugging Face (conversión JAX) |
| google/siglip2-base-patch16-256 (upstream) | ~86 M (codificador) | 256 / 16 | no aplica | Apache 2.0 | Hugging Face (PyTorch) |
| SigLIP 2 variantes mayores (p. ej. so400m) | mayor | variable | no aplica | Apache 2.0 | Hugging Face |
| CLIP ViT-B/16 | ~86 M (codificador) | 224 / 16 | no aplica | MIT (según variante) | Hugging Face |

La comparación se limita a datos estructurales; no se dispone de resultados de benchmarks en la información proporcionada para comparar rendimiento numérico entre estos modelos.

## Limitaciones y advertencias

- Es solo el codificador visual: no incluye la torre de texto, por lo que no puede usarse por sí solo para tareas imagen-texto sin el codificador textual correspondiente de SigLIP 2.
- Conversión independiente: no es una release oficial de Google; no hay endorsement implícito de los autores originales.
- Sesgos: al derivar de SigLIP 2, hereda los sesgos del dataset de preentrenamiento original, no documentados en esta ficha.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios alejados de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los términos pueden cambiar upstream; se recomienda verificar la versión vigente enlazada en la model card.
- Sin datos de benchmarks ni de rendimiento en esta conversión; no se puede garantizar paridad numérica exacta con el modelo original de PyTorch.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitb16-256
- Modelo upstream: https://huggingface.co/google/siglip2-base-patch16-256
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio big_vision de Google Research: https://github.com/google-research/big_vision
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
