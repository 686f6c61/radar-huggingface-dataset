# NeoteAI/n0-twam-neosim-absee

## Resumen

N0-TWAM (NeoSim, variante absEE) es un checkpoint multi-tarea de un modelo world-action para manipulacion robotica con contacto rico, desarrollado por NeoteAI en colaboracion con el equipo TEAI de la Universidad de Fudan. No es un modelo de lenguaje: es un modelo de difusion (libreria `diffusers`) que predice acciones de efector final absolutas a partir de observaciones visuales y de flujo tactil GelSight sin marcadores. El checkpoint publicado es el resultado del post-entrenamiento sobre 12 tareas de manipulacion, cuatro de un solo brazo y ocho de doble brazo, con estadisticas de normalizacion independientes por tarea.

El modelo resuelve el problema de la generalizacion entre tareas en robotica de contacto: en lugar de entrenar una politica por tarea, un unico conjunto de pesos cubre inserciones de precision (USB, tornillo en casquillo), agarre de objetos fragiles, vertido, apilado y desapilado de cuencos, vasos y platos, y transferencia entre brazos. La integracion de tacto nativo (`local_tactile` con 18 tensores) es la innovacion central frente a politicas puramente visuales.

Con 7.207.357.844 parametros y un repositorio de 14,4 GB en safetensors, es un modelo de escala media que requiere GPU de datacenter o workstation para inferencia en precision completa. Su relevancia actual reside en que el codigo de despliegue y el paper estan publicados abiertamente bajo licencia Apache 2.0, lo que permite reproducir la evaluacion sin depender de pesos cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para world-action (libreria `diffusers`); detalles internos no disponibles |
| Parametros totales | 7.207.357.844 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; el horizonte de accion no se especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica; las entradas son prompts de tarea en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformer/config.json` + safetensors) |

## Arquitectura y entrenamiento

El checkpoint se distribuye como un pipeline de `diffusers` con un subdirectorio `transformer/` que contiene la configuracion y los pesos. La entrada combina flujo visual RGB con flujo tactil GelSight sin marcadores; el modelo procesa 18 tensores en la clave `local_tactile`, lo que indica una representacion tactil local por punto de contacto en lugar de una senal agregada. La salida son acciones de efector final absolutas (absEE), no incrementales, lo que simplifica el control pero exige una normalizacion coherente entre entrenamiento y servicio.

El post-entrenamiento cubre 12 tareas con estadisticas de normalizacion propias por tarea, guardadas en `train_meta.json` junto con las claves de camara y tacto y los canales de accion. El autor advierte explicitamente de que el sobre agregado de `train_meta.json` es un fallback inalcanzable y que servir con el desnormaliza las acciones a una escala incorrecta; es obligatorio usar la configuracion `multitask_server` con las variables de entorno `TWAM_SERVE_POOL` y `TWAM_SERVE_TASK`. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Manipulacion robotica multi-tarea con un unico conjunto de pesos: 12 tareas entrenadas que cubren insercion, agarre, vertido, apilado, desapilado y transferencia bimanual.
- Percepcion tactil nativa mediante flujo GelSight sin marcadores, con 18 tensores `local_tactile` por observacion.
- Percepcion visual RGB combinada con tacto para tareas de contacto rico donde la vision sola es insuficiente.
- Prediccion de acciones de efector final absolutas (absEE), adecuada para control de posicion directo.
- Control de un solo brazo (4 tareas) y de doble brazo (8 tareas), incluyendo coordinacion entre brazos en `dual_cup_handover` y `dual_screw_sleeve`.
- Condicionamiento por prompt de tarea en lenguaje natural, que debe enviarse literalmente tal como aparece en la tabla de la model card.
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking, vision general, audio y capacidades multilingues: no disponible (no son capacidades de este modelo).

## Casos de uso

- Insercion de precision en linea de montaje: la tarea `insert_USB` permite ensamblar conectores USB en ranuras con tolerancia estrecha usando la senal tactil para detectar el alineamiento, alli donde la vision por si sola falla por oclusion.
- Manipulacion de componentes fragiles: `grasp_chip` esta entrenada para agarrar chips sin aplastarlos, un escenario tipico de pick-and-place en electronica donde el control de fuerza es critico.
- Automatizacion de vertido: `pour_ball` cubre agarrar una taza y verter su contenido sobre un plato, util en laboratorios o cocina robotizada donde se requiere control del angulo y del punto de vertido.
- Ensamblaje bimanual de precison: `dual_screw_sleeve` usa un brazo para sujetar el casquillo y el otro para insertar el tornillo, un patron habitual en estaciones de montaje que hoy requieren dos efectores coordinados.
- Empaquetado y almacenamiento: `dual_bowl_stack`, `dual_cup_stack` y `dual_plate_stack` permiten anidar y apilar menaje de forma centrada, aplicable a logistica de hosteleria y manipulacion de vajilla.
- Alimentacion de lineas con piezas engranadas: `dual_gear_holder` recoge engranajes y los ensarta en las clavijas verticales de un soporte, tarea repetitiva de kitting industrial.
- Transferencia entre brazos: `dual_cup_handover` demuestra el paso de un objeto de un brazo a otro, base para reconfigurar la orientacion de una pieza antes de colocarla.
- Investigacion en robotica tactil: el checkpoint sirve como referencia reproducible para comparar politicas visuales frente a politicas tacto-visuales en las mismas 12 tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7.207.357.844 parametros, en FP16 se requieren aproximadamente 14,4 GB solo para pesos, mas memoria para activaciones y buffers del pipeline de difusion; en FP32, unos 28,8 GB. Los tipos de cuantizacion no estan documentados, por lo que no se puede estimar una ruta de menor precision.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia comoda en precision completa con margen para el pipeline.
- GPU de consumo: una RTX 4090 de 24 GB puede alojar los pesos en FP16, pero el margen para activaciones y el resto del pipeline de `diffusers` es ajustado; no hay confirmacion del autor de que funcione en 24 GB.
- Opciones de despliegue: el autor publica un servidor `multitask_server` con configuracion por variables de entorno `TWAM_SERVE_POOL` y `TWAM_SERVE_TASK`, documentado en `DEPLOY.md` del repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tacto nativo | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| N0-TWAM NeoSim absEE | 7,21 B | no disponible | Si (GelSight, 18 tensores) | 12 (4 mono + 8 dual) | Apache 2.0 | Pesos en HF, codigo en GitHub |
| Alternativas de robotica tacto-visual | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El checkpoint es multi-tarea y exige servir con la configuracion por tarea (`TWAM_SERVE_POOL` / `TWAM_SERVE_TASK`); usar el sobre agregado de `train_meta.json` desnormaliza las acciones a una escala incorrecta y produce fallos silenciosos.
- Los prompts de tarea deben enviarse literalmente como aparecen en la tabla de la model card; parafrasearlos puede degradar el comportamiento porque el condicionamiento se entreno con esas cadenas exactas.
- Las acciones son de efector final absoluto (absEE), lo que ata el modelo a una convencion de espacio de trabajo y calibracion concreta; no es directamente portable a otras celdas sin reentrenamiento o recalibracion.
- Depende de flujo tactil GelSight sin marcadores con 18 tensores `local_tactile`; un hardware tactil distinto o un montaje con marcadores invalida la entrada.
- Solo se documentan tareas de manipulacion de laboratorio con objetos concretos (USB, chips, cuencos, vasos, platos, engranajes, tornillos); no hay evidencia de generalizacion a objetos o escenas fuera de esa distribucion.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no se puede verificar el rendimiento frente a alternativas.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma; en robotica el riesgo equivalente es la ejecucion de una accion incorrecta con dano fisico, por lo que se recomienda supervision humana y limites de fuerza y velocidad en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion en produccion recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeoteAI/n0-twam-neosim-absee
- Paper en arXiv: https://arxiv.org/abs/2607.23783
- Repositorio de codigo: https://github.com/neoteai/N0-TWAM
- Documentacion de despliegue: https://github.com/neoteai/N0-TWAM/blob/main/docs/DEPLOY.md#serving-a-multi-task-checkpoint
