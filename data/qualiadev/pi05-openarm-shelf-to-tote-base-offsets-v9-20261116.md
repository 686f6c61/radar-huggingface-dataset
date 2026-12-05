# qualiadev/pi05-openarm-shelf-to-tote-base-offsets-v9-20261116

## Resumen

`qualiadev/pi05-openarm-shelf-to-tote-base-offsets-v9-20261116` es un fine-tune del modelo vision-language-action (VLA) pi0.5 de Physical Intelligence, publicado por el usuario qualiadev para el robot bimanual OpenArm. El modelo resuelve una tarea muy concreta de manipulación: recoger un cartón de una estantería de dos niveles (posiciones izquierda, centro y derecha) y devolverlo a la tote de origen. Esta versión v9 se entrena a partir del checkpoint final de la v8 añadiendo demostraciones simuladas en las que la base del robot parte de posiciones estacionarias ligeramente distintas (traslaciones horizontales de entre 6 y 22,5 mm).

La arquitectura es pi05, compuesta por un backbone gemma_2b y un cabezal gemma_300m en bfloat16, con entrenamiento mediante flow matching y acciones expresadas como deltas en espacio articular. El modelo consume tres cámaras RGB (base, muñeca izquierda y muñeca derecha) y 16 canales de estado articular/agarre, y emite chunks de 35 acciones a 30 Hz (1,17 s de horizonte).

Es relevante porque ilustra el patrón de fine-tuning de VLAs sobre hardware abierto con datasets propios y evaluación estrictamente en simulación, con un servidor de políticas que autodescribe sus requisitos (prompts cerrados, orden de cámaras, tasas de control) a partir de un `checkpoint.json`. No hay validación en robot real ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (VLA): gemma_2b + gemma_300m, bfloat16, flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 200 tokens maximos (max token length) |
| Tipos de cuantizacion | no disponible (pesos en safetensors bfloat16) |
| Idiomas soportados | no disponible (prompts de instruccion en ingles, conjunto cerrado de 6) |
| Licencia | other |
| Formato de pesos | safetensors (directorio `pytorch/`) y JAX `params/` |
| Tamano del repo | 118,2 GB |
| Acciones | chunk de 35 acciones, 16 dimensiones (delta mask `1111111011111110`), estado discreto |
| Frecuencia de control | 30 Hz |
| Camaras | 3 RGB: `base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb` (sin recorte) |
| Robot | OpenArm (bimanual, 7 DOF por brazo + agarre) |
| Checkpoint | step 4999 |
| Libreria | openpi |

## Arquitectura y entrenamiento

El modelo sigue la receta pi05: un transformer multimodal con backbone de lenguaje gemma_2b y un cabezal de accion de gemma_300m, entrenado con flow matching (peso 1.0) y sin perdidas auxiliares de subtask ni FAST (ambas a 0.0). El estado se introduce de forma discreta y las acciones se predicen como deltas respecto al estado articular actual para las 14 dimensiones de articulaciones, mientras que los dos canales de agarre se predicen como objetivos absolutos. Internamente la anchura de accion es 16, rellenada a 32.

El fine-tune parte del checkpoint final evaluado de la v8 (`qualiadev/pi05-openarm-shelf-to-tote-locations-v8-20261115`, revision `306ca6b6`) y se entrena una sola vez sobre 120 demostraciones simuladas aceptadas del dataset `qualiadev/openarm-shelf-to-tote-base-offsets-v9-train-20261116` (LeRobot v2.1, revision `58df8541`). La novedad respecto a la v8 son las posiciones iniciales variadas de la base del robot, mantenida estacionaria durante cada episodio. El run es `qualia_pi05/openarm-shelf-to-tote-base-offsets-v9-20261116`, revision de codigo `03dc1094`, y el checkpoint final esta en el paso 4999. La conversion JAX a PyTorch se realizo con el conversor de openpi.

## Capacidades

