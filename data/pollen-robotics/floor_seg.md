# pollen-robotics/floor_seg

## Resumen

floor_seg es un modelo de segmentación semántica binaria de suelo diseñado específicamente para el robot social Reachy Mini de Pollen Robotics. Su tarea es clasificar, píxel a píxel, qué partes de la imagen de una cámara situada a baja altura corresponden a suelo transitable ("floor") y cuáles son obstáculos (paredes, muebles, objetos). El modelo produce además un tercer canal que identifica suelo visible situado bajo salientes como camas o sillas.

La arquitectura es deliberadamente compacta: una cabeza LR-ASPP sobre un backbone MobileNetV3-Small de torchvision, con solo 1.087.550 parámetros. Esta elección permite ejecutar inferencia en tiempo real sobre una Raspberry Pi CM4 (el ordenador de a bordo de Reachy Mini) a aproximadamente 9 Hz en fp32 con ONNX Runtime, con una latencia mediana de unos 90 ms por fotograma.

El modelo se ha entrenado exclusivamente con renders sintéticos (ProcTHOR-10K vía AI2-THOR e Infinigen), con aumento de datos orientado a cámara real y retexturizado procedural del suelo. La versión publicada es la de desarrollo `v10c_crossdoor`. Su relevancia radica en demostrar que una red de menos de 1,1 M de parámetros puede ofrecer navegación segura en robots de bajo coste, con licencia Apache 2.0 y artefactos listos para desplegar (ONNX fp32 y RKNN fp16 para NPU Rockchip RK3566).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LR-ASPP head sobre MobileNetV3-Small (torchvision) |
| Parametros totales | 1.087.550 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1x3x192x320) |
| Tipos de cuantizacion | fp32 (ONNX), fp16 (RKNN para RK3566); no se documentan otras |
| Idiomas soportados | no disponible (modelo visual, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (opset 17), RKNN (RK3566) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de segmentación semántica con backbone MobileNetV3-Small inicializado desde pesos ImageNet-1k de torchvision, sobre el que se monta una cabeza LR-ASPP (Lightweight Reduced Atrous Spatial Pyramid Pooling) de torchvision. La entrada es un tensor 1x3x192x320 en RGB, normalizado con media (0.485, 0.456, 0.406) y desviación (0.229, 0.224, 0.225) tras reescalar a 0..1 con interpolación de área. La salida son logits 1x3x192x320: los canales 0 y 1 corresponden a no-suelo y suelo, y el canal 2 es un logit "under" que indica, mediante sigmoide > 0.5, que un píxel de suelo tiene algo a menos de 0,45 m por encima (por ejemplo, bajo una cama o una silla).

El entrenamiento es completamente sintético, con renders desde el punto de vista del robot (cámara a 0,25-0,55 m del suelo) a través de la lente calibrada de Reachy Mini. Se usan casas ProcTHOR-10K renderizadas con AI2-THOR (`thor_v1`: 9.929 vistas, 1.996 casas; `thor_v4`: 11.196 vistas con clutter, máscara "under" y zócalos) y escenas Infinigen (`infinigen_v1`: 805 vistas, 163 habitaciones; `infinigen_v2`: 4.982 vistas, 998 habitaciones con puertas y umbrales; `infinigen_v3`: vistas a través de puertas hacia habitaciones con otro suelo). Se aplica retexturizado procedural del suelo (texturas foto CC0 de ambientCG, baldosas, alfombras, manchas de sol, brillos), recoloreado de zócalos, tiras de umbral y un paso de brillo tras una línea en el suelo. El aumento de datos imita cámara real: color/gamma, ruido, desenfoque, motion blur, JPEG, zoom-crop, flip y roll de ±15 grados. Se entrenan 30 épocas con AdamW, one-cycle LR y precisión mixta, seleccionando la mejor época por IoU de suelo en validación sintética con casas y habitaciones no vistas.

## Capacidades

- Segmentación binaria píxel a píxel de suelo transitable frente a obstáculos, con salida de logits por píxel.
- Detección de suelo "under": marca suelo visible bajo salientes (camas, sillas) a partir del tercer canal.
- Definición de etiqueta precisa: es suelo todo punto 3D a 1 cm o menos del plano del suelo; cables, umbrales y bordes de alfombra cuentan como suelo.
- Funcionamiento con cámara de baja altura (0,25-0,55 m), típica de robots pequeños.
- Inferencia en tiempo real en hardware de bajo consumo: ~9 Hz en Raspberry Pi CM4 y soporte de NPU RK3566 con el modelo RKNN fp16.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de segmentación.
- Sin modo "thinking" ni capacidades de visión general más allá de la tarea de suelo.

## Casos de uso

- Navegación segura de Reachy Mini: el robot usa la máscara de suelo con umbral 0.7 para decidir por dónde avanzar y evitar obstáculos, con una tasa de falso suelo del 1,3 % en marcos reales, lo que reduce el riesgo de colisión.
- Detección de zócalos y patas de muebles: la banda base (4-20 px por encima del borde del suelo) tiene un falso suelo del 7,4 % con umbral 0.7, útil para frenar antes de golpear rodapiés o patas.
- Gestión de umbrales de puerta: con 2,0 % de falso suelo y 2,1 % de suelo perdido en el conjunto de doorsteps, el modelo permite cruzar puertas de forma fiable en interiores domésticos.
- Evitar entrar bajo muebles: el canal "under" identifica suelo bajo camas o sillas, permitiendo al robot decidir si es zona transitable o restringida según su altura.
- Robots de bajo coste con Raspberry Pi CM4: el modelo ONNX fp32 corre a ~9 Hz con un solo hilo, lo que permite integrarlo en un bucle de control reactivo sin GPU.
- Despliegue en NPU Rockchip RK3566: el artefacto RKNN fp16 permite llevar la segmentación a plataformas embebidas con NPU, liberando la CPU para otras tareas.
- Prototipado e investigación en robótica doméstica: al ser Apache 2.0 y con código de entrenamiento y evaluación público, sirve como base para experimentos de segmentación de suelo en entornos sintéticos.

## Benchmarks y rendimiento

| Conjunto (fotogramas) | Umbral | IoU suelo | Falso suelo | Suelo perdido | Falso suelo banda base |
|---|---|---|---|---|---|
| Validación sintética | 0.5 | 0.950 | 2.0 % | 2.4 % | no disponible |
| Todos (150) | 0.5 | 0.963 | 2.2 % | 1.4 % | 13.3 % |
| Todos (150) | 0.7 | 0.961 | 1.3 % | 2.7 % | 7.4 % |
| Conducción general (75) | 0.7 | 0.962 | 1.1 % | 2.8 % | 5.4 % |
| Umbrales de puerta (16) | 0.7 | 0.965 | 2.0 % | 2.1 % | 10.7 % |
| Umbral de cocina (17) | 0.7 | 0.953 | 1.9 % | 2.9 % | 13.3 % |
| Zócalos y patas (42) | 0.7 | 0.960 | 1.1 % | 2.6 % | 7.2 % |

En hardware: ~90 ms de inferencia mediana en Raspberry Pi CM4 con ONNX Runtime fp32, un hilo y spinning de intra-op desactivado, lo que da ~9 Hz incluyendo reescalado y normalización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) porque el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo corre en CPU y NPU. En GPU sería inferior a 1 GB en fp32.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) lo ejecutaría con latencia muy baja, pero el diseño apunta a CPU embebida.
- Cabe en cualquier hardware consumer: Raspberry Pi CM4 (CPU, ~9 Hz), Rockchip RK3566 (NPU, fp16), y por supuesto en GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (CPU), rknn-toolkit2 / runtime para RK3566, PyTorch nativo con `floor_seg.model.FloorNet`.
- Latencia y throughput: ~90 ms por fotograma en CM4 fp32, un hilo; ~9 Hz con preprocesado. En RK3566 no se documenta latencia concreta.
- Recomendación de configuración: desactivar el spinning de hilos de ONNX Runtime (`session.intra_op.allow_spinning = 0`), que consume ~0,45 núcleos extra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| floor_seg (este) | 1,09 M | 192x320 RGB | Segmentación de suelo | Apache 2.0 | HF + GitHub |
| MobileNetV3-Small + LR-ASPP (torchvision) | ~1,5 M (backbone+head genérica) | variable | Segmentación semántica VOC | BSD-3 | torchvision |
| SAM2 (Meta) | cientos de M | imagen + prompts | Segmentación general | Apache 2.0 (versión 2.1) | HF |
| DeepLabV3-MobileNetV3 (torchvision) | ~3,3 M | variable | Segmentación semántica | BSD-3 | torchvision |

