# zymogen/rtmo-m-onnx

## Resumen

RTMO-m (ONNX) es una exportación a formato ONNX del modelo RTMO-m de OpenMMLab, una familia de estimadores de pose humana "en una sola etapa" (single-stage) desarrollada dentro del proyecto mmpose. El modelo original es obra de OpenMMLab y la exportación a ONNX corresponde a Xenova (Hugging Face); el repositorio `zymogen/rtmo-m-onnx` es una copia sin modificaciones publicada por Zymogen Studio para garantizar una fuente estable de descarga.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue, no de un modelo de lenguaje: un único fichero `model.onnx` de aproximadamente 89,3 MB (85 MiB) listo para ejecutarse en el runtime ONNX Runtime en CPU o GPU, sin dependencias de PyTorch. RTMO resuelve la estimación de pose multi-persona en tiempo real sin necesidad de un detector de personas separado, lo que simplifica el pipeline en aplicaciones de visión por computador.

Al no disponer de model card técnica del autor en este repositorio, varios campos de especificaciones (parámetros exactos, contexto, idiomas) figuran como "no disponible". Toda la información fiable procede del README del repositorio y de los enlaces al proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMO (estimador de pose single-stage basado en FCOS/ResNet, no disponible el detalle de backbone en la informacion proporcionada) |
| Parametros totales | no disponible (el fichero ONNX ocupa 89.291.929 bytes) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (solo se distribuye el export ONNX sin cuantizar) |
| Idiomas soportados | no disponible (modelo de vision, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

RTMO (Real-Time Multi-person Pose Estimation) es un modelo de estimación de pose humana multi-persona de una sola etapa desarrollado por OpenMMLab en el proyecto mmpose. A diferencia de los pipelines clásicos en dos etapas (detector de personas y luego estimador de pose por persona), RTMO formula la estimación de pose como una tarea de detección directa sobre la imagen completa, lo que reduce la latencia y simplifica el despliegue. La variante "m" corresponde al tamaño medio de la familia y está exportada por Xenova a ONNX.

No se dispone en la información proporcionada de los detalles de entrenamiento: número de tokens o imágenes, composición del dataset (COCO, CrowdPose u otros), ni si se aplicaron técnicas de refinamiento post-entrenamiento. El repositorio no incluye información sobre innovaciones específicas más allá de lo que documenta el proyecto original de mmpose. Para esos datos deben consultarse los enlaces a OpenMMLab y a Xenova incluidos en la sección de enlaces.

## Capacidades

- Estimación de pose humana multi-persona en una sola etapa sobre imágenes o fotogramas.
- Salida de puntos clave (keypoints) por persona detectada; el número exacto de keypoints no se especifica en la información disponible (el estándar en RTMO/COCO es 17).
- Inferencia en tiempo real sobre CPU o GPU mediante ONNX Runtime, sin requerir PyTorch.
- Ejecución independiente del framework: el fichero ONNX puede integrarse en aplicaciones C++, Python, JavaScript o móviles con un runtime compatible.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de texto; su dominio es exclusivamente visual.

## Casos de uso

- Análisis de video en tiempo real para gimnasios y entrenamiento físico: el modelo procesa fotogramas consecutivos con ONNX Runtime en CPU/GPU y devuelve los keypoints por persona sin un detector previo, lo que simplifica el pipeline de corrección postural.
- Monitorización de seguridad industrial: sobre cámaras IP, el modelo detecta la postura de varios operarios a la vez y permite alertar sobre caídas o posturas de riesgo en entornos de planta.
- Aplicaciones de realidad aumentada y efectos sobre imagen: al ser un modelo ONNX ligero (~89 MB), se integra en aplicaciones web (ONNX Runtime Web) o móviles para superponer esqueletos sobre el usuario en tiempo real.
- Análisis deportivo y biomecánico: extracción de keypoints por fotograma para calcular ángulos articulares y métricas de movimiento en grabaciones de entrenamiento.
- Control por gestos en interfaces sin ratón: el modelo proporciona la posición de hombros, codos y muñecas necesaria para reconocer gestos en aplicaciones de accesibilidad o presentaciones.
- Investigación en visión por computador y benchmarking de pose: al ser una exportación estable y reproducible (con SHA-256 documentado), es adecuado como referencia para comparar pipelines de inferencia ONNX frente a las implementaciones originales de PyTorch.
- Integración en sistemas embebidos o edge: el tamaño reducido y el formato ONNX permiten desplegar inferencia en dispositivos con recursos limitados mediante ONNX Runtime o runtimes compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de precisión (AP sobre COCO, CrowdPose u otros) ni de velocidad (FPS, latencia) para la exportación ONNX. Para resultados de referencia deben consultarse los enlaces al proyecto RTMO de mmpose y al repositorio de Xenova.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con un fichero ONNX de ~89 MB (≈85 MiB), el modelo cabe holgadamente en GPU de gama consumer.
- GPU recomendadas: no disponibles; cualquier GPU con soporte CUDA/ROCm compatible con ONNX Runtime (RTX 3060 o superior, T4, A100, H100) podría ejecutarlo, aunque no se aportan datos de latencia.
- Cabe en GPU consumer: sí, por tamaño de artefacto; no se especifica el rendimiento.
- Opciones de despliegue: ONNX Runtime (CPU/CUDA/DirectML/Web), y runtimes compatible ONNX; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTMO-m (ONNX) (este repo) | ONNX | no disponible (~89 MB) | no aplica | Apache-2.0 | Hugging Face |
| RTMO-m original (OpenMMLab / mmpose) | PyTorch | no disponible | no aplica | Apache-2.0 | GitHub mmpose |
| RTMO-m (Xenova) | ONNX | no disponible | no aplica | Apache-2.0 | Hugging Face |
| RTMPose (mmpose) | PyTorch | no disponible | no aplica | Apache-2.0 | GitHub mmpose |

Este repositorio es una copia de RTMO-m (Xenova) que a su vez exporta RTMO-m (OpenMMLab). La comparación significativa es con el original en PyTorch (requiere el stack de mmpose) y con variantes de la misma familia (RTMPose, RTMO de otros tamaños) cuyos datos concretos no están disponibles en esta búsqueda.

## Limitaciones y advertencias

- Es un artefacto de despliegue: no incluye código de preprocesado ni postprocesado (normalización, NMS, decodificación de keypoints), que deben implementarse a partir de la documentación de mmpose.
- No se documentan sesgos del dataset de entrenamiento; como modelo de visión, su precisión depende de la distribución de entornos, iluminación y oclusiones vista en entrenamiento (no especificada aquí).
- Riesgo de fallos en escenas con muchas personas muy solapadas o con cuerpos parcialmente ocultos; sin benchmark publicado no puede cuantificarse la degradación.
- Licencia Apache-2.0 permite uso comercial con atribución y aviso de cambios; aun así, el autor pide explícitamente citar y enlazar a los autores originales (OpenMMLab y Xenova) en lugar de a este repositorio.
- Las descargas y likes son 0 al momento de la consulta; el repositorio es una copia recién creada sin verificación independiente de integridad más allá del SHA-256 documentado del fichero.
- No debe asumirse ninguna capacitación de texto, agente o tool calling; cualquier uso fuera de estimación de pose no está respaldado por la documentación.
- El tamaño del repositorio (0,1 GB) contiene un único archivo `model.onnx`; no hay configuraciones de entrada/salida ONNX documentadas en la model card, por lo que la firma del tensor debe inspeccionarse antes de integrar el modelo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zymogen/rtmo-m-onnx
- Fuente original de la exportación: https://huggingface.co/Xenova/RTMO-m
- Fichero original (commit fijado): https://huggingface.co/Xenova/RTMO-m/resolve/3aba1280472b98ee2bf663482e27e243038d23fe/onnx/model.onnx
- Proyecto RTMO en mmpose: https://github.com/open-mmlab/mmpose/tree/main/projects/rtmo
- Perfil del autor: https://huggingface.co/zymogen
