# RISys-Lab/sparrow-unified

## Resumen

SPARROW es un adaptador de ajuste fino (LoRA) sobre VideoGLaMM, un modelo de lenguaje multimodal orientado a vídeo que combina un backbone de lenguaje visual con un mecanismo de segmentación guiada por texto. Lo desarrolla RISys-Lab (grupo de investigación en sistemas robóticos e inteligencia artificial, vinculado a Khalifa University) y se publica como parte del trabajo "SPARROW: Learning Spatial Precision and Temporal Referential Consistency in Pixel-Grounded Video MLLMs", aceptado en CVPR 2026 (arXiv:2603.12382). El modelo resuelve tareas de referring video object segmentation (RVOS) y video grounding: dado un vídeo y una expresión lingüística, devuelve máscaras de segmentación o cajas delimitadoras del objeto referido a lo largo del tiempo.

La relevancia de esta publicación radica en que un único checkpoint entrenado una sola vez se evalúa sin cambios en cinco benchmarks distintos (Ref-DAVIS17, MeViS, Ref-YouTube-VOS, VidSTG y VideoGCG), lo que demuestra generalización entre tareas. El repositorio no contiene el modelo completo: incluye únicamente el adaptador LoRA, la proyección del token `[SEG]`, el projector multimodal y las cabezas de cajas y filtrado, y requiere descargar aparte el checkpoint base de VideoGLaMM, el proponente D-DETR y el código de evaluación del repositorio SPARROW. El tamaño del repositorio es de 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre VideoGLaMM (MLLM de vídeo con backbone visual, LLM y cabezas de segmentación/grounding); incluye proyección `[SEG]`, projector multimodal y cabezas de cajas y filtrado |
| Parametros totales | no disponible (el repo contiene solo los pesos del adaptador; el total depende del checkpoint base de VideoGLaMM) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el entrenamiento y los benchmarks son en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo contiene el adaptador y cabezas; el formato exacto de los ficheros no se detalla en la model card) |

## Arquitectura y entrenamiento

SPARROW se construye como un ajuste fino con LoRA sobre el checkpoint público de VideoGLaMM. Sobre esa base añade cuatro componentes específicos: el adaptador LoRA, una proyección para el token especial `[SEG]` que permite al modelo emitir una señal de segmentación en su salida de texto, un projector multimodal que alinea las representaciones visuales con el espacio del LLM, y dos cabezas adicionales (una de predicción de cajas y otra de filtrado). El pipeline completo depende de un proponente D-DETR (checkpoint `360360` de `RISys-Lab/sparrow-det-pretrain`, guardado como `ddetr_sam2`) que genera propuestas de objetos que luego se filtran y refinan.

El entrenamiento se realiza una única vez y el checkpoint resultante se evalúa sin modificaciones en los cinco benchmarks reportados. En inferencia, el modelo activa el prompt `[SEG]` en 8 fotogramas y conserva un prompt adicional solo cuando concuerda con la trayectoria del fotograma 0 (gate de 0,1). Los box prompts se desactivan en inferencia porque redujeron las puntuaciones sobre este backbone. Estos hiperparámetros se seleccionaron sobre Ref-DAVIS17 y Ref-YouTube-VOS y se verificaron en MeViS valid_u. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Segmentación de objetos referidos en vídeo (RVOS): genera máscaras por píxel del objeto descrito por una expresión de texto a lo largo de la secuencia.
- Video grounding: localiza temporal y espacialmente el objeto referido mediante cajas delimitadoras.
- Generación de texto asociada a la segmentación: el benchmark VideoGCG evalúa respuestas generadas con métricas de recuperación (recall 0,601), METEOR (0,208) y CIDEr (1,549).
- Emisión de tokens especiales `[SEG]` para invocar la cabeza de segmentación desde la salida del LLM.
- Procesamiento de vídeo multi-fotograma con propagación temporal de la referencia (prompt en 8 fotogramas con verificación contra el fotograma 0).
- Capacidades multilingües: no disponibles; los benchmarks y el entrenamiento son en inglés.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Edición y postproducción de vídeo: el modelo permite aislar automáticamente un objeto descrito en lenguaje natural (por ejemplo, "el ciclista con casco rojo") para aplicar máscaras de color, desenfoque o sustitución de fondo fotograma a fotograma, gracias a su capacidad de propagación temporal.
- Análisis de vídeo de vigilancia o tráfico: localizar y seguir vehículos o peatones a partir de descripciones textuales, usando la salida de cajas del grounding para alimentar sistemas de conteo o alertas.
- Robótica y conducción autónoma: segmentar objetos referidos en secuencias de cámara para tareas de manipulación o navegación asistida, aprovechando que un mismo checkpoint cubre tanto segmentación como grounding.
- Anotación automática de datasets de vídeo: generar máscaras y cajas pseudoetiquetadas a partir de descripciones textuales para acelerar la creación de corpus de RVOS o video grounding.
- Interfaces de búsqueda visual en vídeo: permitir consultas en lenguaje natural sobre archivos de vídeo y devolver la localización temporal y espacial del objeto, útil en herramientas de búsqueda y recuperación.
- Evaluación comparativa de modelos de segmentación referida: el checkpoint sirve como referencia reproducible en los cinco benchmarks reportados (Ref-DAVIS17, MeViS, Ref-YouTube-VOS, VidSTG, VideoGCG) para medir mejoras de nuevos métodos.
- Aplicaciones de accesibilidad: describir y resaltar objetos concretos en vídeo para personas con discapacidad visual, combinando la generación de texto con la segmentación del objeto referido.