La comparación con SAM2 es asimétrica: SAM2 es un modelo general de segmentación con prompts, mucho más pesado y no especializado en suelo ni en tiempo real sobre CM4. Los modelos de torchvision son alternativas genéricas; floor_seg está afinado para la tarea concreta y el punto de vista del robot.

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos: aunque los resultados en marcos reales son buenos (IoU 0,961 con umbral 0.7), puede fallar en iluminaciones, suelos o geometrías no representadas en los renders.
- Sesgo hacia entornos domésticos interiores: no se ha validado en exteriores, suelos muy reflectantes ni alfombras de pelo largo.
- Riesgo de falso suelo del 1,3 % en el conjunto general y del 7,4 % en la banda base con umbral 0.7: un falso positivo puede llevar al robot a chocar con un obstáculo bajo.
- El conjunto de validación real es privado (150 fotogramas, no liberado); la reproducibilidad completa de las métricas reales no es posible con los artefactos publicados.
- Los renders de entrenamiento no se han publicado todavía, lo que limita la reproducción del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el backbone MobileNetV3-Small proviene de torchvision (BSD-3); conviene revisar las notas de licencia del repositorio.
- No es un modelo de propósito general: no genera texto, no razona y no admite instrucciones; cualquier uso fuera de segmentación de suelo requiere reentrenamiento.
- El modelo RKNN está pensado para RK3566 en fp16 sin cuantización; otros NPU requerirán conversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/pollen-robotics/floor_seg
- Repositorio de código (entrenamiento, renderizado, evaluación): https://github.com/pollen-robotics/floor_seg
- Reachy Mini (Pollen Robotics): https://www.pollen-robotics.com/reachy-mini/
- AI2-THOR: https://ai2thor.allenai.org/
- ProcTHOR-10K: https://procthor.allenai.org/
- Infinigen: https://infinigen.org/
- ambientCG (texturas CC0): https://ambientcg.com/
- torchvision (MobileNetV3, LR-ASPP): https://github.com/pytorch/vision
- rknn-toolkit2: https://github.com/airockchip/rknn-toolkit2
