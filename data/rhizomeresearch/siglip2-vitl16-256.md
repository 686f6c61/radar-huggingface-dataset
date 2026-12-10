# RhizomeResearch/siglip2-vitl16-256

## Resumen

SigLIP 2 es una familia de codificadores visión-lenguaje desarrollada por Google Research que extiende el preentrenamiento imagen-texto con pérdida sigmoide de SigLIP incorporando preentrenamiento basado en captioning, autodestilación y predicción enmascarada. Esta ficha corresponde a `RhizomeResearch/siglip2-vitl16-256`, una conversión no oficial de los pesos del codificador de imagen `google/siglip2-large-patch16-256` al formato JAX/Equinox de la librería Meristax. No es un modelo generativo: es un extractor de características visuales que produce embeddings de imagen alineados con texto.

El checkpoint contiene 303.361.024 parámetros (aproximadamente 303 M) en un repositorio de 1,2 GB, con arquitectura ViT-L/16 a resolución 256x256. Su relevancia radica en que permite reutilizar los pesos de SigLIP 2 —con mejoras en comprensión semántica, localización y características densas respecto al SigLIP original— dentro del ecosistema JAX/Equinox, útil para pipelines de recuperación multimodal, clasificación zero-shot y tareas de visión que requieran embeddings densos de alta calidad.

La licencia es Apache 2.0, heredada del modelo upstream, y el pipeline declarado es `image-feature-extraction`. El modelo no soporta generación de texto ni tareas generativas; su función es exclusivamente la codificación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16), codificador de imagen SigLIP 2 |
| Parametros totales | 303.361.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; admite `dtype=` al cargar) |
| Idiomas soportados | no disponible (codificador de imagen; el componente textual de SigLIP 2 es multilingüe, pero este repo solo incluye el encoder visual) |
| Licencia | Apache 2.0 (heredada de SigLIP 2) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Resolución de entrada | 256x256 |
| Tamaño de parche | 16x16 |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamaño Large con parches de 16x16 y resolución de entrada 256x256, correspondiente al codificador de imagen de `google/siglip2-large-patch16-256`. SigLIP 2, descrito en el paper arXiv:2502.14786, parte del preentrenamiento imagen-texto con pérdida sigmoide de SigLIP y añade tres componentes: preentrenamiento basado en captioning, autodestilación y predicción enmascarada. Estos cambios mejoran la comprensión semántica, la localización de objetos y la calidad de las características densas frente a SigLIP v1.

Los pesos de este repositorio no fueron entrenados por RhizomeResearch: son una conversión de un archivo Equimo 0.2.3 (de `poiretclement/equimo`) al layout de parámetros JAX/Equinox de Meristax, almacenados como safetensors. La conversión verifica cada archivo descargado contra su digest SHA-256. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni los detalles de RLHF/DPO en la información proporcionada; esos datos corresponden al paper original de SigLIP 2 y no se reproducen aquí.

## Capacidades

- Extracción de características de imagen: genera embeddings visuales a partir de imágenes de 256x256.
- Recuperación imagen-texto: los embeddings están alineados con el espacio textual de SigLIP 2, lo que permite búsqueda cross-modal.
- Clasificación zero-shot: mediante comparación de embeddings de imagen con embeddings de etiquetas textuales.
- Características densas: adecuado para tareas de segmentación y localización gracias a las mejoras de SigLIP 2 en features densos.
- Detección y localización de objetos: el paper reporta mejoras en localization respecto a SigLIP v1.
- No soporta tool calling, function calling ni agentes: es un codificador, no un modelo generativo.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- Capacidades multilingües: no aplicables al encoder visual aislado; el componente textual multilingüe de SigLIP 2 no está incluido en este repositorio.
- Sin modo thinking ni capacidades de audio.

## Casos de uso

