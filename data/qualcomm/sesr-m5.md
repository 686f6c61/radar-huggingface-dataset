# qualcomm/SESR-M5

## Resumen

SESR-M5 es un modelo de superresolución de imágenes (image-to-image) desarrollado por Qualcomm y publicado en Hugging Face bajo el paraguas de Qualcomm AI Hub Models. Su propósito es el reescalado eficiente de imágenes directamente en dispositivos con hardware Qualcomm (Snapdragon y Dragonwing), ejecutándose principalmente sobre la NPU. Se trata de un modelo extremadamente compacto: 343.000 parámetros, 1,32 MB en precisión float y 395 KB en cuantización w8a8.

El modelo parte de la implementación SESR-M5 disponible en el repositorio aimet-model-zoo de Qualcomm y se distribuye como artefactos pre-exportados en varios runtimes (ONNX, QNN_DLC y TFLite) para su despliegue en dispositivos móviles y de borde. Trabaja sobre entradas de 128x128 píxeles y aplica un factor de escalado de 3x, según se deduce del checkpoint referenciado (`sesr_m5_3x_checkpoint`).

Su relevancia actual reside en la optimización para inferencia en el dispositivo: los tiempos medidos oscilan entre 0,36 ms y 7,6 ms según chipset y precisión, con un consumo de memoria pico muy bajo (en muchos casos por debajo de 30 MB). Es un componente práctico para pipelines de procesamiento de imagen en tiempo real en móviles, cámaras y plataformas IoT con silicio Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para superresolución (SESR, según implementación de AIMET Model Zoo) |
| Parametros totales | 343K |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 128x128) |
| Tipos de cuantizacion | float y w8a8 |
| Idiomas soportados | no disponible (no aplica, modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (artefactos pre-exportados); checkpoint PyTorch en el repo (0,2 GB) |

## Arquitectura y entrenamiento

SESR-M5 es una red convolucional orientada a superresolución de imágenes, integrada en el catálogo de AIMET Model Zoo de Qualcomm. El modelo opera sobre parches de 128x128 píxeles y produce una salida escalada 3x (384x384), según el checkpoint `sesr_m5_3x_checkpoint` indicado en la model card. Su diseño prioriza la eficiencia computacional y de memoria para ejecutarse en la NPU de chipsets Qualcomm.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes procesadas, ni sobre si se aplicaron técnicas de ajuste fino específicas (RLHF, DPO u otras). La model card no detalla la composición del corpus ni innovaciones de entrenamiento. El valor técnico diferencial está en la exportación y optimización: los artefactos se compilan con Qualcomm AI Hub Workbench (QAIRT 2.51) y ONNX Runtime 1.30.0, con variantes float y w8a8 cuantizadas para maximizar el rendimiento en NPU.

## Capacidades

- Superresolución de imágenes: reescalado 3x de entradas de 128x128 píxeles.
- Inferencia en dispositivo sobre NPU de chipsets Qualcomm (Snapdragon y Dragonwing).
- Ejecución en múltiples runtimes: ONNX, QNN_DLC y TFLite.
- Variantes de precisión float y w8a8 para equilibrar calidad y velocidad.
- Exportación personalizada mediante la librería Qualcomm AI Hub Models (pesos ajustados, formas de entrada y configuraciones de dispositivo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la propia imagen.

## Casos de uso

- Mejora de miniaturas y previsualizaciones en aplicaciones móviles: el modelo reescala parches de 128x128 a 384x384 en menos de 1 ms en chipsets de gama alta, lo que permite mostrar imágenes nítidas sin cargar el asset completo.
- Procesamiento de imagen en tiempo real en cámara: al ejecutarse en NPU con latencias de 0,36-1 ms (w8a8) en Snapdragon 8 Elite, puede integrarse en flujos de captura para mejorar la resolución de recortes o regiones de interés.
- Visión por computador en dispositivos de borde: en plataformas Dragonwing (IoT industrial), el modelo sirve como paso previo de superresolución antes de tareas de detección o segmentación, con memoria pico de pocos MB.
- Optimización de ancho de banda en transmisión de imágenes: enviar imágenes de baja resolución y reconstruirlas en el dispositivo con SESR-M5 reduce el consumo de red en aplicaciones de mensajería o streaming.
- Aplicaciones de fotografía computacional: mejora de recortes digitales (digital zoom) en tiempo real sobre la NPU, con un coste de memoria inferior a 30 MB en la mayoría de chipsets medidos.
- Prototipado e integración en pipelines de Qualcomm AI Hub: los artefactos ONNX/TFLite permiten validar el modelo en emuladores y dispositivos antes de pasar a producción con QNN_DLC.
- Mejora de imágenes en documentoscopia o escaneo móvil: reescalado de regiones de texto o detalle en capturas de documentos antes de OCR.

## Benchmarks y rendimiento

Los datos publicados corresponden a tiempos de inferencia y memoria pico por chipset, no a métricas de calidad de imagen (PSNR, SSIM). Se recogen los valores más representativos:

| Chipset | Runtime | Precision | Tiempo inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,834 | 0-28 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 0,964 | 0-27 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 1,107 | 0-27 | NPU |
| Snapdragon 8 Gen 3 | ONNX | float | 1,383 | 0-40 | NPU |
| Snapdragon 8 Gen 1 | ONNX | float | 2,899 | 0-45 | NPU |
| Snapdragon X Elite | ONNX | float | 1,977 | 8-8 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 0,363 | 0-29 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a8 | 0,409 | 0-28 | NPU |
| Snapdragon 8 Gen 3 | ONNX | w8a8 | 0,530 | 0-40 | NPU |
| Snapdragon 8 Gen 1 | ONNX | w8a8 | 1,001 | 1-47 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 2,866 | 0-3 | NPU |
| Dragonwing Q-6690 | ONNX | w8a8 | 7,609 | 2-140 | NPU |

No se han publicado en la información disponible resultados de calidad de reconstrucción (PSNR, SSIM, LPIPS) ni comparativas con otros modelos de superresolución.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está pensado para NPU integrada. El tamaño float es de 1,32 MB y el w8a8 de 395 KB, con memoria pico medida de 0 a 140 MB según chipset.
- GPU recomendadas: no se especifican GPU de escritorio; el objetivo son NPU de Qualcomm (Snapdragon 8 Gen 1/3/Elite, Snapdragon X Elite/X2 Elite, Dragonwing QCS6490, QCS8450, IQ-8275, IQ-9075, Q-6690, Q-7790, Q-8750, entre otros).
- Cabe en hardware de consumo: sí, en móviles y portátiles con Snapdragon; no se documenta soporte para GPU de consumo NVIDIA/AMD.
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm QAIRT 2.51 (QNN_DLC), TFLite; exportación con la librería `ai-hub-models` y perfilado con Qualcomm AI Hub Workbench.
- Latencia y throughput: latencias de 0,36-2,9 ms en chipsets de gama alta (w8a8) y de 0,83-3,2 ms en float; en chipsets de gama baja como Q-6690 sube a 7,6 ms. El throughput no se publica explícitamente, pero con estas latencias se superan las 1.000 inferencias por segundo en los chipsets más rápidos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad (PSNR/SSIM) en la información proporcionada, por lo que la comparativa se limita a características estructurales:

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SESR-M5 (Qualcomm) | 343K | 128x128, escalado 3x | BSD-3-Clause | Hugging Face, Qualcomm AI Hub |
| Alternativas de superresolución ligeras (p. ej. ESPCN, FSRCNN) | no disponible | variable | no disponible | no disponible |
| Modelos de superresolución de mayor tamaño (p. ej. EDSR, SwinIR) | no disponible | variable | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento o calidad frente a modelos concretos de la misma categoría. Se recomienda consultar la documentación de AIMET Model Zoo para obtener comparativas internas.

## Limitaciones y advertencias

- Modelo especializado en superresolución; no es un modelo de lenguaje ni multimodal general.
- Solo se documenta entrada de 128x128 píxeles con escalado 3x; no se especifican otros factores de escala.
- No se publican métricas de calidad de imagen (PSNR, SSIM), lo que dificulta evaluar la fidelidad de la reconstrucción.
- Orientado exclusivamente a hardware Qualcomm; no hay soporte documentado para GPU de escritorio ni otras plataformas.
- Posibles artefactos de reconstrucción en imágenes con mucho detalle o ruido, habituales en modelos convolucionales ligeros (no cuantificado en la información disponible).
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; conviene revisar las condiciones exactas del texto de la licencia.
- La model card está truncada en la información proporcionada; pueden existir detalles adicionales de rendimiento o limitaciones no recogidos aquí.
- No se documentan sesgos específicos, pero al ser un modelo de imagen pueden aparecer sesgos derivados del dataset de entrenamiento (no disponible).

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/SESR-M5
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/sesr_m5
- Repositorio GitHub AI Hub Models (SESR-M5): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/sesr_m5
- Implementación en AIMET Model Zoo: https://github.com/quic/aimet-model-zoo/tree/develop/aimet_zoo_torch/sesr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv:2103.09404): https://arxiv.org/abs/2103.09404
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
