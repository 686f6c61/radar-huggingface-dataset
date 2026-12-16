# open-edge-platform/motion-tracking

## Resumen

Motion Tracking es una solución de analítica de vídeo para el sector del transporte metropolitano, publicada por open-edge-platform (Intel) en Hugging Face. No es un modelo generativo, sino un pipeline de detección de objetos combinada con seguimiento multiobjeto (multi-object tracking, MOT) que asigna identificadores persistentes (`track_id`) a cada objeto detectado a lo largo de los fotogramas de un vídeo.

El sistema se apoya en un detector de objetos en tiempo real (YOLO26 de Ultralytics, por defecto, o DETR de Facebook como alternativa) exportado a OpenVINO IR y, opcionalmente, cuantizado a INT8 con NNCF. El seguimiento se realiza mediante el elemento `gvatrack` de DLStreamer, con un tracker basado en filtro de Kalman (`short-term-imageless`) o, alternativamente, Deep SORT con un modelo de extracción de características para reidentificación.

Su relevancia radica en que permite desplegar analítica de trayectorias, medición de tiempos de permanencia y disparo de eventos por zona sobre hardware de borde (CPU, GPU y NPU de Intel) sin necesidad de infraestructura de GPU dedicada, algo útil para estaciones de metro, intersecciones y entornos industriales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (CNN, por defecto) o DETR ResNet-50 (transformer, alternativa) + tracker Kalman (`gvatrack`) o Deep SORT |
| Parametros totales | No disponible (depende de la variante: `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` o `detr-resnet-50`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision con NNCF) |
| Idiomas soportados | Inglés (etiqueta de idioma `en`; las clases son las 80 de COCO) |
| Licencia | MIT (repositorio); el modelo base YOLO26 es AGPL-3.0 y DETR es Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`), exportado desde PyTorch |

## Arquitectura y entrenamiento

El pipeline combina dos etapas. La primera es un detector de objetos: YOLO26 (variantes `n`, `s`, `m`, `l`, con entrada de 640 x 640 y salida `[1, 300, 6]`) o DETR ResNet-50 (entrada de 800 x 800, salida `[1, 100, 6]`, sin NMS). El script de exportación embebe en el IR de OpenVINO la normalización, la decodificación de cajas y el remapeo de clases de DETR, de modo que ambos detectores producen el mismo formato de salida y los mismos identificadores de clase. La segunda etapa es el tracker: `gvatrack` de DLStreamer con `tracking-type=short-term-imageless` (filtro de Kalman sin datos de imagen) o `tracking-type=deep-sort` con un modelo de extracción de características como `mars-small128` para reidentificación más robusta.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicó RLHF o DPO, ya que no es un modelo de lenguaje. Los detectores base se entrenaron sobre COCO (80 clases). La cuantización INT8 se realiza mediante cuantización post-entrenamiento de NNCF. No se mencionan innovaciones como decodificación especulativa ni atención lineal.

## Capacidades

- Detección de objetos en tiempo real sobre las 80 clases de COCO (configurable).
- Seguimiento multiobjeto con identificadores persistentes (`track_id`) entre fotogramas.
- Generación de trayectorias por objeto para análisis de caminos y cálculo de tiempos de permanencia.
- Disparo de eventos basados en zonas (entrada o salida de áreas definidas).
- Ejecución en CPU, GPU y NPU mediante OpenVINO.
- Integración con pipelines de DLStreamer (`gvadetect` + `gvatrack`).
- Soporte de dos detectores intercambiables (YOLO26 y DETR) con el mismo contrato de salida.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión multimodal, tool calling ni agentes.

## Casos de uso

- Análisis de trayectorias de peatones en estaciones de metro: el pipeline asigna un `track_id` persistente a cada persona y registra su recorrido, lo que permite optimizar flujos de circulación y detectar cuellos de botella.
- Medición de tiempos de permanencia (dwell-time): al mantener el identificador entre fotogramas, se puede calcular cuánto tiempo permanece cada individuo en una zona concreta, útil para estudios de ocupación y seguridad.
- Detección de eventos por zona: se configuran áreas de interés y el sistema dispara alertas cuando un objeto rastreado entra o sale, aplicable a control de accesos o zonas restringidas.
- Analítica de flujo de tráfico en intersecciones: el seguimiento de vehículos permite ajustar tiempos de semáforo y estimar volúmenes de tráfico.
- Reconstrucción forense de incidentes: las trayectorias almacenadas permiten revisar a posteriori el recorrido de objetos tras un evento.
- Despliegue en borde con alto FPS: las variantes `yolo26n` y `yolo26s` en FP16 o INT8 sobre CPU, GPU o NPU de Intel permiten procesar vídeo en tiempo real sin GPU dedicada.
- Integración en pipelines de vídeo con DLStreamer: el uso de `gvadetect` y `gvatrack` facilita encadenar detección y seguimiento dentro de aplicaciones GStreamer existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ejecutarse en OpenVINO sobre CPU, GPU o NPU, el consumo depende de la variante y la precisión. Las variantes `yolo26n` y `yolo26s` en FP16 o INT8 están pensadas para despliegue en borde de alto FPS.
- GPU recomendadas: no se especifican modelos concretos; el soporte abarca CPU, GPU y NPU de Intel a través de OpenVINO.
- Cabe en GPU de consumo: no disponible (no se indican modelos de GPU de consumo concretos).
- Opciones de despliegue: OpenVINO (IR), DLStreamer (`gvadetect` + `gvatrack`), exportación desde PyTorch con Ultralytics o Hugging Face Transformers, cuantización con NNCF. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; la model card indica que YOLO26 ofrece el máximo throughput en dispositivos de borde y que DETR es más pesado y funciona a menor tasa de fotogramas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | Detector CNN | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Máximo throughput en borde; variantes `n`, `s`, `m`, `l` |
| DETR ResNet-50 | Detector transformer | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Sin NMS; más pesado y menor FPS; licencia permisiva |

No se dispone de comparativas con otros pipelines de seguimiento multiobjeto en la información proporcionada.

## Limitaciones y advertencias

- La licencia del repositorio es MIT, pero el modelo base YOLO26 (opción por defecto) está bajo AGPL-3.0, lo que impone obligaciones de copyleft para uso comercial; DETR (Apache-2.0) es la alternativa permisiva.
- El tracker por defecto (`short-term-imageless`) es un filtro de Kalman sin datos de imagen, por lo que la reidentificación tras oclusiones prolongadas puede ser limitada; se recomienda Deep SORT con `mars-small128` cuando se requiera robustez.
- El detector DETR es más pesado y ofrece menor tasa de fotogramas que YOLO26.
- Las clases detectadas por defecto son las 80 de COCO; usos fuera de ese conjunto requieren configuración o reentrenamiento.
- El idioma soportado es inglés y las etiquetas de clase están en inglés.
- No se han publicado benchmarks ni métricas de precisión en la información disponible, por lo que el rendimiento real debe validarse en el escenario de despliegue.
- La validación previa se realizó con el stack de desarrollo RC1, lo que puede implicar dependencias no estables.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/motion-tracking
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Paper DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
