# SyncRoboticai/SyncQP-B16-v1

## Resumen

SyncQP-B16-v1 es un modelo de percepción visual multi-tarea desarrollado por Syncroboticai, orientado a robots cuadrúpedos y otras plataformas con patas. A partir de una única imagen RGB y en un solo pase forward, predice detección de objetos con máscaras de instancia (242 clases), segmentación semántica (289 clases), profundidad métrica monocular en metros y embeddings de reidentificación de personas. Todas las tareas comparten un único encoder ViT-B/16 de DINOv3, de modo que el robot obtiene percepción de objetos, escena y distancia desde un solo modelo PyTorch y un único fichero safetensors.

El modelo se apoya en el backbone preentrenado facebook/dinov3-vitb16-pretrain-lvd1689m, sobre el que se añaden cuatro cabezas específicas. El repositorio ocupa 0,5 GB, lo que resulta manejable para despliegue en plataformas robóticas con recursos limitados. Su relevancia radica en consolidar en una sola red tareas que tradicionalmente requieren varios modelos independientes (detección, segmentación, profundidad y ReID), reduciendo la latencia y la complejidad de integración en pipelines de percepción embarcada.

La licencia es MIT con un componente DINOv3 sujeto a la DINOv3 License, lo que condiciona el uso comercial del encoder. El modelo está etiquetado para inglés y su pipeline declarado es image-segmentation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) DINOv3 con cuatro cabezas multi-tarea |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | mit-with-dinov3-component (MIT excepto los pesos del encoder DINOv3, bajo DINOv3 License) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea un encoder ViT-B/16 de la familia DINOv3 (base facebook/dinov3-vitb16-pretrain-lvd1689m) como tronco compartido. Sobre las características de ese encoder se conectan cuatro cabezas: detección de objetos con máscaras de instancia sobre 242 clases, segmentación semántica con logits por píxel sobre 289 clases (taxonomía universal fusionada de varios datasets), profundidad métrica monocular por píxel en metros (z-depth de cámara) y embeddings de reidentificación de personas. El diseño permite un único pase forward para las cuatro tareas.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de visión). La model card menciona que la taxonomía semántica de 289 clases se obtuvo fusionando varios datasets, y que las evaluaciones de profundidad se realizan en rangos de 0 a 10 metros. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Detección de objetos con máscaras de instancia sobre 242 clases en una sola imagen RGB.
- Segmentación semántica por píxel sobre 289 clases con taxonomía universal.
- Estimación de profundidad métrica monocular en metros (z-depth de cámara), evaluada en el rango 0-10 m.
- Reidentificación de personas (person ReID) mediante embeddings.
- Percepción multi-tarea en un único pase forward con encoder compartido.
- Orientado a robótica cuadrúpeda y plataformas con patas (percepción de objetos, escena y distancia).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües más allá del etiquetado en inglés.

## Casos de uso

