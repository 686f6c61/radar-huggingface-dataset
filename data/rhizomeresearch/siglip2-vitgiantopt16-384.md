# RhizomeResearch/siglip2-vitgiantopt16-384

## Resumen

SigLIP 2 es una familia de codificadores visión-lenguaje desarrollada por Google Research que extiende el preentrenamiento imagen-texto con pérdida sigmoide de la primera generación de SigLIP incorporando objetivos adicionales de captioning, autodestilación y predicción enmascarada. Este repositorio concreto, `RhizomeResearch/siglip2-vitgiantopt16-384`, contiene una conversión independiente de los pesos del codificador de imagen del modelo `google/siglip2-giant-opt-patch16-384` al formato JAX/Equinox de la librería Meristax, publicada bajo licencia Apache 2.0.

El modelo es un Vision Transformer de tipo "giant" con patch size 16 y resolución de entrada 384×384, con aproximadamente 1.135 millones de parámetros. Su función principal es la extracción de características visuales densas y semánticas, no la generación de texto: se trata de un encoder que produce embeddings de imagen alineados con el espacio textual de SigLIP 2, útil como componente en pipelines multimodales, clasificación zero-shot, recuperación imagen-texto y tareas de localización.

La relevancia de esta ficha reside en que ofrece una implementación alternativa en JAX/Equinox (vía Meristax) de un modelo originalmente distribuido en PyTorch, lo que interesa a equipos que trabajan con el ecosistema JAX y necesitan pesos verificados por SHA-256 con carga directa en aceleradores. La conversión preserva la licencia Apache 2.0 del original y no cuenta con el respaldo de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de SigLIP 2, patch size 16, resolución 384×384 |
| Parametros totales | 1.135.329.792 (~1,14 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (encoder de imagen; el componente textual de SigLIP 2 es multilingüe, pero este repo solo incluye el encoder visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estándar de tipo "giant" con patch size 16 y resolución de entrada 384×384, correspondiente al codificador de imagen del modelo SigLIP 2 de Google. SigLIP 2 se entrena con una combinación de objetivos: la pérdida sigmoide de imagen-texto original, preentrenamiento basado en captioning, autodestilación y predicción enmascarada, lo que mejora la comprensión semántica, la localización y la calidad de las características densas frente a SigLIP 1. El modelo original se distribuye como par encoder de imagen + encoder de texto; este repositorio contiene únicamente el encoder visual.

Los pesos de este repositorio no se han reentrenado: se han convertido desde un archivo de Equimo 0.2.3 (repositorio `poiretclement/equimo`, commit `8add307d`) al layout de parámetros JAX/Equinox de Meristax y se han almacenado en safetensors. La carga verifica cada archivo descargado contra su digest SHA-256. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni los detalles de RLHF/DPO en la información proporcionada; esos datos corresponden al paper de SigLIP 2 (arXiv:2502.14786).

## Capacidades

- Extracción de características visuales: genera embeddings de imagen de alta dimensión adecuados para recuperación, clustering y clasificación.
- Comprensión semántica imagen-texto: al estar alineado con el espacio textual de SigLIP 2, permite tareas de zero-shot y recuperación imagen-texto cuando se combina con el encoder textual correspondiente.
- Características densas y localización: los objetivos de entrenamiento de SigLIP 2 mejoran la calidad de features densas, útiles para segmentación y detección débilmente supervisada.
- Procesamiento por lotes mediante `jax.vmap` (el modelo toma un ejemplo no batcheado y se vectoriza explícitamente).
- Carga en precisión alternativa o en acelerador mediante los argumentos `dtype=` y `device=`.
- Soporte de tool calling / function calling: no aplica (modelo de visión, no generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no disponible en este repo (solo encoder visual).
- Capacidades especiales: no dispone de modo thinking, visión generativa, audio ni decodificación especulativa.

## Casos de uso

- Recuperación imagen-texto (image-text retrieval): usar los embeddings del encoder visual junto con el encoder textual de SigLIP 2 para indexar y buscar imágenes por descripción en un catálogo, aprovechando el alineamiento semántico del preentrenamiento sigmoide.
- Clasificación zero-shot de imágenes: calcular similitudes entre embeddings de imagen y embeddings de etiquetas textuales para clasificar sin entrenamiento específico, útil en dominios con pocas anotaciones.
- Moderación de contenido visual: extraer features densas para alimentar clasificadores ligeros de contenido sensible en pipelines de moderación a gran escala.
- Búsqueda visual en productos de comercio electrónico: indexar imágenes de catálogo con el encoder y permitir búsqueda por similitud visual o por texto, con la ventaja de un encoder de 1,14 mil millones de parámetros que ofrece representaciones ricas.
- Segmentación y localización débilmente supervisada: emplear las características densas mejoradas de SigLIP 2 para tareas de detección de regiones u objetos con supervisión a nivel de imagen.
- Preprocesamiento en pipelines multimodales: servir como torre visual en sistemas que combinan un LLM con un encoder de imagen, extrayendo embeddings que luego se proyectan al espacio del modelo de lenguaje.
- Investigación en JAX/Equinox: reproducir experimentos de visión con pesos verificados criptográficamente y cargables directamente en TPU/GPU, sin depender del ecosistema PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación propias de esta conversión; los resultados del modelo original deben consultarse en el paper de SigLIP 2 (arXiv:2502.14786).

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 4,5 GB solo para pesos (coincide con el tamaño del repo); en BF16/FP16, unos 2,3 GB; con overhead de activaciones para lotes pequeños, prever 4-8 GB en BF16.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia cómoda en BF16; GPUs con 8 GB o más pueden ejecutar el modelo en BF16 con lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB (RTX 3070/4060 Ti en adelante) usando BF16; en FP32 requiere 12 GB o más.
- Opciones de despliegue: Meristax (JAX/Equinox) es la vía nativa; al ser pesos convertidos, no hay soporte directo documentado en vLLM, llama.cpp, Ollama o TGI para este formato. Para usar el modelo original en PyTorch puede recurrirse a `google/siglip2-giant-opt-patch16-384` con Transformers.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / patch | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitgiantopt16-384 (este) | ~1,14 mil M | 384 / 16 | no aplica | Apache 2.0 | Hugging Face, JAX/Equinox |
| google/siglip2-giant-opt-patch16-384 | ~1,14 mil M (encoder imagen) | 384 / 16 | no aplica | Apache 2.0 | Hugging Face, PyTorch |
| google/siglip2-so400m-patch14-384 | ~0,88 mil M (encoder imagen) | 384 / 14 | no aplica | Apache 2.0 | Hugging Face, PyTorch |
| google/siglip2-base-patch16-256 | ~0,09 mil M (encoder imagen) | 256 / 16 | no aplica | Apache 2.0 | Hugging Face, PyTorch |

La comparación con alternativas de otros autores (p. ej. CLIP ViT-L/14 o EVA-CLIP) no está disponible en la información proporcionada; los datos de rendimiento comparativo deben consultarse en el paper de SigLIP 2.

## Limitaciones y advertencias

- Este repositorio contiene únicamente el encoder de imagen; no incluye el encoder textual, por lo que no puede usarse de forma autónoma para tareas imagen-texto sin cargar por separado el componente textual correspondiente.
- Es una conversión independiente, no una release oficial de Google; los autores originales no la respaldan.
- No se han publicado evaluaciones de esta conversión concreta: el rendimiento puede diferir del original si la conversión introduce discrepancias numéricas.
- Riesgo de sesgos heredados del dataset de preentrenamiento de SigLIP 2 (no documentado en esta ficha); pueden aparecer sesgos demográficos, culturales y de género en los embeddings.
- Limitaciones de idioma: el encoder visual no procesa texto; el comportamiento multilingüe depende del encoder textual de SigLIP 2, no incluido aquí.
- Licencia Apache 2.0 permite uso comercial, pero los términos pueden cambiar upstream; conviene revisar la versión vigente antes de desplegar en producción.
- Al ser un modelo de 1,14 mil millones de parámetros, la inferencia en CPU es lenta; se recomienda acelerador para uso interactivo.
- No dispone de capacidades generativas, tool calling ni razonamiento multi-paso; no debe emplearse como sustituto de un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitgiantopt16-384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Big Vision (Google Research): https://github.com/google-research/big_vision
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
