# SyncRoboticai/SyncQP-B16-v1

## Resumen
SyncQP-B16-v1 es un modelo de visión por computador multitarea desarrollado por SyncRoboticai (Syncrobotic), pensado para la percepción de robots cuadrúpedos y otros robots con patas. A partir de una única imagen RGB y en un solo pase directo, predice detección de objetos con máscaras de segmentación de instancias (242 clases), segmentación semántica (289 clases), profundidad métrica monoculo y reidentificación de personas (person ReID). Está construido sobre el encoder DINOv3 ViT-B/16 de Facebook (`facebook/dinov3-vitb16-pretrain-lvd1689m`), con arquitectura Vision Transformer de tipo base (ViT-B/16).

El modelo resuelve la fragmentación típica de los pipelines de percepción robótica, donde detección, segmentación, profundidad y ReID suelen requerir modelos separados y costes de cómputo acumulados. Al unificarlos en un único backbone con cabezas multitarea, reduce la latencia y simplifica el despliegue en plataformas con presupuesto de cómputo limitado. Es relevante ahora porque los robots cuadrúpedos comerciales y de investigación necesitan percepción densa en tiempo real, y porque el modelo sirve de base para investigación en percepción robótica con licencia permisiva salvo el componente DINOv3.

SyncQP-B16-v1 está marcado como archivado en su model card: ha sido sustituido por SyncQP-B16-v2, que añade keypoints humanos y cajas 3D, aunque elimina las máscaras de instancia y restringe sus pesos a investigación no comercial. Este v1 mantiene sus máscaras de instancia y su licencia original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) con encoder DINOv3 y cabezas multitarea |
| Parametros totales | no disponible (backbone ViT-B/16; tamaño de repo 0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas de clases en inglés) |
| Licencia | apache-2.0-with-dinov3-component (Apache-2.0 excepto pesos del encoder DINOv3, sujetos a DINOv3 License) |
| Formato de pesos | safetensors (librería pytorch) |

Otros datos de la ficha: pipeline declarado `image-segmentation`, tarea principal segmentación de imágenes, tamaño del repositorio 0,5 GB, 85 descargas y 1 like en el momento de la consulta, creado el 2026-12-15 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento
El modelo se basa en un Vision Transformer ViT-B/16 inicializado desde el encoder DINOv3 `facebook/dinov3-vitb16-pretrain-lvd1689m`. Sobre ese backbone se añaden cabezas multitarea que producen, en un único pase directo sobre una imagen RGB: detección de objetos con máscaras de instancia (242 clases), segmentación semántica (289 clases), profundidad métrica monoculo y embeddings de reidentificación de personas. La naturaleza multitarea permite compartir representaciones visuales entre tareas densas y de identidad.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO (no aplicables típicamente a visión, pero no confirmadas). Tampoco se especifican innovaciones como decodificación especulativa o atención lineal. Los tags indican entrenamiento multitarea (`multi-task-learning`) y uso en percepción robótica (`robot-perception`, `quadruped`, `legged-robot`). No se dispone de más información sobre el procedimiento de entrenamiento en la documentación proporcionada.