- Navegación de robots cuadrúpedos: el modelo proporciona en un solo pase detección de obstáculos, segmentación de escena y profundidad métrica, lo que permite al robot planificar trayectorias y evitar colisiones sin encadenar varios modelos.
- Percepción de escena en interiores: con segmentación semántica de 289 clases y profundidad métrica, el robot puede identificar superficies transitables, muebles y obstáculos, y estimar distancias reales en metros para la toma de decisiones.
- Seguimiento y reidentificación de personas: los embeddings de ReID permiten al robot reconocer y seguir a una persona concreta a lo largo del tiempo en entornos con múltiples individuos.
- Detección de objetos específicos en tareas de manipulación o inspección: las 242 clases de detección con máscaras de instancia facilitan localizar y segmentar objetos de interés en el entorno del robot.
- Monitorización de entornos exteriores: las evaluaciones en Virtual KITTI 2 y DIODE outdoor indican uso previsto en escenas de exterior, útil para robots que operan fuera de interiores.
- Integración en pipelines de percepción embarcada: al ser un único modelo PyTorch de 0,5 GB con un solo fichero safetensors, simplifica el despliegue en plataformas con recursos computacionales limitados.
- Análisis de escenas con muchas entidades: las métricas en EntitySeg y LVIS sugieren aplicación en escenas con gran número de objetos y categorías diversas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Deteccion de objetos | COCO 2017 val | box AP | 47.5 |
| Deteccion de objetos | COCO 2017 val | box AP50 | 64.1 |
| Deteccion de objetos | COCO 2017 val | box AP75 | 51.5 |
| Segmentacion de instancias | COCO 2017 val | mask AP | 40.6 |
| Segmentacion de instancias | COCO 2017 val | mask AP50 | 61.6 |
| Segmentacion de instancias | COCO 2017 val | mask AP75 | 43.9 |
| Deteccion de objetos | LVIS v1 minival (136 clases mapeadas) | box AP | 45.0 |
| Segmentacion de instancias | LVIS v1 minival (136 clases mapeadas) | mask AP | 37.8 |
| Deteccion de objetos | EntitySeg val | box AP | 22.6 |
| Segmentacion de instancias | EntitySeg val | mask AP | 20.0 |
| Deteccion de objetos | SUN RGB-D (sin B3DO) val | box AP | 57.8 |
| Segmentacion semantica | COCO-Stuff (171 clases) val | mIoU | 46.9 |
| Segmentacion semantica | ADE20K (150 clases) val | mIoU | 43.0 |
| Segmentacion semantica | EntitySeg (150 clases) val | mIoU | 41.3 |
| Segmentacion semantica | SUN RGB-D (sin B3DO) val | mIoU | 56.4 |
| Segmentacion semantica | MaSS13K (6 clases) val | mIoU | 89.2 |
| Reidentificacion de personas | Market-1501 test | Rank-1 | 91.7 |
| Reidentificacion de personas | Market-1501 test | mAP | 79.2 |
| Profundidad metrica | OccScanNet (40 imagenes, 0-10 m) | AbsRel | 0.123 |
| Profundidad metrica | OccScanNet (40 imagenes, 0-10 m) | delta1 | 0.842 |
| Profundidad metrica | OccScanNet (40 imagenes, 0-10 m) | MAE (m) | 0.222 |
| Profundidad metrica | Virtual KITTI 2 (20 imagenes, 0-10 m) | AbsRel | 0.188 |
| Profundidad metrica | Virtual KITTI 2 (20 imagenes, 0-10 m) | delta1 | 0.820 |
| Profundidad metrica | Virtual KITTI 2 (20 imagenes, 0-10 m) | MAE (m) | 1.318 |
| Profundidad metrica | DIODE outdoor (12 imagenes, 0-10 m) | AbsRel | 1.053 |
| Profundidad metrica | DIODE outdoor (12 imagenes, 0-10 m) | delta1 | 0.100 |
| Profundidad metrica | DIODE outdoor (12 imagenes, 0-10 m) | MAE (m) | 4.621 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,5 GB, lo que sugiere un modelo de tamaño moderado (compatible con GPUs de gama media).
- GPU recomendadas: no disponible. Al tratarse de un ViT-B/16, es previsible que funcione en GPUs consumer como RTX 3060/4090, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: PyTorch (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (percepción multi-tarea para robótica con encoder DINOv3 compartido). No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las predicciones de detección, segmentación y profundidad pueden ser erróneas; los benchmarks declarados no están verificados (verified: false).
- Limitaciones de contexto o idioma: modelo de visión, sin contexto textual; etiquetado únicamente en inglés.
- Restricciones de licencia: la licencia es MIT excepto los pesos del encoder DINOv3 incluidos, sujetos a la DINOv3 License; es necesario revisar esa licencia antes de uso comercial.
- Caveats para producción: las evaluaciones de profundidad en DIODE outdoor muestran AbsRel de 1.053 y delta1 de 0.100, lo que indica un rendimiento muy limitado en escenas exteriores; los resultados de EntitySeg son también bajos (box AP 22.6, mask AP 20.0); no hay datos de latencia ni de requisitos de hardware confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/SyncRoboticai/SyncQP-B16-v1
- Repositorio GitHub de Syncrobotic: https://github.com/Syncrobotic
- Modelo base: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
