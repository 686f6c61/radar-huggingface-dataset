# qualcomm/AOT-GAN

## Resumen

AOT-GAN es un modelo generativo adversarial (GAN) especializado en *inpainting* de imágenes: elimina regiones de una imagen de entrada y rellena el hueco con contenido sintetizado coherente con el contexto. La implementación original procede del repositorio de investigación [researchmm/AOT-GAN-for-Inpainting](https://github.com/researchmm/AOT-GAN-for-Inpainting) (paper arXiv:2104.01431), y la versión publicada en Hugging Face por Qualcomm es un paquete de pesos pre-exportados y optimizados para ejecutarse en la NPU de dispositivos Snapdragon y Dragonwing.

No es un modelo de lenguaje: es un modelo de visión image-to-image de 15,2 millones de parámetros y 58 MB en precisión float, con entrada fija de 512x512 píxeles. Su relevancia radica en que Qualcomm distribuye artefactos listos para desplegar en Android y en plataformas embebidas (ONNX, QNN_DLC y TFLite), con tiempos de inferencia medidos en la NPU que van de 37 ms a 183 ms según el chipset.

El checkpoint incluido está entrenado sobre CelebAHQ, por lo que su dominio natural son rostros y escenas tipo retrato. La licencia MIT facilita su integración comercial, aunque conviene revisar las condiciones del modelo base original antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GAN para inpainting de imágenes (AOT-GAN, agregación de bloques de contexto) |
| Parametros totales | 15,2 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija de 512x512) |
| Tipos de cuantizacion | float (artefactos publicados en precisión float); no se listan variantes int8/int16 en la información disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC (Qualcomm AI Engine Direct) y TFLite; pesos PyTorch en el repo |
| Tamaño del checkpoint | 58,0 MB (float) |
| Resolución de entrada | 512x512 |
| Checkpoint de origen | CelebAHQ |
| Tamaño del repositorio | 5,4 GB |
| Runtime / SDK | QAIRT 2.51; ONNX Runtime 1.30.0 |

## Arquitectura y entrenamiento

AOT-GAN (Aggregated Contextual Transformations GAN) es una red generativa adversarial diseñada para *image inpainting*. El generador emplea bloques de agregación de contexto que combinan información de múltiples escalas para reconstruir regiones ausentes de forma coherente con el entorno, y el discriminador se entrena para distinguir parches reales de sintéticos. El paper original (arXiv:2104.01431) describe la arquitectura y la estrategia de entrenamiento; esta ficha no dispone del detalle de tokens, composición del dataset ni si hubo etapas de refinamiento adicionales más allá de lo indicado en el paper.

La versión de Qualcomm no reentrena el modelo: parte de la implementación de referencia y del checkpoint CelebAHQ, y lo exporta y compila mediante Qualcomm AI Hub Workbench para ejecutarse en la NPU de los chipsets Snapdragon y Dragonwing. La innovación técnica relevante aquí es la cadena de despliegue (compilación a QNN_DLC, ONNX y TFLite con perfilado por dispositivo), no cambios arquitectónicos sobre el modelo original.

## Capacidades

- Inpainting de imágenes: elimina una región de la entrada y la rellena con contenido sintetizado.
- Eliminación de objetos (*object removal*): borra elementos no deseados de una fotografía y reconstruye el fondo.
- Edición de retratos: el checkpoint CelebAHQ está orientado a rostros y escenas de retrato.
- Entrada image-to-image con resolución fija de 512x512.
- Inferencia en NPU de dispositivos móviles y embebidos Qualcomm (Snapdragon 8 Gen 1 a 8 Elite Gen 6, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8450, QCS8550, SA8295P).
- Exportación con pesos personalizados, formas de entrada personalizadas y configuraciones de dispositivo/runtime mediante la librería `ai-hub-models`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Eliminación de objetos en apps de fotografía móvil: el usuario marca una región y el modelo la rellena en la NPU en 37-183 ms según el chipset, lo que permite una experiencia interactiva casi en tiempo real sin enviar la imagen a la nube.
- Retoque de retratos en Android: con el checkpoint CelebAHQ, corregir imperfecciones o eliminar elementos del fondo de un retrato antes de compartirlo, ejecutando todo en el dispositivo.
- Edición de imágenes en dispositivos embebidos (automoción, IoT): el soporte de QNN_DLC en plataformas Dragonwing y SA8295P permite integrar el inpainting en cámaras o sistemas de infoentretenimiento con NPU dedicada.
- Preprocesado en pipelines de visión por computador: eliminar marcas de agua, logos o regiones dañadas antes de pasos posteriores de detección o clasificación.
- Herramientas de diseño y edición offline: integrar el modelo en aplicaciones de escritorio o móviles que requieran funcionar sin conectividad, gracias al tamaño reducido (58 MB) y a los artefactos ONNX/TFLite.
- Prototipado e investigación en inpainting: usar el checkpoint y la librería de exportación para experimentar con formas de entrada o pesos ajustados antes de desplegar en hardware Qualcomm.
- Demos y validación en Qualcomm AI Hub: comparar latencia y memoria pico entre chipsets para elegir el objetivo de despliegue adecuado.

