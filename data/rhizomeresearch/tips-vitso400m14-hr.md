# RhizomeResearch/tips-vitso400m14-hr

## Resumen

TIPS (Text-Image Pretraining with Spatial Awareness) es una familia de codificadores imagen-texto desarrollada por Google DeepMind, presentada en el paper arXiv:2410.16512 y publicada en ICLR 2025. El modelo `tips-vitso400m14-hr` es una conversión no oficial de los pesos `google/tipsv1-so400m14` al formato JAX/Equinox de la librería Meristax, mantenida por RhizomeResearch. Su rasgo distintivo frente a otros CLIP es que produce características visuales densas (espacialmente conscientes) de alta calidad, además de las representaciones globales habituales para clasificación zero-shot.

El repositorio empaqueta dos componentes: un codificador de imagen ViT-SO400M/14 (`vision/`, 1,65 GB) y un codificador de texto transformer (`text/`, 1,79 GB) con su tokenizador SentencePiece. La tarea principal es la clasificación de imágenes zero-shot mediante similitud imagen-texto, aunque las características espaciales lo hacen útil para segmentación, detección y tareas densas sin reentrenamiento.

Es relevante para investigadores que trabajan en el ecosistema JAX/Equinox y necesitan un encoder multimodal con licencia Apache 2.0, sin dependencias de PyTorch. Al ser una conversión independiente (no oficial), debe evaluarse con cautela frente al checkpoint original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-SO400M/14 (vision) + transformer encoder de texto |
| Parametros totales | no disponible (pesos: 1,65 GB vision + 1,79 GB text) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tokenizador configurable, ejemplo con max_length=64) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; `dtype=` configurable en carga) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El componente visual es un Vision Transformer ViT-SO400M con parches de 14x14, orientado a producir tanto embeddings globales como mapas de características densas con conciencia espacial. El componente textual es un transformer encoder que procesa IDs de SentencePiece y genera embeddings alineados con el espacio visual. La conversión a Meristax reorganiza los parámetros al layout JAX/Equinox y los almacena en safetensors, verificando integridad por SHA-256.

El entrenamiento original de TIPS (Google DeepMind) combina preentrenamiento imagen-texto con objetivos de conciencia espacial, lo que mejora las características densas frente a CLIP convencional. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; esos datos figuran en el paper original (arXiv:2410.16512). La conversión no reentrena el modelo: solo transforma y valida los pesos.

## Capacidades

- Clasificación de imágenes zero-shot mediante comparación de embeddings imagen-texto.
- Extracción de características visuales globales para retrieval y búsqueda multimodal.
- Características visuales densas (espacialmente conscientes) para segmentación, detección y tareas densas.
- Codificación de texto a embeddings alineados con el espacio visual.
- Procesamiento por lotes mediante `jax.vmap` (el modelo procesa un ejemplo no batcheado por llamada).
- Carga en distintas precisiones y dispositivos mediante `dtype=` y `device=`.
- Soporte de tool calling / function calling: no aplica (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: características espaciales densas; no dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación zero-shot de imágenes: se construyen prompts de texto por clase y se compara la similitud con el embedding de la imagen, sin entrenamiento adicional; adecuado por la alineación imagen-texto del par de encoders.
- Búsqueda multimodal (texto-a-imagen e imagen-a-imagen): se indexan embeddings globales y se recuperan los vecinos más cercanos en el espacio compartido.
- Segmentación y detección sin reentrenamiento: las características densas del ViT-SO400M/14 permiten alimentar cabezas ligeras o métodos de segmentación abierta sobre los mapas espaciales.
- Moderación de contenido visual: clasificación zero-shot de categorías definidas por texto para filtrar imágenes en pipelines de ingestión.
- Etiquetado automático de datasets: generación de etiquetas débiles por similitud texto-imagen para preanotar grandes corpus visuales.
- Investigación en JAX/Equinox: integración nativa en pipelines JAX sin conversión a PyTorch, útil para experimentos de investigación multimodal.
- Prototipado de visión en producción ligera: el tamaño moderado (3,4 GB en total) permite desplegar el par de encoders en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 4-6 GB en fp32 para el par completo (3,4 GB de pesos); en bf16/fp16 aproximadamente 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; A100/H100 para lotes grandes o alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 (8 GB) en adelante; en GPUs con menos de 6 GB conviene usar bf16.
- Opciones de despliegue: la librería Meristax (JAX/Equinox); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tips-vitso400m14-hr (este) | no disponible (3,4 GB) | no disponible | no disponible | Apache 2.0 | Hugging Face (conversion no oficial) |
| google/tipsv1-so400m14 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (oficial) |
| CLIP ViT-L/14 | ~428 M | 77 tokens de texto | no disponible en esta ficha | MIT | Hugging Face |
| SigLIP SO400M/14 | ~400 M | 64 tokens de texto | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación cuantitativa con CLIP y SigLIP no está disponible en la información proporcionada; los datos de rendimiento deben consultarse en el paper de TIPS.

## Limitaciones y advertencias

- Conversión no oficial: no es un release de Google DeepMind y no implica respaldo de los autores originales.
- Riesgo de sesgos heredados del dataset de entrenamiento original de TIPS (no detallado en la información disponible).
- Alucinación: no aplica generación de texto; el riesgo es de clasificación errónea en zero-shot ante prompts ambiguos.
- Idioma: no se especifican idiomas soportados por el codificador de texto.
- Longitud de contexto textual: no documentada; el ejemplo usa 64 tokens, insuficiente para descripciones largas.
- Licencia Apache 2.0 permite uso comercial, pero los términos pueden cambiar upstream; conviene revisar la versión vigente.
- Dependencia del ecosistema JAX/Equinox (Meristax); no hay pesos en formato PyTorch/GGUF en este repositorio.
- El modelo procesa un ejemplo por llamada; el batching requiere `jax.vmap`, lo que afecta al diseño de pipelines.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/tips-vitso400m14-hr
- Modelo upstream: https://huggingface.co/google/tipsv1-so400m14
- Paper TIPS: https://arxiv.org/abs/2410.16512
- Repositorio TIPS (Google DeepMind): https://github.com/google-deepmind/tips
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo
- Licencia TIPS de referencia: https://huggingface.co/google/tipsv1-b14
