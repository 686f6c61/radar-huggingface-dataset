# qualcomm/BEVDet

## Resumen

BEVDet es un modelo de visión por computador orientado a conducción asistida que genera una representación en vista de pájaro (bird's-eye view) a partir de las cámaras montadas en un vehículo. Lo publica Qualcomm en su repositorio de Hugging Face `qualcomm/BEVDet`, como parte de Qualcomm AI Hub Models, y está basado en la implementación original del paper BEVDet (arXiv:2112.11790).

El repositorio no contiene pesos de un modelo de lenguaje, sino artefactos pre-exportados y optimizados para dispositivos Qualcomm (Snapdragon, Dragonwing), con variantes en ONNX, QNN_DLC y TFLite. El modelo base es `bevdet-r50.pth`, con 44 millones de parámetros y un tamaño de checkpoint de 171 MB, y espera una entrada de 1 x 6 x 3 x 256 x 704 (un lote de 6 cámaras con resolución 256x704).

Su relevancia actual radica en que permite desplegar percepción 3D tipo BEV en el NPU de chipsets móviles y de automoción de Qualcomm con latencias de un dígito en milisegundos (por ejemplo, 2,5-5,3 ms en Snapdragon 8 Elite Gen 5/6 con precisión mixta), lo que lo hace útil para prototipado y producción en sistemas embebidos de vehículos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de percepción para vista de pájaro (BEVDet, basada en ResNet-50 como backbone según el checkpoint `bevdet-r50.pth`) |
| Parametros totales | 44 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | float y mixed_with_float (exportaciones ONNX, QNN_DLC y TFLite) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint `bevdet-r50.pth`), ONNX, QNN_DLC, TFLite |
| Entrada | 1 x 6 x 3 x 256 x 704 (6 cámaras, 256x704) |
| Tamano del checkpoint | 171 MB |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

BEVDet es un modelo de percepción para conducción autónoma que transforma imágenes multi-cámara en una representación en vista de pájaro mediante una arquitectura de tipo "lift-splat-shoot" o proyección a espacio BEV, con un backbone convolucional (ResNet-50 en la variante `bevdet-r50`) y cabezas de detección/segmentación sobre el mapa BEV. El paper original (arXiv:2112.11790) describe el pipeline completo: extracción de características por cámara, proyección al espacio BEV y decodificación de tareas de percepción.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset (habitualmente nuScenes en la familia BEVDet), ni si se aplicó RLHF/DPO (no aplica a un modelo de visión). Tampoco se detallan innovaciones técnicas adicionales más allá de la propia arquitectura BEVDet y de la optimización para NPU de Qualcomm mediante el flujo de Qualcomm AI Hub Workbench (compilación, perfilado y evaluación).

## Capacidades

- Generación de representación en vista de pájaro (BEV) a partir de 6 cámaras montadas en vehículo.
- Percepción 3D para conducción asistida (el model card clasifica el caso de uso como `driver_assistance`).
- Inferencia optimizada en NPU de chipsets Qualcomm (Snapdragon y Dragonwing).
- Exportación a múltiples runtimes: ONNX Runtime, QNN_DLC (QAIRT) y TFLite.
- Posibilidad de re-exportar con pesos personalizados, formas de entrada personalizadas y configuraciones de dispositivo/runtime mediante la librería `qai-hub-models`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No se documentan modos especiales como thinking, visión general o audio más allá de la entrada de cámaras.

## Casos de uso

- Percepción BEV en vehículos de producción con SoC Qualcomm: el modelo se despliega en el NPU de chipsets como Snapdragon 8 Elite o Dragonwing QCS8550 para generar el mapa BEV a partir de las cámaras, con latencias de 2,5-25 ms según chipset y precisión.
- Prototipado rápido en dispositivos móviles: gracias a las exportaciones ONNX y TFLite, se puede validar el pipeline de percepción en un teléfono Snapdragon antes de portarlo a hardware de automoción.
- Sistemas de ayuda a la conducción (ADAS) de bajo consumo: al ejecutarse en NPU con precisión mixta, reduce el consumo energético frente a ejecución en CPU/GPU en plataformas embebidas.
- Investigación en percepción 3D: el checkpoint `bevdet-r50.pth` y la librería `qai-hub-models` permiten reproducir y comparar resultados de BEVDet en entornos Qualcomm.
- Integración en pipelines de compilación personalizados: mediante la exportación con configuraciones propias (formas de entrada, pesos fine-tuneados, dispositivo objetivo) se puede adaptar el modelo a resoluciones o cámaras específicas.
- Evaluación comparativa de runtimes: las variantes float y mixed_with_float permiten medir el compromiso entre precisión y latencia en el NPU (por ejemplo, 5,1 ms float frente a 2,85 ms mixed_with_float en Snapdragon 8 Elite Gen 5 for Galaxy).
- Despliegue en plataformas Dragonwing (automoción/IoT): chipsets como IQ-8275, IQ-9075 o Q-8750 tienen métricas publicadas (7,9-25,9 ms según precisión), lo que facilita la selección de hardware para un caso de uso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, NDS, etc.) en la información disponible. Sí se publican métricas de latencia y memoria por chipset y precisión:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 5 for Galaxy | 5,121 | 3-149 | NPU |
| ONNX | float | Snapdragon 8 Elite for Galaxy | 7,256 | 3-150 | NPU |
| ONNX | float | Snapdragon X2 Elite | 6,262 | 4-4 | NPU |
| ONNX | float | Snapdragon X Elite | 11,946 | 34-34 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 | 8,757 | 0-166 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 22,424 | 0-166 | NPU |
| ONNX | float | Dragonwing IQ-8275 | 25,892 | 4-12 | NPU |
| ONNX | float | Dragonwing QCS8550 (proxy) | 11,469 | 0-37 | NPU |
| ONNX | float | Dragonwing IQ-9075 | 23,408 | 3-10 | NPU |
| ONNX | float | Dragonwing Q-8750 | 7,256 | 3-150 | NPU |
| ONNX | mixed_with_float | Snapdragon 8 Elite Gen 5 for Galaxy | 2,853 | 4-157 | NPU |
| ONNX | mixed_with_float | Snapdragon 8 Elite for Galaxy | 3,812 | 0-151 | NPU |
| ONNX | mixed_with_float | Snapdragon X2 Elite | 3,72 | 8-8 | NPU |
| ONNX | mixed_with_float | Snapdragon X Elite | 6,207 | 16-16 | NPU |
| ONNX | mixed_with_float | Snapdragon 8 Gen 3 | 4,661 | 7-201 | NPU |
| ONNX | mixed_with_float | Dragonwing IQ-8275 | 7,953 | 5-9 | NPU |
| ONNX | mixed_with_float | Dragonwing IQ-9075 | 6,625 | 5-8 | NPU |
| ONNX | mixed_with_float | Dragonwing Q-8750 | 3,812 | 0-151 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Gen 5 for Galaxy | 5,109 | 0-144 | NPU |

