# qualcomm/EasyOCR

## Resumen

EasyOCR es un sistema de reconocimiento óptico de caracteres (OCR) basado en aprendizaje profundo que detecta y transcribe texto en imágenes. Esta ficha corresponde a la versión publicada por Qualcomm en Hugging Face, que no es el modelo original de EasyOCR sino una exportación optimizada del mismo para ejecutarse en dispositivos con aceleración NPU de Qualcomm (Snapdragon y Dragonwing). El modelo original fue desarrollado por JaidedAI y esta variante ha sido compilada, perfilada y evaluada mediante Qualcomm AI Hub Workbench.

El sistema consta de dos componentes diferenciados: un detector de texto de 20,8 millones de parámetros y un reconocedor de 3,84 millones de parámetros, con un tamano en coma flotante de 79,2 MB y 14,7 MB respectivamente. La entrada se procesa a una resolución de 608x800 píxeles. El modelo soporta más de 80 idiomas y los principales sistemas de escritura, según la model card del autor.

La relevancia de esta publicación radica en que ofrece artefactos pre-exportados en múltiples runtimes (ONNX, QNN_DLC y TFLite) con precisiones float y w8a8, lo que permite desplegar OCR en dispositivos de borde (móviles, portátiles ARM y plataformas IoT) sin necesidad de infraestructura en la nube. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: detector de texto y reconocedor (implementación EasyOCR de JaidedAI, exportada para Qualcomm) |
| Parametros totales | 24,64 M (20,8 M detector + 3,84 M reconocedor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | Más de 80 idiomas y principales sistemas de escritura (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite (artefactos pre-exportados) y PyTorch para exportación personalizada |
| Resolucion de entrada | 608x800 píxeles |
| Checkpoint | easyocr-small-stage1 |
| Tamano del repo | 4,9 GB |
| Runtime evaluado | QAIRT 2.51, ONNX Runtime 1.30.0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de EasyOCR original, que es un pipeline de dos etapas. La primera etapa es un detector de texto basado en una red convolucional (CRAFT en la implementación original de EasyOCR) que localiza regiones con texto en la imagen. La segunda etapa es un reconocedor que transcribe el contenido de cada región detectada. En esta exportación de Qualcomm, el detector tiene 20,8 M de parámetros y el reconocedor 3,84 M, lo que da un total de aproximadamente 24,64 M de parámetros.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes utilizadas, ni sobre si se aplicaron técnicas de RLHF o ajuste fino específico. La model card indica que el checkpoint utilizado es `easyocr-small-stage1` y que los artefactos han sido compilados y perfilados con Qualcomm AI Hub Workbench. La innovación principal de esta publicación no está en el entrenamiento sino en la optimización para hardware: exportación a ONNX, QNN_DLC y TFLite, cuantización w8a8 y ejecución sobre la NPU de los chipsets Snapdragon y Dragonwing.

## Capacidades

- Detección de regiones con texto en imágenes a resolución 608x800.
- Reconocimiento y transcripción de texto en más de 80 idiomas y principales sistemas de escritura.
- Procesamiento de imágenes con texto en escenas naturales, documentos y capturas.
- Ejecución en NPU de dispositivos Qualcomm con latencias de inferencia del detector entre 4,8 ms y 77,4 ms según chipset y precisión.
- Exportación a múltiples runtimes: ONNX (float y w8a8), QNN_DLC (float) y TFLite (float y w8a8).
- Soporte de exportación con pesos personalizados, formas de entrada personalizadas y configuraciones de dispositivo mediante la librería Qualcomm AI Hub Models.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking; es un modelo de visión puro.

## Casos de uso

- Digitalización de documentos en movil: el detector y el reconocedor pueden ejecutarse en la NPU de un Snapdragon 8 Gen 3 en torno a 9,6 ms (w8a8) para el detector, permitiendo escanear facturas, tickets y formularios en tiempo real sin conexión.
- Traducción de carteles y menús: al soportar más de 80 idiomas, el modelo puede extraer texto de imágenes capturadas con la cámara y pasarlo a un motor de traducción local, útil en aplicaciones de viaje.
- Accesibilidad para personas con discapacidad visual: integración en gafas o aplicaciones móviles que lean en voz alta el texto del entorno, con latencias compatibles con uso interactivo.
- Automatización de procesos en dispositivos IoT industriales: lectura de etiquetas, códigos y seriales en líneas de producción usando plataformas Dragonwing IQ-8275 o QCS8550, con inferencia en el propio dispositivo.
- Extracción de datos de documentos en portátiles ARM: los chipsets Snapdragon X Elite y X2 Elite permiten ejecutar OCR local en aplicaciones de escritorio sin enviar imágenes a la nube.
- Procesamiento por lotes en el borde para digitalización de archivos: el bajo consumo de memoria (rangos de 1 a 232 MB según chipset y precisión) facilita el despliegue en dispositivos con recursos limitados.
- Preprocesamiento en pipelines de visión: el texto extraído puede alimentar modelos de lenguaje o sistemas de búsqueda documental en arquitecturas híbridas de borde.

## Benchmarks y rendimiento

La model card proporciona tiempos de inferencia del detector en distintos chipsets Qualcomm, pero no incluye métricas de calidad (precisión, recall, F1, exactitud de transcripción) ni comparaciones con otros modelos OCR. Se reproduce una selección representativa de los datos disponibles:

| Chipset | Runtime | Precision | Tiempo inferencia detector (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 13,561 | 0 - 156 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 14,164 | 0 - 157 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 15,843 | 5 - 166 |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 26,464 | 8 - 232 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 65,115 | 1 - 230 |
| Snapdragon X Elite | ONNX | float | 35,995 | 35 - 35 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | w8a8 | 4,994 | 2 - 159 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 5,453 | 2 - 163 |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 9,627 | 2 - 212 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 16,564 | 2 - 213 |
| Qualcomm Dragonwing IQ-8275 | ONNX | w8a8 | 14,481 | 1 - 11 |
| Qualcomm Dragonwing Q-8750 | ONNX | w8a8 | 7,241 | 2 - 160 |

No se han publicado resultados de benchmarks de calidad (exactitud de reconocimiento) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo está pensado para NPU de dispositivos Qualcomm. En float, el detector ocupa 79,2 MB y el reconocedor 14,7 MB de pesos.
- Memoria pico observada: entre 1 MB y 232 MB según chipset y precisión (w8a8 reduce el tiempo de inferencia aproximadamente a la mitad respecto a float en los mismos chipsets).
- GPU recomendadas: no se documentan GPU discretas; el objetivo son NPU integradas en Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS8550 y QCS8450.
- Cabe en dispositivos de consumo: sí, en móviles y portátiles con los chipsets citados; no se indica soporte para GPU de consumo tipo RTX 4090.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLite, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput: latencias del detector entre 4,778 ms (Snapdragon 8 Elite Extreme Gen 6, w8a8) y 77,448 ms (Dragonwing IQ-8275, float). No se proporcionan datos de throughput del reconocedor ni del pipeline completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EasyOCR (Qualcomm) | 24,64 M (detector + reconocedor) | Imagen 608x800 | 80+ | Apache 2.0 | Hugging Face, AI Hub |
| EasyOCR original (JaidedAI) | No disponible en la información | No disponible | 80+ | Apache 2.0 | GitHub, PyPI |
| Tesseract OCR | No disponible en la información | No disponible | 100+ | Apache 2.0 | Repositorios estándar |
| PaddleOCR | No disponible en la información | No disponible | 80+ | Apache 2.0 | GitHub, Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de calidad entre estas alternativas. La ventaja diferencial de la versión de Qualcomm es la optimización para NPU de dispositivos Qualcomm y la disponibilidad de artefactos pre-exportados en ONNX, QNN_DLC y TFLite.

## Limitaciones y advertencias

- No se han publicado métricas de calidad (exactitud, F1, tasa de error por carácter) en la información disponible, lo que impide evaluar su precisión frente a otros motores OCR.
- El rendimiento está documentado únicamente para hardware Qualcomm; en otras plataformas (GPU NVIDIA, CPU x86) no se ofrecen latencias ni garantías de optimización.
- La model card no detalla sesgos conocidos, pero al ser un modelo entrenado sobre datos no especificados, puede heredar sesgos en la transcripción de determinados sistemas de escritura o tipografías.
- Riesgo de alucinación: en OCR, esto se traduce en errores de sustitución, omisión o inserción de caracteres, especialmente en imágenes de baja calidad o texto manuscrito; no se documenta el comportamiento en estos casos.
- Aunque se indican más de 80 idiomas, no se especifica el nivel de soporte ni la calidad por idioma; conviene validar el rendimiento en el idioma objetivo antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de EasyOCR (JaidedAI), por lo que conviene revisar también las condiciones del proyecto original.
- El tamano del repo (4,9 GB) incluye múltiples artefactos; el despliegue real solo requiere los ficheros del runtime elegido.
- No se documentan limitaciones específicas de contexto ni de resolución más allá de la entrada fija de 608x800.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EasyOCR
- EasyOCR en Qualcomm AI Hub: https://aihub.qualcomm.com/models/easyocr
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/easyocr
- Implementación original de EasyOCR (JaidedAI): https://github.com/JaidedAI/EasyOCR
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
- Qualcomm en Wikipedia: https://en.wikipedia.org/wiki/Qualcomm
