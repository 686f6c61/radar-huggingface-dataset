# qualcomm/First-Order-Motion-Model

## Resumen

First-Order-Motion-Model (FOMM) es un modelo de generación de vídeo a partir de una imagen (image-to-video) desarrollado originalmente por Aliaksandr Siarohin y publicado en el paper arXiv:2003.00196. Esta ficha corresponde a la versión redistribuida por Qualcomm dentro de su catálogo Qualcomm AI Hub Models, con pesos preexportados y optimizados para ejecutarse en dispositivos con chipsets Snapdragon y Dragonwing mediante NPU.

El modelo anima una imagen estática replicando los movimientos extraídos de un vídeo de referencia. Para ello emplea un detector que estima campos de movimiento de primer orden (keypoints y transformaciones afines) y un generador que sintetiza el fotograma animado a partir de la imagen fuente y dichos campos. La resolución de trabajo es 256x256 y el checkpoint utilizado es `vox-256`.

Su relevancia actual reside en que Qualcomm ofrece artefactos listos para producción (ONNX y TFLite en precisión float) con tiempos de inferencia medidos en NPU de milisegundos, lo que permite animación facial en tiempo real en dispositivos móviles y de borde sin depender de la nube. El repositorio ocupa 2,7 GB e incluye los binarios exportados, no solo los pesos en bruto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector de movimiento de primer orden + generador de imagen (implementación FOMM de Siarohin et al.) |
| Parámetros totales | No disponible (tamaño en disco: detector 54,2 MB float; generador 174 MB float) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | float (ONNX y TFLite); no se listan variantes int8/int16 en la información disponible |
| Idiomas soportados | No aplica (modelo de imagen/vídeo) |
| Licencia | MIT |
| Formato de pesos | PyTorch (repo), ONNX float, TFLite float |
| Resolución de entrada | 256x256 |
| Checkpoint | vox-256 |
| Runtime objetivo | QAIRT 2.51, ONNX Runtime 1.30.0, TFLite |

## Arquitectura y entrenamiento

FOMM sigue un esquema de dos etapas. El detector recibe la imagen fuente y un fotograma del vídeo de conducción y estima un conjunto de keypoints junto con transformaciones afines locales (aproximación de primer orden del movimiento). El generador, basado en una red de densificación de movimiento y un módulo de renderizado, warpea la imagen fuente según esos campos y sintetiza el fotograma resultante. Esta separación permite transferir movimiento de un vídeo a una imagen sin necesidad de un modelo generativo de difusión.

El checkpoint `vox-256` procede del entrenamiento original de FOMM sobre el dataset VoxCeleb (vídeos de caras parlantes) a resolución 256x256. No se dispone en la información proporcionada del número exacto de tokens, horas de vídeo, composición completa del dataset ni de si se aplicaron etapas de refinamiento adicionales. La innovación técnica principal del modelo original es el uso de transformaciones de primer orden para modelar movimiento, lo que reduce el coste computacional frente a enfoques basados en flujo óptico denso y facilita el despliegue en NPU.

## Capacidades

- Generación de vídeo a partir de una imagen estática (image-to-video) replicando el movimiento de un vídeo de referencia.
- Transferencia de movimiento facial: animación de retratos a partir de vídeos de conducción.
- Estimación de keypoints y campos de movimiento de primer orden mediante el módulo detector.
- Renderizado de fotogramas animados a 256x256 mediante el módulo generador.
- Ejecución en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, Dragonwing IQ-8275, QCS8550, SA8775P, entre otros).
- Exportación a ONNX y TFLite en precisión float.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modo thinking, al no ser un modelo de lenguaje.

## Casos de uso

- Animación de retratos en aplicaciones móviles: el generador tarda entre 10,8 ms y 36 ms por fotograma en NPU según el chipset, lo que permite animar una foto de perfil con la expresión de un vídeo de referencia en tiempo real en un teléfono Snapdragon 8 Gen 3 o superior.
- Avatares para videollamadas y asistentes virtuales: el detector (2,4-7,4 ms en NPU) extrae el movimiento de la cara del usuario y el generador lo aplica a un avatar fijo, con un coste de memoria pico de 180-201 MB.
- Creación de contenido para redes sociales: animar fotos estáticas con clips cortos de baile o gestos para generar vídeos de 256x256 que luego se reescalan en postproducción.
- Pruebas de concepto de generación de vídeo en el borde: validar pipelines de image-to-video sin GPU ni conexión a la nube usando los artefactos ONNX/TFLite y Qualcomm AI Hub Workbench.
- Integración en aplicaciones Android: el tag `android` y los binarios TFLite permiten incrustar el modelo en apps nativas mediante el SDK de Qualcomm para NPU.
- Investigación en transferencia de movimiento: usar el checkpoint `vox-256` como línea base reproducible (licencia MIT) para comparar métodos de animación facial.
- Personalización con pesos propios: la librería `ai-hub-models` permite reexportar con checkpoints ajustados y formas de entrada personalizadas para dominios distintos de caras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, L1, etc.) en la información disponible. Sí se proporcionan métricas de latencia y memoria por dispositivo:

| Modelo | Runtime | Chipset | Tiempo inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| detector | ONNX float | Snapdragon 8 Elite Gen 5 For Galaxy | 2,782 | 0-27 | NPU |
| detector | ONNX float | Snapdragon 8 Gen 3 | 3,345 | 0-36 | NPU |
| detector | ONNX float | Snapdragon 8 Gen 1 | 7,38 | 1-42 | NPU |
| detector | ONNX float | Snapdragon X Elite | 4,621 | 27-27 | NPU |
| detector | TFLITE float | Snapdragon 8 Elite Gen 5 For Galaxy | 2,728 | 0-26 | NPU |
| detector | TFLITE float | SA7255P | 20,053 | 1-15 | GPU |
| generator | ONNX float | Snapdragon 8 Elite Gen 5 For Galaxy | 10,782 | 16-184 | NPU |
| generator | ONNX float | Snapdragon 8 Gen 3 | 15,907 | 0-188 | NPU |
| generator | ONNX float | Snapdragon 8 Gen 1 | 36,045 | 17-201 | NPU |
| generator | ONNX float | Snapdragon X Elite | 22,303 | 90-90 | NPU |
| generator | ONNX float | Dragonwing IQ-8275 | 38,677 | 16-21 | NPU |
| generator | ONNX float | QCS8550 (proxy) | 21,526 | 18-20 | NPU |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: detector 54,2 MB y generador 174 MB en float; memoria pico medida en dispositivo entre 15 y 201 MB según chipset y runtime.
- GPU recomendadas: no aplica para el objetivo principal (NPU de Qualcomm). En el listado aparece SA7255P ejecutando el detector en GPU con 20,053 ms, sustancialmente más lento que en NPU.
- Cabe en hardware de consumo: sí, en móviles y portátiles con Snapdragon 8 Gen 1 o superior, Snapdragon X Elite/X2 Elite y plataformas Dragonwing; también en GPUs de consumo mediante exportación propia con la librería `ai-hub-models`.
- Opciones de despliegue: ONNX Runtime 1.30.0, TFLite, QAIRT 2.51, Qualcomm AI Hub Workbench y la librería `ai-hub-models` (v0.69.0) para exportación personalizada.
- Latencia y throughput: 2,4-7,4 ms por fotograma en el detector y 10,8-38,7 ms en el generador en NPU, lo que equivale a decenas de fotogramas por segundo en los chipsets más recientes (Snapdragon 8 Elite Gen 5 y X2 Elite).

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Licencia | Despliegue en borde | Notas |
|---|---|---|---|---|---|
| FOMM (Qualcomm AI Hub) | Image-to-video por keypoints | 256x256 | MIT | Sí (ONNX/TFLite, NPU Qualcomm) | Esta ficha |
| FOMM original (Siarohin) | Image-to-video por keypoints | 256x256 / 512x512 | MIT | Parcial (PyTorch) | Implementación de referencia en GitHub |
| LivePortrait | Animación facial por keypoints implícitos | Hasta 512x512 | MIT (según repo) | Parcial | No disponible en la información proporcionada |
| Thin-Plate Spline Motion Model | Image-to-video por TPS | 256x256 | MIT (según repo) | Parcial | No disponible en la información proporcionada |

Los datos de los modelos alternativos no provienen de la información proporcionada en esta búsqueda; se listan como referencia de categoría y deben verificarse en sus respectivos repositorios.

## Limitaciones y advertencias

- El modelo está entrenado sobre caras (VoxCeleb); su rendimiento en otros dominios (cuerpo completo, objetos, escenas) no está garantizado.
- Resolución fija de 256x256; para vídeo en alta definición se requiere reescalado posterior o reentrenamiento.
- Riesgo de artefactos y alucinación visual en oclusiones, poses extremas o movimientos fuera de la distribución de entrenamiento.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni tool calling.
- La licencia MIT permite uso comercial, pero el modelo original y los datasets de entrenamiento (VoxCeleb) pueden tener condiciones adicionales de uso; conviene revisar la licencia del dataset.
- Los binarios preexportados están optimizados para chipsets Qualcomm; en otras plataformas el rendimiento puede degradarse notablemente (véase el caso SA7255P en GPU).
- El repositorio incluye artefactos exportados (2,7 GB) y no necesariamente los pesos originales en formato PyTorch estándar.
- No se dispone de información sobre cuantizaciones int8/int16 en esta ficha; el despliegue en NPU se ha medido en float.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/First-Order-Motion-Model
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/fomm
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Librería ai-hub-models (v0.69.0): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/fomm
- Implementación original de FOMM: https://github.com/AliaksandrSiarohin/first-order-model/tree/master
- Paper arXiv:2003.00196: https://arxiv.org/abs/2003.00196
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/fomm/releases/v0.69.0/fomm-onnx-float.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/fomm/releases/v0.69.0/fomm-tflite-float.zip
