# shiwano/siglip-gguf

## Resumen

`siglip-gguf` es una conversión al formato GGUF del modelo `google/siglip2-base-patch16-256`, un codificador vision-lenguaje de tipo dual-encoder desarrollado por Google. El repositorio, publicado por el usuario shiwano, empaqueta en un único fichero GGUF tanto el codificador de imágenes como el codificador de texto, junto con el tokenizador BPE de Gemma, para su uso con el runtime `imaging.cpp`.

El modelo resuelve tareas de embedding multimodal: genera vectores normalizados de 768 dimensiones para imágenes y para texto, de modo que la similitud coseno (producto escalar) entre ambos permite búsqueda semántica, clasificación zero-shot o recuperación imagen-texto. La relevancia de esta conversión radica en que permite ejecutar SigLIP 2 en local con un runtime en C++ ligero, sin depender de PyTorch ni de infraestructura de GPU dedicada.

El modelo base tiene 92.884.224 parámetros con pesos completos y el repositorio ocupa 0,9 GB. La cuantización ofrecida es F16 (727,1 MiB), manteniendo en F32 las biases, parámetros de normalización, embeddings posicionales y la sonda de pooling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (dual-encoder vision-lenguaje, ViT con patch size 16 a 256 px) |
| Parametros totales | 92.884.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (lineales, convoluciones y embeddings de token en F16; biases, normalizacion, embeddings posicionales y pooling probe en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado desde safetensors) |

## Arquitectura y entrenamiento

SigLIP 2 es un modelo dual-encoder que empareja un codificador de imágenes basado en Vision Transformer (ViT-Base, patch 16, resolución 256 px) con un codificador de texto, ambos proyectando a un espacio común de 768 dimensiones. A diferencia de CLIP, SigLIP emplea una función de pérdida sigmoide sobre pares imagen-texto en lugar de softmax contrastivo, lo que permite entrenar con batches más pequeños y mejora la eficiencia. La versión 2 del paper incorpora mejoras en comprensión semántica, localización y características densas, además de soporte multilingüe en el modelo original.

Los detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Esta conversión a GGUF no reentrena el modelo: únicamente transforma los pesos de `google/siglip2-base-patch16-256` (commit `3f9f96c`) al formato GGUF mediante el script `scripts/convert/siglip.py` del repositorio `imaging.cpp`, redondeando a F16 los pesos lineales, convolucionales y de embedding de token. Los metadatos GGUF incluyen `siglip2.logit_scale` y `siglip2.logit_bias`.

## Capacidades

- Generación de embeddings de imagen normalizados de 768 dimensiones en float32.
- Generación de embeddings de texto normalizados de 768 dimensiones en float32 (requiere el flag `--text`).
- Comparación imagen-texto e imagen-imagen mediante producto escalar (similitud coseno).
- Extracción de características de imagen (`image-feature-extraction`).
- Clasificación zero-shot de imágenes mediante prompts textuales.
- Búsqueda y recuperación multimodal (texto a imagen y viceversa).
- Tokenización BPE de Gemma incluida en el propio fichero GGUF.
- No dispone de generación de texto autoregresiva, tool calling, razonamiento multi-paso ni modo thinking: es un encoder, no un modelo generativo.

## Casos de uso

- Búsqueda semántica de imágenes en una biblioteca local: indexar un corpus de imágenes generando embeddings con `imaging-cli -i` y consultar con embeddings de texto generados con `--text`, ordenando por producto escalar.
- Clasificación zero-shot sin entrenamiento: definir etiquetas como prompts textuales ("A photo of a cat.") y asignar a cada imagen la etiqueta con mayor similitud coseno.
- Filtrado y moderación de contenido: comparar imágenes contra descripciones textuales de contenido no deseado para priorizar revisiones manuales.
- Deduplicación y agrupación de imágenes: calcular la matriz de similitudes entre embeddings para detectar duplicados o agrupar por temática.
- Sistemas de recomendación visual: usar los embeddings como características de entrada para un modelo de ranking o para recuperar elementos visualmente similares.
- Etiquetado automático de activos digitales: generar descripciones candidatas y verificar su correspondencia con la imagen antes de asignar metadatos.
- Integración en pipelines C++ sin dependencias de Python: al ejecutarse con `imaging.cpp`, el modelo puede embeberse en aplicaciones nativas con requisitos mínimos de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB con la cuantización F16 (727,1 MiB de pesos más activaciones); el modelo es muy ligero.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU, ya que `imaging.cpp` es un runtime en C++ ligero.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: `imaging.cpp` (runtime específico para el que se ha convertido este GGUF, con soporte de arquitectura `siglip2` y flag `--text`). No se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiwano/siglip-gguf (SigLIP 2 Base/16 256) | 92,9 M | no disponible | no disponible | Apache 2.0 | GGUF para imaging.cpp |
| google/siglip2-base-patch16-256 | 92,9 M | no disponible | no disponible | Apache 2.0 | safetensors en Hugging Face |
| CLIP ViT-B/16 | no disponible | no disponible | no disponible | no disponible | safetensors / ONNX |
| SigLIP 2 (otras variantes) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base original y a alternativas de la misma familia; no se dispone de datos de rendimiento ni de especificaciones de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un codificador, no un modelo generativo: no produce texto, código ni respuestas; solo embeddings.
- Los idiomas soportados no están documentados en esta conversión; el modelo base SigLIP 2 es multilingüe, pero no se especifica el alcance exacto.
- La cuantización F16 puede introducir pequeñas diferencias numéricas frente a los pesos originales en safetensors.
- Requiere una build de `imaging.cpp` que soporte la arquitectura `siglip2` y el flag `--text`; no es compatible con otros runtimes GGUF estándar.
- La salida es un vector float32 normalizado de 768 dimensiones; el uso correcto exige aplicar producto escalar (o similitud coseno) entre embeddings del mismo espacio.
- No se han publicado benchmarks ni evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia.
- El repositorio tiene un número muy bajo de descargas (129) y 0 likes, lo que indica una adopción limitada y menor probabilidad de soporte comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/siglip-gguf
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
- Commit del modelo base usado en la conversión: https://huggingface.co/google/siglip2-base-patch16-256/tree/3f9f96cb90da5dbc758b01813f2f6f1aee24c1ab
- Runtime imaging.cpp: https://github.com/shiwano/imaging.cpp
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