El model card incluye además entradas para Snapdragon 8 Elite Extreme Gen 6 (4,426 ms float / 2,486 ms mixed), Snapdragon 8 Elite Gen 6 (5,314 ms float / 2,64 ms mixed), Dragonwing IQ-X7181 (11,946 ms float / 6,207 ms mixed) y QCS8450 (22,424 ms float). La tabla completa de QNN_DLC y TFLite está truncada en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint pesa 171 MB; en NPU las métricas de memoria pico publicadas oscilan entre 0 y 201 MB según chipset y precisión.
- GPU recomendadas: no se documentan requisitos de GPU de escritorio; el modelo está orientado a NPU de Qualcomm. Para ejecución en GPU convencional sería necesario exportar a ONNX/PyTorch y disponer de una GPU compatible, sin métricas publicadas.
- ¿Cabe en GPU de consumo? No hay datos publicados para RTX 4090 u otras GPU de consumo; por tamaño (44 M de parámetros) es plausible, pero no está verificado en la información disponible.
- Opciones de despliegue: ONNX Runtime (versiones 1.28.0 y 1.30.0), Qualcomm QAIRT 2.51 (QNN_DLC), TFLite, y la librería `qai-hub-models` para exportación personalizada. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: latencias de inferencia de 2,486 ms a 25,892 ms según chipset y precisión (ver tabla de benchmarks). No se publica throughput.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos BEV (por ejemplo, variantes de BEVDet, BEVDepth o similares) ni de métricas de precisión que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qualcomm/BEVDet | 44 M | No aplica | Apache 2.0 | Hugging Face + Qualcomm AI Hub |
| Alternativas BEV | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, razonamiento ni multilingües.
- El repositorio contiene artefactos optimizados para dispositivos Qualcomm; el uso en otras plataformas requiere exportación propia y no está validado.
- No se publican métricas de precisión (mAP, NDS) en la información disponible, por lo que no se puede evaluar su calidad de detección sin consultar el paper original o ejecutar evaluaciones propias.
- Las métricas de latencia corresponden a chipsets concretos y versiones de SDK específicas (QAIRT 2.51, ONNX Runtime 1.28.0/1.30.0); pueden variar con otras configuraciones.
- La tabla de rendimiento del model card está parcialmente truncada en la información disponible (faltan filas de QNN_DLC y TFLite).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base y datasets originales de BEVDet (nuScenes tiene sus propias restricciones de uso).
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de falsos positivos/negativos en la percepción, crítico en conducción asistida.
- El modelo está pensado para conducción asistida; no debe usarse como único sistema de seguridad en vehículos sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/BEVDet
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/bevdet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio `qai-hub-models` (BEVDet): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/bevdet
- Implementación original de BEVDet: https://github.com/HuangJunJie2017/BEVDet/
- Paper BEVDet: https://arxiv.org/abs/2112.11790
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/bevdet/releases/v0.69.0/bevdet-onnx-float.zip
- Descarga ONNX mixed_with_float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/bevdet/releases/v0.69.0/bevdet-onnx-mixed_with_float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/bevdet/releases/v0.69.0/bevdet-qnn_dlc-float.zip
- Descarga QNN_DLC mixed_with_float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/bevdet/releases/v0.69.0/bevdet-qnn_dlc-mixed_with_float.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/bevdet/releases/v0.69.0/bevdet-tflite-float.zip
- Demo (imagen): https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/bevdet/web-assets/model_demo.png