## Benchmarks y rendimiento

La información proporcionada no incluye métricas de calidad de inpainting (PSNR, SSIM, FID) sobre conjuntos de validación. Sí se publican tiempos de inferencia y memoria pico por dispositivo en la NPU, de los que se resume una selección:

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | QNN_DLC | float | 37,127 | 0 - 516 |
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 40,471 | 12 - 540 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 44,007 | 5 - 468 |
| Snapdragon X2 Elite | QNN_DLC | float | 45,895 | 0 - 0 |
| Snapdragon 8 Elite Gen 6 | QNN_DLC | float | 54,347 | 0 - 365 |
| Snapdragon 8 Elite For Galaxy | QNN_DLC | float | 67,73 | 32 - 565 |
| Snapdragon 8 Gen 3 | QNN_DLC | float | 85,525 | 3 - 649 |
| Snapdragon X Elite | QNN_DLC | float | 120,658 | 0 - 0 |
| Snapdragon 8 Gen 1 | QNN_DLC | float | 181,222 | 0 - 578 |
| Dragonwing IQ-8275 | QNN_DLC | float | 172,446 | 0 - 6 |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario objetivo (ejecución en NPU móvil); el checkpoint float ocupa 58 MB y la memoria pico medida en NPU oscila entre 0 y 677 MB según chipset y runtime.
- GPU recomendadas: no se documentan; el modelo está optimizado para NPU Qualcomm (Hexagon) y se distribuye para ONNX Runtime, QNN y TFLite.
- ¿Cabe en GPU de consumo? El tamaño (58 MB) lo permitiría en cualquier GPU consumer, pero no se publican métricas de latencia en GPU.
- Opciones de despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51, QNN_DLC (Qualcomm AI Engine Direct) y TFLite; exportación personalizada mediante `ai-hub-models`.
- Latencia: 37,1 ms en Snapdragon 8 Elite Extreme Gen 6 (QNN_DLC) hasta 183,3 ms en SA8295P (QNN_DLC); en Snapdragon 8 Gen 1, 180-181 ms según runtime.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| AOT-GAN (Qualcomm) | 15,2 M | 512x512 | MIT | Inpainting GAN optimizado para NPU Qualcomm |
| AOT-GAN original (researchmm) | 15,2 M (misma arquitectura) | 512x512 | ver repositorio original | Implementación de referencia en PyTorch |
| LaMa (inpainting) | no disponible en esta información | no disponible | no disponible | Inpainting basado en transformer/Fourier |
| Stable Diffusion Inpainting | no disponible en esta información | 512x512 | no disponible | Difusión latente |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparación se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- Dominio restringido: el checkpoint CelebAHQ está entrenado sobre rostros; el rendimiento en escenas generales puede degradarse notablemente.
- Resolución fija de 512x512: no admite entradas de otro tamaño sin reexportar el modelo con formas personalizadas.
- Riesgo de artefactos y alucinación visual: el contenido sintetizado puede ser incoherente con el contexto en regiones grandes o texturas complejas.
- Sin capacidades de texto, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- Sesgos: al derivar de CelebAHQ, puede reflejar sesgos demográficos del dataset de entrenamiento en la reconstrucción de rostros.
- Licencia MIT para este paquete, pero conviene verificar las condiciones del modelo y dataset originales (AOT-GAN y CelebAHQ) antes de uso comercial.
- Los artefactos publicados son de precisión float; no se listan variantes cuantizadas, lo que puede limitar el ahorro de memoria en dispositivos con NPU de gama baja.
- Las métricas de latencia y memoria pico dependen del chipset y del runtime; no se garantizan en hardware no listado.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/AOT-GAN
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/aotgan
- Repositorio `ai-hub-models` (AOT-GAN): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/aotgan
- Implementación original: https://github.com/researchmm/AOT-GAN-for-Inpainting
- Paper: https://arxiv.org/abs/2104.01431
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/aotgan/releases/v0.68.0/aotgan-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/aotgan/releases/v0.68.0/aotgan-qnn_dlc-float.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/aotgan/releases/v0.68.0/aotgan-tflite-float.zip
