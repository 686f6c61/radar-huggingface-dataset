# zymogen/siglip2-so400m-384-onnx

## Resumen

SigLIP 2 so400m-patch16-384 (ONNX, fp16) es una exportación a ONNX del modelo multimodal de visión y lenguaje SigLIP 2 desarrollado por Google, en su variante so400m con parches de 16x16 y resolución de entrada de 384 píxeles. La exportación la firma el usuario zymogen para su uso en Zymogen Studio y separa el modelo en dos grafos independientes, uno para la torre de visión (857 MB) y otro para la torre de texto (1,4 GB), con pesos en fp16 y entradas y salidas en fp32.

El propósito del modelo es la extracción de características conjuntas imagen-texto: genera embeddings alineados en un mismo espacio vectorial que permiten búsqueda semántica de imágenes, clasificación zero-shot, recuperación multimodal y tareas de similitud entre texto e imagen. La relevancia de esta exportación concreta está en que ofrece los pesos en formato ONNX, lo que permite ejecutar el modelo con ONNX Runtime en entornos sin PyTorch y desplegarlo en CPU, GPU o aceleradores especializados con un grafo autocontenido.

El repositorio tiene un tamaño total de 2,3 GB y se publica bajo licencia Apache 2.0, la misma del modelo original de Google. Es una exportación reciente (enero de 2027) sin descargas ni valoraciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dual (torre de vision ViT + torre de texto) tipo SigLIP 2 |
| Parametros totales | No disponible de forma explicita (variante so400m, aproximadamente 400M en el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (pesos) con entradas y salidas fp32 |
| Idiomas soportados | No disponible (el tokenizador usa el vocabulario de Gemma con minúsculas ASCII) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (vision.onnx, text.onnx) + vocab.json |

## Arquitectura y entrenamiento

La arquitectura corresponde a SigLIP 2 en la variante so400m-patch16-384 de Google: un modelo de visión y lenguaje con dos torres transformer independientes, una para procesar imágenes (con parches de 16x16 sobre entradas de 384x384) y otra para procesar texto. SigLIP 2 se entrena con una función de pérdida sigmoide en lugar de softmax (de ahí el nombre "SigLIP"), lo que permite escalar el entrenamiento sin necesidad de normalizar sobre todo el lote de negativos. La exportación a ONNX mantiene esta separación en dos grafos, de modo que el usuario puede calcular embeddings de imagen y de texto por separado y luego compararlos por producto escalar o similitud coseno.

No se dispone de datos concretos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card de esta exportación no los detalla y remite al modelo original de Google. La exportación se realizó con el script `export_siglip.py`, incluido en el repositorio, que verifica cada grafo frente a su fuente antes de escribirlo. El tokenizador de texto aplica minúsculas ASCII y usa el vocabulario de Gemma (`vocab.json`), tal como se entrenó SigLIP 2.

## Capacidades

- Extracción de embeddings de imagen y de texto en un espacio vectorial compartido.
- Búsqueda semántica de imágenes a partir de consultas en lenguaje natural.
- Clasificación zero-shot de imágenes mediante prompts de texto.
- Recuperación multimodal (image retrieval y text retrieval).
- Cálculo de similitud imagen-texto y detección de alineación entre modalidades.
- Ejecución con ONNX Runtime sin dependencia de PyTorch.
- Separación en dos grafos independientes para cachear embeddings de imagen o de texto.
- Soporte de procesamiento por lotes según la implementación de inferencia que se use.
- No dispone de capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso, ya que no es un modelo generativo.

## Casos de uso

- Búsqueda de imágenes por descripción textual: se calculan embeddings de un catálogo de imágenes con `vision.onnx` y se comparan con el embedding de la consulta calculado con `text.onnx`, permitiendo recuperar las imágenes más relevantes sin etiquetas manuales.
- Clasificación zero-shot en pipelines de moderación de contenido: se definen prompts textuales para cada categoría y se asigna a cada imagen la categoría cuyo embedding tenga mayor similitud coseno.
- Filtrado y deduplicación de datasets de imágenes: los embeddings de imagen permiten agrupar imágenes visualmente cercanas y eliminar duplicados o casi duplicados antes de entrenar otros modelos.
- Sistemas de recomendación visual: se indexan embeddings de productos y se recuperan los más similares a la imagen o al texto que aporta el usuario.
- Búsqueda dentro de archivos multimedia en aplicaciones de gestión documental: se indexan miniaturas y se permite buscar por texto en lenguaje natural.
- Despliegue en entornos sin PyTorch: al estar en ONNX, el modelo puede ejecutarse con ONNX Runtime en servidores CPU, dispositivos edge o aceleradores que soporten el formato, reduciendo dependencias.
- Análisis de similitud entre pares imagen-texto para validación de datasets de captioning: se comprueba si las descripciones asociadas a las imágenes son coherentes con su contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en fp16 ocupan aproximadamente 857 MB (torre de visión) más 1,4 GB (torre de texto), es decir, unos 2,3 GB en total. Con activaciones y buffers de ONNX Runtime, se recomienda reservar entre 3 y 4 GB de VRAM para ejecutar ambas torres.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para uso en fp16. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y GPUs de datacenter similares.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer con 4 GB o más de VRAM (por ejemplo, RTX 3050 8 GB, RTX 3060, RTX 4060, RTX 4090). También puede ejecutarse en CPU con ONNX Runtime, aunque con mayor latencia.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), servidores de inferencia compatibles con ONNX y frameworks que acepten grafos ONNX. No se proporcionan pesos en GGUF, safetensors ni otros formatos en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. Dependerán del hardware, del tamaño de lote y de si se ejecuta en CPU o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zymogen/siglip2-so400m-384-onnx (este) | ~400M (so400m) | No disponible | ONNX fp16 | Apache 2.0 | Hugging Face |
| google/siglip2-so400m-patch16-384 | ~400M (so400m) | No disponible | Safetensors/PyTorch | Apache 2.0 | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | ~428M | 77 tokens de texto | PyTorch/ONNX comunitario | MIT (variantes) | Hugging Face / GitHub |
| SigLIP original so400m | ~400M | No disponible | PyTorch | Apache 2.0 | Hugging Face |

