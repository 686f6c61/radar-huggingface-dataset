# qualcomm/WAFT-Stereo

## Resumen

WAFT-Stereo es un modelo de estimación de disparidad (depth via estéreo) que calcula, píxel a píxel, el desplazamiento horizontal entre un par de imágenes estéreo rectificadas. Lo desarrolla Princeton Vision & Learning Lab en su implementación original y Qualcomm lo redistribuye empaquetado y optimizado para sus chipsets (NPU de Snapdragon y Dragonwing), con assets pre-exportados en ONNX y QNN_DLC. La innovación clave es que sustituye el voluminoso coste volumétrico 4D por un refinamiento iterativo basado en warping, lo que reduce memoria y cómputo.

El repositorio de Hugging Face no contiene pesos genéricos listos para usar en un servidor GPU, sino binarios compilados con Qualcomm AI Hub Workbench para ejecutarse en dispositivos móviles y de borde con NPU Qualcomm. El checkpoint de origen es WAFT-Stereo SynLarge DAv2S-4 (DAv2S-4.pth), con resolución de entrada fija de 240x320 y salida de mapa de disparidad.

Es relevante para robótica, visión por computador en Android y sistemas embebidos que necesitan profundidad estéreo de baja latencia (entre 4,7 ms y 36,7 ms por inferencia según el chipset) sin depender de GPU de escritorio. Licencia BSD-3-Clause, permisiva para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red estéreo con refinamiento iterativo basado en warping (sin coste volumétrico 4D); encoder DAv2S-4 |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija de 240x320) |
| Tipos de cuantización | float y mixed_with_float (assets QNN_DLC); float en ONNX |
| Idiomas soportados | No aplicable (modelo de visión sin componentes de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX y QNN_DLC (compilados para QAIRT 2.51); checkpoint original .pth en PyTorch |

Tamaños reportados por el autor:

| Variante | float | mixed_with_float |
|---|---|---|
| classification | 98,2 MB | 27,6 MB |
| encoder | 177 MB | 53,7 MB |
| regression | 262 MB | 262 MB |

## Arquitectura y entrenamiento

WAFT-Stereo (Warping-based Accurate Feature-based stereo) estima disparidad mediante un esquema iterativo de refinamiento por warping en lugar de construir un volumen de coste 4D, que es la aproximación dominante en redes estéreo clásicas (como PSMNet o RAFT-Stereo). Esto reduce el consumo de memoria y permite ejecutar la inferencia en aceleradores de bajo consumo. El modelo combina un extractor de características (encoder DAv2S-4, derivado de Depth Anything V2 Small) con un módulo de refinamiento iterativo que actualiza progresivamente el mapa de disparidad a partir de un par estéreo rectificado.

El checkpoint distribuido corresponde a la variante SynLarge entrenada sobre datos sintéticos a gran escala, según indica la model card. No se especifican en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (no tendría sentido en un modelo de visión densa, pero no se confirma). Tampoco se detallan técnicas de decodificación especulativa ni attention linear.

La redistribución de Qualcomm divide el pipeline en tres submodelos (classification, encoder y regression) para optimizar el despliegue en NPU, con perfiles de tamaño y latencia distintos según el objetivo.

## Capacidades

- Estimación densa de disparidad por píxel a partir de un par de imágenes RGB estéreo rectificadas.
- Generación de mapas de profundidad (disparidad) a resolución de entrada 240x320.
- Diseñado para ejecución en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Elite, X Elite, Dragonwing IQ-8275, QCS8550, QCS8450, entre otros).
- Exportable a configuraciones personalizadas mediante la librería Qualcomm AI Hub Models (pesos ajustados, formas de entrada propias, selección de runtime).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- Sin modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Robótica de borde: sistemas embarcados que necesitan profundidad estéreo a baja latencia (por debajo de 30 ms en Snapdragon 8 Gen 1 y bajo 10 ms en 8 Elite Gen 5) para evitación de obstáculos y navegación en interior.
- Visión en Android: aplicaciones de cámara de móvil que requieren mapas de disparidad para efectos de bokeh, medición de distancias o reconstrucción 3D ligera usando la NPU.
- Drones y UAV: estimación de profundidad en plataformas con cómputo restringido (Dragonwing IQ-8275 o QCS8550) para planificación de trayectorias y aterrizaje seguro.
- Automatización industrial: cámaras estéreo en cadenas de producción para inspección dimensional y medición de distancias entre componentes, desplegable en SoC Qualcomm con NPU.
- Realidad aumentada y mixta: fusión de la disparidad estéreo con sensores IMU para seguimiento de posición en dispositivos de bajo consumo.
- Prototipado en escritorio y validación: uso de los assets ONNX en un equipo con GPU para probar el pipeline antes de portar la inferencia a dispositivo Qualcomm.
- Vehículos y sistemas AMR: percepción estéreo para detección de obstáculos en robots móviles autónomos que operan con QCS8450 o chipsets Dragonwing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (tipo MMLU, HumanEval, GSM8K o datasets estéreo estándar como Middlebury o KITTI) en la información disponible. La model card sí incluye una tabla de rendimiento de inferencia por chipset:

