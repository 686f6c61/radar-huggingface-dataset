# RabbitDaisuke/gemx-onnx-fp16

## Resumen

GEM-X ONNX FP16 es una exportación a formato ONNX en precisión FP16 de los modelos Body y Hand del proyecto GEM-X, desarrollado originalmente por NVIDIA Labs (NVlabs). El modelo base, `nvidia/GEM-X`, junto con `nvidia/EgoHand-v1`, forma parte de una familia de modelos orientados a la estimación de pose de cuerpo y manos a partir de imágenes, con salida de parámetros de pose y tokens. Esta ficha describe la exportación publicada por el usuario RabbitDaisuke, no el modelo original.

El repositorio contiene únicamente los artefactos de exportación: ficheros `body_fp16.onnx` y `hand_fp16.onnx`, junto con checkpoints en safetensors convertidos a FP16 y diversos logs de inspección, exportación y cuantización. No se incluyen los ficheros ONNX en FP32, que fueron eliminados durante el proceso para ajustarse al límite de disco de 32 GB de la máquina de exportación (un GitHub Codespace con CPU).

La relevancia de esta publicación es acotada: se trata de un artefacto derivado, sin descargas ni interacciones en el momento de la consulta, pensado como paso intermedio para la construcción de motores TensorRT-RTX en una GPU concreta (RTX 4070 Ti SUPER, CUDA 13.4, TensorRT-RTX 1.7.1.116). No es un modelo de lenguaje ni un modelo generativo de texto, por lo que las secciones habituales sobre contexto, cuantización de pesos LLM o benchmarks de razonamiento no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de estimacion de pose cuerpo/mano; arquitectura interna no descrita en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (exportacion ONNX y checkpoints); FP32 no incluido |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | other (Body: NVIDIA Open Model License; Hand: OpenMDW 1.1; tooling: Apache 2.0) |
| Formato de pesos | ONNX (FP16) y safetensors (FP16) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de GEM-X ni de EgoHand-v1. Lo que se deduce de los artefactos es que se trata de dos redes separadas: un modelo Body que produce parámetros de pose y un token, y un modelo Hand que produce parámetros de pose, un token y, adicionalmente, las salidas `kp2d_mu` y `kp2d_presence` empleadas en la resolución de cámara (camera solve). Ambos se exportaron a ONNX en FP16 mediante el script `run_gemx_onnx.py` sobre el commit `4aef1452e5df171deff4f293c08e643eb450981e` del repositorio NVlabs/GEM-X.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes procesadas, ni sobre si se aplicaron técnicas de ajuste fino como RLHF o DPO (improcedentes en este dominio). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El proceso de exportación incluyó una conversión AutoCast a FP16 y la generación de logs de inspección, comparación y cuantización, pero los detalles de dichas comprobaciones no se recogen en el texto disponible.

## Capacidades

- Estimación de pose corporal a partir de imágenes, con salida de parámetros de pose y un token asociado.
- Estimación de pose de manos, incluyendo parámetros de pose, token y las salidas `kp2d_mu` y `kp2d_presence` para la resolución de cámara.
- Ejecución en formato ONNX, apto para inferencia con runtimes compatibles (ONNX Runtime, TensorRT-RTX).
- Exportación preparada para compilación a motores TensorRT-RTX mediante el comando indicado en la model card.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, por no tratarse de un modelo de lenguaje.
- No se documentan capacidades de visión general más allá de la estimación de pose cuerpo/mano.

## Casos de uso

- Captura de movimiento sin marcadores: el modelo Body permite extraer parámetros de pose de sujetos en vídeo o imagen fija, útil para animación y análisis biomecánico básico.
- Seguimiento de manos en interacción humano-ordenador: el modelo Hand, con sus salidas `kp2d_mu` y `kp2d_presence`, sirve para reconstruir la pose de la mano y resolver la cámara en aplicaciones de realidad aumentada o control gestual.
- Teleoperación de robots: la estimación de pose de cuerpo y manos puede alimentar pipelines de retargeting para brazos robóticos o avatares.
- Análisis ergonómico y deportivo: extracción de poses corporales en grabaciones para estudiar posturas y movimientos, siempre que se respeten las licencias de los pesos.
- Despliegue en producción con TensorRT-RTX: los ficheros ONNX FP16 están pensados para compilarse a motores `.trt` en GPU, lo que facilita la integración en aplicaciones de baja latencia.
- Investigación en visión por computador: reproducción de experimentos sobre GEM-X partiendo de artefactos ONNX en lugar de los checkpoints originales, útil cuando se dispone de un runtime ONNX pero no del framework de origen.
- Prototipado en entornos sin GPU de gran capacidad: al ser FP16 y estar en ONNX, puede ejecutarse en runtimes de CPU o GPU modesta para validar pipelines antes de compilar a TensorRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (por ejemplo, error de pose en milímetros o porcentaje de keypoints correctos) ni comparaciones con otros modelos de estimación de pose.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,5 GB en total, pero ese tamaño incluye checkpoints safetensors, ONNX y logs, no solo los pesos necesarios en memoria.
- GPU recomendadas: la model card menciona una RTX 4070 Ti SUPER (16 GB de VRAM) como máquina de destino para compilar los motores TensorRT-RTX con CUDA 13.4 y TensorRT-RTX 1.7.1.116. No se indican otras GPU.
- ¿Cabe en GPU de consumo? Probablemente sí en una RTX 4070 Ti SUPER según el flujo descrito por el autor, pero no se aportan cifras de VRAM reales por modelo.
- Opciones de despliegue: ONNX Runtime, TensorRT-RTX (compilación a motores `.trt` con `--memPoolSize=tacticSharedMem:48K`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de estimación de pose (por ejemplo, familias como MediaPipe, SMPL-based o similares), ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Artefacto derivado y no oficial: se trata de una exportación de terceros (RabbitDaisuke) a partir del código de NVlabs, no de una publicación oficial de NVIDIA.
- Sin ficheros FP32: la model card indica explícitamente que los ONNX en FP32 se eliminaron tras la conversión AutoCast, por lo que no es posible comparar precisiones dentro de este repositorio.
- Detector YOLOX-X HumanArt no incluido: la model card advierte que su estado de uso comercial no está verificado, lo que puede impedir un pipeline completo solo con este repositorio.
- Licencias mixtas: los pesos Body usan la NVIDIA Open Model License y los Hand la OpenMDW 1.1; el tooling es Apache 2.0. Cualquier uso comercial debe verificar cada componente por separado.
- Sin datos de sesgo, alucinación o robustez: al no ser un modelo de lenguaje, los riesgos típicos de sesgo textual no aplican, pero tampoco se documentan sesgos demográficos o de dominio en la estimación de pose.
- Sin métricas de calidad: no hay benchmarks publicados, por lo que no se puede garantizar el rendimiento en producción.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la validación comunitaria del artefacto.
- Dependencia de versiones concretas: el flujo de compilación a TensorRT-RTX se documenta para CUDA 13.4 y TensorRT-RTX 1.7.1.116; otras versiones pueden requerir ajustes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RabbitDaisuke/gemx-onnx-fp16
- Repositorio de código de GEM-X (NVlabs): https://github.com/NVlabs/GEM-X
- Commit de referencia de la exportación: `4aef1452e5df171deff4f293c08e643eb450981e` (en el repositorio anterior)
- Modelo base Body: https://huggingface.co/nvidia/GEM-X
- Modelo base Hand: https://huggingface.co/nvidia/EgoHand-v1
