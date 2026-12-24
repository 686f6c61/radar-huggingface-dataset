# qualcomm/BEVFormer

## Resumen
BEVFormer es un modelo de percepción para conducción asistida que aprende una representación Bird's-Eye-View (BEV) del entorno a partir de seis cámaras, mediante transformers espacio-temporales. La implementación original procede de Fundamental Vision y este repositorio de Qualcomm contiene los artefactos preexportados y optimizados para ejecutarse en dispositivos Qualcomm (Snapdragon, Dragonwing y plataformas SA/QCS) a través de Qualcomm AI Hub Workbench.

Concretamente, el checkpoint incluido es la variante tiny (`bevformer_tiny_deformable_optimized_exp_86_epoch_24.pth`), con 27 millones de parámetros y un tamaño de fichero de 120 MB del que se infiere una precisión en coma flotante de 32 bits. Acepta un tensor de entrada de resolución 6 x 3 x 480 x 800 (seis cámaras, tres canales, 480 x 800 píxeles) y se distribuye en dos formatos: ONNX en precisión float y QNN_DLC en precisión float, ambos universales y compilados con QAIRT 2.51.

Su relevancia actual radica en el despliegue en el borde: el modelo no se ofrece como un modelo generativo de propósito general, sino como un componente de percepción listo para la NPU de SoC Qualcomm, con latencias de inferencia medidas entre 628,7 ms y 2011,958 ms según chipset y runtime, y con huellas de memoria máxima que oscilan entre 0 MB y 974 MB. La licencia del repositorio es Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer espacio-temporal con representación Bird's-Eye-View (BEV), variante tiny basada en deformable attention |
| Parametros totales | 27 millones (27M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión, no lingüístico; entrada fija de 6 x 3 x 480 x 800) |
| Tipos de cuantizacion | Inferencia en precisión float (ONNX y QNN_DLC); no se documentan cuantizaciones int8/int16 en la información disponible |
| Idiomas soportados | No disponible (modelo de percepción visual, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 (la implementación original de BEVFormer en GitHub tiene su propia licencia) |
| Formato de pesos | ONNX y QNN_DLC (artefactos preexportados optimizados para Qualcomm); checkpoint original .pth (`bevformer_tiny_deformable_optimized_exp_86_epoch_24.pth`) |

## Arquitectura y entrenamiento
BEVFormer construye una representación en vista de pájaro a partir de imágenes de múltiples cámaras mediante una arquitectura de transformer espacio-temporal: un codificador BEV combina un módulo de atención deformable espacial (que consulta cada posición BEV a través de múltiples cámaras) con un módulo de atención temporal que propaga información entre fotogramas consecutivos. Este diseño permite fusionar vistas de cámara y dependencias temporales en un único espacio BEV sin necesidad de estimación explícita de profundidad.

El checkpoint empleado es la variante `tiny`, con 27M parámetros, nombrada `bevformer_tiny_deformable_optimized_exp_86_epoch_24.pth`, lo que indica un entrenamiento de 24 épocas en su nombre de fichero. No se documenta en el material disponible el número exacto de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni si se aplicaron técnicas adicionales como decodificación especulativa o atención lineal. El texto de la model card describe el modelo como "SOTA model of interest to the Auto BU", sin aportar más detalles del proceso de entrenamiento.

La optimización realizada por Qualcomm no modifica la arquitectura semántica: se ofrecen los artefactos compilados y perfiles medidos en NPU (unidad de cómputo primaria reportada en todas las filas de rendimiento) para distintos SoC.

## Capacidades
- Percepción visual multi-cámara para conducción asistida: procesa seis cámaras simultáneamente en resolución 480 x 800 y genera una representación BEV.
- Codificación espacio-temporal: integra información de fotogramas consecutivos gracias al módulo de atención temporal.
- Detección y comprensión del entorno en vista de pájaro (BEV) para tareas de conducción.
- Ejecución en dispositivos Qualcomm: los artefactos ONNX y QNN_DLC se ejecutan en NPU y están diseñados para chipsets Snapdragon, Dragonwing y plataformas SA/QCS.
- Exportación configurable: la librería `qai-hub-models` permite exportar con pesos personalizados (por ejemplo, checkpoints afinados), formas de entrada personalizadas y configuraciones de dispositivo y runtime.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, agentes, capacidades multilingües ni vision-language: es un modelo de visión puro.

## Casos de uso
- Percepción de entorno en ADAS embebido: el modelo se ejecuta en la NPU del SoC a ~0,7-2 s por inferencia según chipset y runtime, lo que permite integrarlo como módulo de percepción de bajo consumo en plataformas automotrices sin GPU dedicada.
- Sistemas de conducción asistida sobre Snapdragon Ride o Dragonwing: la disponibilidad de artefactos QNN_DLC y perfiles por chipset (8950P, 8295P, IQ-8275, IQ-9075, entre otros) facilita la integración en plataformas de automoción Qualcomm.
- Investigación y prototipado de BEV con atención deformable: el checkpoint tiny de 27M parámetros (120 MB) sirve como punto de partida ligero para experimentos de representación BEV y fusión multi-cámara sin requerir hardware de gran VRAM.
- Despliegue en dispositivos de borde no automotrices: el modelo puede ejecutarse en Snapdragon 8 Gen 1, 8 Elite y X Elite con latencias medidas de 919-1869 ms, útil para robótica o prototipos con cámara múltiple.
- Validación de pipelines de compilación a NPU: los artefactos permiten medir el comportamiento real de compilación QAIRT 2.51 y ONNX Runtime 1.30.0 en diferentes SoC antes de llevar un pipeline de percepción a producción.
- Benchmarking de trade-offs entre runtime ONNX y QNN_DLC: el repositorio ofrece datos comparativos (por ejemplo, Snapdragon 8 Elite Gen 6 Mobile: 715,2 ms en ONNX frente a 676,5 ms en QNN_DLC; 8 Gen 1: 1796,2 ms en ambos) que permiten elegir el runtime según latencia, memoria y disponibilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precisión (por ejemplo mAP en nuScenes) en la información disponible. Sí existen métricas de inferencia en NPU por chipset y runtime:

| Modelo | Runtime | Precision | Chipset | Inference time (ms) | Memoria pico (MB) |
|---|---|---|---|---|---|
| BEVFormer | ONNX | float | Snapdragon 8 Elite Gen 6 Mobile | 715,226 | 27 - 731 |
| BEVFormer | QNN_DLC | float | Snapdragon 8 Elite Gen 6 Mobile | 676,5 | 0 - 744 |
| BEVFormer | QNN_DLC | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 628,707 | 0 - 737 |
| BEVFormer | ONNX | float | Snapdragon 8 Elite For Galaxy Mobile | 919,43 | 1 - 729 |
| BEVFormer | QNN_DLC | float | Snapdragon 8 Elite For Galaxy Mobile | 953,35 | 0 - 733 |
| BEVFormer | QNN_DLC | float | Snapdragon X Elite | 1724,149 | 0 - 0 |
| BEVFormer | ONNX | float | Snapdragon 8 Gen 1 Mobile | 1796,183 | 32 - 974 |
| BEVFormer | QNN_DLC | float | Qualcomm SA8295P | 1821,866 | 1 - 684 |
| BEVFormer | QNN_DLC | float | Qualcomm SA8650P | 2011,958 | 26 - 863 |

Todas las mediciones listadas indican NPU como unidad de cómputo primaria.

## Requisitos de hardware
- VRAM estimada: no disponible como VRAM de GPU; en su lugar se publican rangos de memoria pico en el dispositivo, desde 0 MB hasta 974 MB según chipset y runtime (por ejemplo, 32-974 MB en Snapdragon 8 Gen 1 Mobile con ONNX y 1-925 MB con QNN_DLC).
- GPU recomendadas: no se especifican GPU convencionales; el despliegue objetivo es la NPU de SoC Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS8450, QCS8550, Q-8750, SA8255P, SA8295P y SA8650P).
- Con encaje en GPU de consumo: no se documenta; el modelo está compilado para NPU mediante QAIRT 2.51, no para CUDA.
- Opciones de despliegue: Qualcomm AI Hub Workbench; librería `qai-hub-models` (v0.70.0) para compilar y exportar; runtime ONNX 1.30.0; runtime QNN_DLC con QAIRT 2.51.
- Latencia y throughput estimados: inferencias entre 628,707 ms (Snapdragon 8 Elite Extreme Gen 6 Mobile, QNN_DLC) y 2011,958 ms (SA8255P y SA8650P, QNN_DLC). No se publica throughput.

