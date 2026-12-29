# SyncRoboticai/SyncQP-B16-v1

## Resumen

SyncQP-B16-v1 es un modelo de visión por computador multi-tarea desarrollado por Syncrobotic, orientado a la percepción de robots cuadrúpedos y otros robots con patas. A partir de una única imagen RGB y en un solo pase de inferencia, predice detección de objetos con máscaras de instancia (242 clases), segmentación semántica (289 clases), profundidad métrica monocular en metros y embeddings de reidentificación de personas.

El modelo se construye sobre un encoder DINOv3 ViT-B/16 compartido por cuatro cabezas especializadas, de forma que el robot obtiene percepción de objetos, escena y distancia desde un único modelo de PyTorch y un único fichero `safetensors` de aproximadamente 0,5 GB. Su relevancia radica en la consolidación de cuatro tareas de percepción en un backbone ViT-B, lo que reduce el coste de despliegue en plataformas robóticas con recursos computacionales limitados.

El modelo se publica bajo una licencia compuesta: Apache-2.0 para el modelo, con componente DINOv3 sujeto a la licencia de DINOv3. Está disponible en Hugging Face con 55 descargas y 1 like en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) DINOv3 con cuatro cabezas multi-tarea (detección, segmentación de instancia, segmentación semántica, profundidad métrica y ReID) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada basada en imagen) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (etiquetas de clase en inglés); el modelo procesa imágenes, no texto |
| Licencia | Apache-2.0 con componente DINOv3 (apache-2.0-with-dinov3-component) |
| Formato de pesos | safetensors (PyTorch); tamaño del repo 0,5 GB |

## Arquitectura y entrenamiento

SyncQP-B16-v1 emplea como backbone el modelo `facebook/dinov3-vitb16-pretrain-lvd1689m`, un ViT-B/16 preentrenado con DINOv3 sobre el corpus LVD-1689M. Sobre este encoder compartido se han añadido cuatro cabezas de predicción que operan simultáneamente en un único pase hacia delante: detección con máscaras de instancia sobre 242 clases, segmentación semántica sobre 289 clases, profundidad métrica monocular en metros y extracción de embeddings para reidentificación de personas.

El modelo base se ha afinado (finetune) para el dominio robótico/multi-tarea. El número de tokens de entrenamiento, la composición exacta del dataset y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada. El tamaño del repositorio (0,5 GB) es consistente con un backbone ViT-B/16 más cabezas añadidas en `safetensors`.

## Capacidades

