# zuoym15/OGNI-DC

## Resumen

OGNI-DC (Optimization-Guided Neural Iterations for Depth Completion) es un modelo de visión por computador para la tarea de *depth completion*, es decir, la reconstrucción de un mapa de profundidad denso a partir de una imagen de color y un conjunto disperso de medidas de profundidad (típicamente generadas por LiDAR). El modelo fue desarrollado por Yiming Zuo y Jia Deng, del laboratorio Princeton Vision & Learning (Princeton-VL), y se presentó en ECCV 2024.

Este repositorio de Hugging Face no contiene el modelo en sí ni su código de inferencia, sino un espejo de los *checkpoints* publicados por los autores: `NYU_best_performance.pt`, `NYU_generalization.pt` y `KITTI_generalization.pt`. Se trata, por tanto, de un artefacto de distribución de pesos, no de una librería lista para usar. El uso previsto requiere clonar el repositorio oficial de GitHub, colocar los ficheros en la carpeta `checkpoints/` y ejecutar los scripts de evaluación originales.

La relevancia del modelo reside en su planteamiento: en lugar de una única pasada de red, OGNI-DC formula el *depth completion* como un problema de optimización que se resuelve mediante iteraciones guiadas por una red neuronal, lo que permite refinar progresivamente la profundidad estimada. Los ficheros incluyen un manifiesto (`source-manifest.json`) con los identificadores de origen, tamaños y sumas MD5, lo que facilita la verificación de integridad de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con iteraciones de optimización guiadas (OGNI); detalles internos no disponibles en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible; los checkpoints se distribuyen en formato PyTorch (`.pt`) |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | no disponible (la model card remite a los términos de uso del repositorio original) |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

OGNI-DC se basa en un esquema de *optimización guiada por red neuronal*: el modelo aprende a realizar iteraciones de actualización sobre una estimación inicial de profundidad, de forma análoga a un solver iterativo pero con los pasos de actualización parametrizados por una red. Esta formulación se presenta en el artículo "OGNI-DC: Robust Depth Completion with Optimization-Guided Neural Iterations" (ECCV 2024).

Los *checkpoints* publicados corresponden a tres configuraciones: dos para el conjunto de datos NYU (una de mejor rendimiento y otra orientada a generalización) y una para KITTI orientada a generalización. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset de entrenamiento, ni sobre el uso de RLHF/DPO (no aplicable en un modelo de visión). Cualquier dato adicional sobre capas, parámetros o función de pérdida debe consultarse en el paper y el repositorio oficial.

## Capacidades

- *Depth completion*: reconstrucción de mapas de profundidad densos a partir de imagen RGB y profundidad dispersa.
- Evaluación en los *benchmarks* NYU Depth V2 y KITTI Depth Completion.
- Variantes específicas para mejor rendimiento (NYU) y para generalización (NYU y KITTI).
- No soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No incluye modo *thinking*, visión general, audio ni otras capacidades fuera del *depth completion*.

## Casos de uso

- Vehículos autónomos y ADAS: completar la nube de puntos LiDAR dispersa con profundidad densa por píxel para percepción 3D y planificación de trayectorias; el modelo está entrenado específicamente para esta tarea en KITTI.
- Robótica móvil: generar mapas de profundidad densos a partir de sensores LiDAR de bajo coste combinados con cámaras RGB para navegación y evitación de obstáculos.
- Reconstrucción 3D y fotogrametría: densificar medidas de profundidad dispersas para generar nubes de puntos o mallas densas en pipelines de modelado 3D.
- Realidad aumentada y mixta: estimar profundidad densa en tiempo real para oclusión correcta y anclaje de objetos virtuales en escenas reales.
- Drones y UAV: completar la profundidad en escenas aéreas donde los sensores de profundidad son escasos o ruidosos.
- Investigación en visión por computador: servir como *baseline* reproducible para comparar métodos de *depth completion* sobre NYU y KITTI, usando los *checkpoints* de generalización.
- Evaluación de robustez: la variante de generalización permite probar el comportamiento del modelo en dominios distintos al de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas (RMSE, MAE, etc.) ni comparaciones numéricas; estas deben consultarse en el paper (arXiv:2406.11711) y en el repositorio oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño del modelo, que no se especifica.
- GPU recomendadas: no disponible. Al ser un modelo de visión para evaluación, se recomienda una GPU con soporte CUDA; el repositorio original indica los requisitos concretos.
- Compatibilidad con GPU de consumo: no confirmada; debe verificarse en el repositorio oficial.
- Opciones de despliegue: el flujo previsto es PyTorch con los scripts de evaluación del repositorio `princeton-vl/OGNI-DC`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio es únicamente un espejo de *checkpoints*; no incluye código de inferencia ni instrucciones de uso más allá de remitir al repositorio original.
- La licencia no está especificada en la model card; el uso comercial queda sujeto a los términos del repositorio original y del paper, que deben verificarse antes de cualquier despliegue en producción.
- El modelo está especializado en *depth completion* y no debe esperarse de él ninguna capacidad de lenguaje, razonamiento o generación de texto.
- El rendimiento fuera de los dominios NYU y KITTI (sensores, iluminación, escenas) puede degradarse; las variantes de generalización están pensadas precisamente para mitigar este problema, pero no lo eliminan.
- No se dispone de información sobre sesgos, tasas de alucinación (en el sentido de profundidades espurias) ni robustez ante condiciones adversas.
- Al ser un modelo de investigación (ECCV 2024), no hay garantías de mantenimiento, soporte ni actualizaciones.
- Verificar la integridad de los ficheros descargados mediante `source-manifest.json` (MD5) antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/zuoym15/OGNI-DC
- Repositorio de código y evaluación: https://github.com/princeton-vl/OGNI-DC
- Paper (arXiv): https://arxiv.org/abs/2406.11711
- Carpeta original de checkpoints (Google Drive): https://drive.google.com/drive/folders/1LWrb1uFcJ5SGJdS8a9aqeyzkRMYyECRt
