# qualcomm/MediaPipe-Pose-Estimation

## Resumen

MediaPipe-Pose-Estimation es un pipeline de estimación de pose humana publicado por Qualcomm en Hugging Face, con el identificador `qualcomm/MediaPipe-Pose-Estimation`. El modelo predice cajas delimitadoras y esqueletos de pose de cara, manos y torso en una imagen, y se distribuye como un conjunto de artefactos preexportados y optimizados para dispositivos con chipsets Qualcomm (Snapdragon y Dragonwing). Está basado en la implementación de MediaPipe Pose disponible en el repositorio `zmurez/MediaPipePyTorch`.

El repositorio tiene un tamaño de 1,6 GB, se publica bajo licencia Apache 2.0 y se etiqueta con los tags `real_time`, `android`, `keypoint-detection` y `pytorch`. La propuesta de valor no es un modelo generativo, sino un pipeline de visión por computador listo para despliegue en el borde: incluye variantes en ONNX en precisión float y cuantización w8a8, además de binarios precompilados para el runtime QNN de Qualcomm (QAIRT 2.50/2.51 y ONNX Runtime 1.30.0) dirigidos a plataformas móviles y de PC con Snapdragon.

Es relevante ahora porque permite ejecutar detección de keypoints de pose en tiempo real en dispositivos de consumo sin depender de la nube, con artefactos ya compilados para el acelerador neuronal (NPU) de Qualcomm y una vía de exportación reproducible mediante la librería Qualcomm AI Hub Models (versión v0.69.0 referenciada en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de detección de keypoints (MediaPipe Pose; detalles internos de la red no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float y w8a8 (int8 pesos y activaciones) |
| Idiomas soportados | No disponible (tarea de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, ONNX (float y w8a8), PRECOMPILED_QNN_ONNX |

## Arquitectura y entrenamiento

El modelo es un pipeline de visión por computador para detección de keypoints, orientado a la estimación de pose del cuerpo, con predicción de cajas delimitadoras y esqueletos de cara, manos y torso. La model card indica que se basa en la implementación de MediaPipe Pose de `zmurez/MediaPipePyTorch`, pero no detalla la arquitectura interna de la red (capas, número de parámetros, resolución de entrada) ni los datos de entrenamiento empleados.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni sobre procesos de ajuste fino, RLHF o DPO. La innovación técnica destacable no está en el entrenamiento, sino en el despliegue: Qualcomm AI Hub Workbench compila, perfila y evalúa el modelo para distintos chipsets, generando binarios precompilados para el runtime QNN que aprovechan la NPU de los SoC Snapdragon y Dragonwing. El repositorio también permite exportar el modelo con configuraciones personalizadas mediante la librería `qualcomm/ai-hub-models`.

## Capacidades

- Detección de keypoints de pose humana en imágenes: cara, manos y torso.
- Predicción de cajas delimitadoras junto con los esqueletos de pose.
- Inferencia en tiempo real, según el tag `real_time` de la model card.
- Ejecución en dispositivos Android y en plataformas con chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite, X Plus 8-Core, Dragonwing IQ-8275, QCS8550, IQ-9075).
- Ejecución mediante ONNX Runtime (versión 1.30.0) y mediante el runtime QNN de Qualcomm (QAIRT 2.50/2.51).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Seguimiento de ejercicios en aplicaciones móviles: el modelo estima los keypoints del esqueleto en cada fotograma y permite contar repeticiones o corregir la postura de forma local en el teléfono, sin enviar vídeo a la nube.
- Realidad aumentada y filtros en Android: al predecir esqueletos de cara y manos, se puede anclar contenido virtual a los puntos clave en tiempo real usando el binario precompilado para Snapdragon 8 Gen 3 o 8 Elite.
- Análisis ergonómico en el puesto de trabajo: con la variante ONNX w8a8 se puede desplegar en un PC con Snapdragon X Elite para monitorizar posturas durante sesiones de trabajo, con menor huella de memoria que la versión float.
- Control gestual en dispositivos de borde: la detección de keypoints de manos permite implementar interfaces sin contacto en quioscos o paneles industriales con Dragonwing IQ-8275.
- Telemedicina y rehabilitación: el pipeline puede registrar la evolución de la movilidad de un paciente a partir de la pose estimada, ejecutándose en el propio dispositivo para preservar la privacidad del vídeo.
- Prototipado rápido con ONNX: la variante ONNX float universal permite integrar el modelo en un pipeline existente de ONNX Runtime en servidor o escritorio antes de portarlo a un chipset Qualcomm concreto.
- Análisis de vídeo deportivo offline: procesando fotogramas con el modelo en un equipo de escritorio se pueden extraer trayectorias de articulaciones para estudios biomecánicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de "performance summary" con métricas por dispositivo, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 1,6 GB, pero ese tamaño incluye todos los artefactos exportados (ONNX float, ONNX w8a8 y múltiples binarios precompilados por chipset), no el peso de una única variante.
- GPU recomendadas: no se indican GPU de escritorio; el objetivo son las NPU integradas en chipsets Qualcomm Snapdragon y Dragonwing.
- Cabe en dispositivos de consumo: sí, en móviles y PC con Snapdragon (8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, X Elite, X2 Elite, X Plus 8-Core) y en plataformas Dragonwing (IQ-8275, QCS8550, IQ-9075), mediante los binarios PRECOMPILED_QNN_ONNX.
- Opciones de despliegue: ONNX Runtime 1.30.0 (variantes ONNX float y w8a8), runtime QNN de Qualcomm con QAIRT 2.50/2.51, y exportación personalizada con la librería `qualcomm/ai-hub-models` (v0.69.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card remite a Qualcomm AI Hub Workbench para perfilar el modelo en dispositivos alojados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualcomm/MediaPipe-Pose-Estimation | Detección de keypoints de pose | No disponible | No aplica | Apache 2.0 | Hugging Face y Qualcomm AI Hub |
| MediaPipe Pose (Google, implementación original) | Detección de keypoints de pose | No disponible | No aplica | No disponible en la información | Repositorio de MediaPipe |
| zmurez/MediaPipePyTorch | Implementación PyTorch de MediaPipe Pose | No disponible | No aplica | No disponible en la información | GitHub |

La comparativa se limita a las alternativas citadas en la model card (la implementación original de MediaPipe y su port a PyTorch). No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa con otros modelos de estimación de pose como OpenPose o YOLO-Pose.

## Limitaciones y advertencias

- No se detallan sesgos conocidos del modelo en la información disponible; como todo modelo de visión entrenado con datos de personas, puede presentar diferencias de precisión según tono de piel, vestimenta, iluminación o ángulo de cámara, pero no hay datos publicados que lo confirmen.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos en la detección de keypoints con oclusiones, cuerpos parciales o imágenes de baja calidad.
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión sin componente lingüístico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; conviene revisar las licencias de las dependencias (MediaPipe, ONNX Runtime, QAIRT) antes de distribuir en producción.
- Los binarios PRECOMPILED_QNN_ONNX están atados a versiones concretas de QAIRT (2.50) y ONNX Runtime (1.30.0) y a chipsets específicos; un cambio de versión del runtime o de plataforma puede requerir recompilación.
- La model card no documenta la resolución de entrada, el número de keypoints por región ni el formato exacto de salida, por lo que es necesario consultar la librería `ai-hub-models` o el repositorio de referencia para integrarlo.
- El repositorio es grande (1,6 GB) por incluir muchos artefactos; en despliegues reales conviene descargar solo la variante correspondiente al chipset objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MediaPipe-Pose-Estimation
- Repositorio de referencia MediaPipePyTorch: https://github.com/zmurez/MediaPipePyTorch/
- Librería Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/mediapipe_pose
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper citado en los tags (arXiv:2006.10204): https://arxiv.org/abs/2006.10204
- Demo visual del modelo: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mediapipe_pose/web-assets/model_demo.png
