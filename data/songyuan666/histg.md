# Songyuan666/HiSTG

## Resumen

HiSTG (Hierarchical Spatiotemporal Graphs) es un modelo de robótica orientado a la manipulación móvil bimanual de largo horizonte, publicado por el usuario Songyuan666 en Hugging Face. Su propuesta consiste en emplear grafos espacio-temporales jerárquicos para mantener el contexto de la tarea y guiar la coordinación de dos brazos durante secuencias largas de acciones, un escenario donde los modelos de política robótica habituales pierden coherencia temporal.

El modelo se construye sobre el backbone π0.5 PT50 y se distribuye como una colección de checkpoints: un baseline PT50 original y un checkpoint seleccionado o final por cada una de las siete tareas incluidas (cocinar perritos calientes, encender la radio, traer agua, esconder huevos de Pascua, mover cajas al almacén, recoger basura y hacer palomitas en el microondas). El repositorio ocupa 237,9 GB y contiene pesos en formato safetensors para PyTorch.

Su relevancia actual radica en que aborda explícitamente el problema del horizonte largo en manipulación bimanual móvil, un área donde la mayoría de los modelos publicados se limitan a tareas cortas de una sola mano. La información pública disponible es escasa: no se documentan parámetros, licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (backbone π0.5 PT50 con grafos espacio-temporales jerárquicos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

HiSTG se presenta como una extensión del backbone π0.5 PT50, sobre el que añade una representación de grafos espacio-temporales jerárquicos. Según la model card, esos grafos se usan para "mantener el seguimiento del contexto de la tarea y guiar la manipulación coordinada de dos brazos a lo largo de horizontes largos". El repositorio se organiza como una colección de checkpoints independientes por tarea, más un baseline PT50 sin el componente de grafos, lo que sugiere que cada política se entrena o selecciona específicamente para un escenario.

No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento, el volumen de tokens o episodios, ni sobre si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o mecanismos de atención lineal. Todo lo relativo al entrenamiento queda, por tanto, como no disponible.

## Capacidades

- Control robótico de manipulación móvil bimanual: coordinación de dos brazos sobre una base móvil.
- Ejecución de tareas de largo horizonte mediante grafos espacio-temporales jerárquicos que mantienen el contexto de la tarea.
- Políticas especializadas por tarea: el repositorio incluye checkpoints para siete escenarios concretos (cocinar perritos calientes, encender la radio, traer agua, esconder huevos de Pascua, mover cajas al almacén, recoger basura y hacer palomitas en el microondas).
- Baseline PT50 incluido para comparación.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Manipulación bimanual en entornos domésticos: el checkpoint de "cocinar perritos calientes" puede emplearse para coordinar dos brazos en una secuencia de preparación de comida, un escenario donde la coordinación entre manos y el mantenimiento del contexto de la tarea son críticos.
- Tareas de servicio en interiores: el checkpoint de "traer agua" permite evaluar políticas de navegación móvil combinada con agarre y transporte, útil para robots de asistencia en hogares u oficinas.
- Recogida de residuos: el checkpoint de "recoger basura" sirve como base para robots de limpieza que deben localizar, agarrar y depositar objetos en varios pasos.
- Logística de interiores: el checkpoint de "mover cajas al almacén" es aplicable a robots de almacén que transportan objetos entre ubicaciones con coordinación de dos brazos.
- Investigación en planificación de largo horizonte: el par baseline PT50 frente a HiSTG permite medir de forma controlada el efecto de los grafos espacio-temporales jerárquicos en tareas largas.
- Evaluación comparativa de políticas bimanuales: la colección de checkpoints por tarea facilita reproducir experimentos en siete escenarios distintos con un mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 237,9 GB, por lo que almacenar la colección entera requiere espacio en disco de ese orden; conviene descargar solo el checkpoint de la tarea deseada mediante el filtro `--include` que documenta la model card.
- VRAM estimada para inferencia: no disponible. No se publican parámetros ni tamaños por checkpoint.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica que el checkpoint debe abrirse en el "HiSTG runtime" correspondiente a cada tarea; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Dominio | Backbone | Checkpoints | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiSTG | Manipulación móvil bimanual de largo horizonte | π0.5 PT50 | 1 baseline + 7 tareas | No disponible | Hugging Face (Songyuan666/HiSTG) |
| PT50 (baseline incluido) | Manipulación robótica | π0.5 PT50 | 1 | No disponible | Incluido en el mismo repositorio |
| Otros modelos de manipulación bimanual | Manipulación robótica | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- La información pública es mínima: no hay datos de parámetros, licencia, idiomas, benchmarks ni requisitos de hardware.
- La ausencia de licencia explícita impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- El modelo está especializado por tarea: cada checkpoint cubre un escenario concreto y no hay evidencia de generalización a tareas fuera de las siete publicadas.
- El tamaño del repositorio (237,9 GB) y la dependencia de un runtime específico ("HiSTG runtime") dificultan la reproducción y el despliegue fuera del entorno previsto por el autor.
- No se documentan sesgos, tasas de alucinación ni límites de contexto; en robótica, los fallos de política pueden traducirse en daños físicos, por lo que se recomienda evaluación en entornos controlados.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Songyuan666/HiSTG
- Índice de checkpoints: https://huggingface.co/Songyuan666/HiSTG/blob/main/checkpoints/index.json
- Baseline PT50: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/pt50/baseline
- HiSTG — Cook Hot Dogs: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/cook_hot_dogs/selected
- HiSTG — Turn On the Radio: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/turning_on_radio/selected
- HiSTG — Bring Water: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/bringing_water/selected
- HiSTG — Hide Easter Eggs: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/hiding_Easter_eggs/final
- HiSTG — Move Boxes to Storage: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/moving_boxes_to_storage/final
- HiSTG — Pick Up Trash: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/picking_up_trash/final
- HiSTG — Make Microwave Popcorn: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/make_microwave_popcorn/final