- Generacion de acciones motoras bimanuales en espacio articular para el robot OpenArm (14 dimensiones de articulaciones mas 2 de agarre).
- Condicionamiento por instruccion en lenguaje natural, restringido a un conjunto cerrado de 6 prompts exactos; el servidor rechaza cualquier otro.
- Percepcion visual con tres camaras RGB simultaneas (vista base y dos muñecas).
- Ejecucion de una tarea de pick-and-place: retirar un carton de la estanteria inferior o superior (izquierda, centro, derecha) y devolverlo a la tote de origen.
- Prediccion de chunks de accion de 35 pasos a 30 Hz para control reactivo de horizonte corto.
- Robustez limitada a pequenas variaciones de la posicion inicial de la base (6-22,5 mm) con base estacionaria.
- No soporta tool calling, agentes multi-paso ni capacidades multilingues; es un modelo puramente robotico.

## Casos de uso

- Investigacion en manipulacion bimanual simulada: evaluar como afecta la variacion de la pose inicial de la base al exito de una politica VLA, usando la escena Newton/OVRTX v9 y las seis condiciones de prompt.
- Baseline reproducible para fine-tuning de pi0.5 sobre hardware abierto: el par dataset+checkpoint permite replicar el entrenamiento con openpi y comparar contra la v8.
- Estudio de representaciones de accion en espacio articular: comparar deltas frente a objetivos absolutos y medir el efecto del delta mask en la estabilidad de la politica.
- Desarrollo de infraestructura de servicio de politicas roboticas: el servidor autodescribe requisitos (cams, fps, prompts, orden de estado) desde `checkpoint.json`, util para probar bridges y clientes ROS/simulacion.
- Generacion de datos sinteticos de evaluacion: usar la politica como generador de trayectorias en simulacion para aumentar cobertura de condiciones iniciales antes de un despliegue real.
- Docencia y prototipado en robotica de aprendizaje: ejemplo completo de pipeline LeRobot v2.1 + openpi + servidor de politica con pesos safetensors convertidos desde JAX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evaluation: Not evaluated" y advierte que "more training does not establish improved policy quality".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por la composicion gemma_2b + gemma_300m en bfloat16 se espera un rango de varios GB, pero el autor no lo documenta.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado por el autor.
- Opciones de despliegue: servidor oficial de openpi (`start_policy_server.sh`) con pesos PyTorch en `pytorch/`; existe tambien el formato JAX `params/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el control se especifica a 30 Hz y chunks de 1,17 s, pero sin cifras medidas.
- Almacenamiento: el repo ocupa 118,2 GB, por lo que la descarga y el cache requieren espacio considerable en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-openarm-shelf-to-tote-base-offsets-v9 (este) | gemma_2b + gemma_300m | 200 tokens | Pick-and-place bimanual OpenArm en simulacion | other | Hugging Face, repo 118,2 GB |
| qualiadev/pi05-openarm-shelf-to-tote-locations-v8-20261115 | misma familia pi05 | 200 tokens | Misma tarea, sin offsets de base | other | Hugging Face (modelo base de este) |
| pi0.5 original (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes; la unica relacion documentada es la de fine-tune v8 a v9.

## Limitaciones y advertencias

- Solo simulacion: no hay validacion en robot real.
- Variacion de base muy limitada (6-22,5 mm) y base estacionaria durante todo el episodio; no cubre navegacion ni cambios de pose mayores.
- Un unico carton por escena: no se evalua la seleccion entre distractores.
- Prompts cerrados: el servidor rechaza cualquier instruccion distinta de las seis entrenadas, lo que impide generalizacion linguistica.
- Doce condiciones retenidas y todos los pilotos de desarrollo quedan excluidos del entrenamiento, pero no se reportan metricas sobre ellas.
- El autor advierte que mas entrenamiento no implica mejor calidad de politica; no hay evaluacion que lo respalde.
- Licencia "other" sin terminos explicitos en la informacion disponible: verificar condiciones antes de uso comercial.
- Riesgo de alucinacion motora y de sobreajuste al dominio simulado; sin datos de robustez ante cambios de iluminacion, texturas o fisica.
- Repo de gran tamano (118,2 GB) y necesidad de conversion JAX a PyTorch si se usa una revision de paso sin `pytorch/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/pi05-openarm-shelf-to-tote-base-offsets-v9-20261116
- Modelo base v8: https://huggingface.co/qualiadev/pi05-openarm-shelf-to-tote-locations-v8-20261115
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/openarm-shelf-to-tote-base-offsets-v9-train-20261116
- Repositorio openpi (referenciado por la libreria del modelo): no disponible en la informacion proporcionada
- Paper de pi0.5: no disponible en la informacion proporcionada
