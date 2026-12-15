# wesjos/YOLO26n-face-ReLU-Pose

## Resumen

YOLO26n-face-ReLU es un conjunto de dos pesos de detección facial derivados de Ultralytics YOLO26n, publicados por el usuario wesjos en Hugging Face. El autor sustituye las activaciones SiLU originales por ReLU para facilitar la cuantización a INT8 y la ejecución en NPU, ya que ReLU es una operación `max(0, x)` que los backends de cuantización pueden fusionar sin recurrir a FP32. El modelo se entrena a 640×640 sobre el conjunto WIDER FACE con una única clase, `face`.

El repositorio incluye dos variantes: una de detección pura (`yolo26n_face_wider640_relu.pt`, mAP50 de 0,6964 en el split val de WIDER FACE) y otra de pose que añade cinco landmarks faciales en un solo pase (`yolo26n_face_wider_pose_ft_kpt.pt`, mAP50 de 0,6585). La segunda cuesta 3,8 puntos porcentuales de mAP50 en detección, concentrados en caras pequeñas, a cambio de devolver ojos, nariz y comisuras de la boca junto con la caja.

La relevancia del modelo es de ingeniería: en CPU con OpenVINO, los pesos ReLU son entre 1,49× y 1,79× más rápidos que el original con SiLU, y la cuantización INT8 aporta una ganancia real de 1,21× que en el modelo SiLU es nula. En GPU de escritorio en FP32 la diferencia es inexistente, por lo que el beneficio es de compatibilidad de operadores y rendimiento en INT8/NPU, no de velocidad en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics) con activaciones ReLU en lugar de SiLU |
| Parametros totales | No disponible como recuento de parámetros; tamaños de IR de OpenVINO: 10,0M (detección) y 10,5M (pose) en FP32; 3,3M y 3,5M en INT8 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 e INT8 (cuantización automática con OpenVINO) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) para Ultralytics; exportable a OpenVINO IR |
| Tarea | Detección de objetos (`detect`) y estimación de pose (`pose`) |
| Resolución de entrenamiento | 640×640 |
| Clases | Una única clase: `face` |
| Landmarks (variante pose) | 5 puntos: ojo izquierdo, ojo derecho, punta de nariz, comisura izquierda y comisura derecha |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO26n, un detector de una etapa en tiempo real, y modifica la función de activación de SiLU a ReLU en todo el camino de activación. El motivo es operativo: SiLU requiere una exponencial y una división, lo que obliga a los toolchains de cuantización INT8 a caer a FP32 para esa operación o a no fusionarla; ReLU se fusiona limpiamente. El entrenamiento se realiza sobre WIDER FACE a 640×640 con una sola clase `face`, y la caja cubre la región facial desde la línea del pelo hasta la barbilla, sin cuello.

La variante de pose añade una cabeza de regresión de cinco keypoints (ojos, nariz y comisuras de la boca) que se infiere en el mismo pase forward que la detección. El autor documenta que el coste de esta multitarea es una caída de 3,8 puntos porcentuales en mAP50 de detección, estadísticamente significativa según un bootstrap emparejado, y que se concentra casi por completo en el bucket de caras pequeñas. No se mencionan datos de entrenamiento más allá del conjunto WIDER FACE ni uso de RLHF/DPO, que no aplican a un detector.

## Capacidades

- Detección de caras en imágenes con una única clase `face`, devolviendo cajas en píxeles (x1, y1, x2, y2).
- Regresión de cinco landmarks faciales por cara en un solo pase (solo variante pose): ojo izquierdo, ojo derecho, punta de nariz y comisuras de la boca, con confianza por punto.
- Inferencia en tiempo real a 640×640 con Ultralytics.
- Soporte de escenas densas mediante `max_det=900` (el valor por defecto de 300 trunca fotos de multitudes).
- Compatibilidad con cuantización INT8 y toolchains de NPU gracias a las activaciones ReLU.
- Exportación a OpenVINO IR (medida en el repositorio) y, por la librería Ultralytics, a otros formatos de despliegue.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- **Control de acceso y verificación de presencia**: el modelo de detección devuelve cajas de cara con mAP50 de 0,6964 en WIDER FACE val, suficiente para contar o localizar personas en una entrada antes de pasar a un reconocedor facial posterior.
- **Análisis de multitudes en fotografía**: con `max_det=900` y `imgsz=640`, el modelo separa cajas en grupos densos; el autor muestra ejemplos con 6 caras en una foto de grupo con confianzas de 0,93 a 0,97 y sin duplicados.
- **Alineación facial previa a reconocimiento**: la variante pose entrega cinco landmarks normalizados y con confianza por punto, que se usan para calcular una transformación afín y recortar la cara alineada antes de pasarla a un modelo de identificación.
- **Edición y retoque automático**: los landmarks de ojos, nariz y boca permiten colocar efectos, gafas virtuales o filtros sin un detector de landmarks independiente, en un único pase forward.
- **Despliegue en dispositivos de borde con NPU**: los pesos ReLU están pensados para toolchains INT8/NPU; en CPU con OpenVINO el modelo de detección pasa de 8,48 ms (SiLU) a 5,69 ms en FP32 y de 8,46 ms a 4,72 ms en INT8, con una ganancia de cuantización de 1,21×.
- **Procesamiento de vídeo en CPU**: a 4,72 ms por imagen en INT8 sobre Xeon 8566C (batch 1, mediana de 20 ejecuciones), el modelo puede sostener decenas de fotogramas por segundo en CPU sin GPU dedicada.
- **Anonimización de caras en imágenes**: la detección de cajas permite aplicar desenfoque o pixelado sobre todas las caras detectadas en un pipeline por lotes.

