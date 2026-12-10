# RhizomeResearch/siglip2-vitl16-512

## Resumen

`siglip2-vitl16-512` es una conversión no oficial de los pesos del codificador de imagen SigLIP 2 de Google (`google/siglip2-large-patch16-512`) al formato JAX/Equinox de la librería Meristax, desarrollada por RhizomeResearch. SigLIP 2 es una familia de codificadores visión-lenguaje que extiende el preentrenamiento imagen-texto con pérdida sigmoide de SigLIP incorporando preentrenamiento basado en captioning, autodestilación y predicción enmascarada, lo que mejora la comprensión semántica, la localización y la calidad de las características densas.

El checkpoint corresponde a la variante "large" con parches de 16x16 píxeles y resolución de entrada de 512x512, con 304.147.456 parámetros (aproximadamente 304 millones) y un peso de 1,22 GB en safetensors. No es un modelo generativo: es un extractor de características de imagen (pipeline `image-feature-extraction`) pensado para tareas de visión como clasificación zero-shot, recuperación imagen-texto, segmentación y detección.

Su relevancia radica en que ofrece los pesos de SigLIP 2 en un stack JAX/Equinox nativo, lo que facilita su integración en pipelines de investigación que ya trabajan con JAX y permite cargar los pesos directamente en aceleradores con control de precisión, sin depender de PyTorch. La licencia es Apache 2.0, heredada del modelo upstream.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con parches 16x16, encoder de imagen SigLIP 2 |
| Parametros totales | 304.147.456 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 512x512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la librería permite `dtype=` al cargar) |
| Idiomas soportados | no disponible (el encoder de imagen no procesa texto directamente) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer (ViT) que procesa imágenes de 512x512 píxeles divididas en parches de 16x16, correspondiente al codificador de imagen del modelo SigLIP 2 large de Google. SigLIP 2 parte del preentrenamiento imagen-texto con pérdida sigmoide de SigLIP y lo amplía con objetivos de captioning, autodestilación y predicción enmascarada, lo que mejora las representaciones semánticas y densas frente a la versión original.

Los detalles concretos de composición del dataset de entrenamiento (número de tokens, proporción de datos, uso de RLHF/DPO) no están disponibles en la información proporcionada. Esta ficha describe únicamente la conversión de pesos: el repositorio no documenta un reentrenamiento propio, sino la conversión del checkpoint upstream `google/siglip2-large-patch16-512` al layout de parámetros de Meristax, con verificación de integridad mediante SHA-256 de cada archivo descargado.

## Capacidades

- Extracción de características de imagen (embeddings) para tareas downstream.
- Comprensión semántica de imágenes y alineación imagen-texto heredada de SigLIP 2.
- Localización y características densas mejoradas respecto a SigLIP original.
- Clasificación zero-shot y recuperación imagen-texto (uso típico del encoder).
- Soporte de precisión configurable al cargar (`dtype=`) y carga directa en acelerador (`device=`).
- Procesamiento por lotes mediante `jax.vmap` (la API toma un ejemplo no batcheado).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible en esta información (el encoder de imagen no genera texto).

## Casos de uso

- Búsqueda y recuperación imagen-texto: generar embeddings de imagen con el encoder y compararlos con embeddings de texto de un codificador de texto SigLIP 2 emparejado para construir un motor de búsqueda visual.
- Clasificación zero-shot de imágenes: calcular similitudes entre embeddings de imagen y prompts de texto para etiquetar imágenes sin entrenamiento específico.
- Moderación de contenido visual: usar los embeddings como entrada a un clasificador ligero que detecte categorías de imágenes en pipelines de revisión.
- Segmentación y detección asistida: aprovechar las características densas mejoradas de SigLIP 2 como backbone congelado para tareas de localización.
- Investigación en JAX: integrar el encoder en pipelines de investigación que ya usan JAX/Equinox, evitando la dependencia de PyTorch y permitiendo control fino de precisión y dispositivo.
- Filtrado y deduplicación de datasets de imágenes: generar embeddings para agrupar o eliminar imágenes duplicadas o visualmente similares en conjuntos de datos grandes.
- Preentrenamiento de modelos multimodal: usar el encoder como componente visual congelado en arquitecturas visión-lenguaje propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1,22 GB en precisión original; en fp32 ocuparía aproximadamente 1,2 GB de parámetros más activaciones, y en bf16/fp16 alrededor de 0,6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en bf16; A100/H100 para lotes grandes o investigación a escala.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con VRAM suficiente.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es el método documentado; no se indica soporte para vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo generativo de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / parche | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitl16-512 | 304 M | 512 / 16 | Apache 2.0 | safetensors (JAX/Equinox) | Conversión no oficial para Meristax |
| google/siglip2-large-patch16-512 | ~304 M | 512 / 16 | Apache 2.0 | safetensors (PyTorch) | Modelo upstream oficial |
| SigLIP original (large) | similar | 384 / 16 | Apache 2.0 | safetensors | Sin mejoras de captioning ni autodestilación |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: no cuenta con el respaldo de los autores de SigLIP 2 y no debe presentarse como release oficial.
- No es un modelo generativo ni de lenguaje: no responde a prompts de texto ni realiza razonamiento.
- Riesgo de sesgos heredados del dataset de preentrenamiento de SigLIP 2; no se documentan evaluaciones de sesgo en esta información.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero los embeddings pueden producir similitudes engañosas en dominios alejados de los datos de entrenamiento.
- Limitaciones de idioma y contexto: no disponibles; al ser un encoder de imagen, el comportamiento multilingüe depende del codificador de texto emparejado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los términos pueden cambiar upstream; conviene revisar la versión vigente antes de usar en producción.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validación comunitaria; verificar la integridad de los pesos antes de usarlos en producción.
- La API de Meristax toma un ejemplo no batcheado; es necesario usar `jax.vmap` para lotes, lo que añade complejidad frente a frameworks con batching nativo.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitl16-512
- Modelo upstream: https://huggingface.co/google/siglip2-large-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio big_vision de Google: https://github.com/google-research/big_vision
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia upstream de referencia: https://huggingface.co/google/siglip2-base-patch16-256