## Comparativa con modelos similares
No se dispone en la información proporcionada de datos de precisión ni de benchmarks comparativos frente a otras variantes de BEVFormer (base, small, large) ni frente a modelos de percepción BEV alternativos, por lo que la comparativa cuantitativa no está disponible.

| Aspecto | BEVFormer (Qualcomm, tiny) | BEVFormer base (implementación original) | Otras variantes |
|---|---|---|---|
| Parámetros | 27M | No disponible en la información proporcionada | No disponible |
| Contexto / entrada | 6 x 3 x 480 x 800 | No disponible en la información proporcionada | No disponible |
| Licencia | Apache 2.0 (implementación original con su propia licencia) | Licencia en el repositorio de Fundamental Vision | No disponible |
| Disponibilidad | Pesos ONNX y QNN_DLC preexportados en Hugging Face y Qualcomm AI Hub | Código en GitHub | No disponible |
| Rendimiento de precisión | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un modelo puro de percepción visual: no genera texto, no razona en lenguaje natural, no ofrece tool calling ni capacidades de agente. No debe evaluarse con expectativas de un LLM.
- La model card advierte de que el modelo no normaliza internamente: las imágenes deben preprocesarse con media y desviación estándar de ImageNet antes de la inferencia.
- La entrada tiene forma fija (6 x 3 x 480 x 800) por defecto; alterarla exige exportar con configuraciones personalizadas mediante `qai-hub-models`.
- No se publican métricas de precisión (mAP, NDS u otras) en el material disponible: la calidad de la representación BEV no puede verificarse a partir de este repositorio.
- Las latencias en NPU (0,6-2 s por inferencia) son altas para control de bucle cerrado en tiempo real en automoción; deben evaluarse en el contexto del pipeline completo, no solo de este módulo.
- No se documentan sesgos específicos, pero al ser un modelo de visión entrenado con datos de conducción, puede heredar sesgos de la distribución de datos de entrenamiento original.
- Riesgo de alucinación: no aplica en el sentido lingüístico; en visión, aplican fallos de detección y de representación en condiciones fuera de distribución (clima adverso, iluminación extrema, obstrucciones).
- Restricciones de licencia: el repositorio indica Apache 2.0, pero el license text de la implementación original de BEVFormer se remite a un enlace externo que debe revisarse antes del uso comercial. No se da una declaración explícita sobre uso comercial en la información disponible.
- Los artefactos están ligados a QAIRT 2.51 y ONNX Runtime 1.30.0; versiones distintas de SDK pueden requerir recompilación.

## Enlaces
- Hugging Face: https://huggingface.co/qualcomm/BEVFormer
- Qualcomm AI Hub, modelo BEVFormer: https://aihub.qualcomm.com/models/bevformer
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Librería Qualcomm AI Hub Models (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/bevformer
- Implementación original de BEVFormer: https://github.com/fundamentalvision/BEVFormer/
- Licencia de la implementación original: https://github.com/fundamentalvision/BEVFormer/blob/master/LICENSE
- Paper: https://arxiv.org/abs/2203.17270
- Descarga ONNX (float): https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/bevformer/releases/v0.70.0/bevformer-onnx-float.zip
- Descarga QNN_DLC (float): https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/bevformer/releases/v0.70.0/bevformer-qnn_dlc-float.zip
- Imagen de demostración: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/bevformer/web-assets/model_demo.png
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Wikipedia (Qualcomm): https://en.wikipedia.org/wiki/Qualcomm
