# open-edge-platform/running-detection

## Resumen

Running Detection es un caso de uso de analítica de vídeo (Metro Analytics) publicado por open-edge-platform en Hugging Face. No es un modelo de lenguaje, sino un pipeline de detección de objetos, seguimiento multi-objeto y estimación de velocidad que identifica a personas que corren o se desplazan por encima de un umbral configurable. Se construye sobre YOLO26 (Ultralytics, por defecto) o DETR (Facebook, alternativa), exportado a OpenVINO IR y combinado con el tracker `gvatrack` de DLStreamer (filtro de Kalman).

El sistema detecta la clase `person` (clase 0 de COCO), asigna un ID de seguimiento persistente a cada persona entre fotogramas y estima su velocidad a partir del desplazamiento del centro del bounding box. Una persona se marca como "corriendo" cuando la velocidad estimada supera el umbral durante una ventana sostenida breve, lo que suprime el ruido de un solo fotograma. Está pensado para despliegues en CPU, GPU y NPU mediante OpenVINO, con variantes YOLO26n/s/m/l y precisiones FP32, FP16 e INT8.

Su relevancia actual reside en la optimización para edge: cuantización INT8 con NNCF, exportación a OpenVINO IR y soporte de NPU permiten inferencia de alta tasa de fotogramas en hardware de bajo consumo, algo crítico en vigilancia ferroviaria y control de flujos de multitudes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (Ultralytics) o DETR ResNet-50 (Facebook) + tracker `gvatrack` (filtro de Kalman) de DLStreamer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (post-training quantization con NNCF) |
| Idiomas soportados | en (etiqueta declarada; el modelo no procesa texto) |
| Licencia | MIT (repo); los pesos base YOLO26 son AGPL-3.0 y DETR es Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`); pesos fuente PyTorch (Ultralytics / Transformers) |

## Arquitectura y entrenamiento

El pipeline combina dos componentes. El detector es YOLO26, un detector de objetos en tiempo real de Ultralytics entrenado sobre COCO, del que se usan las variantes n, s, m y l con entrada de 640×640 y salida `[1, 300, 6]`. Como alternativa se ofrece DETR ResNet-50, un detector transformer sin NMS entrenado sobre COCO con entrada de 800×800 y salida `[1, 100, 6]`; el script de exportación incrusta la normalización, la decodificación de cajas y el remapeo de clases en el IR de OpenVINO para que ambos modelos produzcan el mismo formato de salida. Sobre las detecciones actúa `gvatrack`, un tracker de filtro de Kalman de DLStreamer que asigna IDs persistentes entre fotogramas.

No se proporcionan datos sobre el número de tokens ni la composición del dataset de entrenamiento (los detectores base se entrenan sobre COCO). La innovación técnica destacable es el pipeline de despliegue: exportación a OpenVINO IR, cuantización INT8 con NNCF usando un fotograma de calibración extraído del vídeo de muestra, y estimación de velocidad por desplazamiento del centro del bounding box con umbral en píxeles por segundo (`RUNNING_SPEED = 250.0`) y ventana de sostenimiento temporal para suprimir el jitter.

## Capacidades

- Detección de objetos de la clase `person` (clase 0 de COCO) en vídeo.
- Seguimiento multi-objeto con IDs persistentes por persona mediante `gvatrack`.
- Estimación de velocidad por track a partir del desplazamiento del centro del bounding box.
- Clasificación de "corriendo" mediante umbral de velocidad sostenido en el tiempo.
- Ejecución en CPU, GPU y NPU mediante OpenVINO.
- Cuantización INT8 con NNCF para despliegue de alto rendimiento en edge.
- Compatibilidad con los samples de OpenVINO y DLStreamer, seleccionando el modelo con la constante `MODEL`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Seguridad en plataformas ferroviarias: detectar personas que corren hacia puertas que se cierran o cruzan la plataforma a toda velocidad, usando el umbral de velocidad y la ventana de sostenimiento para evitar falsos positivos por jitter.
- Detección de incidentes: identificar carreras súbitas que puedan indicar persecuciones, altercados o emergencias, con IDs de track para seguir a la persona implicada entre fotogramas.
- Monitorización de flujo de multitudes: distinguir el paso normal del movimiento anómalamente rápido en vestíbulos y pasillos, desplegando la variante YOLO26n o s en CPU para alta tasa de fotogramas.
- Zonas de velocidad restringida: hacer cumplir áreas de solo caminar en escaleras mecánicas, rampas y escaleras, con el umbral ajustable en píxeles por segundo.
- Despliegue en edge con NPU: usar la precisión FP16 o INT8, compatibles con NPU, para procesar vídeo en dispositivos de bajo consumo sin GPU dedicada.
- Integración en pipelines de vídeo existentes: los samples de OpenVINO y DLStreamer permiten encadenar detección, tracking y estimación de velocidad con `ffmpeg` para codificar la salida.
- Sustitución por licencia permisiva: emplear DETR ResNet-50 (Apache-2.0) en lugar de YOLO26 (AGPL-3.0) cuando la licencia del detector sea un requisito, aceptando menor tasa de fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican cifras de memoria por variante).
- GPU recomendadas: no se especifican modelos concretos; el pipeline declara soporte de CPU, GPU y NPU vía OpenVINO.
- Cabe en GPU de consumo: no se indica explícitamente; las variantes YOLO26n y s están recomendadas para despliegue edge de alta tasa de fotogramas.
- Opciones de despliegue: OpenVINO (runtime principal), DLStreamer con `gvatrack`, y scripts de exportación basados en Ultralytics y Hugging Face Transformers; cuantización INT8 con NNCF.
- Latencia y throughput estimados: no disponibles; la documentación solo indica que YOLO26 ofrece máximo throughput en edge y que DETR es más pesado y corre a menor tasa de fotogramas.
- Requisitos de software: Python 3.11+, `ffmpeg`, y un entorno virtual creado con `--system-site-packages` para acceder a OpenVINO y DLStreamer del sistema.
- Compatibilidad de precisión: FP32 en CPU y GPU (no NPU); FP16 e INT8 en CPU, GPU y NPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (n/s/m/l) | Detector CNN en tiempo real | 640×640 | `[1, 300, 6]` | AGPL-3.0 | Máximo throughput en edge; variantes mayores mejoran recall en escenas densas |
| DETR ResNet-50 | Detector transformer sin NMS | 800×800 | `[1, 100, 6]` | Apache-2.0 | Más pesado y menor tasa de fotogramas; licencia permisiva |
| Running Detection (pipeline) | Detección + tracking + velocidad | Según detector base | Flags de "corriendo" por track | MIT (repo) | Combina detector y `gvatrack`; depende de la licencia del detector base |

No se dispone de comparativas con otros pipelines de detección de carrera en la información proporcionada.

## Limitaciones y advertencias

- El umbral de velocidad se expresa en píxeles por segundo (`RUNNING_SPEED = 250.0`), por lo que depende de la resolución, la perspectiva y la calibración de la cámara; requiere ajuste por emplazamiento.
- La calibración INT8 por defecto usa un único fotograma extraído del vídeo de muestra; para precisión en producción debe sustituirse por un conjunto representativo de fotogramas del sitio de despliegue.
- Solo detecta la clase `person`; no reconoce otros objetos ni actividades distintas de correr.
- Riesgo de falsos positivos y negativos en escenas densas, oclusiones o con movimiento de cámara; las variantes mayores mejoran el recall a costa de rendimiento.
- La licencia del repositorio es MIT, pero los pesos de YOLO26 son AGPL-3.0, lo que impone restricciones importantes para uso comercial y distribución; DETR (Apache-2.0) es la alternativa permisiva.
- No se publican métricas de precisión, sesgos ni benchmarks; no hay datos sobre sesgo demográfico en la detección de personas.
- No procesa texto ni soporta tool calling, agentes o razonamiento multi-paso; las etiquetas de idioma (`en`) no implican capacidades lingüísticas.
- La validación previa se realizó con el stack de desarrollo RC1; conviene revisar la matriz de soporte de dispositivos antes de elegir runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/running-detection
- Documentación de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Paper de DETR: https://arxiv.org/abs/2005.12872
- Script de exportación y cuantización: https://huggingface.co/open-edge-platform/running-detection/resolve/main/export_and_quantize.sh
