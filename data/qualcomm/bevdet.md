# qualcomm/BEVDet

## Resumen

BEVDet es un modelo de visión por computador para conducción autónoma que genera una representación en vista de pájaro (bird's eye view, BEV) a partir de las imágenes de las cámaras montadas en un vehículo. El modelo original fue desarrollado por investigadores independientes (repositorio HuangJunJie2017/BEVDet) y esta ficha corresponde a la versión optimizada y exportada por Qualcomm para ejecutarse en dispositivos con sus chips (Snapdragon, Dragonwing y QCS), dentro del catálogo Qualcomm AI Hub Models.

La relevancia de esta variante no está en la arquitectura en sí, sino en la cadena de despliegue: Qualcomm proporciona pesos pre-exportados en ONNX, QNN_DLC y TFLITE, compilados y perfilados con Qualcomm AI Hub Workbench para ejecutarse en la NPU de sus plataformas. El checkpoint base es bevdet-r50, con 44 millones de parámetros y un tamaño de 171 MB, y procesa una entrada de 6 cámaras a resolución 256x704 (tensor 1x6x3x256x704).

Se trata, por tanto, de un modelo de percepción 3D para automoción orientado a dispositivos *edge*, no de un modelo de lenguaje: no genera texto ni tiene ventana de contexto en el sentido habitual de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para percepción BEV (BEVDet, backbone ResNet-50 según checkpoint `bevdet-r50.pth`) |
| Parametros totales | 44 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 1 x 6 x 3 x 256 x 704) |
| Tipos de cuantizacion | float y mixed_with_float (exportaciones ONNX, QNN_DLC y TFLITE) |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint original), ONNX, QNN_DLC, TFLITE |
| Tamano del modelo | 171 MB (checkpoint); repositorio de 1,4 GB |
| Caso de uso declarado | `Model_use_case.driver_assistance` |
| Runtime / SDK | QAIRT 2.51, ONNX Runtime 1.28.0 / 1.30.0 |
| Unidad de cómputo principal | NPU (Qualcomm Hexagon) |

## Arquitectura y entrenamiento

BEVDet es un modelo de percepción para conducción autónoma que transforma características extraídas de múltiples cámaras en un espacio BEV (vista de pájaro) mediante un módulo de *view transformation*. La variante publicada aquí usa un backbone ResNet-50 (`bevdet-r50.pth`) con 44 M de parámetros y acepta un lote de 6 cámaras con imágenes de 256x704 píxeles. El modelo original se describe en el paper arXiv:2112.11790 ("BEVDet: High-Performance Multi-Camera 3D Object Detection in Bird-Eye-View").

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento (presumiblemente nuScenes en el trabajo original, pero no se confirma aquí), el número de tokens o épocas, ni si hubo etapas de ajuste fino específicas. La aportación de esta versión de Qualcomm es de despliegue: exportación a ONNX, QNN_DLC y TFLITE, compilación con QAIRT 2.51 y perfilado en NPU de distintas plataformas Snapdragon y Dragonwing, con precisión float y mixed_with_float.

## Capacidades

- Generación de representación BEV a partir de 6 cámaras simultáneas (entrada 1x6x3x256x704).
- Percepción 3D para asistencia a la conducción (detección de objetos en el entorno del vehículo en el espacio BEV).
- Ejecución en NPU de chips Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275, IQ-9075, QCS8550, QCS8450, Q-8750, entre otros).
- Exportación con configuraciones personalizadas (pesos ajustados, formas de entrada propias, dispositivo y runtime objetivo) mediante la librería `qai_hub_models`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Asistencia a la conducción en vehículos: el modelo transforma las imágenes de 6 cámaras en una representación BEV que alimenta módulos de detección de obstáculos y planificación de trayectoria, con latencias de 2,5 a 26 ms según chipset y precisión.
- Sistemas ADAS embarcados en plataformas Snapdragon Ride/Dragonwing: al estar compilado para NPU con QNN_DLC, se integra en SoC automotrices sin necesidad de GPU dedicada.
- Prototipado rápido de percepción 3D: los assets ONNX float y mixed_with_float permiten validar pipelines BEV en PC antes de portar a dispositivo.
- Robots móviles y vehículos industriales (AGV/AMR) con cámaras múltiples: la entrada de 6 vistas y la salida BEV son directamente aplicables a navegación en almacenes.
- Investigación en percepción BEV: el checkpoint ResNet-50 de 44 M sirve como línea base reproducible para comparar técnicas de *view transformation*.
- Evaluación de rendimiento en NPU: la tabla de prestaciones por chipset permite seleccionar hardware (por ejemplo, Snapdragon 8 Elite Extreme Gen 6 con 2,486 ms en mixed_with_float frente a QCS8450 con 22,424 ms en float) para cumplir presupuestos de tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, NDS, etc.) en la información disponible. Sí se incluyen métricas de inferencia por dispositivo (tiempo en ms y memoria pico en MB) para el módulo decoder:

