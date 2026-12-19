# RhizomeResearch/tips-vitb14-hr

## Resumen

`tips-vitb14-hr` es una conversión comunitaria a JAX/Equinox de los pesos del modelo TIPS ViT-B/14 de Google DeepMind, publicada por RhizomeResearch dentro de su librería Meristax. TIPS (Text-Image Pretraining with Spatial Awareness) es una familia de encoders imagen-texto diseñada para tareas de visión general y uso multimodal, con especial énfasis en características espaciales densas. El repositorio empaqueta dos componentes: un encoder de imagen ViT-B/14 (`vision/`) y un encoder de texto transformer (`text/`), ambos en formato safetensors.

El modelo resuelve tareas de clasificación de imágenes zero-shot y recuperación imagen-texto, y resulta relevante para la comunidad JAX porque permite cargar los pesos oficiales de `google/tipsv1-b14` en un stack nativo de JAX/Equinox sin depender de PyTorch. La arquitectura ViT-B/14 implica aproximadamente 86 millones de parámetros en la torre de visión; el tamaño de contexto, los parámetros totales exactos y los idiomas soportados no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/14 (vision) + transformer encoder de texto (text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la carga admite `dtype=` para cambiar precisión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de `google/tipsv1-b14`) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El componente de visión es un Vision Transformer ViT-B/14, con parches de 14x14 píxeles y backbone tipo base. El componente de texto es un transformer encoder que incluye el tokenizador SentencePiece. El entrenamiento sigue el paradigma de pretraining imagen-texto de TIPS, orientado a producir representaciones espaciales densas además de embeddings globales, lo que lo hace adecuado tanto para clasificación zero-shot como para tareas de segmentación o localización densa.

Los pesos de este repositorio no son un entrenamiento nuevo: son una conversión de los checkpoints oficiales de `google/tipsv1-b14` desde archivos Equimo (versiones 0.2.3 para visión y 0.2.4 para texto) al layout de parámetros de Meristax, con verificación de digest SHA-256 de cada archivo. No se dispone de detalles sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificación de imágenes zero-shot mediante comparación de embeddings imagen-texto.
- Recuperación imagen-texto y texto-imagen.
- Extracción de características espaciales densas para tareas de visión densa.
- Generación de embeddings multimodales alineados en un espacio compartido.
- Soporte de tokenización SentencePiece para el encoder de texto.
- Inferencia en JAX/Equinox con `jax.vmap` para procesamiento por lotes.
- No disponible: tool calling, agentes, razonamiento multi-paso, modo thinking, audio.

## Casos de uso

- Clasificación zero-shot en producción: usar los embeddings de imagen y texto para etiquetar imágenes sin entrenamiento específico, aprovechando la alineación imagen-texto de TIPS.
- Búsqueda visual en catálogos: indexar embeddings de imagen y recuperar por consulta textual en un motor de búsqueda multimodal.
- Moderación de contenido: clasificar imágenes contra descripciones textuales de categorías prohibidas mediante similitud de embeddings.
- Anotación asistida de datasets: generar etiquetas preliminares zero-shot para acelerar el etiquetado humano en pipelines de datos.
- Investigación en visión densa: extraer características espaciales del encoder ViT-B/14 para experimentos de segmentación o localización en JAX.
- Integración en stacks JAX existentes: sustituir modelos PyTorch por esta conversión nativa en pipelines de inferencia JAX/Equinox.
- Prototipado de sistemas multimodal: combinar los dos encoders para construir demos de recuperación imagen-texto sin dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,8 GB en total (345,3 MB visión + 438,5 MB texto); la inferencia en fp32 requiere aproximadamente 2-3 GB de VRAM, y menos en bf16/fp16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 son sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070 o superiores.
- Opciones de despliegue: Meristax (JAX/Equinox), con soporte de `dtype=` y `device=` para cargar directamente en acelerador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tips-vitb14-hr (esta ficha) | no disponible (ViT-B/14 + text encoder) | no disponible | Apache 2.0 | Hugging Face, JAX/Equinox |
| google/tipsv1-b14 | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| CLIP ViT-B/14 | ~150 M (aprox.) | 77 tokens de texto | MIT (variantes) | Amplia, PyTorch |
| SigLIP ViT-B/14 | ~200 M (aprox.) | 64 tokens de texto | Apache 2.0 | Amplia, PyTorch/JAX |

Los datos de CLIP y SigLIP son aproximados y no provienen de la información proporcionada; se incluyen solo como referencia de categoría. No se dispone de comparativas de rendimiento publicadas para esta conversión.

## Limitaciones y advertencias

- Es una conversión independiente, no un lanzamiento oficial de Google DeepMind; no implica respaldo de los autores originales.
- La licencia Apache 2.0 se hereda de los pesos upstream y puede cambiar; conviene verificar la versión vigente antes de uso comercial.
- No se documentan idiomas soportados ni longitud de contexto del encoder de texto.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de embeddings, los sesgos se manifiestan en la calidad de la recuperación y clasificación.
- El modelo requiere la librería Meristax y JAX/Equinox; no es directamente compatible con pipelines de Hugging Face Transformers.
- El tokenizador SentencePiece requiere la dependencia extra `tokenizers`.
- Los modelos Meristax procesan un ejemplo no batcheado por llamada; hay que usar `jax.vmap` para lotes.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/tips-vitb14-hr
- Modelo base: https://huggingface.co/google/tipsv1-b14
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio TIPS: https://github.com/google-deepmind/tips
- Paper TIPS: https://arxiv.org/abs/2410.16512
- Conversión Equimo: https://huggingface.co/poiretclement/equimo
