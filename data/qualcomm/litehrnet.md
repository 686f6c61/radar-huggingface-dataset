# qualcomm/LiteHRNet

## Resumen

LiteHRNet es un modelo de estimación de pose humana (keypoint detection) optimizado por Qualcomm para su despliegue en dispositivos con aceleración NPU de la familia Snapdragon y Dragonwing. Se trata de una implementación ligera de la familia HRNet, publicada originalmente en el artículo arXiv:2104.06403, que estima la posición y confianza de 17 articulaciones corporales a partir de una imagen de una sola persona recortada y redimensionada a una resolución de entrada de 256x192 píxeles.

El modelo es relevante porque demuestra que la estimación de pose de alta calidad puede ejecutarse en tiempo real en hardware móvil y embebido: con solo 1,11 millones de parámetros y un tamaño en coma flotante de 4,49 MB, alcanza latencias inferiores a 2 ms en los chipsets Snapdragon más recientes (8 Elite Gen 5, 8 Elite Extreme Gen 6) cuando se ejecuta sobre la NPU. Qualcomm distribuye pesos pre-exportados en formato ONNX, QNN_DLC y TFLITE, listos para integrarse en aplicaciones Android y en plataformas de cómputo en el borde.

La ficha describe un modelo de visión por computador, no un modelo de lenguaje: no genera texto ni mantiene conversaciones, sino que produce coordenadas y puntuaciones de confianza para 17 keypoints. Esta distinción es importante para evaluar su idoneidad en pipelines de visión artificial, análisis deportivo, realidad aumentada o interfaces gestuales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LiteHRNet (variante ligera de High-Resolution Network, HRNet) |
| Parámetros totales | 1,11 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 256x192 píxeles) |
| Tipos de cuantización | float (los assets publicados son de precisión float; no se documentan variantes cuantizadas en la información disponible) |
| Idiomas soportados | no aplica (modelo de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (pre-exportados); PyTorch para exportación personalizada |

## Arquitectura y entrenamiento

LiteHRNet es una variante compacta de HRNet que mantiene representaciones de alta resolución a lo largo de toda la red mediante ramas paralelas conectadas por fusiones repetidas, en lugar de recurrir a un encoder-decoder con downsampleo agresivo. Esta elección preserva la precisión espacial de los keypoints, algo crítico en estimación de pose. La versión distribuida por Qualcomm corresponde a la implementación del repositorio oficial HRNet/Lite-HRNet y está pensada para ejecutarse sobre la NPU de chipsets Snapdragon y Dragonwing mediante el runtime QAIRT.

La información disponible no detalla el número de tokens de entrenamiento ni la composición exacta del dataset (habitualmente COCO en este tipo de modelos), ni si se aplicaron técnicas de refinamiento posteriores. El modelo espera una imagen de una sola persona pre-recortada y redimensionada a 256x192; no incluye el detector de personas, que debe aportarse externamente y no forma parte de las métricas de rendimiento reportadas. La innovación principal no está en el algoritmo sino en la exportación y optimización para NPU: Qualcomm AI Hub Workbench compila, perfila y evalúa el modelo para cada chipset, generando assets específicos por dispositivo.

## Capacidades

- Estimación de pose humana con 17 keypoints (articulaciones corporales), cada uno con coordenada y puntuación de confianza.
- Entrada de imagen de una sola persona recortada y redimensionada a 256x192 píxeles.
- Ejecución en NPU de chipsets Snapdragon y Dragonwing con latencias de milisegundos.
- Exportación a ONNX, QNN_DLC y TFLITE para distintos runtimes.
- Posibilidad de reexportar con pesos personalizados (fine-tuning) y formas de entrada personalizadas mediante la librería Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo de visión.

## Casos de uso

- Análisis deportivo en tiempo real: el modelo estima la pose de un atleta a partir de fotogramas recortados y permite calcular ángulos articulares y detectar posturas incorrectas con latencias de 2-5 ms por fotograma en chipsets móviles.
- Realidad aumentada y filtros corporales: al ejecutarse en la NPU con un consumo mínimo, puede integrarse en apps Android que superponen elementos gráficos sobre el cuerpo del usuario en vídeo en directo.
- Interfaces gestuales y control por movimiento: los 17 keypoints permiten reconocer gestos de brazos y manos para controlar dispositivos sin contacto, adecuado para entornos industriales o sanitarios.
- Seguridad y ergonomía laboral: monitorización de posturas de trabajadores en puestos de riesgo mediante cámaras fijas, detectando posturas forzadas con un modelo de 4,49 MB que cabe en dispositivos de borde.
- Domótica y robótica de asistencia: detección de presencia y posición de personas para ajustar iluminación, activar avisos de caída o guiar robots colaborativos en interiores.
- Aplicaciones de fitness en el móvil: corrección de ejercicios (sentadillas, flexiones) en el propio dispositivo, sin enviar vídeo a la nube, lo que reduce latencia y preserva la privacidad.
- Visión embebida en vehículos y kioscos: integración en plataformas Dragonwing (QCS8550, QCS8450, SA8295P) para análisis de ocupantes o interacción con usuarios en pantallas táctiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (AP, PCK, etc.) en la información disponible. La model card únicamente reporta latencias de inferencia por chipset y runtime. Se recogen a continuación las más representativas:

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 1,776 | 1 - 102 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 1,967 | 1 - 106 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 2,099 | 1 - 101 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 2,986 | 0 - 125 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 5,172 | 1 - 128 | NPU |
| Snapdragon X Elite | ONNX | float | 4,471 | 5 - 5 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | QNN_DLC | float | 1,821 | 0 - 88 | NPU |
| Snapdragon 8 Gen 3 Mobile | QNN_DLC | float | 1,395 | 0 - 100 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | TFLITE | float | 1,529 | 1 - 83 | NPU |

El patrón general muestra latencias de 1,4 a 5,2 ms según chipset y runtime, con la NPU como unidad de cómputo en todos los casos. No se dispone de datos de throughput agregado ni de precisión del modelo en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo pesa 4,49 MB en float y se ejecuta en NPU de dispositivos móviles y embebidos con memoria compartida.
- GPU recomendadas: no se documentan; el diseño está orientado a NPU Qualcomm (Hexagon) mediante QAIRT.
- ¿Cabe en GPU de consumo? El modelo es tan pequeño que cabría en cualquier GPU de consumo, pero la información disponible no reporta rendimiento en GPU de escritorio; el soporte oficial es para chipsets Snapdragon y Dragonwing.
- Opciones de despliegue: ONNX Runtime (con QAIRT 2.51), QNN_DLC mediante QAIRT, TFLITE; exportación personalizada con la librería Qualcomm AI Hub Models.
- Latencia: entre 1,4 y 5,2 ms por inferencia en los chipsets listados; memoria pico en el rango de 0 a 128 MB según dispositivo y runtime.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| LiteHRNet (Qualcomm) | 1,11 M | 256x192 | Apache 2.0 | Pose 2D, optimizado para NPU Qualcomm | Hugging Face + Qualcomm AI Hub |
| HRNet-W32 (original) | ~28,5 M | 256x192 | MIT (repo HRNet) | Pose 2D de alta precisión, orientado a servidor | Repositorio oficial HRNet |
| MoveNet (TensorFlow) | no disponible | 192x192 / 256x256 | Apache 2.0 | Pose 2D ligera para móvil y navegador | TensorFlow Hub |
| MediaPipe Pose | no disponible | variable | Apache 2.0 | Pose 2D/3D con pipeline completo | MediaPipe |

La comparativa se basa en características generales de la familia; no se dispone de datos de precisión comparables en la información proporcionada, por lo que no se puede establecer una clasificación de rendimiento relativo.

## Limitaciones y advertencias

- El modelo estima la pose de una sola persona por imagen; no realiza detección de múltiples personas ni seguimiento temporal.
- Requiere un detector de personas externo que recorte y redimensione la imagen a 256x192; ese detector no está incluido y no se contabiliza en las métricas de rendimiento.
- No se documentan sesgos específicos, pero al ser un modelo de visión entrenado probablemente sobre COCO, puede presentar menor precisión en posturas extremas, oclusiones severas o personas con proporciones corporales atípicas.
- No se han publicado métricas de precisión (AP, PCK) en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los assets pre-exportados y del runtime QAIRT de Qualcomm.
- El rendimiento reportado está medido en chipsets Qualcomm concretos; extrapolar latencias a otros hardware no es fiable.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/LiteHRNet
- Página en Qualcomm AI Hub: https://aihub.qualcomm.com/models/litehrnet
- Repositorio Qualcomm AI Hub Models (LiteHRNet): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/litehrnet
- Implementación original Lite-HRNet: https://github.com/HRNet/Lite-HRNet
- Artículo arXiv: https://arxiv.org/abs/2104.06403
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