## Benchmarks y rendimiento

| Benchmark | VideoGLaMM (paper) | + SPARROW (paper) | Este modelo |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 69,5 | 76,8 | 69,09 |
| MeViS valid_u J&F | 48,5 | 57,4 | 50,12 |
| Ref-YouTube-VOS val J&F | 66,8 | 68,9 | 60,61 |
| VidSTG interrogative mIoU | 39,66 | 45,06 | 38,90 |
| VideoGCG mIoU | 62,34 | 65,59 | 66,70 |

Notas de evaluación publicadas por el autor: VidSTG se evalúa sobre 1 de cada 10 muestras de test (1.031 de 10.303) con cajas ground-truth corregidas; VideoGCG usa decodificación greedy (recall 0,601, METEOR 0,208, CIDEr 1,549); Ref-YouTube-VOS se puntúa localmente contra las anotaciones válidas, no en el servidor oficial; MeViS val no se ejecutó. Con `[SEG]` solo en el fotograma 0, el mismo checkpoint obtiene 66,07 / 48,58 / 57,72 en Ref-DAVIS17 / MeViS valid_u / Ref-YouTube-VOS. El autor advierte que este checkpoint no es el que produce las cifras "+ SPARROW (paper)".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del checkpoint base de VideoGLaMM, del proponente D-DETR y del número de fotogramas procesados (el modelo activa `[SEG]` en 8 fotogramas).
- GPU recomendadas: no disponibles; por el tipo de pipeline (MLLM de vídeo + D-DETR + cabezas de segmentación) se requiere una GPU con memoria suficiente para el modelo base, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles; el autor indica que el código de setup, evaluación y entrenamiento está en `backbones/videoglamm` del repositorio SPARROW.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ref-DAVIS17 J&F | MeViS J&F | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SPARROW (este checkpoint) | no disponible (adaptador sobre VideoGLaMM) | no disponible | 69,09 | 50,12 | Apache 2.0 | Hugging Face + repo SPARROW |
| VideoGLaMM (base) | no disponible | no disponible | 69,5 | 48,5 | no disponible | Repositorio mbzuai-oryx/VideoGLaMM |
| SPARROW + VideoGLaMM (paper) | no disponible | no disponible | 76,8 | 57,4 | Apache 2.0 (según repo) | No publicado como checkpoint |

La comparación se limita a las variantes de VideoGLaMM y SPARROW reportadas por el autor; no se dispone de datos de otros modelos de RVOS en la información proporcionada.

## Limitaciones y advertencias

- Este checkpoint no reproduce las cifras del paper: en Ref-DAVIS17, MeViS y Ref-YouTube-VOS queda por debajo de "+ SPARROW (paper)", y en VidSTG también (38,90 frente a 45,06). Solo supera al paper en VideoGCG (66,70 frente a 65,59).
- El repositorio no es autocontenido: requiere el checkpoint base de VideoGLaMM, el proponente D-DETR (`checkpoint-360360` de `RISys-Lab/sparrow-det-pretrain`) y el código de `backbones/videoglamm`. Sin esos componentes el adaptador no es utilizable.
- Los box prompts se desactivan en inferencia porque empeoraron los resultados sobre este backbone; los usuarios que necesiten grounding basado en cajas deben tenerlo en cuenta.
- La evaluación de Ref-YouTube-VOS es local y no en el servidor oficial; MeViS val no se ejecutó; VidSTG se evalúa sobre una submuestra del 10 % del test. Las cifras no son directamente comparables con las publicadas en los servidores oficiales.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni contexto máximo; el entrenamiento y los benchmarks son en inglés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base VideoGLaMM y el proponente D-DETR tienen sus propias condiciones que deben verificarse antes de producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto de investigación reciente (creado en diciembre de 2026) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-unified
- Paper (arXiv): https://arxiv.org/abs/2603.12382
- Repositorio SPARROW: https://github.com/RISys-Lab/SPARROW
- Código del backbone VideoGLaMM en SPARROW: https://github.com/RISys-Lab/SPARROW/tree/main/backbones/videoglamm
- Repositorio VideoGLaMM: https://github.com/mbzuai-oryx/VideoGLaMM
- Proponente D-DETR (checkpoint-360360): https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Imagen del proyecto: https://raw.githubusercontent.com/RISys-Lab/SPARROW/main/assets/sparrow.png
