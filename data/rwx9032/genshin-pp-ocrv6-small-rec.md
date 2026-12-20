# rwx9032/Genshin-PP-OCRv6-small-rec

## Resumen

Genshin-PP-OCRv6-small-rec es un modelo de reconocimiento de texto (OCR) de línea para chino simplificado, obtenido mediante ajuste fino de `PP-OCRv6_small_rec` de PaddleOCR. Lo publica el usuario rwx9032 en Hugging Face y está orientado a la lectura de avisos breves de recogida e interacción en pantalla del videojuego Genshin Impact, con integración prevista en la herramienta BetterGI.

El modelo se distribuye en dos formatos: pesos nativos de PaddlePaddle (`model.pdparams`) para continuar el entrenamiento con PaddleOCR v3.7.0, y un ONNX en FP32 (`slim.onnx`) pensado para inferencia en CPU dentro de BetterGI. La tarea es image-to-text con decodificación CTC sobre un diccionario de 18.708 caracteres.

Su relevancia es acotada pero concreta: cubre un dominio estrecho (textos cortos de interfaz en chino simplificado) con métricas de coincidencia exacta de línea publicadas (98,83 % en texto con efecto de aparición gradual y 96,70 % en textos con caracteres poco frecuentes), aunque el propio autor advierte de que la precisión en capturas reales del juego no se ha medido y que no se alcanza el objetivo de 99,5 % de coincidencia exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de texto OCR de PaddleOCR (PP-OCRv6_small_rec), salida CTC; detalles internos de capas no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen `[N, 3, 48, W]` con ancho dinámico; salida `[N, T, 18710]`) |
| Tipos de cuantizacion | No disponible (se publica ONNX en FP32; no se listan variantes cuantizadas) |
| Idiomas soportados | Chino simplificado (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.pdparams` (PaddlePaddle), `slim.onnx` (ONNX FP32), `training_config.yml`, `inference.yml`, `ppocrv6_dict.txt` |
| Tamano del repositorio | 1,5 GB |
| Diccionario | 18.708 caracteres (orden original de PP-OCRv6) |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El modelo parte de `PP-OCRv6_small_rec` de PaddleOCR, un reconocedor de texto de línea que procesa imágenes normalizadas a 48 píxeles de alto y ancho variable, y produce una secuencia de logits CTC de dimensión 18.710 (18.708 caracteres del diccionario más clases auxiliares de CTC). La entrada ONNX es una imagen BGR FP32 con forma `[N, 3, 48, W]` y la salida `[N, T, 18710]`, con lote y ancho dinámicos.

El ajuste fino se realizó con PaddleOCR v3.7.0 y la configuración incluida en el repositorio (`training_config.yml`), que conserva la estructura de red, el optimizador y los parámetros de procesamiento de datos del entrenamiento. El corpus de entrenamiento no se distribuye: el autor indica que los textos provienen del TextMap en chino simplificado y de textos del juego de AnimeGameData, renderizados en escenas sintéticas, y que el repositorio no incluye fuentes, texturas ni el conjunto de datos. La versión publicada corresponde a unos pesos con refuerzo de caracteres poco frecuentes (`rec_char_boost/latest`). No se documenta el número de tokens ni de pasos de entrenamiento, ni el uso de RLHF o DPO (no aplica a un modelo OCR).

## Capacidades

- Reconocimiento de texto de línea en chino simplificado sobre imágenes de interfaz de juego.
- Lectura específica de avisos cortos de recogida e interacción de Genshin Impact.
- Decodificación CTC con diccionario fijo de 18.708 caracteres, manteniendo el orden original de PP-OCRv6.
- Inferencia en CPU mediante ONNX Runtime, con lote y ancho dinámicos.
- Exportación y reentrenamiento con PaddleOCR v3.7.0 a partir de `model.pdparams`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Automatización de recogida de objetos en Genshin Impact: el modelo lee el texto del aviso de interacción y permite a un bot decidir la acción; está entrenado específicamente sobre ese tipo de rótulos y funciona en CPU vía ONNX.
- Integración en BetterGI: sustituyendo `slim.onnx` e `inference.yml` en `Assets/Model/PaddleOCR/Rec/V6/PP-OCRv6_small_rec_infer/` y activando el backend ONNX Runtime, se obtiene reconocimiento de avisos con el diccionario original.
- Reconocimiento de texto superpuesto con efecto de aparición gradual: el modelo reporta 98,83 % de coincidencia exacta en esta condición, útil para capturas tomadas durante transiciones de interfaz.
- Detección de nombres con caracteres poco frecuentes: el refuerzo de caracteres raros da 96,70 % de coincidencia exacta en textos cortos con baja frecuencia, aplicable a etiquetas de objetos o misiones con nombres inusuales.
- Reentrenamiento con datos propios: los pesos PaddlePaddle y la configuración permiten adaptar el reconocedor a otros juegos o interfaces en chino simplificado con PaddleOCR v3.7.0.
- Extracción de texto en pipelines de visión por computador sobre CPU: el ONNX FP32 con formas dinámicas se integra en servicios sin GPU para transcribir rótulos de 48 px de alto.
- Evaluación y comparación de reconocedores CTC: `metrics.json` y el diccionario incluido facilitan reproducir la evaluación de coincidencia exacta de línea y CER sobre conjuntos sintéticos propios.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre texto sintético corto, con coincidencia exacta de línea estricta (todos los caracteres y signos de puntuación deben coincidir) y CER calculada como distancia de edición total dividida por el número total de caracteres de referencia:

| Test | Correctos / muestras | Coincidencia exacta de línea | CER |
|---|---:|---:|---:|
| Texto con aparición gradual | 1.186 / 1.200 | 98,83 % | 0,202 % |
| Textos cortos con caracteres chinos poco frecuentes | 967 / 1.000 | 96,70 % | 0,463 % |

El autor indica que el conjunto de evaluación se usó para comparar distintos pesos candidatos, por lo que los datos son de pruebas durante el desarrollo. La precisión sobre capturas reales del juego no se ha medido y la versión no alcanza el objetivo de 99,5 % de coincidencia exacta de línea.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; el modelo está pensado para inferencia en CPU con ONNX Runtime y el repositorio ocupa 1,5 GB, por lo que el peso en memoria de los pesos FP32 es del orden de cientos de MB, aunque el dato exacto no se publica.
- GPU recomendadas: no se especifican; el caso de uso principal es CPU.
- GPU de consumo: no se documenta compatibilidad ni rendimiento en tarjetas como RTX 4090; al ser un modelo pequeño de OCR, es esperable que quepa en cualquier GPU, pero no hay cifras publicadas.
- Despliegue: ONNX Runtime (backend usado por BetterGI) y PaddleOCR/PaddlePaddle para entrenamiento e inferencia nativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un OCR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Genshin-PP-OCRv6-small-rec | OCR de línea, ajuste fino de PP-OCRv6_small_rec | Chino simplificado | Apache-2.0 | Hugging Face (repo de 1,5 GB) | Especializado en avisos de Genshin Impact; 98,83 % / 96,70 % de coincidencia exacta en pruebas sintéticas |
| PP-OCRv6_small_rec (PaddleOCR) | OCR de línea base | Multilingüe (incluye chino) | Apache-2.0 | GitHub de PaddleOCR | Modelo original sin ajuste; no hay métricas comparables publicadas en esta ficha |
| Otros OCR de línea para chino (no disponibles) | OCR de línea | Chino | No disponible | No disponible | No se dispone de datos verificables para comparar |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado resultados de terceros en la información disponible.

## Limitaciones y advertencias

- La precisión en capturas reales del juego no se ha medido; todas las métricas proceden de texto sintético y de un conjunto usado durante el desarrollo, lo que puede inflar los resultados.
- No alcanza el objetivo de 99,5 % de coincidencia exacta de línea fijado por el autor.
- Solo cubre chino simplificado; no hay soporte documentado para otros idiomas.
- El diccionario de 18.708 caracteres está fijado y debe mantenerse en el orden original; cambiarlo invalida la salida CTC.
- El corpus de entrenamiento no se distribuye y el repositorio no incluye fuentes, texturas ni el conjunto de datos, lo que dificulta reproducir el ajuste fino.
- Es un ajuste fino de comunidad, independiente de los lanzamientos oficiales de Genshin Impact, PaddleOCR y BetterGI.
- La licencia Apache-2.0 permite uso comercial, pero los textos del juego provienen de AnimeGameData y pueden estar sujetos a las condiciones de sus titulares; conviene revisarlas antes de un uso comercial.
- No se publican datos de sesgo, robustez ante ruido, compresión de imagen o cambios de resolución distintos de la entrada `[N, 3, 48, W]`.
- El backend ncnn de BetterGI usa archivos de modelo independientes; el ONNX publicado no sirve para ese backend.

## Enlaces

- Hugging Face: https://huggingface.co/rwx9032/Genshin-PP-OCRv6-small-rec
- PaddleOCR (modelo base y framework): https://github.com/PaddlePaddle/PaddleOCR
- Código de ajuste fino y exportación: https://github.com/rwx9032/genshin-ocr-finetune
- AnimeGameData (textos del juego): https://gitlab.com/Dimbreath/AnimeGameData
