# twanghcmut/openvla-oft-so101-left-arm-task3

## Resumen

OpenVLA-OFT fine-tuned para el brazo izquierdo del robot SO-101 es un modelo vision-language-action (VLA) de 7.541 millones de parámetros derivado de `openvla/openvla-7b` mediante el repositorio oficial OpenVLA-OFT. Lo publica el usuario `twanghcmut` y está especializado en tres tareas concretas de manipulación con el brazo izquierdo de un SO-101: sacar un cubo rojo de una olla de acero y meterlo en un cubo hueco naranja, abrir un cajón y colocar un bloque cuadrado rojo dentro, y abrir el cajón para apilar un cubo rojo sobre uno azul. El modelo resuelve el problema de control visomotor de un brazo robótico de bajo coste a partir de dos cámaras y el estado articular, sin necesidad de planificación explícita.

La arquitectura sigue el enfoque OFT (Optimized Fine-Tuning) de OpenVLA: un backbone VLM de 7B con decodificación paralela de un chunk de 25 acciones continuas, cabeza de regresión L1, condicionamiento lingüístico FiLM, entrada de dos imágenes (cámara `top` y `wrist`) y estado propioceptivo de 6 dimensiones. El ajuste se hizo con LoRA de rango 32 posteriormente fusionado en los pesos, sobre 159 episodios y 133.763 fotogramas a 30 fps.

Es relevante ahora porque forma parte de una familia de checkpoints comparables (GR00T, π0.5, TurboVLA, MolmoAct) sobre el mismo conjunto de datos SO-101, lo que permite evaluar recetas de VLA en robótica de bajo coste con una métrica común de error de acción en lazo abierto. Conviene subrayar que las cifras publicadas son de ajuste sobre datos de entrenamiento, no de generalización ni de tasa de éxito en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer VLM de 7B con cabeza de regresión L1 y decodificación paralela de chunks de acción; condicionamiento FiLM y proyector propioceptivo |
| Parametros totales | 7.541.237.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no la especifica para este ajuste) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión de entrenamiento; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (las instrucciones de tarea están en inglés, pero no se declara cobertura multilingüe) |
| Licencia | MIT (los pesos base `openvla-7b` y el código OpenVLA-OFT son MIT; el backbone Llama-2 está además cubierto por la Llama 2 Community License) |
| Formato de pesos | safetensors (modelo fusionado) más checkpoints `.pt` auxiliares: `action_head--24000_checkpoint.pt`, `proprio_projector--24000_checkpoint.pt`, `vision_backbone--24000_checkpoint.pt` y `dataset_statistics.json` |

## Arquitectura y entrenamiento

El modelo parte de `openvla/openvla-7b` y aplica la receta OFT+ del repositorio oficial OpenVLA-OFT (commit `e4287e9`), adaptada al robot SO-101. La configuración activa `use_l1_regression`, `use_film`, `num_images_in_input 2`, `use_proprio` y LoRA de rango 32 fusionado en los pesos finales. La salida es un chunk de 25 acciones continuas de dimensión 6 (articulaciones absolutas normalizadas con `BOUNDS` a [-1, 1] y pinza continua), predichas por decodificación paralela en lugar de generación autorregresiva token a token, lo que reduce la latencia de inferencia frente a OpenVLA estándar. La entrada combina dos imágenes de 224x224 (cámara superior y de muñeca), el estado articular de 6 dimensiones y la instrucción de tarea.

El entrenamiento usó 159 episodios y 133.763 fotogramas a 30 fps procedentes de tres datasets de Hugging Face fusionados localmente, con un dataset PyTorch propio que reproduce el pipeline RLDS (padding de chunks al final de episodio, aumentos y formato de etiquetas). Se entrenó con batch efectivo de 32 (8 x 4 de acumulación), learning rate 5e-4 con decaimiento 10x en el paso 16.000 y 24.000 pasos en total (unos 768.000 muestras, aproximadamente 5,7 épocas) en una H100 de 80 GB en bf16, con pico de 72 GiB y 20,3 horas (3,05 s/paso). La pérdida L1 bajó de 0,72 en el paso 10 a 0,023 en el paso 24.000. Los autores señalan que las ejecuciones oficiales de ALOHA usan 100.000 pasos o más, por lo que este ajuste es más corto.

## Capacidades

