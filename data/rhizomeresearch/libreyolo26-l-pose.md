# RhizomeResearch/libreyolo26-l-pose

## Resumen

LibreYOLO26-l-pose es un modelo de deteccion de puntos clave (keypoint detection) de la familia LibreYOLO26, desarrollado originalmente por Xuban Ceccon bajo el proyecto LibreYOLO y redistribuido por RhizomeResearch como conversión a JAX/Equinox para la librería Meristax. El modelo combina un backbone HGNetv2 con un cuello CSP-PAFPN y una cabeza especifica de estimación de poses, aplicando NMS por clase sobre las detecciones densas.

El problema que resuelve es la deteccion de esqueletos humanos o de objetos mediante puntos clave directamente sobre imágenes RGB de 640×640 píxeles. Con 36.742.005 parámetros totales y un checkpoint de 147,1 MB en formato safetensors, está orientado a tareas de visión por computador en producción.

Su relevancia actual reside en tres factores: es una implementación permisiva (Apache 2.0, a diferencia de las restricciones de Ultralytics YOLO), ofrece una ruta de ejecución en JAX/Equinox que aprovecha aceleradores como TPU y GPU, y la conversión conserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables, lo que la hace adecuada tanto para inferencia como para ajuste fino posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2, cuello CSP-PAFPN, cabeza especifica de pose con NMS por clase |
| Parametros totales | 36.742.005 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 3×640×640 RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la carga admite `dtype=` para cambiar precision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox, libreria meristax) |

## Arquitectura y entrenamiento

LibreYOLO26 emplea un backbone HGNetv2 seguido de un cuello CSP-PAFPN para tareas densas y una cabeza especifica por tarea. En esta variante la tarea es la deteccion de puntos clave (pose). El modelo aplica NMS por clase sobre las salidas densas y conserva, en esta conversión a Meristax, las estadisticas de batch sin fusionar y las ramas auxiliares entrenables del modelo original, lo que permite continuar el entrenamiento sobre la conversión.

Los pesos proceden del checkpoint `LibreYOLO26l-pose.pt` de LibreYOLO/LibreYOLO26l-pose (revisión `3bd7e6e4b51d0c5a9cc23a379dd1060914f926e0`), convertido a un layout de parámetros JAX/Equinox y almacenado en safetensors. La validación frente a la implementación original reporta un error absoluto máximo de 0,00236 y un error absoluto medio de 6,61e-05 en doble precision (raw head replay en float32), además de la deriva de fusión propia de PyTorch. La familia LibreYOLO26 cubre detección COCO, segmentación de instancias y pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento con Objects365. No se detallan en la información disponible el número de tokens de entrenamiento (no aplica a visión), la composición del dataset de pose ni el uso de RLHF/DPO.

## Capacidades

- Deteccion de puntos clave (keypoint detection / estimación de pose) sobre imágenes RGB.
- Entrada fija de 3×640×640 píxeles en float32, con preprocesado de letterbox al rango [0, 1] integrado en `model.preprocessing.preprocess`.
- NMS por clase integrado en el proceso de predicción.
- Compatible con `jax.vmap` para procesar lotes en paralelo sobre JAX.
- Carga verificada con SHA-256 de cada archivo descargado.
- Carga directa en otra precision o en acelerador mediante argumentos `dtype=` y `device=`.
- Ramas auxiliares entrenables conservadas, aptas para ajuste fino (fine-tuning).
- No se documentan capacidades de texto, vision-lenguaje, tool calling, agentes o razonamiento multimodelo en la información disponible.

## Casos de uso

- Analisis de postura deportiva: estimar la posición de articulaciones a partir de imágenes de entrenamiento para calcular ángulos y detectar errores técnicos, aprovechando la cabeza de pose sobre entradas 640×640.
- Control de calidad en ergonomía laboral: procesar capturas de puestos de trabajo para detectar posturas inadecuadas, usando la salida de keypoints y el NMS por clase para filtrar detecciones.
- Seguimiento de movimiento en rehabilitación: extraer esqueletos cuadro a cuadro de grabaciones para medir rangos articulares, con la opción de ejecutar lotes con `jax.vmap` para acelerar el procesado.
- Robótica y manipulación: obtener puntos clave de objetos o partes del cuerpo como señal de control en tiempo real, integrándolo en un pipeline JAX compartido con el resto de la pila del robot.
- Aplicaciones de realidad aumentada: anclar superposiciones visuales a articulaciones detectadas en vídeo, con la ventaja de una licencia Apache 2.0 sin restricciones de uso comercial.
- Ajuste fino en dominios especificos: al conservar ramas auxiliares entrenables y estadisticas de batch sin fusionar, sirve como punto de partida para reentrenar pose en datasets propios (por ejemplo, fauna o industria).
- Investigacion reproducible en JAX: uso como referencia de conversión de pesos YOLO a Equinox, con validación numérica documentada frente al original de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 147,1 MB en float32; en inferencia el pico de memoria ronda 1-2 GB incluyendo activaciones para una entrada 3×640×640, aunque no se publican mediciones oficiales.
- GPU recomendadas: tarjetas con soporte JAX (NVIDIA con CUDA, AMD con ROCm o TPU); H100 o A100 para procesamiento por lotes intensivo.
- GPU de consumo: cabe holgadamente en cualquier GPU consumer con varios GB de VRAM (GTX 1060 6 GB, RTX 2070, RTX 3060, RTX 4090); no se detallan mediciones concretas por modelo.
- Despliegue: libreria meristax (`meristax.vision.models.libreyolo26_l_pose` o `meristax.from_pretrained`); no se documenta soporte en esta conversión para vLLM, llama.cpp, Ollama o TGI, que son orientados a LLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26-l-pose (este) | 36.742.005 | 3×640×640 | keypoint detection | Apache 2.0 | Hugging Face (RhizomeResearch) y upstream LibreYOLO |
| Ultralytics YOLO (variante pose de tamano L) | no disponible en la info | entrada de imagenes | keypoint detection | AGPL-3.0 / comercial | paquete oficial Ultralytics |
| Documentacion de la serie LibreYOLO26 (otras variantes) | no disponible en la info | 3×640×640 | deteccion, segmentacion, pose, DOTA | Apache 2.0 | Hugging Face (LibreYOLO) |

No se dispone de números comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se publican sesgos conocidos ni evaluaciones de robustez en la información disponible; conviene auditar sobre poblaciones y condiciones de iluminación propias.
- Riesgo de alucinación o falsos positivos en keypoints cuando hay oclusiones parciales, ya que el modelo aplica NMS por clase sin una etapa de verificación explicita documentada.
- Entrada fija 3×640×640 con letterbox: imágenes de alta resolución u objetos pequeños pueden perder precisión tras el redimensionado.
- Restricciones de licencia: Apache 2.0 heredado del upstream LibreYOLO26, no las licencias MIT y Apache-2.0 propias de Meristax. Los términos pueden cambiar upstream; comprobar la versión vigente antes de uso comercial.
- No es un lanzamiento oficial de los autores originales; no implica respaldo alguno.
- Modelo de visión: no soporta texto, agentes, tool calling ni razonamiento multimodal, por lo que no debe usarse en tareas lingüísticas.
- Conversión con error máximo documentado de 0,00236 frente a PyTorch; en pipelines sensibles a precisión hay que validar la salida específica.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/RhizomeResearch/libreyolo26-l-pose
- Upstream Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l-pose
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25725781
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