La diferencia principal frente al modelo original de Google es el formato: esta exportación ofrece grafos ONNX listos para ONNX Runtime, mientras que el repositorio de Google publica pesos en PyTorch. Frente a CLIP, SigLIP 2 incorpora la pérdida sigmoide y mejoras de entrenamiento que suelen reportar mejores resultados en tareas de recuperación y clasificación zero-shot, aunque en esta ficha no se incluyen cifras de benchmarks.

## Limitaciones y advertencias

- Es un modelo de extracción de características, no un modelo generativo: no produce texto ni respuestas, solo embeddings.
- No se dispone de información sobre sesgos del modelo; al ser una exportación del modelo de Google, hereda los sesgos del dataset de entrenamiento original, que no se detalla aquí.
- La torre de texto espera token ids generados con el tokenizador de Gemma tras aplicar minúsculas ASCII; usar otro tokenizador producirá embeddings incorrectos.
- La longitud máxima de contexto de texto no está documentada en esta ficha; conviene consultar la model card del modelo original de Google antes de usarlo con textos largos.
- Los idiomas soportados no están documentados; el uso de minúsculas ASCII sugiere un tratamiento limitado de idiomas con caracteres no ASCII.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar el trabajo original de Google y no este repositorio, tal como indica el autor.
- El repositorio no tiene descargas ni valoraciones registradas; conviene verificar la integridad de los ficheros con los SHA-256 indicados en la model card antes de desplegarlo en producción.
- El script de exportación y los grafos se publicaron en enero de 2027; no hay evidencia de mantenimiento posterior en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zymogen/siglip2-so400m-384-onnx
- Modelo original de Google: https://huggingface.co/google/siglip2-so400m-patch16-384
- Perfil del autor: https://huggingface.co/zymogen
