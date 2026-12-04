# pallepadehat/recall-siglip2-base-coreml

## Resumen

Recall SigLIP 2 base Core ML es una conversión a Core ML del modelo multimodal de visión y lenguaje google/siglip2-base-patch16-224, publicada por el usuario pallepadehat. El modelo original lo desarrolla Google y forma parte de la familia SigLIP 2, una evolución de la arquitectura SigLIP (Sigmoid Loss for Language-Image Pre-training) que combina un codificador de imágenes de tipo Vision Transformer con un codificador de texto, ambos alineados en un espacio de embeddings compartido de 768 dimensiones. Esta conversión concreta está pensada para ejecutarse íntegramente en local en macOS, dentro de la aplicación Recall, para búsqueda de fotos y vídeos en el dispositivo.

El modelo resuelve el problema de la recuperación imagen-texto (image-text retrieval) sin depender de la nube: dado un texto en lenguaje natural, devuelve el embedding correspondiente y permite comparar por similitud coseno con los embeddings de las imágenes indexadas. Al estar empaquetado como Core ML, se ejecuta sobre el framework de Apple (Core ML / Neural Engine / GPU) en lugar de requerir PyTorch o CUDA.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos con cuantización int8 por canal y embeddings de tokens en 4 bits, orientada a despliegue on-device. El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) para imagen + codificador de texto transformer; alineamiento tipo SigLIP (sigmoid loss) |
| Parametros totales | no disponible (modelo base SigLIP 2 base, patch16, 224) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (input_ids [1, 64]) |
| Tipos de cuantizacion | int8 por canal en ambos codificadores; tabla de embeddings de tokens en 4 bits (bloque 32); computo en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage dentro de un Apple Archive .aar) |

## Arquitectura y entrenamiento

La arquitectura subyacente es SigLIP 2 base con parches de 16x16 y resolución de entrada 224x224, procedente del modelo google/siglip2-base-patch16-224. Se compone de dos torres: un codificador de imagen que procesa la imagen RGB de 224x224 (con la normalización SigLIP incorporada) y produce un embedding L2-normalizado de 768 dimensiones, y un codificador de texto que recibe input_ids de tipo Int32 con longitud fija de 64 tokens y produce otro embedding de 768 dimensiones también L2-normalizado. El alineamiento entre ambas modalidades se aprende mediante la función de pérdida sigmoidea característica de SigLIP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card de esta conversión no lo detalla. La innovación técnica destacable de esta publicación es la propia conversión: cuantización int8 por canal para ambos codificadores, tabla de embeddings de tokens en 4 bits con tamaño de bloque 32 y cómputo en FP16. El autor indica que el top-1 de recuperación coincide con el modelo PyTorch en FP32 en las 60 consultas de prueba y que la similitud coseno de los embeddings de imagen respecto a PyTorch es mayor o igual a 0,997. Se incluye el SHA-256 del archivo .aar para verificación de integridad.

## Capacidades

- Recuperación imagen-texto: genera embeddings de imagen y de texto en un espacio compartido de 768 dimensiones para búsqueda por similitud.
- Búsqueda de fotos y vídeos en local: pensado para indexar y consultar bibliotecas multimedia en macOS sin conexión.
- Codificación de imágenes: entrada RGB 224x224 con normalización SigLIP incorporada.
- Codificación de texto: tokenización con minúsculas, adición de etiqueta eos (id 1) y relleno por la derecha con etiqueta pad (id 0) hasta 64 tokens.
- Ejecución on-device: sin dependencia de GPU dedicada ni de servicios en la nube.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión generativa, audio ni modo de pensamiento; es un modelo puramente de representación y recuperación.

## Casos de uso

- Búsqueda semántica de fotos en macOS: el usuario escribe una descripción en lenguaje natural y la aplicación compara el embedding del texto con los embeddings de las imágenes indexadas para devolver las más similares. Adecuado por su ejecución local y su ventana de texto de 64 tokens, suficiente para consultas cortas.
- Búsqueda de fotogramas en vídeos: se extraen fotogramas, se codifican con el ImageEncoder y se indexan; las consultas de texto recuperan los momentos relevantes. La naturaleza on-device evita subir contenido multimedia a servidores.
- Organización automática de bibliotecas fotográficas: agrupar imágenes por similitud visual usando los embeddings normalizados, sin etiquetado manual.
- Filtrado y moderación de contenido visual: comparar imágenes contra descripciones textuales de referencia para clasificar o descartar contenido, con la ventaja de que los datos no salen del dispositivo.
- Prototipado de aplicaciones de visión en Apple Silicon: integrar los .mlpackage en apps Swift o en pipelines de Core ML para experimentar con recuperación multimodal sin infraestructura de servidor.
- Indexación de archivos multimedia personales con privacidad: al ejecutarse enteramente en el Mac, cumple requisitos de tratamiento local de datos sensibles.
- Detección de duplicados o near-duplicates visuales: la similitud coseno entre embeddings de imagen permite identificar imágenes casi idénticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta que el top-1 de recuperación coincide con el modelo PyTorch en FP32 en las 60 consultas de prueba y que la similitud coseno de los embeddings de imagen respecto a PyTorch es mayor o igual a 0,997.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo corre en el Neural Engine o GPU de Apple mediante Core ML. El repositorio ocupa 0,3 GB, lo que da una idea del peso en disco de los pesos cuantizados.
- GPU recomendadas: hardware Apple con soporte de Core ML (chips de la familia M y superiores); no se especifican requisitos mínimos en la model card.
- Cabe en hardware de consumo: sí, al estar diseñado para ejecutarse en un Mac de consumo con Core ML.
- Opciones de despliegue: Core ML (formato nativo), con extracción del Apple Archive mediante la herramienta `aa extract`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recall SigLIP 2 base Core ML (esta ficha) | no disponible (base) | 64 tokens | Core ML (.mlpackage) | Apache 2.0 | Hugging Face |
| google/siglip2-base-patch16-224 | no disponible (base) | no disponible | PyTorch / safetensors | Apache 2.0 | Hugging Face |
| Otros modelos SigLIP 2 (variantes large, so400m, etc.) | no disponible | no disponible | PyTorch / safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de un modelo existente, no un modelo nuevo; su valor está en el formato Core ML y la cuantización, no en capacidades adicionales.
- La ventana de texto está fijada en 64 tokens, lo que limita las consultas a frases cortas y descarta contextos largos.
- No se especifican los idiomas soportados; el comportamiento multilingüe del codificador de texto no está documentado en esta conversión.
- No apta para generación de texto, razonamiento, código ni tareas agénticas.
- La cuantización int8 y los embeddings en 4 bits introducen una pérdida mínima pero no nula respecto al modelo FP32 original (coseno mayor o igual a 0,997 en imagen según el autor).
- Licencia Apache 2.0, por lo que se permite uso comercial, pero conviene verificar las condiciones del modelo base google/siglip2-base-patch16-224.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en producción por parte de la comunidad.
- Depende del ecosistema Apple (Core ML); no es portable a Linux, Windows o GPUs NVIDIA sin reconversión.
- Riesgo de alucinación no aplica en el sentido generativo, pero la recuperación puede devolver resultados poco relevantes si las consultas exceden el dominio de entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pallepadehat/recall-siglip2-base-coreml
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
