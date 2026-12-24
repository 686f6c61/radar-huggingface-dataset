# Songyuan666/TC-pi0.5

## Resumen
HiSTG (Hierarchical Spatiotemporal Graphs) es un modelo de robótica para manipulacion movil bimanual de largo horizonte, publicado por el usuario Songyuan666 en Hugging Face bajo el identificador TC-pi0.5. Construye grafos espacio-temporales jerarquicos para mantener el contexto de la tarea y coordinar la manipulacion con dos brazos a lo largo de secuencias largas de acciones.

El modelo parte del backbone π0.5 PT50 y se distribuye como una coleccion de checkpoints: uno por tarea seleccionada (cocinar perritos calientes, encender la radio, traer agua, esconder huevos de Pascua, mover cajas, recoger basura, hacer palomitas en el microondas) mas el baseline PT50 original. El repositorio ocupa 237,9 GB y se distribuye en formato PyTorch/safetensors.

Es relevante para la investigacion en manipulacion bimanual de horizonte largo, donde la coordinacion entre brazos y el seguimiento del progreso de la tarea son cuellos de botella. La ficha se limita a los datos disponibles en el repositorio; no hay informacion sobre arquitectura interna, parametros ni entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (backbone π0.5 PT50; grafo espacio-temporal jerarquico para la planificacion de la tarea) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo de robótica, sin soporte de lenguaje documentado) |
| Licencia | No disponible |
| Formato de pesos | safetensors / PyTorch (library_name: pytorch) |

## Arquitectura y entrenamiento
La informacion disponible indica que HiSTG usa grafos espacio-temporales jerarquicos para representar el contexto de la tarea y guiar la manipulacion coordinada de dos brazos en horizontes largos. El modelo se construye sobre el backbone π0.5 PT50. No se detallan la arquitectura del backbone, el numero de parametros, la composicion del dataset ni si se empleo RLHF o DPO.

El repositorio incluye un checkpoint por tarea y el baseline PT50, con una estructura de directorios `checkpoints/<tarea>/selected` o `final`, y un indice `checkpoints/index.json`. El tamano total del repo (237,9 GB) sugiere pesos en precision alta, pero no se proporciona informacion sobre cuantizacion ni sobre el proceso de entrenamiento.

## Capacidades
- Manipulacion robotica movil bimanual de largo horizonte.
- Mantenimiento de contexto de tarea mediante grafos espacio-temporales jerarquicos.
- Coordinacion de dos brazos en tareas secuenciales (cocinar, mover cajas, recoger basura, etc.).
- Basado en el backbone π0.5 PT50, reutilizable como punto de partida.
- No se documenta soporte de tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso
- Manipulacion movil bimanual en entornos domesticos simulados: usar HiSTG como controlador para tareas largas (cocinar, mover cajas) donde se requiere mantener contexto entre subtareas.
- Investigacion en planificacion jerarquica: emplear los grafos espacio-temporales como representacion intermedia para estudiar la descomposicion de tareas de largo horizonte.
- Evaluacion comparativa frente al baseline PT50: el repositorio incluye ambos para medir la mejora introducida por HiSTG en las tareas publicadas.
- Transferencia por tarea: seleccionar el checkpoint de la tarea relevante (por ejemplo `turning_on_radio/selected`) y ejecutarlo en el runtime HiSTG correspondiente.
- Prototipado en simulacion: integrar los checkpoints en pipelines de evaluacion robotica para validar politicas antes de transferir a hardware real.
- Reproduccion de resultados: descargar el indice `checkpoints/index.json` y los checkpoints concretos para replicar experimentos publicados por el autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el repo de 237,9 GB sugiere pesos de gran tamano y probablemente varios checkpoints, pero no se detalla el tamano de cada uno.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica un runtime HiSTG especifico por tarea; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HiSTG (TC-pi0.5) | No disponible | No disponible | No disponible | Hugging Face (Songyuan666/TC-pi0.5) |
| Baseline PT50 (mismo repo) | No disponible | No disponible | No disponible | Incluido en el repo |
| Otros modelos de manipulacion bimanual | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Sin datos de benchmarks ni de parametros: no es posible estimar rendimiento ni coste de computo.
- Sin informacion sobre sesgos, idiomas ni riesgo de alucinacion (modelo de robótica, no de lenguaje).
- Dependencia de un runtime HiSTG especifico y de checkpoints por tarea: no hay modelo unico generalizable documentado.
- Repo de gran tamano (237,9 GB): requiere almacenamiento y ancho de banda considerables.
- Sin garantia de soporte ni mantenimiento; autor individual y creado en 2026-10-26.
- Los checkpoints estan especializados por tarea; el uso fuera de las tareas publicadas no esta documentado.

## Enlaces
- Hugging Face: https://huggingface.co/Songyuan666/TC-pi0.5
- Repositorio HiSTG: https://huggingface.co/Songyuan666/HiSTG
- Baseline PT50: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/pt50/baseline
- Indice de checkpoints: https://huggingface.co/Songyuan666/HiSTG/blob/main/checkpoints/index.json
- Checkpoint Cook Hot Dogs: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/cook_hot_dogs/selected
- Checkpoint Turn On the Radio: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/turning_on_radio/selected
- Checkpoint Bring Water: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/bringing_water/selected
- Checkpoint Hide Easter Eggs: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/hiding_Easter_eggs/final
- Checkpoint Move Boxes to Storage: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/moving_boxes_to_storage/final
- Checkpoint Pick Up Trash: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/picking_up_trash/final
- Checkpoint Make Microwave Popcorn: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/make_microwave_popcorn/final