- Detección de objetos con máscaras de instancia sobre 242 clases (compatible con COCO, LVIS, EntitySeg y SUN RGB-D).
- Segmentación semántica sobre 289 clases (evaluado en COCO-Stuff 171 clases, ADE20K 150 clases, EntitySeg y MaSS13K).
- Estimación de profundidad métrica monocular en metros (0-10 m en las evaluaciones reportadas).
- Reidentificación de personas (person ReID) mediante embeddings, evaluada en Market-1501.
- Inferencia multi-tarea en un solo pase hacia delante desde una única imagen RGB.
- Diseñado específicamente para percepción robótica en robots cuadrúpedos y con patas.
- Soporte de tool calling / function calling: no aplica (modelo de visión, no de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica; las etiquetas de clase están en inglés.
- Capacidades especiales: salida conjunta de cajas, máscaras, etiquetas, profundidad métrica y embeddings ReID.

## Casos de uso

- Navegación autónoma de robots cuadrúpedos: el modelo proporciona en un solo pase profundidad métrica en metros (0-10 m) y segmentación semántica de 289 clases, lo que permite al robot construir un mapa de obstáculos y distinguir terreno transitable de obstáculos en interiores y exteriores.
- Evitación de colisiones y planificación de trayectorias: la detección de objetos con máscaras de instancia (242 clases) y la profundidad métrica permiten estimar la posición 3D de obstáculos en el entorno cercano del robot.
- Seguimiento y conteo de personas en flotas robóticas: los embeddings de ReID (91,7 Rank-1 y 79,2 mAP en Market-1501) permiten reidentificar personas entre frames o vistas de cámara para tareas de seguimiento y asistencia.
- Percepción de escena para inspección industrial: la segmentación semántica (ADE20K 43,0 mIoU, COCO-Stuff 46,9 mIoU) y la profundidad métrica permiten caracterizar el entorno de una planta o almacén con un solo modelo.
- Despliegue embarcado en robots con recursos limitados: al consolidar cuatro tareas en un backbone ViT-B/16 y un único fichero `safetensors` de 0,5 GB, se reduce el número de modelos a mantener y el coste de inferencia frente a pipelines separados.
- Análisis de imágenes de interior con profundidad y semántica: sobre SUN RGB-D obtiene 57,8 box AP y 56,4 mIoU, adecuado para aplicaciones de robótica de interiores y domótica.
- Segmentación de entidades complejas: sobre EntitySeg obtiene 22,6 box AP y 20,0 mask AP, útil en aplicaciones que requieren separar objetos poco convencionales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Detección de objetos | COCO 2017 val | box AP | 47,5 |
| Detección de objetos | COCO 2017 val | box AP50 | 64,1 |
| Detección de objetos | COCO 2017 val | box AP75 | 51,5 |
| Segmentación de instancia | COCO 2017 val | mask AP | 40,6 |
| Segmentación de instancia | COCO 2017 val | mask AP50 | 61,6 |
| Segmentación de instancia | COCO 2017 val | mask AP75 | 43,9 |
| Detección de objetos | LVIS v1 minival (136 clases mapeadas) | box AP | 45,0 |
| Segmentación de instancia | LVIS v1 minival (136 clases mapeadas) | mask AP | 37,8 |
| Detección de objetos | EntitySeg val | box AP | 22,6 |
| Segmentación de instancia | EntitySeg val | mask AP | 20,0 |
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

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone ViT-B/16 y un repo de 0,5 GB, la inferencia en fp32 requiere del orden de 1-2 GB de VRAM, aunque el dato no está confirmado en la documentación.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del backbone (ViT-B/16), es compatible con GPU de consumo como RTX 3090/4090 y con GPU de datacenter (A100, H100).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 0,5 GB del repo y el backbone ViT-B/16; no confirmado por el autor.
- Opciones de despliegue: PyTorch (librería declarada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se ha publicado en la información proporcionada una comparativa con modelos alternativos de la misma categoría. Se indica "no disponible" para parámetros, contexto, rendimiento, licencia y disponibilidad de los modelos comparables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SyncQP-B16-v1 | no disponible | no aplica (visión) | ver tabla de benchmarks | Apache-2.0 con componente DINOv3 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks declarados en el `model-index` tienen `verified: false`; no han sido verificados de forma independiente.
- El rendimiento en profundidad métrica sobre DIODE outdoor es muy bajo (AbsRel 1,053, delta1 0,100, MAE 4,621 m), lo que sugiere degradación severa en escenas exteriores con ese dominio; el rango evaluado es 0-10 m.
- Las evaluaciones de profundidad métrica se han realizado sobre conjuntos muy pequeños (40, 20 y 12 imágenes), por lo que la fiabilidad estadística de esas métricas es limitada.
- El modelo está etiquetado únicamente en inglés (`language: en`); las etiquetas de clase están en inglés y no se documenta soporte multilingüe.
- La licencia es compuesta: Apache-2.0 para el modelo, pero el encoder DINOv3 incluido está sujeto a la DINOv3 License; es necesario revisar las restricciones de uso comercial de esa licencia antes de desplegar en producción.
- No se dispone de información sobre sesgos, tasas de alucinación, ni sobre el proceso de entrenamiento (tokens, datasets, RLHF/DPO), lo que dificulta evaluar riesgos en producción.
- Al ser un modelo de visión multi-tarea, no soporta generación de texto, tool calling ni razonamiento multi-paso; su uso está restringido a tareas perceptivas.

## Enlaces

- Hugging Face: https://huggingface.co/SyncRoboticai/SyncQP-B16-v1
- Repositorio de Syncrobotic: https://github.com/Syncrobotic
- Modelo base: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Licencia: LICENSE (incluido en el repositorio de Hugging Face)