## Capacidades
- Detección de objetos con cajas delimitadoras sobre 242 clases, con máscaras de segmentación de instancias asociadas.
- Segmentación semántica densa sobre 289 clases.
- Estimación de profundidad métrica monoculo (profundidad en metros, no solo relativa).
- Reidentificación de personas (person ReID) mediante embeddings de identidad.
- Percepción multitarea en un único pase directo sobre una imagen RGB.
- Orientado a robótica cuadrúpeda y con patas: percepción para navegación y manipulación en robots legged.
- Procesamiento de imagen con backbone ViT-B/16 preentrenado con DINOv3.
- No se declaran capacidades de generación de texto, tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso
- Navegación de robots cuadrúpedos: el modelo proporciona en un solo pase detección, segmentación semántica y profundidad métrica, lo que permite al robot identificar obstáculos, suelo transitable y distancias reales sin encadenar varios modelos.
- Localización de personas y seguimiento: la combinanción de detección de instancias con ReID permite al robot reconocer y seguir a personas concretas en entornos cambiantes, útil en tareas de asistencia o guiado.
- Mapeo y evitación de obstáculos en interiores: la profundidad métrica (0-10 m) y la segmentación semántica alimentan mapas de ocupación y coste para planificación de trayectorias.
- Inspección de entornos con muchas clases de objetos: con 242 clases de detección y 289 de segmentación semántica, el modelo cubre catálogos amplios para inventario o auditoría visual en robots de inspección.
- Investigación en percepción robótica multitarea: sirve como baseline reproducible sobre DINOv3 para comparar estrategias de cabezas multitarea, destilación o cuantización en plataformas embebidas.
- Análisis de escenas para robótica de servicio: detección de personas y objetos, junto con profundidad, permite decidir interacciones seguras (distancias, presencia humana) en robots de recepción o logística.
- Prototipado rápido de pipelines de percepción: al integrar cuatro tareas en un único modelo y formato safetensors/PyTorch, reduce el tiempo de integración frente a ensamblar detectores, segmentadores, modelos de profundidad y ReID por separado.

## Benchmarks y rendimiento
Los resultados siguientes son los declarados por el autor en el model-index de la model card (no verificados, `verified: false`). No se han publicado otros resultados de benchmarks en la información disponible.

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Detección de objetos | COCO 2017 val | box AP | 47,5 |
| Detección de objetos | COCO 2017 val | box AP50 | 64,1 |
| Detección de objetos | COCO 2017 val | box AP75 | 51,5 |
| Segmentación de instancias | COCO 2017 val | mask AP | 40,6 |
| Segmentación de instancias | COCO 2017 val | mask AP50 | 61,6 |
| Segmentación de instancias | COCO 2017 val | mask AP75 | 43,9 |
| Detección de objetos | LVIS v1 minival (136 clases mapeadas) | box AP | 45,0 |
| Segmentación de instancias | LVIS v1 minival (136 clases mapeadas) | mask AP | 37,8 |
| Detección de objetos | EntitySeg val | box AP | 22,6 |
| Segmentación de instancias | EntitySeg val | mask AP | 20,0 |
| Detección de objetos | SUN RGB-D (sin B3DO) val | box AP | 57,8 |
| Segmentación semántica | COCO-Stuff (171 clases) val | mIoU | 46,9 |
| Segmentación semántica | ADE20K (150 clases) val | mIoU | 43,0 |
| Segmentación semántica | EntitySeg (150 clases) val | mIoU | 41,3 |
| Segmentación semántica | SUN RGB-D (sin B3DO) val | mIoU | 56,4 |
| Segmentación semántica | MaSS13K (6 clases) val | mIoU | 89,2 |
| Reidentificación de personas | Market-1501 test | Rank-1 | 91,7 |
| Reidentificación de personas | Market-1501 test | mAP | 79,2 |
| Profundidad métrica | OccScanNet (40 imágenes retenidas, 0-10 m) | AbsRel | 0,123 |
| Profundidad métrica | OccScanNet (40 imágenes retenidas, 0-10 m) | delta1 | 0,842 |
| Profundidad métrica | OccScanNet (40 imágenes retenidas, 0-10 m) | MAE (m) | 0,222 |
| Profundidad métrica | Virtual KITTI 2 (20 imágenes retenidas, 0-10 m) | AbsRel | 0,188 |
| Profundidad métrica | Virtual KITTI 2 (20 imágenes retenidas, 0-10 m) | delta1 | 0,820 |
| Profundidad métrica | Virtual KITTI 2 (20 imágenes retenidas, 0-10 m) | MAE (m) | 1,318 |
| Profundidad métrica | DIODE outdoor (12 imágenes retenidas, 0-10 m) | AbsRel | 1,053 |
| Profundidad métrica | DIODE outdoor (12 imágenes retenidas, 0-10 m) | delta1 | 0,100 |
| Profundidad métrica | DIODE outdoor (12 imágenes retenidas, 0-10 m) | MAE (m) | 4,621 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita en la documentación. El tamaño del repositorio (0,5 GB) sugiere pesos en precisión de ~16 bits compatibles con GPU consumer, pero el consumo exacto de memoria por las cabezas multitarea no está cuantificado.
- GPU recomendadas: no disponibles; por el tamaño del backbone ViT-B/16, es previsible su ejecución en GPUs de rango medio tipo RTX 4090 o A100/H100 para lotes grandes, aunque no se confirma en la información proporcionada.
- Cabe en GPU consumer: no confirmado en la documentación; el tamaño del checkpoint (0,5 GB) es compatible con tarjetas de 8-16 GB, pero no hay cifras oficiales de consumo.
- Opciones de despliegue: librería declarada PyTorch (`library_name: pytorch`), pesos en safetensors. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no suele aplicarse a modelos de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de comparativas oficiales en la información proporcionada. Se indican alternativas del mismo ecosistema a modo de referencia, sin cifras de rendimiento comparadas porque no constan en la documentación.

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SyncQP-B16-v1 | ViT-B/16 (DINOv3) multitarea | no disponible | apache-2.0-with-dinov3-component | Hugging Face (repo SyncRoboticai/SyncQP-B16-v1) |
| SyncQP-B16-v2 | Multitarea (añade keypoints y cajas 3D, elimina máscaras de instancia) | no disponible | investigación no comercial (según model card) | Hugging Face (repo SyncRoboticai/SyncQP-B16-v2) |
| facebook/dinov3-vitb16-pretrain-lvd1689m | ViT-B/16 DINOv3 base, sin cabezas multitarea | no disponible | DINOv3 License | Hugging Face |