| Variante | Runtime | Precisión | Chipset | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|---|
| classification | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 5,678 | 0–260 | NPU |
| classification | ONNX | float | Snapdragon 8 Elite For Galaxy | 8,237 | 0–255 | NPU |
| classification | ONNX | float | Snapdragon X2 Elite | 6,152 | 7–7 | NPU |
| classification | ONNX | float | Snapdragon X Elite | 14,742 | 46–46 | NPU |
| classification | ONNX | float | Snapdragon 8 Gen 1 | 26,504 | 3–341 | NPU |
| classification | ONNX | float | Dragonwing IQ-8275 | 17,458 | 4–15 | NPU |
| classification | ONNX | float | Dragonwing QCS8550 (Proxy) | 14,239 | 0–50 | NPU |
| classification | ONNX | float | QCS8450 | 26,504 | 3–341 | NPU |
| classification | ONNX | float | Dragonwing IQ-9075 | 17,778 | 4–14 | NPU |
| classification | ONNX | float | Dragonwing IQ-X7181 | 14,742 | 46–46 | NPU |
| classification | ONNX | float | Dragonwing Q-8750 | 8,237 | 0–255 | NPU |
| classification | ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 4,728 | 7–263 | NPU |
| classification | ONNX | float | Snapdragon 8 Elite Gen 6 | 7,341 | 2–246 | NPU |
| encoder | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 9,774 | 24–345 | NPU |
| encoder | ONNX | float | Snapdragon 8 Elite For Galaxy | 13,703 | 24–340 | NPU |
| encoder | ONNX | float | Snapdragon X2 Elite | 10,643 | 34–34 | NPU |
| encoder | ONNX | float | Snapdragon X Elite | 24,354 | 53–53 | NPU |
| encoder | ONNX | float | Snapdragon 8 Gen 1 | 36,697 | 2–411 | NPU |
| encoder | ONNX | float | Dragonwing IQ-8275 | 27,692 | 22–28 | NPU |
| encoder | ONNX | float | Dragonwing QCS8550 (Proxy) | 23,728 | 0–58 | NPU |
| encoder | ONNX | float | QCS8450 | 36,697 | 2–411 | NPU |
| encoder | ONNX | float | Dragonwing IQ-9075 | 28,94 | 25–30 | NPU |
| encoder | ONNX | float | Dragonwing IQ-X7181 | 24,354 | 53–53 | NPU |
| encoder | ONNX | float | Dragonwing Q-8750 | 13,703 | 24–340 | NPU |
| encoder | ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 7,762 | 7–325 | NPU |
| encoder | ONNX | float | Snapdragon 8 Elite Gen 6 | 11,701 | 6–311 | NPU |
| regression | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 23,208 | 11–441 | NPU |

## Requisitos de hardware

