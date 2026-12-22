# teamsleeping/PopCorn

## Resumen

PopCorn Quality es un modelo ligero de evaluacion tecnica de calidad de imagen sin referencia (no-reference IQA), desarrollado por teamsleeping bajo el paraguas de Sleeping AI. Se basa en MobileNetV3-Small con inicializacion ImageNet y sustituye el clasificador original por cinco salidas: una estimacion de calidad inversa de BRISQUE y cuatro salidas auxiliares para alteraciones sinteticas (desenfoque, ruido, compresion JPEG y exposicion). Con 929.893 parametros, esta disenado para ejecutarse en CPU y estimar la concordancia con BRISQUE sin necesitar una imagen de referencia pristina.

El modelo se entrena con pseudo-etiquetas generadas por BRISQUE y etiquetas de alteraciones sinteticas, no con valoraciones humanas. Es un baseline experimental orientado a la evaluacion de calidad tecnica de fotogramas de video muestreados y de imagenes, no a la estetica percibida por humanos. Su relevancia radica en su tamano minimo, su exportacion a ONNX con diferencias de logits inferiores a 0,000008 respecto a PyTorch, y su capacidad de ejecutarse en CPU sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (clasificador sustituido por 5 salidas) |
| Parametros totales | 929.893 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 224 x 224 RGB) |
| Tipos de cuantizacion | no disponible (pesos float32; exportacion ONNX para CPU) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | popcorn-source-and-upstream-terms (codigo propio MIT; activos upstream con sus terminos) |
| Formato de pesos | PyTorch (`model.pt`) y ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

PopCorn utiliza MobileNetV3-Small con inicializacion ImageNet. El clasificador original se reemplaza por cinco salidas: la primera predice calidad inversa de BRISQUE (mediante `100 x sigmoid(logits[0])`), y las otras cuatro predicen alteraciones sinteticas de desenfoque, ruido, compresion JPEG y exposicion. La entrada son parches RGB de 224 x 224 a resolucion nativa, en formato float32 NCHW, normalizados con media `[0.485, 0.456, 0.406]` y desviacion estandar `[0.229, 0.224, 0.225]`.

El entrenamiento se realizo en un Apple M4 con 384 imagenes y 64 videos de las colecciones enlazadas (Threads-200K y Yappy-100K). Se extrajeron dos fotogramas por video y se aplicaron alteraciones controladas, generando 3.072 parches. La division se hizo por fuente exacta (365 entrenamiento / 39 validacion / 44 test). Se entrenaron cuatro epocas con pseudo-etiquetas BRISQUE y etiquetas de alteracion sintetica, sin valoraciones humanas de calidad. Las salidas auxiliares no estan calibradas como probabilidades de defectos del mundo real.

## Capacidades

- Estimacion de calidad tecnica de imagen sin referencia (concordancia con BRISQUE inverso).
- Deteccion auxiliar de alteraciones sinteticas: desenfoque, ruido, compresion JPEG y exposicion (no calibradas como probabilidades reales).
- Evaluacion de fotogramas de video muestreados (calidad espacial, no de movimiento).
- Ejecucion en CPU mediante ONNX Runtime.
- Inferencia sobre parches de 224 x 224 a resolucion nativa.
- Exportacion a PyTorch para reentrenamiento o ajuste fino.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision).

## Casos de uso

- Filtrado previo de datasets de imagenes: el modelo permite descartar o marcar imagenes con baja calidad tecnica antes de entrenar modelos generativos, ejecutandose en CPU a bajo coste.
- Control de calidad en pipelines de captura: integrado en un flujo de ingestion, evalua parches de imagenes nuevas y alerta de desenfoque o ruido excesivo sin requerir GPU.
- Seleccion de fotogramas clave en video: al muestrear varios fotogramas y puntuarlos, ayuda a elegir los de mayor calidad espacial para thumbnails o posters, etiquetando el resultado como calidad espacial.
- Monitorizacion de compresion en CDN o almacenamiento: estima degradacion por compresion JPEG en imagenes servidas, detectando configuraciones de compresion demasiado agresivas.
- Preprocesado en aplicaciones de vision por computador: como etapa de triaje para decidir si una imagen necesita restauracion o re-captura antes de pasar a un modelo mayor.
- Evaluacion comparativa de pipelines de mejora de imagen: mide el incremento de calidad tecnica tras aplicar denoising o superresolucion, usando la puntuacion BRISQUE estimada como metrica proxy.
- Prototipado en dispositivos sin GPU: al caber en CPU y pesar menos de 1 millon de parametros, es adecuado para pruebas en portatiles o entornos embebidos.

## Benchmarks y rendimiento

| Evaluacion held-out | Parches | BRISQUE MAE (menor mejor) | Spearman (mayor mejor) |
|---|---:|---:|---:|
| Parches originales y alterados | 318 | 9,206 | 0,734 |
| Solo parches de fuentes sin alterar | 53 | 10,661 | 0,525 |

El baseline de media constante del entrenamiento tiene MAE 15,165. Estos resultados miden concordancia con BRISQUE, no preferencia humana. Las metricas completas y los hashes estan en `evaluation.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB (929.893 parametros en float32); ejecutable en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU es suficiente, pero el modelo esta optimizado para CPU via ONNX Runtime.
- Cabe en cualquier consumer GPU y en CPU de gama baja.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), PyTorch; el repositorio incluye `runtime.py` para puntuacion multi-parche con BRISQUE.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el modelo esta disenado para ejecucion en CPU con ONNX.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia, el propio modelo se compara contra un baseline de media constante (MAE 15,165 frente a 9,206 en parches originales y alterados), y su objetivo es aproximar BRISQUE (OpenCV BRISQUE como referencia upstream). No hay datos de otros modelos IQA en la informacion proporcionada.

## Limitaciones y advertencias

- Es un baseline experimental: las puntuaciones no son valoraciones esteticas humanas.
- BRISQUE y este modelo pueden juzgar mal anime, capturas de pantalla, grano o desenfoque deliberados y contenido estilizado.
- Los fotogramas muestreados no establecen calidad de movimiento de video; no valida composicion, parpadeo, congelacion ni stutter.
- Las salidas auxiliares de alteracion no estan calibradas como probabilidades de defectos reales.
- El entrenamiento con parche central no valida composicion de la imagen completa.
- Pueden quedar fuentes casi duplicadas entre splits.
- Se requiere evaluacion humana especifica de dominio antes de filtrados con consecuencias; los elementos sin puntuar deben permanecer sin puntuar.
- Restricciones de licencia: el codigo propio es MIT, pero los activos upstream y los derechos del contenido fuente tienen sus propios terminos (OpenCV BRISQUE y TorchVision); revisar `LICENSE` antes de uso comercial.
- No soporta texto, idiomas ni tareas de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/teamsleeping/PopCorn
- Demo: https://pop-corn.sleeping-ai.com/
- Sitio de Sleeping AI: https://www.sleeping-ai.com/
- Codigo: https://github.com/sleepingcat4/popcorn
- OpenCV BRISQUE: https://github.com/opencv/opencv_contrib/tree/2f5266f0489c8d32f23ce6d564a67ea7b2278a35/modules/quality/samples
- TorchVision: https://github.com/pytorch/vision
- Dataset Threads-200K: https://huggingface.co/datasets/teamsleeping/Threads-200K
- Dataset Yappy-100K: https://huggingface.co/datasets/teamsleeping/Yappy-100K