## Benchmarks y rendimiento

Resultados en el split val oficial de WIDER FACE, con el mismo protocolo para ambos pesos:

| Archivo | Tarea | Salida | mAP50 |
|---|---|---|---|
| `yolo26n_face_wider640_relu.pt` | detect | Caja de cara | 0,6964 |
| `yolo26n_face_wider_pose_ft_kpt.pt` | pose | Caja + 5 landmarks | 0,6585 |

Rendimiento en CPU (Xeon 8566C, OpenVINO, cuantización full-auto, batch 1, mediana de 20 ejecuciones tras 5 de calentamiento):

| Modelo | IR FP32 | IR INT8 | OV FP32 b1 | OV INT8 b1 | Ganancia INT8 |
|---|---|---|---|---|---|
| `yolo26n_face_wider640_relu.pt` | 10,0M | 3,3M | 5,69 ms | 4,72 ms | 1,21× |
| `yolo26n_face_wider_pose_ft_kpt.pt` | 10,5M | 3,5M | 6,04 ms | 4,99 ms | 1,21× |
| `yolo26n-face` original (SiLU) | 10,4M | 3,5M | 8,48 ms | 8,46 ms | 1,00× (sin ganancia) |

Frente al original con SiLU, los pesos ReLU son 1,49× más rápidos en FP32 (8,48 → 5,69 ms) y 1,79× más rápidos en INT8 (8,46 → 4,72 ms). En GPU de escritorio en FP32 con batch 1 la diferencia está dentro del ruido (5,71 ms frente a 6,19 ms). Las columnas de IR son tamaños de OpenVINO IR medidos, no recuentos de parámetros. No se han publicado resultados de benchmarks en la información disponible más allá de estos datos del autor.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada; por el tamaño de los pesos (IR FP32 de 10,0M y 10,5M) el modelo es muy ligero y cabe con holgura en cualquier GPU consumer.
- **GPU recomendadas**: no se especifican; el autor benchmarkea en CPU (Xeon 8566C con OpenVINO) y menciona una GPU de escritorio en FP32 sin identificar el modelo concreto.
- **GPU consumer**: por tamaño, cabe en cualquier RTX consumer; no hay mediciones publicadas por modelo concreto.
- **Opciones de despliegue**: Ultralytics (`pip install ultralytics`), exportación a OpenVINO IR (medida en el repositorio) y, por la librería Ultralytics, a otros formatos de exportación estándar.
- **Latencia**: 4,72 ms (detección, INT8, CPU Xeon 8566C, batch 1) y 4,99 ms (pose, INT8, mismas condiciones); en FP32, 5,69 ms y 6,04 ms respectivamente.
- **Throughput**: no disponible explícitamente; a partir de la latencia de 4,72 ms por imagen en batch 1 se puede estimar el orden de decenas de imágenes por segundo en CPU, pero el autor no publica una cifra de throughput.
- **NPU**: no se ha benchmarkeado hardware NPU en esta release; el mecanismo de compatibilidad se argumenta a partir de la ganancia nula de INT8 en el modelo SiLU.

## Comparativa con modelos similares

| Modelo | Tarea | mAP50 (WIDER FACE val) | Activación | Licencia | Latencia CPU INT8 |
|---|---|---|---|---|---|
| YOLO26n-face-ReLU (detección) | detect | 0,6964 | ReLU | AGPL-3.0 | 4,72 ms |
| YOLO26n-face-ReLU (pose) | pose | 0,6585 | ReLU | AGPL-3.0 | 4,99 ms |
| `yolo26n-face` original | detect | No disponible | SiLU | No disponible en la información | 8,46 ms |

El único comparable documentado en la información proporcionada es el `yolo26n-face` original de Ultralytics, sobre el que se construye este modelo. No se dispone de datos de otros detectores faciales (RetinaFace, SCRFD, etc.) en la información disponible.

## Limitaciones y advertencias

- **Pérdida de precisión en la variante pose**: 3,8 puntos porcentuales menos de mAP50 en detección frente a la variante de cajas, con el impacto concentrado en caras pequeñas.
- **Resolución fija**: el autor indica que se mantenga `imgsz=640`; resoluciones superiores no se validaron y pueden perder precisión.
- **Escenas densas**: con el valor por defecto `max_det=300` se truncan fotos de multitudes; hay que subirlo a 900.
- **Landmarks normalizados**: los keypoints se devuelven normalizados y con confianza por punto; en oclusión o perfil extremo conviene filtrar con `kconf`.
- **Licencia AGPL-3.0**: impone obligaciones de copyleft para uso comercial y distribución de servicios en red; hay que revisarla antes de integrar en producto propietario.
- **Sin ganancia en GPU**: en GPU de escritorio en FP32 el cambio a ReLU no aporta velocidad; el beneficio es de compatibilidad de operadores y de rendimiento en INT8/NPU.
- **Sin benchmark en NPU**: no se ha medido hardware NPU en esta release; la mejora en NPU es una inferencia del mecanismo, no una medición.
- **Riesgo de alucinación**: no aplica como tal, pero sí hay riesgo de falsos positivos y de cajas duplicadas en escenas densas, y de landmarks imprecisos en caras ocluidas o de perfil.
- **Una sola clase**: el modelo solo detecta `face`; no distingue identidad, expresión ni atributos.
- **Sesgos**: no se documentan análisis de sesgo por demografía, iluminación o etnia en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/YOLO26n-face-ReLU-Pose
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
- Conjunto de datos WIDER FACE: http://shuoyang1213.me/WIDERFACE/
