# wesjos/YOLO26n-face-ReLU

## Resumen
YOLO26n-face-ReLU es un conjunto de dos pesos de detección de caras derivados de Ultralytics YOLO26n, publicados por el usuario wesjos. La particularidad técnica es que sustituye las activaciones SiLU originales por ReLU, lo que facilita la cuantización a INT8 y la fusión de operadores en backends NPU y toolchains de inferencia. Se entrenó a 640×640 sobre el conjunto WIDER FACE y se ofrece en dos variantes: una de detección de caja (`detect`, mAP50 = 0,6964) y otra de pose que añade cinco puntos faciales (ojos, nariz y comisuras de la boca) en una sola pasada (`pose`, mAP50 = 0,6585).

El modelo es relevante para despliegues en hardware con aceleración INT8 (NPUs, CPUs con OpenVINO) donde las activaciones SiLU provocan caídas a FP32 o impiden la fusión de operadores. Según las mediciones del autor, los pesos ReLU son entre 1,49× y 1,79× más rápidos que el original SiLU en CPU con OpenVINO, mientras que la cuantización INT8 sobre los pesos SiLU no aporta ninguna ganancia. No es un modelo de lenguaje: es un detector de objetos de una sola clase (`face`) con soporte opcional de landmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics), detector de objetos de una etapa con activaciones ReLU |
| Parámetros totales | No disponible (el autor publica tamaños de IR de OpenVINO: 10,0 M FP32 / 3,3 M INT8 para detect; 10,5 M / 3,5 M para pose) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; entrada de imagen fija a 640×640) |
| Tipos de cuantización | FP32 e INT8 (medidos con OpenVINO); el autor no publica otros formatos |
| Idiomas soportados | No disponible (modelo de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (librería Ultralytics); IR de OpenVINO en las mediciones del autor |

## Arquitectura y entrenamiento
YOLO26n es la variante nano de la familia YOLO26 de Ultralytics, un detector de una etapa orientado a inferencia en tiempo real. Este repositorio modifica la función de activación del backbone y la cabeza, sustituyendo SiLU por ReLU para que las operaciones sean `max(0, x)` puras y se fusionen sin problemas en pipelines INT8 y NPU. El autor justifica el cambio porque SiLU requiere `exp` y una división, lo que obliga a los toolchains a caer a FP32 o a no fusionar el operador.

El entrenamiento se realizó a resolución 640×640 sobre WIDER FACE, con una única clase `face`. La variante `pose` se ajustó además para regresar cinco landmarks faciales (ojo izquierdo, ojo derecho, punta de la nariz, comisura izquierda y comisura derecha) en la misma pasada que la caja. El autor señala que el coste de la multitarea es de 3,8 puntos porcentuales de mAP50 en detección, concentrado en el bucket de caras pequeñas, y que la diferencia es estadísticamente significativa según un bootstrap emparejado. No se detallan hiperparámetros, número de épocas ni composición exacta del dataset más allá de WIDER FACE.

## Capacidades
- Detección de caras en una sola clase (`face`), con caja que cubre de la línea del pelo a la barbilla, sin cuello.
- Regresión de cinco landmarks faciales (ojos, nariz, comisuras) en la variante `pose`, con confianza por punto.
- Inferencia en tiempo real a 640×640 con `max_det=900` para escenas densas.
- Compatibilidad con cuantización INT8 y fusión de operadores en backends NPU y OpenVINO.
- Soporte de lotes y despliegue mediante la librería Ultralytics (`pip install ultralytics`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso
- **Control de acceso y verificación de presencia**: el modelo detecta caras en tiempo real a 640×640 y puede alimentar un pipeline de acceso que compruebe si hay una persona frente a la cámara antes de activar un segundo modelo de reconocimiento facial. La variante `detect` maximiza la precisión de caja.
- **Anonimización de vídeo y fotos**: en un pipeline de privacidad, las cajas devueltas por `detect` permiten aplicar desenfoque o pixelado sobre cada cara detectada; el umbral `conf=0.25` y `max_det=900` cubren escenas con muchas personas.
- **Análisis de orientación y mirada aproximada**: la variante `pose` devuelve cinco puntos normalizados por cara, suficientes para estimar pose de cabeza, dirección de mirada o encuadre en aplicaciones de fotografía y videollamada.
- **Alineación facial para reconocimiento**: los cinco landmarks permiten aplicar una transformación afín para alinear la cara antes de pasarla a un modelo de reconocimiento o de análisis de expresión, todo en una sola pasada.
- **Despliegue en edge con NPU o CPU INT8**: el motivo principal de los pesos ReLU es ejecutar en hardware con aceleración INT8; según el autor, en CPU con OpenVINO se obtiene 4,72 ms por imagen en INT8 frente a 8,46 ms del original SiLU.
- **Conteo de personas en eventos y aforos**: en fotos de grupo o escenas de calle, el modelo devuelve el número de caras con confianza; el autor documenta 6, 6 y 4 caras detectadas en tres imágenes de demostración.
- **Preprocesado para modelos de emoción o edad**: las cajas y landmarks sirven como etapa de detección y alineación previa a clasificadores faciales más específicos.

## Benchmarks y rendimiento
El autor publica mAP50 sobre el split oficial de validación de WIDER FACE y latencias medidas en CPU Xeon 8566C con OpenVINO, batch 1, mediana de 20 ejecuciones tras 5 calentamientos.

| Modelo | Tarea | mAP50 | IR FP32 | IR INT8 | OV FP32 b1 | OV INT8 b1 | Ganancia INT8 |
|---|---|---|---|---|---|---|---|
| `yolo26n_face_wider640_relu.pt` | detect | 0,6964 | 10,0 M | 3,3 M | 5,69 ms | 4,72 ms | 1,21× |
| `yolo26n_face_wider_pose_ft_kpt.pt` | pose | 0,6585 | 10,5 M | 3,5 M | 6,04 ms | 4,99 ms | 1,21× |
| `yolo26n-face` original (SiLU) | detect | No disponible | 10,4 M | 3,5 M | 8,48 ms | 8,46 ms | 1,00× |

Frente al original SiLU, los pesos ReLU son 1,49× más rápidos en FP32 (8,48 → 5,69 ms) y 1,79× más rápidos en INT8 (8,46 → 4,72 ms). En GPU de escritorio en FP32 con batch 1 el autor indica que ambos están a la par (5,71 ms frente a 6,19 ms, dentro del ruido). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a un detector visual.

## Requisitos de hardware
- **VRAM estimada**: no disponible explícitamente; por el tamaño del modelo (IR FP32 de 10,0–10,5 M) cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- **GPU recomendadas**: no especificadas por el autor. El modelo es lo bastante pequeño para ejecutarse en RTX 4090, A100 o H100 sin problemas, pero también en CPU y NPU.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer moderna; el autor no publica requisitos mínimos.
- **Opciones de despliegue**: librería Ultralytics (`pip install ultralytics`), exportación a OpenVINO IR (medido por el autor), y por el formato `.pt` es compatible con el resto de backends de exportación de Ultralytics (ONNX, TensorRT, etc., aunque no se validan en la ficha).
- **Latencia y throughput**: en CPU Xeon 8566C con OpenVINO, 5,69 ms FP32 y 4,72 ms INT8 para `detect`; 6,04 ms FP32 y 4,99 ms INT8 para `pose`. En GPU de escritorio FP32 batch 1, 5,71 ms para `detect`. No se midió NPU en esta release.

## Comparativa con modelos similares

| Modelo | Tarea | mAP50 WIDER val | Activación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n-face-ReLU (este repo) | detect / pose | 0,6964 / 0,6585 | ReLU | AGPL-3.0 | Hugging Face |
| Ultralytics `yolo26n-face` original | detect | No disponible en la ficha | SiLU | AGPL-3.0 | Hugging Face / Ultralytics |
| Otros detectores de caras (RetinaFace, SCRFD, etc.) | detect / landmarks | No disponible en la información proporcionada | Varía | Varía | Varía |

La comparativa directa que el autor proporciona es contra el `yolo26n-face` original con SiLU: mismo pipeline, mismos datos, pero con ganancia nula al cuantizar a INT8 (8,48 → 8,46 ms) frente a la ganancia de 1,21× de los pesos ReLU. No se han publicado comparativas con otros detectores de caras en la información disponible.

## Limitaciones y advertencias
- **Licencia AGPL-3.0**: impone obligaciones de copyleft para uso comercial y distribución; hay que revisar su compatibilidad antes de integrarlo en productos propietarios.
- **Trade-off de la variante pose**: pierde 3,8 puntos de mAP50 en detección frente a la variante `detect`, concentrado en caras pequeñas; si solo se necesitan cajas, conviene usar `detect`.
- **Resolución fija**: el autor recomienda mantener `imgsz=640`; resoluciones mayores no se validaron y pueden degradar la precisión.
- **Sin validación en NPU**: las mediciones son en CPU con OpenVINO; el mecanismo debería trasladarse a NPU, pero no se ha medido hardware NPU en esta release.
- **Riesgo de truncado en escenas densas**: el valor por defecto `max_det=300` trunca fotos con mucha gente; hay que subirlo a 900.
- **Landmarks con confianza variable**: bajo oclusión o perfiles extremos, cada punto tiene su propia confianza (`kconf`) y conviene filtrar por punto.
- **Sin datos de sesgo**: no se han publicado análisis de sesgo por género, edad o tono de piel, ni evaluación fuera de WIDER FACE.
- **Idiomas y contexto**: no aplica; es un modelo visual sin componente lingüístico.

## Enlaces
- Hugging Face: https://huggingface.co/wesjos/YOLO26n-face-ReLU
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
- Documentación de Ultralytics: https://docs.ultralytics.com/
- Conjunto WIDER FACE: http://shuoyang1213.me/WIDERFACE/
