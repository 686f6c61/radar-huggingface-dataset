# zymogen/rtmo-s-onnx

## Resumen

RTMO-s (ONNX) es una exportación a formato ONNX del modelo RTMO-s de OpenMMLab, una familia de estimadores de pose humana en tiempo real perteneciente al proyecto mmpose. El repositorio, publicado por Zymogen Studio, es una copia sin modificaciones del export realizado originalmente por Xenova, mantenida para garantizar una fuente de descarga estable.

El modelo resuelve el problema de la estimación de pose multi-persona en una sola etapa, combinando la detección de personas y la predicción de puntos clave en un único pase de red, lo que permite inferencias en tiempo real sin depender de detectores externos de personas. El artefacto publicado pesa aproximadamente 39,6 MB (`model.onnx`), lo que lo hace apto para despliegues en CPU y GPUs de gama media.

Su relevancia radica en su distribución en ONNX, formato portable y compatible con múltiples runtimes (ONNX Runtime, TensorRT, OpenVINO, etc.), y en su licencia Apache 2.0, que permite uso comercial y modificación sin restricciones copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMO (estimación de pose multi-persona en una etapa, basada en detector de OpenMMLab) |
| Parametros totales | No disponible (tamaño del fichero ONNX: 39.636.400 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de visión, no tiene ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (el repo solo contiene el export ONNX en precisión original, presumiblemente FP32) |
| Idiomas soportados | No disponible (modelo de visión sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

RTMO (Real-Time Multi-person Pose Estimation) es una arquitectura de estimación de pose multi-persona en una sola etapa desarrollada por OpenMMLab para el proyecto mmpose. A diferencia de los enfoques en dos etapas (detector + estimador por persona), RTMO predice directamente las poses de múltiples personas en una sola pasada de red, lo que reduce la latencia y simplifica los pipelines de despliegue. La variante "s" corresponde a la versión pequeña de la familia.

Los detalles concretos sobre datos de entrenamiento, número de tokens o imágenes, composición del dataset y técnicas de ajuste (RLHF/DPO no aplican al ser un modelo de visión) no están disponibles en la información proporcionada. El repositorio no incluye información adicional sobre el proceso de exportación a ONNX más allá de la procedencia del fichero.

## Capacidades

- Estimación de pose humana multi-persona en una sola etapa.
- Detección implícita de personas integrada en la predicción de puntos clave.
- Inferencia en tiempo real (diseño optimizado para velocidad).
- Ejecución mediante ONNX Runtime y otros runtimes compatibles con ONNX (TensorRT, OpenVINO).
- Capacidades multilingües: no aplica (modelo de visión).
- Tool calling, agentes y razonamiento multi-paso: no aplica.
- Capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Análisis deportivo automatizado: el modelo puede extraer poses de varios atletas en un fotograma o vídeo para calcular ángulos articulares, trayectorias o posturas, aprovechando la detección multi-persona en una etapa.
- Seguridad y vigilancia: monitorización de posturas anómalas (caídas, agresiones) en vídeo en directo, con inferencia en CPU o GPU de gama media gracias al tamaño reducido del artefacto ONNX (39,6 MB).
- Interacción humano-máquina y control por gestos: extracción de puntos clave en tiempo real para sistemas de captura de movimiento sin marcadores, sistemas de control por pose o animación de avatares.
- Rehabilitación y fisioterapia: seguimiento de ejercicios y corrección postural en aplicaciones clínicas o de telerehabilitación, con despliegue local mediante ONNX Runtime.
- Producción audiovisual y Motion Capture: pipeline de captura de movimiento económica para animación 3D, usando múltiples ángulos de cámara y fusión posterior.
- Aplicaciones móviles y edge: despliegue en dispositivos con recursos limitados (móviles, Raspberry Pi, NPUs) gracias al formato ONNX y al tamaño compacto del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del fichero ONNX (39,6 MB) se espera un consumo de memoria reducido, apto para CPU y GPUs de gama media.
- GPU recomendadas: no disponible.
- Compatibilidad con consumer GPU: previsiblemente sí, dado el tamaño reducido del modelo y el formato ONNX, aunque no hay datos explícitos en la información disponible.
- Opciones de despliegue: ONNX Runtime, TensorRT, OpenVINO y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos comparativos con otros modelos de estimación de pose.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual (modelo de visión), pero los puntos clave pueden ser imprecisos en escenarios de oclusión, multitudes o posturas inusuales.
- Limitaciones de contexto o idioma: no aplica (modelo de visión).
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial y modificación; requiere atribución y conservación del aviso de licencia.
- El repositorio es una copia sin modificaciones del export original de Xenova; la responsabilidad sobre el modelo recae en los autores originales de OpenMMLab. El mantenedor recomienda citar y enlazar la fuente original en lugar de este repositorio.
- No se especifica la precisión numérica del ONNX (FP32/FP16/INT8) en la información disponible; conviene verificarla antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zymogen/rtmo-s-onnx
- Repositorio original del export (Xenova/RTMO-s): https://huggingface.co/Xenova/RTMO-s
- Proyecto RTMO en mmpose: https://github.com/open-mmlab/mmpose/tree/main/projects/rtmo
- Perfil de Zymogen Studio: https://huggingface.co/zymogen
