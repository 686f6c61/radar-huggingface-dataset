# software-mansion/YOLO26-pose-ExecuTorch

## Resumen

YOLO26-pose-ExecuTorch es el paquete de exportación del modelo YOLO26 en su variante de estimación de pose (keypoint detection), empaquetado como programas `.pte` de ExecuTorch para su ejecución en dispositivo dentro de la librería React Native ExecuTorch. Lo publica Software Mansion, el equipo detrás de React Native ExecuTorch, y el modelo original procede de Ultralytics (YOLO26, tarea pose).

El repositorio no contiene pesos en formato convencional (safetensors o GGUF), sino binarios `.pte` listos para inferencia on-device en móviles y dispositivos embebidos, con tres backends (Vulkan, CoreML y XNNPACK) y tres resoluciones de entrada (384, 512 y 640 píxeles). La relevancia actual reside en que permite ejecutar detección de puntos clave (pose) localmente, sin depender de la nube, en aplicaciones React Native, con variantes cuantizadas en int8 que reducen el tamaño a unos 6,7 MB por fichero.

El modelo base es la variante `n` (nano) de YOLO26-pose, por lo que el repositorio está orientado a inferencia ligera en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-pose (variante nano, red de detección de keypoints de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (Vulkan y CoreML), fp32 e int8 estático PT2E con pesos per-channel (XNNPACK) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ExecuTorch `.pte` (programas compilados para el runtime ExecuTorch v1.4.1) |

## Arquitectura y entrenamiento

Se trata de un modelo de visión por computador para estimación de pose, basado en la arquitectura YOLO26 de Ultralytics en su tarea `pose`. El repositorio no documenta detalles del entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO u otras técnicas), por lo que esa información no está disponible en el material proporcionado.

La innovación técnica destacable del paquete es la exportación multiplataforma a ExecuTorch con tres backends y tres resoluciones. Para la variante XNNPACK int8 se aplica cuantización estática PT2E con pesos per-channel, manteniendo en fp32 la primera convolución, las salidas del neck (capas 16, 19 y 22) y la cabeza de pose, lo que limita la pérdida de precisión. El backend MLX fue exportado pero no publicado; el repositorio incluye un `NOTES.md` que documenta el motivo.

## Capacidades

- Detección de puntos clave (keypoints) sobre personas en imágenes, tarea `keypoint-detection`.
- Inferencia on-device mediante el runtime ExecuTorch, sin necesidad de servidor.
- Ejecución en React Native a través de la librería React Native ExecuTorch.
- Tres resoluciones de entrada seleccionables (384, 512 y 640 píxeles) para equilibrar precisión y coste computacional.
- Backends diferenciados: Vulkan (GPU en Android y otros), CoreML (Apple) y XNNPACK (CPU).
- Variantes cuantizadas en int8 para reducir huella de memoria y tamaño de fichero.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Aplicaciones móviles de fitness y entrenamiento: el modelo detecta la pose del usuario en tiempo real en el dispositivo con la variante Vulkan fp16 o CoreML fp16, sin enviar vídeo a la nube, lo que reduce latencia y preserva la privacidad.
- Análisis ergonómico en el puesto de trabajo: con la resolución 640 y la variante XNNPACK fp32 se obtiene mayor precisión (56,55 OKS mAP) para evaluar posturas en imágenes capturadas por cámara.
- Rehabilitación y fisioterapia: seguimiento de ejercicios mediante keypoints en apps React Native, usando la variante int8 (6,7 MB) para caber en dispositivos de gama media.
- Control gestual en interfaces: la resolución 384 con Vulkan fp16 (5,8 MB) permite baja latencia en detección de postura para interacción en tiempo real.
- Deporte y análisis de movimiento: procesamiento por lotes de vídeo en servidor o dispositivo con la variante 640 para extraer esqueletos y métricas de movimiento.
- Sistemas de seguridad y monitorización: detección de caídas o posturas anómalas en cámaras locales, aprovechando la ejecución on-device con XNNPACK int8 en CPU.
- Prototipado en React Native: integración directa mediante la constante del registro de modelos de la librería, útil para validar pipelines de pose antes de optimizar.

## Benchmarks y rendimiento

El repositorio publica resultados de COCO keypoint (OKS) mAP50-95 sobre las primeras 500 imágenes de val2017, comparando fp32 e int8 en XNNPACK:

| Resolución | fp32 | int8 |
|---|---|---|
| 384 | 46,08 | 45,32 |
| 512 | 52,53 | 51,82 |
| 640 | 56,55 | 56,13 |

No se han publicado resultados de benchmarks para los backends Vulkan ni CoreML en la información disponible.

## Requisitos de hardware

- Tamaño de los ficheros: 5,8 MB (Vulkan fp16), 6,5 MB (CoreML fp16), 11,4 MB (XNNPACK fp32) y 6,7 MB (XNNPACK int8); el repositorio completo ocupa 0,2 GB.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los binarios, el consumo es bajo y apto para dispositivos móviles.
- GPU recomendadas: no disponible; el backend Vulkan apunta a GPU de Android y el backend CoreML a Apple (ANE/GPU).
- Cabe en GPU de consumo y en móviles: sí, por el tamaño reducido de las variantes (nano) y la orientación on-device del paquete.
- Opciones de despliegue: runtime ExecuTorch v1.4.1, librería React Native ExecuTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio paquete ofrece tres resoluciones y tres backends del mismo modelo base, pero no se incluyen comparativas con otras familias de estimación de pose (por ejemplo, otras variantes de YOLO-pose o MediaPipe Pose) con parámetros, contexto o licencia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red; el uso comercial en productos propietarios requiere evaluar el cumplimiento o contactar con el titular.
- Compatibilidad estricta con ExecuTorch v1.4.1: el runtime no garantiza compatibilidad hacia adelante, por lo que versiones más antiguas pueden fallar al cargar los `.pte`.
- El backend MLX no está publicado; solo se incluye una nota explicativa del fallo.
- La cuantización int8 reduce ligeramente la precisión (pérdidas de entre 0,42 y 0,76 puntos OKS mAP según resolución).
- El modelo es la variante nano, orientada a eficiencia; no se documentan sesgos específicos, riesgo de alucinación ni limitaciones de idioma (no aplican a un modelo de visión).
- No se documentan requisitos de memoria ni latencias, lo que dificulta planificar despliegues en producción sin pruebas propias.
- Al ser un modelo de estimación de pose, su rendimiento depende de la resolución de entrada y de las condiciones de la imagen; no se detallan límites de escena u oclusión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/software-mansion/YOLO26-pose-ExecuTorch
- Modelo original YOLO26 pose (Ultralytics): https://docs.ultralytics.com/tasks/pose/
- Librería React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Nota del backend MLX no publicado: https://huggingface.co/software-mansion/react-native-executorch-yolo26-pose/blob/main/mlx/NOTES.md
