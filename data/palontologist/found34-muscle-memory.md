# palontologist/found34-muscle-memory

## Resumen

found 34 — Muscle Memory (UniBot-V1 Instinct Layer) es un stack de manipulacion robotica ligero desarrollado por el usuario palontologist para el Unitree UniBot World Challenge, una competicion de 32 tareas reales de manipulacion sobre mesa con el robot humanoide Unitree G1 equipado con manos Dex1. El sistema se plantea como la "capa de instinto" de un controlador mayor: en lugar de un unico modelo grande, combina pequenos engramas de fase basados en transformers con bucles (looped transformers) de aproximadamente 0,8 millones de parametros cada uno, una supervision determinista de contacto y una capa de reflejo visual en lazo cerrado.

La propuesta es relevante porque demuestra que es posible ejecutar politicas de manipulacion con control conjunto (joint control) y chunks de accion de tamano 8 enteramente en CPU, con latencias de un solo digito de milisegundos por chunk, lo que habilita despliegue en hardware de borde sin GPU. El modelo se distribuye bajo licencia MIT e incluye 32 bundles de tarea, una tabla de enrutamiento lenguaje-tarea, calibraciones por tarea y un servidor websocket compatible con la interfaz oficial UniBot-V1.

No se dispone de informacion sobre el numero total de parametros del stack completo, la longitud de contexto en tokens ni los idiomas soportados; la model card se centra en la arquitectura de control y en resultados de depuracion en vivo de una unica tarea (T06 ColorArrangement).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer por engrama de fase (4 bucles, embedding de 64), con codificacion de parches de vision en bundles reentrenados; enrutador lenguaje-tarea y maquina de estados supervisada |
| Parametros totales | No disponible (aprox. 0,8 M por engrama; politica fallback agrupada de 800 k parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (observacion: instruccion en lenguaje + 4 frames de propiocepcion apilados + RGB `cam_left_high` de 128x128) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro capas. Primero, un enrutador lenguaje-tarea (`router_index.json`) que resuelve la frase de instruccion a uno de los 32 bundles de tarea, incluyendo parafrasis. Segundo, tres engramas de fase por tarea (`phase0_approach`, `phase1_grasp_and_lift`, `phase2_place_and_release`), cada uno un looped transformer con 4 bucles y dimension de embedding 64, clonados por comportamiento (behavior cloning) a partir de los datasets de tareas del Unitree G1 Dex1; en los bundles reentrenados se anade codificacion de parches de vision (128 px en fase 0, 96 px en fases 1 y 2). Tercero, una maquina de estados guiada por senales de pinza bimanual que transita `PRE_CONTACT -> CONTACT_VERIFIED -> PLACE_AND_RELEASE`, con escalada por temporizador ciego cuando no se verifica contacto y un presupuesto de liberacion tras agarre verificado. Cuarto, un servo de color en lazo cerrado para la tarea T06 ColorArrangement: deteccion HSV de bloques rojo, verde y amarillo sobre el mismo frame RGB, coasting de velocidad durante la oclusion de la pinza, ranuras calibradas al 25/50/75 % del espacio de trabajo, direccionamiento acotado en espacio articular, liberacion solo dentro de la tolerancia de ranura, guarda de deriva con reagarre y confirmacion explicita de subobjetivo visual.

El espacio de control es articular: `action.left_arm(7)`, `action.right_arm(7)`, `action.left_gripper(1)`, `action.right_gripper(1)` y `action.pivot(7)` (a ceros). El servidor de politica habla la interfaz websocket oficial UniBot-V1 (`metadata` -> `get_action(obs)` -> `reset()`) y emite `action_chunk_size=8`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de comandos de accion articular para manipulacion bimanual sobre mesa (chunks de 8 acciones).
- Enrutamiento de instrucciones en lenguaje natural a 32 tareas concretas, con parafrasis.
- Clonacion de comportamiento por fases: aproximacion, agarre y elevacion, colocacion y liberacion.
- Supervision determinista de contacto mediante senales de pinza y maquina de estados con verificacion.
- Reflejo visual en lazo cerrado para deteccion de color (HSV) y colocacion en ranuras calibradas (T06 ColorArrangement).
- Ejecucion en CPU con latencias de un solo digito de milisegundos por chunk de accion.
- Integracion con el evaluador real del Unitree UniBot World Challenge mediante servidor websocket.
- Herramientas de auditoria y depuracion: auditoria de supervisor, detector de bloques de color, monitor en vivo y captura de video.
- No se declaran capacidades de generacion de texto general, codigo, matematicas, tool calling, agentes multi-paso ni multimodalidad fuera de la vision RGB de 128x128.

## Casos de uso

- Competicion Unitree UniBot World Challenge: el stack se conecta al evaluador oficial mediante el servidor websocket (`serve_brain.py`) y ejecuta las 32 tareas de manipulacion con control articular, siendo adecuado porque respeta la interfaz y el formato de accion esperados.
- Manipulacion de mesa en robot humanoide G1 con manos Dex1: los engramas de fase y la maquina de estados de contacto permiten secuencias de aproximacion, agarre, elevacion y liberacion sin GPU, lo que facilita el despliegue en el propio robot.
- Tareas de clasificacion y ordenacion por color: el servo visual HSV con ranuras calibradas al 25/50/75 % y liberacion condicionada a tolerancia es adecuado para tareas tipo ColorArrangement donde la precision de colocacion importa.
- Prototipado rapido de politicas en CPU: con ~0,8 M parametros por engrama y latencia de milisegundos, permite iterar sobre 32 tareas en una maquina sin acelerador, usando los scripts de auditoria para reproducir vuelos guardados.
- Investigacion en behavior cloning con looped transformers: la separacion en tres engramas de fase y el codigo de entrenamiento incluido permiten estudiar el efecto de la profundidad de bucle y de la codificacion visual por parches en tareas de manipulacion.
- Despliegue en hardware de borde: al ser residente en CPU y con dependencias minimas (torch, numpy, pillow, websockets), es adecuado para entornos con recursos computacionales limitados donde no hay GPU disponible.
- Auditoria y depuracion de sistemas de control: las herramientas de replay del supervisor y el informe forense de 32 tareas sirven para diagnosticar fallos de deteccion de contacto y desajustes de calibracion en pipelines de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si reporta resultados de depuracion en vivo de la tarea T06 ColorArrangement contra el evaluador real del G1 (100 puntos: rojo a la derecha 30, verde en el centro 30, amarillo a la izquierda 40):

| Ejecucion | Puntuacion con compuerta visual | Notas |
|---|---|---|
| Pre-correccion (03:01 UTC) | 0-30 / 100 | La heuristica reportaba 100/100; `holds=0`; fases avanzaban solo por temporizadores ciegos |
| Post-correccion, mejores episodios | 100 / 100 (2 ejecuciones) | Rojo derecha + verde centro + amarillo izquierda verificados |
| Post-correccion, tipico | 60 / 100 (4 ejecuciones) | Rojo y verde colocados, amarillo aun asentandose u ocluido |
| Post-correccion, peor | 30 / 100 (1 ejecucion) | Solo rojo a la derecha confirmado |
| Ultimo episodio completo | 60 / 100 | Rojo correcto, verde correcto, amarillo en progreso |

La causa raiz del fallo previo fue que el supervisor de agarre usaba `close_cmd_max=0.5` mientras los comandos de pinza de la politica viven en el rango 1,15-4,75, por lo que `closing` nunca se activaba y `CONTACT_VERIFIED` nunca aparecia. Tambien se corrigieron `gap_on` (no aplicado en el detector de contacto), el techo de estancamiento (2,0 -> 4,8), la escala de comandos de recuperacion/aproximacion (0,56 -> comando de apertura de la tarea) y los `verified_frames` por tarea.

La auditoria de las 32 tareas (replay de todos los vuelos guardados por el supervisor) encontro: 10 tareas donde el supervisor nunca vio un comando de cierre; 3 tareas con cierres pero cero agarres verificados (rechazos por anchura/techo); 6 tareas con desajuste de escala entre anchura calibrada y anchura medida; 9 tareas con fases de entrenamiento divididas por percentiles (fronteras de agarre/liberacion mal etiquetadas); y 13 tareas que aun ejecutan engramas de fase 1/2 sin vision. Las 32 calibraciones se actualizaron con `close_cmd_max` obtenido por split 2-means de los comandos observados, `open_cmd`, `verified_frames=6`, `max_stall_width=4.8` y compuerta de anchura desactivada a la espera de recalibracion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el runtime es solo CPU, con ~0,8 M parametros por engrama y una politica fallback agrupada de 800 k parametros.
- GPU recomendadas: no aplica; el sistema esta disenado para ejecucion en CPU.
- Cabe en GPU de consumo: si, aunque no es el objetivo; el despliegue previsto es CPU.
- Opciones de despliegue: servidor websocket propio (`python -m unibot.serve_brain 8765`) con la interfaz oficial UniBot-V1, cliente validador incluido (`example/run_client.py`); dependencias: torch, numpy, pillow, websockets. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia de un solo digito de milisegundos por chunk de accion en local; throughput no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El sistema no es un modelo de lenguaje generico sino un stack de control robotico especifico del Unitree UniBot World Challenge, por lo que una comparativa directa con modelos de proposito general no seria significativa con los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| found 34 — Muscle Memory | ~0,8 M por engrama (total no disponible) | No disponible | T06: 60/100 tipico, 100/100 mejor caso | MIT | Hugging Face (repo de 0,0 GB) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB y 0 descargas, lo que sugiere que los artefactos binarios (pesos `.pt`, bundles de tarea) pueden no estar subidos o ser muy pequenos; conviene verificar la integridad antes de usarlo.
- Las puntuaciones en vivo de T06 muestran alta varianza: 100/100 en el mejor caso, 60/100 tipico y 30/100 en el peor, con causas ligadas a asentamiento u oclusion del bloque amarillo.
- La auditoria de 32 tareas revela problemas no resueltos: 13 tareas aun usan engramas de fase 1/2 sin vision, 9 tienen fronteras de fase mal etiquetadas por division percentil y la compuerta de anchura esta desactivada pendiente de recalibracion.
- Las ganancias reportadas tras la correccion son mecanicas (deteccion de contacto), no de calidad de agarre; la calidad real depende del reentrenamiento de los engramas.
- La evaluacion publicada se limita a una unica tarea (T06) y a un numero pequeno de ejecuciones (8 en total entre pre y post correccion), insuficiente para conclusiones estadisticas.
- No se declaran sesgos conocidos ni riesgo de alucinacion en el sentido de modelos de lenguaje, al tratarse de un controlador; el riesgo principal es de fallo fisico por contacto no verificado o desajuste de calibracion.
- No se especifican idiomas soportados; el enrutador depende de frases de instruccion y parafrasis predefinidas, lo que limita la generalizacion a instrucciones fuera de ese conjunto.
- Licencia MIT: permite uso comercial, pero no se detallan condiciones adicionales de los datasets de entrenamiento de Unitree ni de los componentes de terceros incluidos (`third_party/unibot_submission`).
- El sistema esta acoplado al robot Unitree G1 con manos Dex1 y al espacio de control articular; portarlo a otro robot requeriria recalibracion y reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/palontologist/found34-muscle-memory
- Repositorio GitHub del proyecto: https://github.com/palontologist/unibot-muscle-memory
- Plantilla oficial de envio UniBot: https://github.com/unitreerobotics/unibot_submission
- Paper referenciado en tags: arXiv 2611.21938 (sin URL directa en la informacion disponible)
- Informe de auditoria del supervisor: `docs/supervisor-audit-20261222.md` (dentro del repositorio)
