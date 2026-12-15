# Xylolabs/siglip2-so400m-patch14-384-QC

## Resumen

siglip2-so400m-patch14-384-QC es una versión cuantizada y compilada para NPU de Qualcomm Hexagon del modelo google/siglip2-so400m-patch14-384, un encoder dual de visión y texto orientado a clasificación de imágenes zero-shot. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm, y distribuye los binarios de contexto QNN (formato nativo de la NPU Hexagon) listos para ejecutarse con el backend onnxruntime-qnn.

El modelo original combina un encoder de visión So400M que procesa imágenes de 384x384 píxeles con parches de 14x14 y un encoder de texto con ventana de 64 tokens. La versión QC mantiene ambos encoders en precisión W8A16 (pesos de 8 bits, activaciones de 16 bits), lo que reduce el peso de los binarios a 932,1 MB para visión y 450,2 MB para texto, con una fidelidad respecto a FP32 de 0,9915 y 0,9985 en similitud coseno.

Es relevante porque permite desplegar clasificación de imágenes zero-shot en hardware móvil y de borde con aceleración NPU real, algo poco habitual en modelos de visión-lenguaje de este tamaño. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder dual visión-texto (SigLIP 2), transformer con parches de 14x14 |
| Parametros totales | So400M en el modelo base (cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens para el encoder de texto; imagen de entrada 384x384 |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en binarios QNN |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para Hexagon NPU, ejecutados vía onnxruntime-qnn |

## Arquitectura y entrenamiento

SigLIP 2 es una familia de modelos de visión-lenguaje con arquitectura de doble encoder: un ViT para imágenes y un transformer para texto, entrenados con una función de pérdida sigmoide sobre pares imagen-texto en lugar de softmax contrastivo. La variante so400m-patch14-384 usa parches de 14x14 sobre imágenes de 384x384 y un encoder de texto de 64 tokens de longitud máxima.

La versión QC no reentrena el modelo: cuantiza los pesos a 8 bits y compila ambos encoders a binarios de contexto QNN para la NPU Hexagon HTP v68. Los detalles de calibración, dataset de cuantización y método de compilación no están disponibles en la información proporcionada.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas textuales arbitrarias.
- Recuperación y similitud imagen-texto (embeddings alineados de ambos encoders).
- Procesamiento de imágenes de 384x384 con parches de 14x14.
- Codificación de texto hasta 64 tokens.
- Soporte multilingüe según los metadatos del modelo base.
- Ejecución acelerada en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- No se documentan capacidades de generación de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo permite etiquetar imágenes con categorías definidas en tiempo de ejecución sin reentrenar, ejecutándose en la NPU Hexagon de un SoC QCS6490 con 1,38 s por imagen a 384x384.
- Moderación de contenido visual en cámaras o dispositivos móviles: las etiquetas textuales se definen según la política de contenido y el modelo puntúa cada imagen localmente sin enviar datos a la nube.
- Búsqueda visual en galerías locales: los embeddings de imagen y texto permiten recuperar imágenes por consulta en lenguaje natural, con el encoder de texto procesando 64 tokens a 14,1 QPS.
- Filtrado automático en pipelines de captura industrial: clasificación zero-shot de piezas o defectos con etiquetas configurables, aprovechando la baja latencia del encoder de texto (71,1 ms) para ajustar categorías sin recompilar.
- Organización de archivos fotográficos en dispositivos con NPU: etiquetado automático de imágenes por categorías definidas por el usuario, ejecutado en local.
- Prototipado de sistemas de visión en hardware Qualcomm: validación de pipelines de clasificación zero-shot antes de portar a producción, usando los binarios QNN directamente con onnxruntime-qnn.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Visión (384x384) | QCS6490 DragonWing | W8A16 | 932,1 MB | 1376,0 ms (0,73 FPS) | 0,9915 cos vs FP32 |
| Texto (64 tokens) | QCS6490 DragonWing | W8A16 | 450,2 MB | 71,1 ms (14,1 QPS) | 0,9985 cos vs FP32 |

No se han publicado resultados de benchmarks estándar (MMLU, ImageNet zero-shot, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing).
- VRAM/RAM estimada: los binarios suman aproximadamente 1,38 GB (932,1 MB visión + 450,2 MB texto); el consumo real de memoria en el dispositivo no está disponible.
- GPU recomendadas: no aplica; el modelo está compilado específicamente para NPU Hexagon, no para GPU convencional.
- Cabe en hardware de borde Qualcomm (QCS6490), no en GPU de consumo estándar sin reconversión.
- Opciones de despliegue: onnxruntime con backend onnxruntime-qnn; se requieren los paquetes onnxruntime, onnxruntime-qnn, numpy, tokenizers, pillow y huggingface-hub.
- Latencia y throughput: 0,73 FPS en visión (384x384) y 14,1 QPS en texto (64 tokens) sobre QCS6490 en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip2-so400m-patch14-384-QC | So400M (base) | 64 tokens | Binarios QNN (W8A16) | Apache-2.0 | Hugging Face |
| google/siglip2-so400m-patch14-384 | So400M | 64 tokens | Safetensors (FP32/BF16) | Apache-2.0 | Hugging Face |
| Otros modelos SigLIP 2 (variantes base/large) | No disponible | No disponible | Safetensors | Apache-2.0 | Hugging Face |

La diferencia clave frente al modelo base es el formato: la versión QC está compilada para NPU Hexagon y cuantizada a W8A16, mientras que el original se distribuye en safetensors para ejecución en GPU/CPU. No se dispone de comparativas de rendimiento con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en NPU Qualcomm Hexagon HTP v68; no es portable a GPU o CPU sin reconvertir el modelo.
- La cuantización W8A16 introduce una pérdida de fidelidad respecto a FP32 (coseno 0,9915 en visión, 0,9985 en texto), que puede afectar a tareas sensibles.
- El encoder de texto está limitado a 64 tokens, insuficiente para descripciones largas o consultas complejas.
- La resolución de entrada está fija en 384x384.
- El modelo es de clasificación y recuperación, no genera texto ni razona; no sirve para tareas generativas.
- Sesgos y riesgos de alucinación del modelo base no están documentados en la información disponible.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- La licencia Apache-2.0 permite uso comercial, pero se debe consultar el archivo NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip2-so400m-patch14-384-QC
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-384
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/siglip2-so400m-patch14-384-QC/blob/main/BENCHMARKS.md
- NOTICE: https://huggingface.co/Xylolabs/siglip2-so400m-patch14-384-QC/blob/main/NOTICE
