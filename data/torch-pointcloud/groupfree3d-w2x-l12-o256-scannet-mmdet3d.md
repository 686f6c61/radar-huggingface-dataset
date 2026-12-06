# torch-pointcloud/groupfree3d-w2x-l12-o256.scannet.mmdet3d

## Resumen

Group-Free 3D es un detector de objetos 3D sobre nubes de puntos presentado en el paper "Group-Free 3D Object Detection via Transformers" (ICCV 2021) por investigadores de Microsoft Research Asia. A diferencia de aproximaciones anteriores que dependían de mecanismos de agrupamiento geométrico no diferenciables, este modelo formula la detección como un problema de atención sobre un conjunto de candidatos a objeto, refinándolos iterativamente mediante un decoder transformer sin necesidad de clustering explícito.

La variante publicada aquí, `groupfree3d-w2x-l12-o256.scannet.mmdet3d`, es una conversión de los pesos originales de MMDetection3D al formato de la librería `torch-pointcloud`, mantenida por Arthur Dujardin. El sufijo indica la configuración: 2 bloques de atención por capa, 12 capas en el decoder y 256 candidatos a objeto. El modelo cuenta con 29,6 millones de parámetros y está entrenado sobre el dataset ScanNet para detección de 18 clases de objetos en interiores.

Es relevante para desarrolladores que trabajan en percepción 3D, reconstrucción de interiores, robótica o realidad aumentada, porque ofrece un detector con licencia Apache-2.0, pesos en safetensors y una API de carga directa mediante `torch-pointcloud`, lo que simplifica su integración frente al uso de MMDetection3D. El repo ocupa apenas 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Group-Free 3D: backbone de extracción de features de nube de puntos + decoder transformer con atención sobre candidatos a objeto |
| Parametros totales | 29.597.377 (29,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre nubes de puntos de 8.192 puntos en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Clases | 18 |
| Canales de features | 288 |
| Dataset de entrenamiento | ScanNet |
| Librería | torch-pointcloud |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Group-Free 3D, que sustituye el agrupamiento geométrico tradicional por un decoder transformer que opera sobre un conjunto fijo de candidatos a objeto (256 en esta configuración). Cada candidato se inicializa a partir de las features del backbone y se refina a través de 12 capas de decoder con 2 bloques de atención por capa, donde la atención permite que los candidatos intercambien información entre sí y con la nube de puntos completa. La predicción final incluye caja 3D, clase y puntuación de confianza para cada candidato.

El backbone extrae features de 288 canales a partir de las coordenadas, colores y normales de la nube de puntos. El modelo fue entrenado sobre ScanNet, un dataset de reconstrucciones 3D de interiores con anotaciones de instancias para 18 clases de objetos. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO (no aplicables en un modelo de detección). La conversión desde MMDetection3D a `torch-pointcloud` preserva los pesos originales del paper.

## Capacidades

- Detección de objetos 3D en nubes de puntos de escenas interiores, con predicción de caja 3D orientada, clase y confianza.
- Clasificación en 18 clases de objetos de interior (definidas por ScanNet).
- Extracción de features de 288 canales mediante `forward_features`, útil como representación intermedia para tareas downstream.
- Procesamiento de nubes de puntos con coordenadas, color y normales (el ejemplo de uso emplea 8.192 puntos por muestra).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM; su "razonamiento" es el refinamiento iterativo de candidatos en el decoder.
- Capacidades multilingües no aplicables.
- No dispone de modo thinking, visión 2D, audio ni otras capacidades multimodales más allá de la entrada de nube de puntos.

## Casos de uso

- Reconstrucción semántica de interiores: el modelo detecta y clasifica objetos en nubes de puntos de habitaciones escaneadas, lo que permite generar inventarios automáticos de mobiliario y elementos estructurales a partir de escaneos con LiDAR o fotogrametría.
- Robótica móvil en interiores: un robot equipado con sensor de profundidad puede usar el detector para localizar sillas, mesas, puertas y otros objetos de las 18 clases de ScanNet, facilitando la navegación semántica y la manipulación.
- Realidad aumentada y gemelos digitales: integración en pipelines de captura 3D para etiquetar objetos en tiempo de post-proceso y superponer información contextual sobre la escena reconstruida.
- Análisis de cumplimiento y accesibilidad: detección de obstáculos y elementos (puertas, sillas, papeleras) en escaneos de edificios para auditorías de espacios.
- Preprocesado para tareas downstream: uso de `forward_features` para obtener representaciones de 288 canales que alimenten modelos de segmentación, clasificación de escenas o planificación de trayectorias.
- Investigación en percepción 3D: reproducción de resultados del paper sobre ScanNet y comparación de variantes del detector con una API unificada de `torch-pointcloud`.
- Prototipado rápido: al ocupar 0,1 GB y cargarse con `tp.create_model`, es adecuado para experimentos en entornos de desarrollo con GPUs modestas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| mAP@0.25 | ScanNet | 67,37 |
| mAP@0.5 | ScanNet | 50,08 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo de detección 3D y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 29,6 M de parámetros y pesos en precisión completa, el modelo ocupa del orden de 120 MB, por lo que la VRAM vendrá dominada por las activaciones de la nube de puntos y el batch.
- GPU recomendadas: cualquier GPU con suficiente memoria para el tamaño de nube de puntos y batch elegido; una RTX 4090, A100 o H100 son holgadas para este tamaño de modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060 en adelante), dado el reducido número de parámetros.
- Opciones de despliegue: `torch-pointcloud` (API nativa `tp.create_model`), PyTorch directamente, y exportación a otros runtimes no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dataset | mAP@0.25 | mAP@0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| groupfree3d-w2x-l12-o256 (este) | 29,6 M | ScanNet | 67,37 | 50,08 | Apache-2.0 | Hugging Face, torch-pointcloud |
| Group-Free 3D original (MMDetection3D) | no disponible | ScanNet | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | GitHub open-mmlab |
| Otras variantes Group-Free 3D | no disponible | ScanNet | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos (VoteNet, H3DNet, etc.) para una comparación cuantitativa fiable, por lo que se indica "no disponible" en las celdas correspondientes.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre ScanNet: el dominio son escenas interiores con las 18 clases de ese dataset; el rendimiento fuera de ese dominio (exteriores, objetos no representados) no está garantizado.
- Sesgos de dataset: la distribución de ScanNet (entornos interiores mayoritariamente residenciales y de oficina, geografía y condiciones de captura concretas) puede introducir sesgos en la detección.
- Riesgo de falsos positivos y negativos: como todo detector, puede alucinar objetos o perder instancias pequeñas u ocluidas; las métricas mAP@0.5 (50,08) indican margen de error considerable en localización precisa.
- Limitaciones de contexto: el ejemplo de uso emplea 8.192 puntos; nubes de puntos mucho mayores requerirán submuestreo o estrategias de partición no documentadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las licencias del dataset ScanNet y de los pesos originales de MMDetection3D para cumplimiento completo.
- Caveat de producción: los resultados del model-index están marcados como no verificados (`verified: false`); conviene reproducirlos en el propio entorno antes de comprometerse con umbrales de producción.
- Idiomas: no aplicable, pero la documentación y la API están en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/groupfree3d-w2x-l12-o256.scannet.mmdet3d
- Paper Group-Free 3D: https://arxiv.org/abs/2104.00678
- Repositorio torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Repositorio MMDetection3D (origen de los pesos): https://github.com/open-mmlab/mmdetection3d
- Dataset ScanNet: https://github.com/ScanNet/ScanNet
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
