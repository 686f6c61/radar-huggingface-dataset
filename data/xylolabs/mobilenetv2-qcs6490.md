# Xylolabs/MobileNetV2-QCS6490

## Resumen

MobileNetV2-QCS6490 es un paquete de binarios de contexto QNN precompilados para el Hexagon HTP v68 del SoC Qualcomm QCS6490, empaquetados por Xylolabs a partir del modelo MobileNetV2 de torchvision entrenado en ImageNet-1K. No es un modelo nuevo: es una conversión y cuantización lista para ejecutar clasificación de imágenes de 1000 clases íntegramente en la NPU Hexagon, sin fallback a CPU, mediante ONNX Runtime con el execution provider QNN.

El repositorio incluye dos variantes cuantizadas con pesos QInt8 simétricos por canal: W8A8 (activaciones de 8 bits) y W8A16 (activaciones de 16 bits). Según las mediciones del autor en una Radxa Dragon Q6A con QCS6490, la variante W8A8 alcanza 678,29 FPS con una latencia mediana de 1,474 ms y una similitud coseno de 0,989937 frente al modelo FP32, manteniendo 16/16 coincidencias top-1.

Su relevancia es práctica: elimina el trabajo de calibración, cuantización y compilación QNN para quien despliegue visión por computador en hardware edge con QCS6490, con un binario de apenas 5,52 MB y un consumo de memoria del host de 75,5 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN con bloques residuales invertidos y convoluciones separables en profundidad, torchvision ImageNet-1K) |
| Parametros totales | no disponible (el tamaño del binario empaquetado es de 5,52 MB en W8A8 y 5,53 MB en W8A16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada fija `[1, 3, 224, 224]`) |
| Tipos de cuantizacion | QInt8 de pesos simétrico por canal; variantes W8A8 y W8A16 |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | BSD-3-Clause |
| Formato de pesos | binarios de contexto QNN para Hexagon HTP v68, ejecutados con ONNX Runtime QNN (`onnxruntime==1.27.0`, `onnxruntime-qnn==2.9.0`) |

## Arquitectura y entrenamiento

MobileNetV2 es una red convolucional diseñada para eficiencia en dispositivos con recursos limitados, basada en bloques residuales invertidos con expansión y proyección lineal y convoluciones separables en profundidad. El modelo original proviene de torchvision y está entrenado en ImageNet-1K para clasificación en 1000 clases; no se ha realizado reentrenamiento ni ajuste fino en este repositorio.

El trabajo de Xylolabs consiste en la calibración, cuantización (QInt8 simétrico por canal), compilación y empaquetado de los binarios de contexto QNN para el HTP v68 del QCS6490. Ambas variantes se ejecutan al 100 % en la NPU Hexagon con `session.disable_cpu_ep_fallback=1`, lo que garantiza que no hay caída a CPU durante la inferencia. No se dispone de información sobre el conjunto de calibración, el número de muestras empleadas ni detalles del proceso de compilación más allá de lo indicado en la model card.

## Capacidades

- Clasificación de imágenes en ImageNet-1K (1000 clases) con entrada fija de 224x224 píxeles en RGB.
- Inferencia íntegra en NPU Hexagon HTP v68 mediante ONNX Runtime QNN, sin fallback a CPU.
- Dos modos de precisión intercambiables: W8A8 (máximo rendimiento) y W8A16 (mayor fidelidad numérica).
- Ejecución de baja latencia apta para pipelines de visión en tiempo real en hardware edge.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Inspección visual en línea de producción: clasificación de piezas o defectos en cadenas de fabricación donde el QCS6490 actúa como controlador de cámara y la NPU procesa cada fotograma a 1,474 ms (W8A8), permitiendo descartar o aceptar piezas en tiempo real sin PC industrial.
- Vigilancia y detección de presencia en cámaras IP edge: el modelo clasifica escenas a más de 600 FPS teóricos, suficiente para procesar múltiples flujos de vídeo en un único SoC con 12 GB de RAM y consumo térmico contenido (55,1 °C medidos).
- Clasificación de productos en terminales de punto de venta o inventario: integrado en un dispositivo con QCS6490, permite reconocer categorías de producto a partir de una imagen capturada por cámara sin depender de la nube.
- Robótica móvil y drones: con 5,52 MB de binario y 75,5 MB de RSS en el host, el modelo cabe en plataformas embebidas con presupuesto de memoria y energía reducidos para tareas de reconocimiento de escena o navegación asistida.
- Clasificación de residuos o materiales en dispositivos de reciclaje inteligente: la baja latencia permite clasificar objetos en movimiento sobre cinta transportadora antes de que abandonen el campo de visión de la cámara.
- Prototipado y validación de pipelines de visión en edge: el repositorio incluye un script (`run_edge_vision_qcs6490.py`) y binarios listos para usar, lo que permite evaluar el rendimiento real de la NPU antes de invertir en el desarrollo de un modelo propio.
- Filtrado previo en sistemas de visión más complejos: usar MobileNetV2 como etapa rápida de clasificación o descarte para decidir qué fotogramas se envían a un modelo mayor, reduciendo el coste computacional global.