- Predicción de chunks de 25 acciones continuas de 6 dimensiones (5 articulaciones más pinza) a partir de dos imágenes y el estado articular.
- Condicionamiento por instrucción en lenguaje natural mediante FiLM, lo que permite seleccionar entre las tres tareas entrenadas.
- Control visomotor de brazo robótico de bajo coste (SO-101) con objetivos articulares absolutos.
- Fusión de información propioceptiva (posición articular actual) con percepción visual de cámara superior y de muñeca.
- Inferencia con decodificación paralela, más rápida que la generación autorregresiva de OpenVLA estándar.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico: es un modelo de política robótica, no un asistente conversacional.
- No se documentan capacidades de visión general, audio ni modo de pensamiento más allá del uso de las imágenes como entrada de control.

## Casos de uso

- Manipulación de pick-and-place en laboratorio: el modelo ejecuta la secuencia de sacar un cubo de una olla y depositarlo en un recipiente hueco, útil para prototipar tareas de ensamblaje o clasificación con un SO-101 de bajo coste.
- Automatización de apertura y cierre de cajones con colocación de objetos: adecuado para tareas de ordenación en entornos de investigación donde se necesita abrir un cajón, depositar un bloque y cerrarlo sin planificador explícito.
- Apilamiento de objetos (cubo rojo sobre cubo azul): escenario de referencia para evaluar precisión de agarre y colocación en brazos de 5 grados de libertad más pinza.
- Banco de pruebas para comparar recetas VLA: al compartir datos y métrica con checkpoints GR00T, π0.5, TurboVLA o MolmoAct, sirve para decidir qué arquitectura adoptar en un pipeline de robótica de bajo coste.
- Docencia y experimentación en robótica: su licencia MIT y su tamaño de 7B permiten desplegarlo en un servidor con una sola GPU para prácticas de aprendizaje por imitación.
- Integración en bucles de control a 30 fps: el chunk de 25 acciones y la decodificación paralela reducen la frecuencia de inferencia necesaria, lo que facilita su uso en lazos de control con latencia limitada.
- Evaluación de la fusión propioceptiva y multimodal: útil para estudiar cuánto aporta cada cámara y el estado articular en el error de predicción de acciones.

## Benchmarks y rendimiento

La model card solo publica evaluación en lazo abierto sobre datos de entrenamiento (in-sample), con MAE en unidades del dataset y porcentaje relativo a 29,97. Se comparan los primeros 16 de los 25 pasos predichos con las acciones registradas, llamando cada 16 pasos desde 6 trayectorias de entrenamiento (episodios 0, 25, 51, 80, 108 y 133).

| Trayectoria | Tarea | MAE |
|---|---|---|
| 0 | 0 | 1,197 |
| 25 | 0 | 1,700 |
| 51 | 1 | 1,081 |
| 80 | 1 | 1,355 |
| 108 | 2 | 1,536 |
| 133 | 2 | 1,505 |
| Media | | 1,396 (4,66 %) |

Líneas base sobre los mismos anclajes: mantener la acción actual da 2,043 (6,82 %) y mantener el estado actual 3,694 (12,33 %). El error crece con la posición dentro del chunk (0,81 en el paso 0 hasta aproximadamente 1,67 en el paso 12).

Comparativa con otros checkpoints de la misma familia (mismas trayectorias, cada uno puntuado con el script de su framework):

| Modelo | MAE |
|---|---|
| TurboVLA | 0,909 |
| GR00T N1.6 | 1,345 |
| π0.7-style π0.5 (RTC) | 1,366 |
| OpenVLA-OFT (este) | 1,396 |
| GR00T N1.7 | 1,440 |
| π0.5 | 1,459 |
| MolmoAct2 | 1,877 |
| Evo-1 | 2,040 |
| OpenVLA (acción única, solo cámara superior) | hold-16 3,619 |

