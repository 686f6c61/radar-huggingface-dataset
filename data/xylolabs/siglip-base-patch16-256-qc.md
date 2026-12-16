# Xylolabs/siglip-base-patch16-256-QC

## Resumen

`siglip-base-patch16-256-QC` es una versión cuantizada y compilada para NPU de Qualcomm del modelo SigLIP de Google (`google/siglip-base-patch16-256`), publicada por Xylolabs. SigLIP es un modelo de clasificación de imágenes zero-shot basado en dos codificadores (visión y texto) que comparten un espacio de embeddings, de modo que la similitud entre la imagen y una etiqueta textual determina la clase predicha sin necesidad de entrenamiento adicional.

La particularidad de esta ficha es el formato de despliegue: no se distribuyen pesos en safetensors ni GGUF, sino binarios de contexto QNN (Qualcomm Neural Network) para la NPU Hexagon, en cuantización W8A16. El codificador de visión procesa parches de 16x16 sobre imágenes de 256x256, y el codificador de texto acepta secuencias de hasta 64 tokens.

Es relevante para desarrolladores que quieran ejecutar clasificación de imágenes zero-shot en hardware Qualcomm (por ejemplo, plataformas Dragonwing) sin recurrir a la GPU, con latencias de decenas de milisegundos y una paridad numérica alta frente al modelo original. El tamaño total del repositorio es de 0,3 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dual-encoder SigLIP (codificador de visión ViT y codificador de texto tipo transformer) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens en el codificador de texto; entrada de imagen 256x256 con parches de 16x16 |
| Tipos de cuantización | W8A16 (pesos 8 bits, activaciones 16 bits) en binarios QNN |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn; el repositorio incluye además un script de inferencia en Python |

## Arquitectura y entrenamiento

El modelo base, `google/siglip-base-patch16-256`, sigue la arquitectura SigLIP: un codificador de visión (ViT con parches de 16x16 sobre imágenes de 256x256) y un codificador de texto independiente que producen embeddings normalizados y comparables mediante producto escalar. A diferencia del enfoque CLIP clásico con softmax contrastivo, SigLIP emplea una pérdida sigmoidea por pares, lo que permite entrenar con lotes más pequeños y simplifica el ajuste.

Esta versión concreta no ha sido reentrenada: es una cuantización y compilación del modelo base (relación `quantized` sobre `google/siglip-base-patch16-256`, revisión `b078df89e446`) a binarios de contexto QNN para la NPU Hexagon de Qualcomm. La cuantización es W8A16 y el despliegue se realiza a través de `onnxruntime-qnn`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas textuales arbitrarias.
- Recuperación imagen-texto y texto-imagen (búsqueda semántica entre ambos dominios).
- Similitud imagen-texto en un espacio de embeddings compartido.
- Procesamiento de imágenes de 256x256 con parches de 16x16.
- Procesamiento de textos de hasta 64 tokens en inglés.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de visión-lenguaje para clasificación, no un modelo generativo.
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos Qualcomm: el modelo permite etiquetar imágenes en el propio dispositivo usando la NPU Hexagon, con una latencia de 71,51 ms por imagen (14,0 FPS) en QCS6490 DragonWing, sin depender de la nube.
- Filtrado y moderación de contenido visual: se pueden definir etiquetas textuales (por ejemplo, categorías de contenido) y clasificar imágenes zero-shot, aprovechando la ventaja de no requerir reentrenamiento al cambiar las clases.
- Búsqueda semántica de imágenes en aplicaciones locales: generando embeddings de imagen y de consultas textuales con los dos codificadores, se puede implementar un índice de búsqueda sobre un catálogo de imágenes en dispositivos con NPU Qualcomm.
- Organización automática de bibliotecas de fotos: clasificación de imágenes en categorías definidas por el usuario mediante etiquetas de texto, con la ventaja de que el modelo cabe en 0,3 GB de repositorio y se ejecuta en NPU.
- Sistemas de inspección visual en edge computing: en entornos industriales o de campo con hardware Qualcomm, el modelo puede clasificar defectos o categorías visuales con latencias de decenas de milisegundos.
- Prototipado de pipelines de visión-lenguaje: el script de inferencia incluido (`run_siglip2_qc.py`) permite validar rápidamente la clasificación zero-shot sobre imágenes de prueba antes de integrar el modelo en un producto.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precisión | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| Visión (256x256) | QCS6490 DragonWing | W8A16 | 135,9 MB | 71,51 ms (14,0 FPS) | cos 0,9962 |
| Texto (64 tokens) | QCS6490 DragonWing | W8A16 | 97,1 MB | 18,30 ms (54,6 QPS) | cos 0,9981 |

La paridad se expresa como similitud coseno frente al modelo original. No se han publicado resultados de benchmarks estándar (MMLU, ImageNet zero-shot, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm (HTP v68 en el caso medido, plataforma QCS6490 DragonWing).
- Tamaño de los binarios: 135,9 MB para el codificador de visión y 97,1 MB para el de texto; repositorio total de 0,3 GB.
- No está pensado para ejecutarse en GPU consumer (RTX 4090, etc.) en este formato: los binarios QNN son específicos de la NPU Hexagon.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn`, con dependencias `numpy`, `tokenizers` y `huggingface-hub`.
- Latencia medida: 71,51 ms por imagen (14,0 FPS) y 18,30 ms por consulta de texto de 64 tokens (54,6 QPS) en QCS6490 DragonWing.
- No se dispone de datos de VRAM ni de opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) para este formato.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip-base-patch16-256-QC (este) | no disponible | Texto 64 tokens; imagen 256x256 | Binarios QNN (W8A16) | Apache-2.0 | Hugging Face (Xylolabs) |
| google/siglip-base-patch16-256 | no disponible | Texto 64 tokens; imagen 256x256 | Pesos originales (safetensors) | Apache-2.0 | Hugging Face (Google) |
| Otros modelos SigLIP cuantizados para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base de Google: misma arquitectura y licencia, pero este repositorio ofrece binarios compilados para NPU Hexagon con cuantización W8A16 y paridad coseno de 0,9962 (visión) y 0,9981 (texto). No se dispone de información sobre otros modelos comparables en la búsqueda realizada.

## Limitaciones y advertencias

- El modelo es específico de hardware Qualcomm Hexagon (QNN); no es portable a GPU o CPU sin reconversión.
- La cuantización W8A16 introduce una pérdida de paridad frente al modelo original (cos 0,9962 en visión, cos 0,9981 en texto), que puede afectar a tareas sensibles a pequeñas diferencias de similitud.
- El codificador de texto está limitado a 64 tokens y el modelo solo soporta inglés; no es adecuado para consultas largas ni multilingües.
- Es un modelo de clasificación zero-shot, no generativo: no produce texto libre ni razonamiento.
- Riesgo de sesgos heredados del dataset de entrenamiento del modelo base de Google, no documentado en esta ficha.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se han publicado datos de entrenamiento ni de evaluación estándar en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip-base-patch16-256-QC
- Modelo base: https://huggingface.co/google/siglip-base-patch16-256
- Revisión del modelo base citada: https://huggingface.co/google/siglip-base-patch16-256/tree/b078df89e446
- Benchmarks detallados: BENCHMARKS.md (referenciado en el repositorio)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
