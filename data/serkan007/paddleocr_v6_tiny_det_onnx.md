# Serkan007/PaddleOCR_v6_tiny_det_onnx

## Resumen

PaddleOCR v6 tiny det (exportado a ONNX) es el modelo de detección de líneas de texto de la familia PP-OCRv6 publicada por PaddlePaddle. Se trata de un detector de cajas de texto, no de un modelo generativo: recibe una imagen y devuelve las regiones donde hay texto, que después se recortan y se pasan a un reconocedor para obtener la transcripción final. Esta variante "tiny" es la de menor tamaño de la familia y está pensada para entornos con recursos limitados o para etapas de preprocesado dentro de pipelines OCR más amplios.

La model card del autor (Serkan007) reexpone el material de PaddlePaddle y destaca el lema de la familia: "From 1.5M to 34.5M Parameters, Surpassing Billion-Scale VLMs on OCR Tasks". Es decir, la propuesta de PP-OCRv6 es competir en tareas OCR con modelos de lenguaje y visión de escala de miles de millones de parámetros usando detectores y reconocedores especializados de pocos millones de parámetros.

El interés práctico de esta ficha es que ofrece un artefacto ONNX listo para ejecutarse con ONNX Runtime o cualquier runtime compatible, sin necesidad de instalar PaddlePaddle. Es relevante para quien quiera integrar detección de texto en producción con dependencias ligeras y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de detección de texto (familia PP-OCRv6, detector tiny); arquitectura interna exacta no disponible |
| Parametros totales | No disponible (la model card cita un rango de 1.5M a 34.5M para la familia PP-OCRv6, sin desglose por variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible; el artefacto publicado es ONNX (la cuantización dependería del export, no se detalla) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un detector de líneas de texto de la familia PP-OCRv6, una evolución de la serie PP-OCR de PaddleOCR. La model card no detalla la arquitectura interna (tipo de backbone, cabeza de detección, función de pérdida ni resolución de entrada). Por el nombre del repositorio y las etiquetas, se trata de un detector de texto ("textline_detection") exportado a ONNX, no de un modelo generativo ni de un reconocedor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste fino con RLHF/DPO (no aplica a un detector) ni sobre innovaciones técnicas concretas más allá del mensaje general de la familia sobre eficiencia en parámetros. Cualquier dato de entrenamiento debe considerarse no disponible en la información proporcionada.

## Capacidades

- Detección de regiones de texto en imágenes (cajas o polígonos de líneas de texto).
- Salida pensada para encadenarse con un reconocedor OCR (por ejemplo, el reconocedor correspondiente de PP-OCRv6) para obtener la transcripción.
- Ejecución mediante ONNX Runtime u otros runtimes compatibles con ONNX, sin dependencia de PaddlePaddle en inferencia.
- Soporte de inglés y chino según los metadatos del modelo.
- No es un modelo generativo: no hace tool calling, no soporta agentes, no tiene modo thinking, no procesa audio y no genera texto libre.
- No se documentan capacidades multilingües más allá de en y zh.

## Casos de uso

- Digitalización de documentos escaneados: el detector localiza las líneas de texto en cada página y las recorta para pasarlas a un reconocedor; su tamaño tiny lo hace adecuado para procesar lotes grandes en CPU.
- Preprocesado en pipelines OCR de facturas y formularios: separar regiones de texto del ruido visual antes de la extracción de campos con reglas o modelos posteriores.
- OCR en el navegador o en el edge: al estar en ONNX, puede ejecutarse con ONNX Runtime Web o en dispositivos de bajos recursos, útil para aplicaciones de escaneo móvil.
- Indexación de archivos PDF con capa de imagen: detectar texto en páginas no nativas para habilitar búsqueda full-text en un repositorio documental.
- Moderación y análisis de capturas de pantalla: localizar texto en imágenes subidas por usuarios antes de aplicar filtros o clasificadores.
- Automatización de extracción de matrículas, carteles o etiquetas en imágenes de cámara, encadenando el detector con un reconocedor especializado.
- Servicio microservicio de detección OCR: desplegar el ONNX detrás de una API ligera (FastAPI + ONNX Runtime) para que otros sistemas pidan cajas de texto bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al ser un detector tiny de pocos millones de parámetros, la huella esperada es muy reducida (del orden de decenas o pocos cientos de MB en función de la resolución de entrada y del runtime).
- GPU recomendadas: cualquier GPU moderna es suficiente; no se detalla una recomendación oficial. Para producción a gran escala, una GPU de inference como T4, L4 o A10 bastaría; en centros de datos, A100/H100 no son necesarias para este tamaño.
- GPU de consumo: cabe con holgura en tarjetas consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, OpenVINO, ONNX Runtime Web; también puede integrarse en pipelines de PaddleOCR si se mantiene el ecosistema Paddle.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PaddleOCR v6 tiny det (este) | Detector de texto | No disponible (familia 1.5M–34.5M) | en, zh | Apache 2.0 | ONNX |
| PP-OCRv5 det | Detector de texto | No disponible | Multilingüe (según versión) | Apache 2.0 | Paddle / ONNX |
| EasyOCR (detector CRAFT) | Detector de texto | No disponible | ~80 idiomas | Apache 2.0 | PyTorch |
| Tesseract (LSTM) | OCR completo | No disponible | ~100 idiomas | Apache 2.0 | Propio |

La comparación cuantitativa de rendimiento no está disponible en la información proporcionada; los datos de parámetros de las alternativas tampoco se detallan en la model card.

## Limitaciones y advertencias

- Es solo un detector: no transcribe texto por sí mismo; requiere un reconocedor posterior para obtener la cadena de caracteres.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en otros alfabetos no está documentado.
- No se detalla la resolución de entrada esperada ni el preprocesado requerido; hay que consultar la documentación de PaddleOCR.
- Riesgo de falsos positivos en imágenes con texturas que parezcan texto (rejillas, patrones) y de falsos negativos en texto muy pequeño o con bajo contraste.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las dependencias del ecosistema PaddleOCR y los términos de los datasets de entrenamiento originales, no detallados en la model card.
- El repositorio tiene muy pocas descargas y ningún "like", y el autor no es la organización oficial de PaddlePaddle; para producción conviene validar el artefacto frente al modelo oficial de PaddlePaddle.
- No hay información sobre cuantizaciones publicadas ni sobre latencia medida, por lo que los requisitos de hardware deben validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_v6_tiny_det_onnx
- Modelo oficial de referencia (PaddlePaddle): https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_onnx
- Modelo Paddle original: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Cuenta de X de PaddlePaddle: https://x.com/PaddlePaddle
- Paper referenciado en los tags (arXiv 2606.13108): https://arxiv.org/abs/2606.13108