## Limitaciones y advertencias
- Modelo archivado: el autor indica que SyncQP-B16-v1 ha sido sustituido por SyncQP-B16-v2 y que este repositorio ya no se actualiza.
- Licencia dual: el código/parte del modelo es Apache-2.0, pero los pesos del encoder DINOv3 incluidos están sujetos a la DINOv3 License. Es necesario revisar sus condiciones antes de uso comercial.
- El sustituto v2 restringe sus pesos a investigación no comercial y elimina las máscaras de instancia; la licencia de v1 no cambia, pero conviene planificar la migración con cuidado.
- Idioma: etiquetas y documentación en inglés; no se declara soporte multilingüe.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgos ni tasas de falsos positivos. Como modelo de visión, los errores se manifiestan como detecciones espurias, máscaras imprecisas o profundidades mal calibradas fuera del rango 0-10 m.
- Profundidad métrica: los resultados en dominios muy distintos (DIODE outdoor con AbsRel 1,053 y delta1 0,100) indican degradación fuerte fuera de distribución doméstica/robótica; no asumir generalización en exteriores complejos.
- Validación de métricas: todos los resultados del model-index figuran como no verificados (`verified: false`), declarados por el autor.
- Contexto y parámetros exactos del backbone y cabezas no están cuantificados en la model card; conviene medir consumo de memoria y latencia en el hardware objetivo antes de producción.
- Uso previsto robótico: no se especifican salvaguardas de seguridad para aplicaciones donde la percepción alimente decisiones de movimiento; es responsabilidad del integrador añadir capas de seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/SyncRoboticai/SyncQP-B16-v1
- Modelo sustituto v2: https://huggingface.co/SyncRoboticai/SyncQP-B16-v2
- Licencia (archivo LICENSE del repo): https://huggingface.co/SyncRoboticai/SyncQP-B16-v1/blob/main/LICENSE
- Repositorio de la organización: https://github.com/Syncrobotic
- Modelo base: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