No hay partición de validación independiente, por lo que estas cifras miden ajuste sobre datos de entrenamiento y no generalización; tampoco son una tasa de éxito. El checkpoint no se ha ejecutado en el robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento usó 72 GiB de pico en una H100 de 80 GB en bf16 con el modelo completo; para inferencia en bf16 se puede estimar en torno a 16-20 GB solo para los pesos de 7,5B más overhead de activaciones y las dos imágenes de entrada, aunque no se publica una medición específica.
- GPU recomendadas: H100 80 GB para reproducir el entrenamiento; A100 80 GB o L40S 48 GB para inferencia en bf16; A100 40 GB o RTX 6000 Ada podrían ser suficientes para inferencia en bf16 con margen limitado.
- GPU de consumo: no se documenta; con cuantización a 8 bits o 4 bits (no publicada para este checkpoint) podría intentarse en RTX 4090 24 GB, pero no hay datos de calidad ni de latencia.
- Opciones de despliegue: el modelo requiere código personalizado (`custom_code` en los tags) y los scripts del repositorio OpenVLA-OFT (`experiments/robot/openvla_utils.py`, con ejemplo en `so101/eval_so101_task3_oft.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que la salida es un chunk de acciones y no texto.
- Latencia y throughput: no disponible; el chunk de 25 acciones y la decodificación paralela reducen el número de llamadas al modelo en comparación con OpenVLA autorregresivo, pero no se publican cifras de latencia por paso de control.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAE (in-sample) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenVLA-OFT (este) | 7,54B | no disponible | 1,396 | MIT + Llama 2 Community | Hugging Face, código OpenVLA-OFT |
| TurboVLA | no disponible | no disponible | 0,909 | no disponible | `twanghcmut/turbovla-so101-left-arm-task3` |
| GR00T N1.6 | no disponible | no disponible | 1,345 | no disponible | `twanghcmut/gr00t-n1d6-so101-left-arm-task3` |
| π0.5 | no disponible | no disponible | 1,459 | no disponible | `twanghcmut/pi05-so101-left-arm-task3` |
| OpenVLA estándar (7B) | 7B | no disponible | hold-16 3,619 | MIT + Llama 2 Community | `twanghcmut/openvla-7b-so101-left-arm-task3` |

La comparativa debe interpretarse con cautela: cada checkpoint se puntúa con el script de su propio framework, las cifras son in-sample y no hay evaluación en robot real ni tasa de éxito.

## Limitaciones y advertencias

- Las métricas publicadas son de ajuste sobre datos de entrenamiento (in-sample) y no miden generalización; no hay partición de validación ni tasa de éxito.
- El checkpoint no se ha ejecutado en el robot real, solo en lazo abierto con acciones registradas.
- Está especializado en tres tareas concretas del brazo izquierdo de un SO-101; no es un modelo general de robótica ni de propósito conversacional.
- Solo acepta instrucciones en inglés según las tareas documentadas; no se declara cobertura multilingüe.
- El error crece con la posición dentro del chunk (de 0,81 en el paso 0 a ~1,67 en el paso 12), por lo que los últimos pasos del chunk son menos fiables.
- El ajuste es corto (24.000 pasos) frente a las ejecuciones oficiales de ALOHA (100.000+), lo que puede limitar la robustez.
- Requiere código personalizado y los checkpoints auxiliares (cabeza de acción, proyector propioceptivo, backbone visual) para funcionar; no es un `transformers` estándar de texto.
- Licencia MIT para pesos y código, pero el backbone Llama-2 añade la Llama 2 Community License, con restricciones adicionales que deben revisarse para uso comercial.
- Riesgo de alucinación en el sentido de acciones incorrectas o inseguras fuera de la distribución de entrenamiento; no debe usarse en producción sin supervisión y validación en robot real.
- No se documentan sesgos demográficos ni de otro tipo, pero la variabilidad de iluminación, objetos y posiciones no está caracterizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/openvla-oft-so101-left-arm-task3
- Modelo base: https://huggingface.co/openvla/openvla-7b
- Repositorio OpenVLA-OFT: https://github.com/moojink/openvla-oft
- Dataset tarea 0: https://huggingface.co/datasets/hungho77/so101-left_arm_task_red_cube_out_of_pot_into_the_orange_hollow_cube
- Dataset tarea 1: https://huggingface.co/datasets/hungho77/so101-left_arm_task_drawer_placing_red_squre_block
- Dataset tarea 2: https://huggingface.co/datasets/hungho77/so101_left_arm_open_drawer_pick_red_cube_stack_on_blue_cube
- Checkpoint TurboVLA comparable: https://huggingface.co/twanghcmut/turbovla-so101-left-arm-task3
- Checkpoint GR00T N1.6 comparable: https://huggingface.co/twanghcmut/gr00t-n1d6-so101-left-arm-task3
- Checkpoint GR00T N1.7 comparable: https://huggingface.co/twanghcmut/gr00t-n1d7-so101-left-arm-task3
- Checkpoint π0.5 comparable: https://huggingface.co/twanghcmut/pi05-so101-left-arm-task3
- Checkpoint π0.7-style π0.5 (RTC) comparable: https://huggingface.co/twanghcmut/openpi-pi07-so101-left-arm-task3
- Checkpoint MolmoAct2 comparable: https://huggingface.co/twanghcmut/molmoact2-so101-left-arm-task3
- Checkpoint Evo-1 comparable: https://huggingface.co/twanghcmut/evo1-so101-left-arm-task3
- Checkpoint OpenVLA estándar comparable: https://huggingface.co/twanghcmut/openvla-7b-so101-left-arm-task3
- Licencia Llama 2 Community: https://ai.meta.com/llama/license/
