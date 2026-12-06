# paulpacaud/RoboProgress-Qwen3VL-4B

## Resumen

RoboProgress-Qwen3VL-4B es un modelo de recompensa para robótica de manipulación, desarrollado por Paul Pacaud y colaboradores (con afiliaciones que incluyen a Cordelia Schmid y Shizhe Chen, del ecosistema de investigación en visión por computador y robótica). Se trata de un ajuste fino completo en bf16 del modelo base Qwen3-VL-4B-Instruct, un transformer multimodal de 4.451 millones de parámetros. El modelo resuelve un problema concreto en el aprendizaje por refuerzo robótico: estimar de forma densa el progreso de una tarea a partir de un vídeo de ejecución, en lugar de depender únicamente de una señal binaria de éxito o fracaso al final del episodio.

Dado un enunciado de tarea y hasta 8 fotogramas RGB de un episodio de robot en orden temporal, el modelo predice para cada fotograma cuatro salidas: una distribución de progreso en 10 bins sobre el intervalo [0, 1], la probabilidad de éxito, la primitiva de manipulación actual (grasp, place, etc.) y la caja del objeto manipulado. Esta última se usa internamente para releer una vista ampliada del objeto antes de predecir el progreso, lo que constituye una innovación de razonamiento espacio-temporal.

Su relevancia actual radica en que proporciona una señal de recompensa densa utilizable para clasificar rollouts de políticas, detectar fallos en tiempo de ejecución y guiar entrenamiento por refuerzo, con resultados competitivos en benchmarks fuera de dominio. La licencia Apache 2.0, heredada del modelo base, facilita su adopción comercial. No obstante, el modelo incorpora cabezas de salida personalizadas y tokens especiales que impiden cargarlo con `transformers` de forma estándar, y el código de inferencia aún no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL), con cabezas de salida personalizadas para progreso, éxito, subtarea y caja de objeto |
| Parametros totales | 4.451.450.767 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; repo de 8,9 GB en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer multimodal que procesa entradas de vídeo-texto. Sobre esta arquitectura se añadieron cabezas de salida específicas para las cuatro tareas (progreso como distribución sobre 10 bins, probabilidad de éxito, clasificación de primitiva de manipulación y regresión de caja de objeto) junto con tokens especiales adicionales. El ajuste fue completo (full fine-tune) en precisión bf16, no un ajuste con adaptadores. La predicción de progreso incorpora un mecanismo de relectura: el modelo utiliza la caja del objeto para extraer una vista ampliada del mismo y volver a procesarla antes de emitir la estimación de progreso, lo que introduce razonamiento espacial explícito en el bucle de inferencia.

Los datos de entrenamiento combinan episodios reales de robots (exitosos, subóptimos y fallidos) con episodios simulados con fallos inyectados, generados en 14 simuladores de robótica distintos. Las etiquetas incluyen curvas de progreso, etiquetas de éxito, primitivas de subtarea y cajas de objeto. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; el modelo es un ajuste supervisado sobre etiquetas densas. El progreso puede aumentar y disminuir dentro de un mismo episodio, lo que permite modelar retrocesos y fallos parciales.

## Capacidades

- Estimación densa de progreso de tarea por fotograma, como distribución sobre 10 bins en el intervalo [0, 1].
- Predicción de probabilidad de éxito de la tarea en cada fotograma.
- Clasificación de la primitiva de manipulación actual (grasp, place, etc.).
- Localización del objeto manipulado mediante caja delimitadora, usada para relectura ampliada.
- Detección de fallos zero-shot: caídas de progreso o ausencia de éxito al final del episodio.
- Uso como recompensa densa para clasificar rollouts de políticas y para entrenamiento por refuerzo.
- Procesamiento de vídeo multimodal: hasta 8 fotogramas RGB en orden temporal junto con un enunciado de tarea.
- Razonamiento espacio-temporal guiado por la caja del objeto.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Clasificación de rollouts de políticas: dado un conjunto de episodios generados por distintas políticas, el modelo puntúa el progreso final y la probabilidad de éxito para ordenar y seleccionar los mejores rollouts antes de un entrenamiento por refuerzo.
- Recompensa densa para RL robótico: las curvas de progreso por fotograma se usan como señal de recompensa intermedia, lo que acelera el aprendizaje frente a recompensas binarias de éxito al final del episodio.
- Detección de fallos en tiempo de ejecución: una caída brusca de progreso o una probabilidad de éxito baja al final del episodio permite marcar ejecuciones fallidas y activar recuperación o reinicio de la tarea.
- Evaluación automática de políticas en simulación: con episodios generados en 14 simuladores, el modelo estima progreso fuera de dominio y reduce la necesidad de anotación manual de curvas de progreso.
- Segmentación de subtareas para imitación jerárquica: la predicción de primitivas (grasp, place, etc.) permite dividir episodios largos en segmentos etiquetados para entrenamiento de políticas jerárquicas.
- Supervisión de robots reales en producción: el modelo procesa 8 fotogramas de un episodio real y emite progreso y éxito, útil para monitorizar tareas de manipulación en entornos industriales o de laboratorio.
- Análisis de datos de teleoperación: permite puntuar y filtrar grandes volúmenes de episodios grabados, identificando ejecuciones subóptimas o fallidas sin revisión manual.