- VRAM / memoria: no requiere GPU de escritorio en producción. Los assets se ejecutan en NPU Qualcomm con memoria pico entre 7 MB y 441 MB según variante y chipset. En la variante de mayor tamaño (regression, float, 262 MB) el pico alcanza 441 MB en Snapdragon 8 Elite Gen 5.
- GPU recomendadas: no aplica para el despliegue objetivo; para validación en escritorio, los assets ONNX float pueden ejecutarse en cualquier GPU con ONNX Runtime 1.30.0, sin cifras publicadas por Qualcomm.
- Cabe en consumer GPU: sí, en cualquier GPU actual si se usa como modelo de visión de 98–262 MB a resolución 240x320; no se han publicado tiempos fuera de NPU Qualcomm.
- Opciones de despliegue: ONNX Runtime 1.30.0 sobre QAIRT 2.51 y QNN_DLC sobre chipsets Qualcomm; exportación personalizada con la librería `qualcomm/ai-hub-models` (v0.70.0) y compilación en Qualcomm AI Hub Workbench.
- Latencia y throughput estimados: según la tabla anterior, entre 4,728 ms y 36,697 ms por inferencia individual según variante y chipset. No se ha publicado throughput en lote ni latencias en GPU.
- Idiomas del SDK: QAIRT 2.51 para QNN_DLC; ONNX Runtime 1.30.0 para ONNX.

## Comparativa con modelos similares

No hay una comparativa publicada en la información disponible. Como referencia estructural, otros estimadores estéreo basados en warping iterativo (RAFT-Stereo, IGEV-Stereo) comparten el enfoque sin volumen de coste 4D, pero no se han facilitado cifras comparativas y no se inventan.

| Modelo | Tipo | Licencia | Plataforma de despliegue | Datos comparativos |
|---|---|---|---|---|
| WAFT-Stereo (Qualcomm) | Estéreo con refinamiento por warping | BSD-3-Clause | NPU Qualcomm (ONNX, QNN_DLC) | Ver tabla de rendimiento arriba |
| RAFT-Stereo | Estéreo iterativo con correlación | No disponible en esta ficha | GPU | No disponible |
| IGEV-Stereo | Estéreo con geometría iterativa | No disponible en esta ficha | GPU | No disponible |

## Limitaciones y advertencias

- Entrada restringida: imágenes rectificadas a 240x320; cualquier uso con otra resolución exige re-exportar el modelo con formas personalizadas.
- Requiere un par estéreo correctamente calibrado y rectificado; los errores de calibración degradan directamente la disparidad estimada.
- No es un modelo de lenguaje: no gestiona contexto, instrucciones, herramientas ni razonamiento multi-paso.
- Los assets distribuidos en Hugging Face están compilados para QAIRT 2.51 y chipsets Qualcomm; fuera de esa plataforma habrá que recurrir al checkpoint original o re-exportar para otro runtime.
- No se han publicado métricas de precisión (EPE, D1, errores de disparidad) en datasets estándar, por lo que no se puede cuantificar la calidad del modelo solo con esta ficha.
- La variante `regression` en float pesa 262 MB, sensiblemente por encima de `classification` (98,2 MB) y `encoder` (177 MB), y en `mixed_with_float` no se reporta reducción de tamaño (sigue en 262 MB).
- Licencia BSD-3-Clause: obliga a conservar el aviso de copyright y la cláusula de no respaldo; permite uso comercial con esas condiciones.
- Los datos de rendimiento proceden de Qualcomm AI Hub Workbench y corresponden a perfiles específicos de dispositivo; pueden no reproducirse exactamente en otras configuraciones.
- No se incluyen cifras de sesgo, dado que se trata de una red de visión geométrica sin corpus textual ni generativo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/WAFT-Stereo
- Repositorio original (Princeton VL): https://github.com/princeton-vl/WAFT-Stereo
- Qualcomm AI Hub Models (waft_stereo, v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/waft_stereo
- Qualcomm AI Hub Models (repositorio general): https://github.com/qualcomm/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Ficha en Qualcomm AI Hub: https://aihub.qualcomm.com/models/waft_stereo
- Asset ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/waft_stereo/releases/v0.70.0/waft_stereo-onnx-float.zip
- Asset QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/waft_stereo/releases/v0.70.0/waft_stereo-qnn_dlc-float.zip
- Asset QNN_DLC mixed_with_float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/waft_stereo/releases/v0.70.0/waft_stereo-qnn_dlc-mixed_with_float.zip
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Página institucional de Qualcomm: https://www.qualcomm.com/
- arXiv referenciado en los tags: 2603.24836 (no se ha facilitado enlace directo; búsqueda por identificador en arxiv.org)