| Runtime | Precisión | Chipset | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 4,426 | 3 - 147 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 5,121 | 3 - 149 | NPU |
| ONNX | float | Snapdragon X Elite | 11,946 | 34 - 34 | NPU |
| ONNX | float | QCS8450 | 22,424 | 0 - 166 | NPU |
| ONNX | mixed_with_float | Snapdragon 8 Elite Extreme Gen 6 | 2,486 | 4 - 156 | NPU |
| ONNX | mixed_with_float | Snapdragon 8 Elite Gen 5 For Galaxy | 2,853 | 4 - 157 | NPU |
| ONNX | mixed_with_float | Snapdragon X Elite | 6,207 | 16 - 16 | NPU |
| QNN_DLC | float | Snapdragon 8 Elite Gen 5 For Galaxy | 5,109 | 0 - 144 | NPU |

La cuantización mixed_with_float reduce el tiempo de inferencia aproximadamente a la mitad respecto a float en los chipsets comparados (por ejemplo, 2,486 ms frente a 4,426 ms en Snapdragon 8 Elite Extreme Gen 6).

## Requisitos de hardware

- VRAM/memoria: el checkpoint pesa 171 MB; la memoria pico medida en NPU oscila entre 0 y 166 MB según chipset y precisión.
- GPU recomendadas: no aplica como requisito; el objetivo son NPU Qualcomm. Para ejecución en PC con ONNX Runtime puede usarse CPU o GPU genérica, sin datos de rendimiento publicados.
- Cabe en dispositivos móviles y embebidos: Snapdragon 8 Elite, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275/IQ-9075/IQ-X7181/Q-8750, QCS8550 y QCS8450.
- Opciones de despliegue: ONNX Runtime (1.28.0/1.30.0), Qualcomm QAIRT 2.51 con QNN_DLC, TFLITE, y la librería `qai_hub_models` para exportación personalizada.
- Latencia: 2,486 a 25,892 ms para el decoder según chipset, runtime y precisión (ver tabla anterior). No se dispone de throughput para el modelo completo (backbone + view transformer + decoder).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos BEV (como BEVFormer, Lift-Splat-Shoot o BEVDepth) para establecer una comparativa cuantitativa fiable. A nivel cualitativo:

| Aspecto | BEVDet (Qualcomm) | Alternativas BEV (p. ej. BEVFormer) |
|---|---|---|
| Parámetros | 44 M (ResNet-50) | No disponible |
| Entrada | 6 cámaras, 256x704 | No disponible |
| Formatos de despliegue | ONNX, QNN_DLC, TFLITE optimizados para NPU Qualcomm | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Perfilado en dispositivo | Sí, tabla por chipset Qualcomm | No disponible |

## Limitaciones y advertencias

- Modelo de visión especializado: no es un LLM ni un modelo multimodal generativo; no admite prompts, texto ni conversación.
- No se han publicado métricas de precisión (mAP/NDS) en esta ficha; no debe asumirse calidad de detección sin evaluarla en el dataset objetivo.
- Los datos de rendimiento corresponden únicamente al módulo decoder; el coste del backbone y del *view transformer* no está desglosado.
- La optimización está orientada a NPU Qualcomm; el rendimiento en GPU o CPU genéricas no está documentado.
- Riesgo de sesgo y alucinación propio de modelos de percepción: depende del dataset de entrenamiento original (no detallado aquí) y de las condiciones de iluminación y climatología.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original de BEVDet y de los datasets empleados en su entrenamiento.
- El repositorio tiene pocas descargas (9) y likes (2); es un artefacto de despliegue, no un modelo ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/BEVDet
- Qualcomm AI Hub (modelo BEVDet): https://aihub.qualcomm.com/models/bevdet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio `ai-hub-models` (BEVDet): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/bevdet
- Implementación original de BEVDet: https://github.com/HuangJunJie2017/BEVDet/
- Paper: https://arxiv.org/abs/2112.11790
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