## Benchmarks y rendimiento

| Benchmark | Num. trayectorias | τa (↑) | VOC (↑) | VOC* (↑) | PTA (↑) |
|---|---|---|---|---|---|
| RBM-EVAL-OOD | 571 | 0,75 | 0,96 | – | – |
| ManiRewardBench | 653 | 0,78 | 0,96 | – | – |
| RoboProgBench-OOD | 1.094 | 0,83 | – | 0,58 | 0,79 |

| Benchmark de deteccion de fallos | Num. trayectorias | Balanced accuracy (↑) | F1 (↑) |
|---|---|---|---|
| RoboFAC (split real) | 1.204 | 0,89 | 0,90 |
| ViFailBack | 5.202 | 0,95 | 0,95 |

Los resultados corresponden a una de las tres semillas de entrenamiento del artículo, por lo que pueden diferir ligeramente de las cifras publicadas (media ± desviación típica). VOC* y PTA requieren anotaciones densas de progreso en trayectorias exitosas y fallidas, que solo proporciona RoboProgBench-OOD. La detección de fallos clasifica una ejecución como exitosa si el progreso terminal supera 0,9 y la probabilidad de éxito supera 0,5; el F1 está balanceado por prevalencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para los pesos (4.451 millones de parámetros), más memoria para activaciones y el procesamiento de hasta 8 fotogramas de vídeo; se recomienda al menos 16-24 GB de VRAM para margen operativo.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en bf16. Una RTX 3090 (24 GB) también sería suficiente en principio.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y tarjetas con 24 GB o más en bf16; con cuantización a 8 bits o 4 bits (si se generan pesos compatibles) cabría en GPUs de 12-16 GB, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: el modelo no se puede cargar con `transformers` de forma estándar debido a las cabezas personalizadas y los tokens especiales; el código de inferencia se publicará junto con el artículo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboProgress-Qwen3VL-4B | 4.451 M | no disponible | Recompensa de progreso robótico multimodal | Apache 2.0 | Pesos en HF, código de inferencia pendiente |
| Qwen3-VL-4B-Instruct (base) | 4.000 M aprox. | no disponible | Vision-lenguaje general | Apache 2.0 | Pesos y código en HF, compatible con transformers |
| Modelos de recompensa robótica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye otros modelos de recompensa de progreso robótico directamente comparables con cifras de benchmarks. El modelo base Qwen3-VL-4B-Instruct sirve como referencia de arquitectura y licencia, pero no es un modelo de recompensa y no comparte las cabezas de salida ni la tarea.

## Limitaciones y advertencias

- No se puede cargar con `transformers` de forma estándar: requiere cabezas personalizadas y tokens especiales, y el código de inferencia aún no está publicado.
- Solo acepta hasta 8 fotogramas por episodio, lo que limita la resolución temporal en episodios largos.
- Los resultados publicados corresponden a una sola semilla de entrenamiento y pueden diferir de la media del artículo.
- La métrica VOC* en RoboProgBench-OOD es moderada (0,58), lo que indica margen de mejora en el seguimiento de la dirección del progreso, especialmente en retrocesos.
- Riesgo de alucinación en la predicción de progreso y de cajas de objeto, especialmente en escenarios visuales fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con episodios reales y simulados, puede heredar sesgos de los simuladores y de las distribuciones de tareas empleadas.
- Idiomas soportados no documentados; el rendimiento multilingüe en los enunciados de tarea no está evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Para producción, la ausencia de código de inferencia y de cuantizaciones oficiales complica el despliegue; habrá que esperar a la publicación del artículo y del código.

## Enlaces

- Hugging Face: https://huggingface.co/paulpacaud/RoboProgress-Qwen3VL-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Artículo citado: Pacaud, Bohle, Marrie, Lopetegui Gonzalez, Schmid, Chen. "RoboProgress: Dense Reward Prediction with Spatio-Temporal Reasoning", 2026 (sin enlace disponible en la información proporcionada).
