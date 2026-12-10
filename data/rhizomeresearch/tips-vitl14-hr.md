# RhizomeResearch/tips-vitl14-hr

## Resumen

TIPS (Text-Image Pretraining with Spatial Awareness) es una familia de codificadores imagen-texto desarrollada por Google DeepMind, presentada en el paper arXiv:2410.16512 y publicada en ICLR 2025. El objetivo del modelo es aprender representaciones visuales que combinen una buena semantica global (util para clasificacion zero-shot y recuperacion imagen-texto) con caracteristicas espaciales densas de alta calidad, algo que los CLIP clasicos tienden a perder. Esta ficha cubre la variante `tips-vitl14-hr`, un encoder ViT-L/14 de alta resolucion.

El repositorio `RhizomeResearch/tips-vitl14-hr` no es un modelo nuevo entrenado desde cero, sino una conversion independiente de los pesos oficiales de `google/tipsv1-l14` al formato JAX/Equinox de la libreria Meristax. Incluye dos subcarpetas: `vision/` con el encoder de imagen (arquitectura `vit`, 1,22 GB de pesos) y `text/` con el encoder de texto (arquitectura `text_transformer_encoder`, 735,7 MB) y el tokenizador SentencePiece.

Es relevante para quienes trabajan en el ecosistema JAX y necesitan un encoder imagen-texto con capacidades densas (segmentacion, deteccion zero-shot, descripcion regional) sin salir de ese stack. La licencia es Apache 2.0, heredada del modelo upstream, y el pipeline declarado es `zero-shot-image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (encoder de imagen) + transformer encoder de texto; familia TIPS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `max_length=64` para texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32; el cargador acepta `dtype=`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de `google/tipsv1-*`; el codigo de TIPS es Apache 2.0 y otros materiales CC BY 4.0) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

TIPS es una familia de encoders imagen-texto con atencion espacial. La variante `vitl14` corresponde a un Vision Transformer Large con parches de 14x14; el sufijo `hr` indica alta resolucion, orientada a preservar detalle espacial para tareas densas. El encoder de texto es un transformer encoder que consume IDs de SentencePiece. El entrenamiento combina el objetivo contrastivo clasico de imagen-texto con senales que fomentan la coherencia espacial de las representaciones, de modo que las features densas resulten utiles para segmentacion y localizacion, no solo para clasificacion global. El paper (arXiv:2410.16512, ICLR 2025) detalla la composicion exacta del dataset y el numero de tokens, que no se reproducen en la informacion disponible de esta ficha.

Esta release concreta es una conversion de pesos: los checkpoints se obtuvieron a partir de archivos Equimo 0.2.3 (vision) y 0.2.4 (texto) del repositorio `poiretclement/equimo`, con verificacion SHA-256, y se reorganizaron al layout de parametros de Meristax. No hay reentrenamiento ni fine-tuning adicional. Meristax procesa ejemplos no batcheados y delega el batching a `jax.vmap`, y el cargador valida cada fichero descargado contra su digest SHA-256.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de embeddings imagen-texto.
- Recuperacion imagen-texto y texto-imagen.
- Caracteristicas visuales densas de alta calidad, utiles para segmentacion, deteccion y tareas de localizacion.
- Procesamiento de imagenes en alta resolucion (variante `hr`) para preservar detalle espacial.
- Codificacion de texto con tokenizador SentencePiece integrado en la subcarpeta `text/`.
- Ejecucion en JAX/Equinox con soporte de `jax.vmap` para lotes y carga directa a acelerador o a otra precision (`dtype=`, `device=`).
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Clasificacion zero-shot en produccion: dado un catalogo de etiquetas en texto, el modelo asigna la clase mas probable a una imagen sin reentrenamiento, aprovechando el pipeline `zero-shot-image-classification`.
- Busqueda visual en un catalogo de productos: se indexan embeddings de imagen y se consultan con descripciones textuales para recuperacion semantica.
- Moderacion de contenido asistida: filtrado por similitud con descripciones textuales de categorias prohibidas, usando el encoder de texto para definir los conceptos.
- Segmentacion y localizacion zero-shot: las features densas de la variante `hr` permiten construir mapas de similitud region-texto para tareas de deteccion abierta.
- Anotacion automatica de datasets: generacion de etiquetas o regiones candidatas para acelerar el etiquetado humano en pipelines de vision.
- Investigacion en representaciones espaciales: base para experimentos que comparan features densas frente a CLIP clasico en tareas de grounding.
- Despliegue en stack JAX: integracion en servicios existentes de JAX/Equinox sin introducir dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper upstream (arXiv:2410.16512) contiene las evaluaciones originales de la familia TIPS, pero no se reproducen cifras en esta ficha para no inventar datos.

## Requisitos de hardware

- VRAM estimada: los pesos suman aproximadamente 1,96 GB (1,22 GB vision + 735,7 MB texto) en la precision de almacenamiento; en bf16 la huella de inferencia ronda los 2-3 GB, mas activaciones segun resolucion de imagen y tamano de lote.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060, 4060, 4070, 4090) para lotes moderados; resoluciones altas incrementan la memoria de activaciones.
- GPU recomendadas para produccion: A100, H100 o L40S para throughput alto; RTX 4090 para prototipado.
- Opciones de despliegue: libreria Meristax (JAX/Equinox); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tips-vitl14-hr (esta ficha) | ViT-L/14 + text encoder (JAX/Equinox) | no disponible | no disponible | Apache 2.0 | Hugging Face (conversion Meristax) |
| google/tipsv1-l14 | ViT-L/14 + text encoder (upstream) | no disponible | no disponible | Apache 2.0 | Hugging Face (oficial) |
| CLIP ViT-L/14 | ViT-L/14 + text transformer | ~428 M | 77 tokens de texto | MIT (segun release OpenAI) | Amplia |

La comparacion con CLIP se ofrece como referencia de categoria; no se dispone de cifras de rendimiento comparadas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion independiente, no una release oficial de Google DeepMind; no implica endorsement de los autores upstream.
- No es un modelo generativo: no produce texto libre ni soporta conversacion, tool calling ni razonamiento multi-paso.
- Los sesgos del dataset de entrenamiento upstream se heredan sin mitigacion adicional en esta conversion.
- Riesgo de alucinacion en el sentido de asignar etiquetas plausibles pero incorrectas en clasificacion zero-shot cuando las clases son ambiguas.
- Idiomas soportados no documentados; el comportamiento multilingue del encoder de texto no esta garantizado.
- La licencia Apache 2.0 puede cambiar upstream; conviene revisar la version vigente antes de uso comercial. El codigo de TIPS usa Apache 2.0 y otros materiales CC BY 4.0.
- Requiere la libreria Meristax y el extra `language` para el tokenizador SentencePiece; no es compatible directamente con `transformers`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/tips-vitl14-hr
- Modelo upstream: https://huggingface.co/google/tipsv1-l14
- Paper TIPS: https://arxiv.org/abs/2410.16512
- Codigo oficial TIPS (Google DeepMind): https://github.com/google-deepmind/tips
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversion): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia de referencia upstream: https://huggingface.co/google/tipsv1-b14
