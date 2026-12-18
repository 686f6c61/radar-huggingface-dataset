# SyncRoboticai/SyncQP-B16-v1

## Resumen

SyncQP-B16-v1 es un modelo de percepción visual multi-tarea desarrollado por Syncrobotic (SyncRoboticai) y orientado específicamente a robots cuadrúpedos y otras plataformas robóticas con patas. A partir de una única imagen RGB y en un solo pase hacia delante, el modelo predice simultáneamente detección de objetos con máscaras de instancia (242 clases), segmentación semántica (289 clases), profundidad métrica monocular en metros y embeddings de reidentificación de personas. Todas las tareas comparten un único codificador DINOv3 ViT-B/16, de modo que el robot obtiene percepción de objetos, escena y distancia desde un solo modelo PyTorch y un único fichero `safetensors`.

El modelo parte del checkpoint preentrenado `facebook/dinov3-vitb16-pretrain-lvd1689m` y se ajusta de forma multi-tarea sobre conjuntos de datos de detección, segmentación, profundidad y reidentificación. Su relevancia actual radica en consolidar en un único backbone ViT-B/16 varias cabezas que tradicionalmente se despliegan como modelos separados, lo que reduce la huella de memoria y la latencia en el ordenador de a bordo de un robot. El repositorio ocupa aproximadamente 0,5 GB y se distribuye bajo licencia Apache-2.0 con un componente DINOv3 sujeto a su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) DINOv3 como codificador compartido con cuatro cabezas multi-tarea (detección con máscaras, segmentación semántica, profundidad métrica y ReID de personas) |
| Parametros totales | no disponible (backbone ViT-B/16; el recuento exacto de parámetros del conjunto no se indica en la información proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; no procesa texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo procesa imágenes, no texto) |
| Licencia | apache-2.0-with-dinov3-component (Apache-2.0 salvo los pesos del codificador DINOv3, sujetos a la DINOv3 License) |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

SyncQP-B16-v1 emplea un codificador DINOv3 ViT-B/16 (`facebook/dinov3-vitb16-pretrain-lvd1689m`) como backbone compartido, sobre el que se montan cuatro cabezas específicas de tarea: detección de objetos con máscaras de instancia sobre 242 clases, segmentación semántica sobre 289 clases, estimación de profundidad métrica monocular en metros y extracción de embeddings para reidentificación de personas. El pipeline declarado en el repositorio es `image-segmentation` y la librería es PyTorch, con pesos en `safetensors`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta de los datasets de ajuste, ni si se aplicaron técnicas de RLHF, DPO u otras. Los benchmarks declarados cubren COCO 2017, LVIS v1 minival, EntitySeg, SUN RGB-D, COCO-Stuff, ADE20K, MaSS13K, Market-1501, OccScanNet, Virtual KITTI 2 y DIODE outdoor, lo que indica que el ajuste multi-tarea abarca detección, segmentación, profundidad y reidentificación, aunque no se detalla la receta de entrenamiento.

## Capacidades

- Detección de objetos con máscaras de instancia sobre 242 clases en un único pase.
- Segmentación semántica sobre 289 clases.
- Estimación de profundidad métrica monocular en metros (rango evaluado de 0 a 10 m en los benchmarks declarados).
- Extracción de embeddings de reidentificación de personas (person ReID).
- Percepción multi-tarea integrada: objetos, escena y distancia desde una sola imagen RGB y un solo modelo.
- Orientado a robótica cuadrúpeda y plataformas con patas (etiquetas `quadruped`, `legged-robot`, `robot-perception`).
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de texto o audio; es un modelo exclusivamente de visión.

## Casos de uso