- Búsqueda visual en catálogos: indexar embeddings de imágenes de producto y permitir búsqueda por texto o por imagen similar; el modelo produce vectores alineados con texto que hacen viable la recuperación cross-modal a escala.
- Clasificación zero-shot de imágenes: comparar el embedding de una imagen con embeddings de descripciones textuales de clases, sin necesidad de entrenamiento adicional, útil para taxonomías que cambian con frecuencia.
- Moderación de contenido visual: generar embeddings de imágenes subidas por usuarios y compararlos contra un conjunto de referencia de contenido no permitido, aprovechando las características densas para detectar regiones.
- Segmentación y localización asistida: usar los features densos del encoder como base para cabezales de segmentación o detección en pipelines de visión por computador.
- Sistemas de recomendación visual: calcular similitud entre embeddings de imágenes para sugerir contenido visualmente relacionado en feeds o plataformas de descubrimiento.
- Preprocesamiento en pipelines JAX: integrar el encoder en flujos de entrenamiento o inferencia escritos en JAX/Equinox, con carga verificada por SHA-256 y control de `dtype` y `device` para aceleradores.
- Deduplicación de imágenes: detectar imágenes duplicadas o casi duplicadas en grandes conjuntos mediante similitud de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas propias y la model card remite al paper de SigLIP 2 (arXiv:2502.14786) para los resultados del modelo upstream, que no se reproducen aquí al no estar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 303 M parámetros, en fp32 requiere aproximadamente 1,2 GB solo para pesos; en bf16/fp16 alrededor de 0,6 GB. Sumando activaciones para imágenes de 256x256, un presupuesto de 2-4 GB es razonable.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, L40S para alto throughput; RTX 4090, RTX 3090, RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 y superiores; también en GPUs con 4-6 GB si se usa bf16.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía nativa; no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitl16-256 | 303 M | 256x256 | no aplica | Apache 2.0 | safetensors (JAX) | Hugging Face |
| google/siglip2-large-patch16-256 | no disponible en la información | 256x256 | no aplica | Apache 2.0 | safetensors (PyTorch) | Hugging Face |
| google/siglip-base-patch16-256 | no disponible en la información | 256x256 | no aplica | Apache 2.0 | safetensors (PyTorch) | Hugging Face |
| openai/clip-vit-large-patch14 | no disponible en la información | 224x224 | no aplica | MIT | safetensors (PyTorch) | Hugging Face |

La comparación principal es con el modelo upstream `google/siglip2-large-patch16-256`: misma arquitectura y pesos, pero en formato PyTorch y con el componente textual incluido. Este repositorio solo contiene el encoder visual y requiere Meristax para su uso nativo.

## Limitaciones y advertencias

- Es una conversión no oficial: no cuenta con el respaldo de los autores de SigLIP 2 y no implica endoso alguno.
- Solo incluye el codificador de imagen: no permite tareas que requieran el encoder textual de SigLIP 2 (por ejemplo, cálculo directo de similitud imagen-texto sin un encoder de texto compatible).
- Sesgos: los hereda del dataset de preentrenamiento de SigLIP 2, no detallado en la información disponible; pueden aparecer sesgos demográficos y culturales en los embeddings.
- Alucinación: no aplica en sentido generativo, pero los embeddings pueden producir falsos positivos en tareas de recuperación o clasificación si el dominio se aleja del entrenamiento.
- Limitaciones de idioma: el encoder visual no procesa texto; cualquier uso multilingüe depende de un encoder textual externo compatible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los términos pueden cambiar upstream; conviene revisar la versión vigente antes de desplegar en producción.
- Dependencia de Meristax: el uso nativo requiere la librería JAX/Equinox de RhizomeResearch; la interoperabilidad con el ecosistema PyTorch no está documentada.
- Sin benchmarks publicados en este repositorio: no hay garantía de rendimiento verificable independientemente de los resultados del paper upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitl16-256
- Modelo upstream: https://huggingface.co/google/siglip2-large-patch16-256
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Big Vision (Google Research): https://github.com/google-research/big_vision
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia Apache 2.0: https://huggingface.co/google/siglip2-base-patch16-256