## Benchmarks y rendimiento

Mediciones del autor en Radxa Dragon Q6A (Qualcomm QCS6490, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel `6.18.2-3-qcom`, modo QNN `burst`, 2026-12-14, entrada `[1, 3, 224, 224]`):

| Precision | Binario | Single FPS | Latencia mediana | Coseno vs FP32 | Paridad top-1 | RSS host | Temp. pico |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| W8A8 | 5,52 MB | 678,29 | 1,474 ms | 0,989937 | 16/16 vs FP32 | 75,5 MB | 55,1 °C |
| W8A16 | 5,53 MB | 484,25 | 2,065 ms | 0,993184 | 16/16 vs FP32 | 75,5 MB | 56,3 °C |

No se han publicado resultados de benchmarks adicionales (por ejemplo, accuracy top-1/top-5 sobre el conjunto de validación completo de ImageNet) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68. No está pensado para GPU de escritorio ni para CPU genérica; los binarios son específicos del HTP v68.
- Memoria: 75,5 MB de RSS en el host medidos durante la inferencia; el binario del modelo ocupa 5,52 MB (W8A8) o 5,53 MB (W8A16).
- Plataforma de referencia validada: Radxa Dragon Q6A con 12 GB de RAM y Radxa OS R2 (kernel `6.18.2-3-qcom`).
- Despliegue: ONNX Runtime 1.27.0 con `onnxruntime-qnn` 2.9.0 y el execution provider QNN configurado en modo `burst`. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput medidos: 1,474 ms y 678,29 FPS en W8A8; 2,065 ms y 484,25 FPS en W8A16.
- No cabe en GPU consumer: requiere la NPU Hexagon del QCS6490 para ejecutarse según lo diseñado.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otras conversiones de MobileNetV2 para NPU (por ejemplo, para HTP de otras generaciones o para NPUs de otros fabricantes). El autor enlaza un repositorio de benchmarks cruzados entre NPUs (`github.com/XylolabsInc/npu-benchmarks`) que podría contener comparativas, pero sus cifras no están incluidas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV2-QCS6490 (W8A8) | no disponible (binario 5,52 MB) | no aplica | 678,29 FPS / 1,474 ms en QCS6490 | BSD-3-Clause | Hugging Face (Xylolabs) |
| MobileNetV2-QCS6490 (W8A16) | no disponible (binario 5,53 MB) | no aplica | 484,25 FPS / 2,065 ms en QCS6490 | BSD-3-Clause | Hugging Face (Xylolabs) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia estricta de hardware: los binarios están compilados para Hexagon HTP v68 (QCS6490) y no funcionan en otras NPUs, GPU ni CPU sin recompilación.
- Entrada fija de 224x224 píxeles en RGB; no admite resoluciones variables ni otras modalidades.
- Solo clasificación en las 1000 clases de ImageNet-1K; no es un modelo de propósito general y no puede adaptarse a nuevas clases sin reentrenamiento y recompilación.
- Riesgo de error de clasificación heredado del modelo original: no se han publicado métricas de accuracy top-1/top-5 sobre el conjunto de validación completo, solo paridad top-1 en 16 muestras frente a FP32.
- La cuantización W8A8 reduce la fidelidad numérica (coseno 0,989937 frente a FP32) respecto a W8A16 (0,993184); en aplicaciones sensibles a pequeños cambios de confianza conviene evaluar ambas variantes.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; es necesario conservar el aviso de copyright y la cláusula de no endoso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay historial de mantenimiento ni comunidad que valide su robustez en producción.
- No se documentan sesgos del modelo original de torchvision en la información disponible, aunque al tratarse de un clasificador ImageNet-1K hereda los sesgos de dicho conjunto de datos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MobileNetV2-QCS6490
- MobileNetV2 (torchvision ImageNet-1K): https://pytorch.org/vision/stable/models/mobilenetv2.html
- Benchmarks cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos referenciados en la model card: `BENCHMARKS.md`, `MANIFEST`, `LICENSE`, `NOTICE` y `run_edge_vision_qcs6490.py` dentro del repositorio de Hugging Face.