- Navegación autónoma de robots cuadrúpedos: el modelo proporciona en un solo pase detección de obstáculos, segmentación de escena y profundidad métrica en metros, lo que permite al robot estimar distancias a obstáculos y planificar trayectorias sin encadenar varios modelos.
- Localización y seguimiento de personas en entornos robóticos: los embeddings de reidentificación (Rank-1 de 91,7 y mAP de 79,2 en Market-1501 según el autor) permiten mantener la identidad de una persona entre fotogramas y cámaras en robots de servicio o vigilancia.
- Percepción de escena en interiores para robots de patas: con mIoU de 56,4 en SUN RGB-D y detección con AP de 57,8 en el mismo conjunto, el modelo es adecuado para segmentar suelos, paredes y mobiliario en interiores.
- Detección y segmentación de objetos en entornos exteriores: los resultados en COCO 2017 (box AP 47,5, mask AP 40,6) y LVIS v1 (box AP 45,0, mask AP 37,8 en 136 clases mapeadas) lo hacen utilizable para inventario visual y evitación de obstáculos en exteriores.
- Análisis de escenas con muchas clases: las 242 clases de detección y 289 de segmentación semántica permiten cubrir categorías finas en aplicaciones de robótica de campo sin modelos adicionales.
- Estimación de distancia para manipulación o aproximación: la profundidad métrica monocular (AbsRel 0,123 y delta1 0,842 en OccScanNet en el rango 0-10 m) sirve para calcular distancias a objetos detectados en tareas de aproximación o agarre.
- Despliegue en plataformas con recursos limitados: al compartir un único backbone ViT-B/16 y un fichero `safetensors` de unos 0,5 GB, el modelo simplifica el pipeline de percepción en el ordenador de a bordo del robot.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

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
| Profundidad métrica | OccScanNet (40 imágenes, 0-10 m) | AbsRel | 0,123 |
| Profundidad métrica | OccScanNet (40 imágenes, 0-10 m) | delta1 | 0,842 |
| Profundidad métrica | OccScanNet (40 imágenes, 0-10 m) | MAE (m) | 0,222 |
| Profundidad métrica | Virtual KITTI 2 (20 imágenes, 0-10 m) | AbsRel | 0,188 |
| Profundidad métrica | Virtual KITTI 2 (20 imágenes, 0-10 m) | delta1 | 0,820 |
| Profundidad métrica | Virtual KITTI 2 (20 imágenes, 0-10 m) | MAE (m) | 1,318 |
| Profundidad métrica | DIODE outdoor (12 imágenes, 0-10 m) | AbsRel | 1,053 |
| Profundidad métrica | DIODE outdoor (12 imágenes, 0-10 m) | delta1 | 0,100 |
| Profundidad métrica | DIODE outdoor (12 imágenes, 0-10 m) | MAE (m) | 4,621 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos benchmarks; los valores anteriores son los del propio modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,5 GB en `safetensors`, por lo que el peso en memoria de los pesos es del orden de cientos de MB, pero no se indica el pico de VRAM con las cabezas multi-tarea activas.
- GPU recomendadas: no se especifican en la información proporcionada.
- Cabe en GPU de consumo: no se indica; el tamaño del backbone ViT-B/16 y el tamaño del repositorio (0,5 GB) sugieren que es viable en GPU de consumo, pero no hay confirmación en los datos disponibles.
- Opciones de despliegue: PyTorch (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables (por ejemplo, otros modelos multi-tarea de percepción robótica o variantes de DINOv3 ajustadas). La comparativa no está disponible.

## Limitaciones y advertencias

- Los benchmarks declarados en el model-index están marcados como `verified: false`, es decir, son resultados del autor no verificados de forma independiente.
- La licencia es `apache-2.0-with-dinov3-component`: el codificador DINOv3 incluido se rige por la DINOv3 License, que puede imponer restricciones adicionales al uso comercial respecto a Apache-2.0 puro; conviene revisar el fichero `LICENSE` del repositorio antes de usarlo en producción.
- El modelo está orientado a percepción robótica y visión por computador; no es un modelo de lenguaje y no procesa texto, por lo que no ofrece generación de texto, razonamiento ni tool calling.
- Los conjuntos de evaluación de profundidad son pequeños (40 imágenes en OccScanNet, 20 en Virtual KITTI 2 y 12 en DIODE outdoor), lo que limita la fiabilidad estadística de esas métricas.
- El rendimiento en profundidad métrica cae notablemente en exteriores (AbsRel 1,053 y delta1 0,100 en DIODE outdoor), por lo que no es fiable para estimación de distancia en escenas exteriores abiertas.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en dominios distintos a los evaluados; en robótica conviene validar el modelo en el entorno real de despliegue.
- No se indica el número de parámetros exacto ni los requisitos de VRAM, lo que dificulta planificar el despliegue sin medirlo directamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SyncRoboticai/SyncQP-B16-v1
- Organización en GitHub: https://github.com/Syncrobotic
- Modelo base: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
