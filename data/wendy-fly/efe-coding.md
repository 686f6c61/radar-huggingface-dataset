# Wendy-Fly/EFE-Coding

## Resumen

EFE-Coding es un repositorio publicado en Hugging Face por el usuario Wendy-Fly que, pese a su nombre, no contiene un modelo de lenguaje entrenado, sino un espacio de trabajo reproducible para resolver el benchmark Embodied First Exam (EFE) mediante solvers privilegiados escritos para Claude Code. El paquete principal, `efe_workspace.tar.gz`, incluye scripts de arranque, entornos Python aislados y solvers especificos por familia de tareas para RoboCasa, un benchmark de manipulacion robotica.

El repositorio recopila ademas las trayectorias generadas por esos solvers y un espejo completo de las ejecuciones publicadas en el leaderboard `MLL-Lab/embodied-exam-runs`, con 17 configuraciones de evaluacion y 16.553 ejecuciones que suman aproximadamente 162 GB. El tamano total del repo es de 165,7 GB, lo que lo situa en la categoria de artefactos de datos mas que de pesos de modelo.

Su relevancia actual es metodologica: documenta un flujo de trabajo de "modo privilegiado" en el que el solver lee el estado del simulador (pero nunca los ficheros `solution/` ni `tests/`), verifica cada trayectoria mediante repeticion con hashes de estado identicos y comprueba que cada `gen.py` regenera exactamente su `trajectory.npz`. No se dispone de arquitectura, parametros ni contexto porque no es un modelo neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un workspace de solvers y trayectorias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefactos: `.tar.gz`, `.npz`, `.zip`, `.jsonl.gz`, `.bin`, `.mp4`, `.jpg`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene pesos ni proceso de entrenamiento. Su "arquitectura" es un conjunto de scripts de Python 3.11 organizados en `solvers_src/robocasa/`, con `casa_ctl.py` (cinematica inversa, planificacion de agarre con comprobacion de colisiones y movimientos de base), ficheros `fam_*.py` (un solver por familia de tareas) y `run.py`, que resuelve, reproduce dos veces y escribe el entregable. El bootstrap clona el repo del benchmark en el commit `5e7c183`, instala paquetes fijados en `~/efe/py-robocasa` mediante `PYTHONUSERBASE` sin tocar el sistema, y descarga RoboCasa en `756598a` junto con sus assets (unos 21 GB) verificados con los SHA-256 del Dockerfile oficial.

El material de datos incluye trayectorias en tres suites: `claude_robocasa` (29 de 29 tareas privilegiadas resueltas), `claude_robocasa365` (30 de 50, con MuJoCo 3.3.1) y `claude_robocasa_gr1` (20 de 24, humanoide GR1, MuJoCo 3.2.6). La validacion se basa en `casa_tool.Session.replay` ejecutado dos veces con hashes de estado identicos, mas una tercera reproduccion del `trajectory.npz` en sesion nueva mediante `verify_one.py`; ninguna de estas comprobaciones paso por Harbor. Se incluyen tambien 341 trayectorias exitosas verificadas por Harbor y 65 solo reproducibles de sesiones Antigravity (Gemini).

## Capacidades

- Ejecucion de solvers de manipulacion robotica en modo privilegiado sobre RoboCasa, robocasa365 y robocasa-gr1.
- Planificacion de agarre con comprobacion de colisiones e IK mediante `casa_ctl.py`.
- Reproduccion determinista de trayectorias: cada `gen.py` regenera su `trajectory.npz` exacto en proceso limpio (`gen_test.sh`).
- Verificacion por triple replay con hashes de estado identicos.
- Despliegue sin Docker: entornos aislados por `PYTHONUSERBASE` para Python 3.11.
- Recopilacion y espejo de ejecuciones del leaderboard en formato `run.json`, `trajectory.jsonl.gz`, `steps.bin`, `replay.mp4` y `poster.jpg`.
- Soporte de dos versiones de MuJoCo (3.3.1 y 3.2.6) segun la suite.
- No ofrece generacion de texto, codigo, vision ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de resultados del Embodied First Exam: un investigador puede descargar `efe_workspace.tar.gz`, ejecutar `bootstrap.sh` en unos 15 minutos y lanzar `run.py robocasa-open-drawer-i00-privileged` para obtener una trayectoria verificada sin montar Docker.
- Auditoria de trayectorias del leaderboard: el espejo `leaderboard_runs/by_setting/` permite comparar las 17 configuraciones y 16.553 ejecuciones con sus `run.json` y videos de replay para analizar diferencias entre harness y modelos.
- Desarrollo de nuevos solvers: los ficheros `fam_*.py` sirven como plantilla por familia de tareas (apertura de cajones, composiciones de frigorifico, rutas largas) para extender la cobertura mas alla del 29/29 actual.
- Validacion de pipelines de evaluacion: `gen_test.sh` y `fix_gen.py` permiten comprobar que un entregable regenera su trayectoria antes de enviarlo a un leaderboard.
- Estudio de limitaciones de manipulacion diestra: las 4 tareas no resueltas de robocasa-gr1 (croissant x2, boniato, pera) documentan fallos concretos de agarre de objetos planos o anchos, utiles para disenar mejoras del efector final.
- Formacion y docencia en robotica: el entorno sin Docker y con dependencias fijadas facilita desplegar RoboCasa en maquinas de laboratorio o portatiles sin privilegios de administrador.
- Analisis de trazas multimodales: los `replay.mp4` y `poster.jpg` por ejecucion permiten inspeccionar cualitativamente el comportamiento de los agentes en cada tarea.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son las tasas de resolucion por suite en modo privilegiado (i00), sin comparacion con otros modelos:

| Suite (privileged, i00) | Resueltas | Notas |
|---|---|---|
| robocasa | 29 / 29 | cobertura completa |
| robocasa365 | 30 / 50 | no resueltas: composites de frigorifico y puerta multiple, objetos bajo encimeras, rutas de mas de 3000 pasos |
| robocasa-gr1 | 20 / 24 | no resueltas: objetos planos o anchos que la mano diestra deja caer (croissant x2, boniato, pera) |

No se han publicado resultados de benchmarks de modelos de lenguaje en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: 165,7 GB para el repositorio completo; el bootstrap descarga unos 21 GB adicionales de assets de RoboCasa.
- VRAM: no aplica para inferencia de un modelo; la ejecucion usa simulacion fisica en CPU (MuJoCo 3.3.1 o 3.2.6) y los solvers son scripts de Python.
- GPU: no se especifica ninguna GPU recomendada; el benchmark no requiere aceleracion por GPU para los solvers privilegiados.
- Consumer GPU: no aplica.
- Despliegue: ejecucion directa con Python 3.11 y entornos aislados por `PYTHONUSERBASE`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato temporal es que `bootstrap.sh` tarda aproximadamente 15 minutos en completarse.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con parametros comparables; su equivalente mas cercano seria el propio benchmark `MLL-Lab/embodied-exam-runs`, del que este repo es un espejo, pero la informacion proporcionada no incluye datos de otros workspaces o solvers alternativos con los que contrastar.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; no debe evaluarse con MMLU, HumanEval o GSM8K.
- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido; conviene contactar con el autor antes de reutilizar los datos.
- Los solvers operan en modo privilegiado leyendo el estado del simulador; los resultados no son directamente comparables con agentes que solo reciben observaciones.
- Ninguna de las verificaciones paso por Harbor, por lo que la validez frente al evaluador oficial del leaderboard no esta confirmada.
- Dos trayectorias de robocasa365 (pack-dessert, prep-for-sanitizing) fueron sustituidas por la salida de su `gen.py` para mantener la coherencia del par, lo que conviene tener en cuenta al auditar.
- Cobertura incompleta: 30/50 en robocasa365 y 20/24 en robocasa-gr1; las tareas no resueltas estan documentadas pero no cuentan con trayectoria.
- El espejo del leaderboard es una copia de terceros; los ficheros ausentes en la fuente tambien faltan aqui.
- El repositorio depende de hosts externos para los assets de RoboCasa y de commits concretos (`5e7c183`, `756598a`), por lo que la reproducibilidad a largo plazo depende de que esos recursos sigan disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wendy-Fly/EFE-Coding
- Leaderboard espejado (referenciado en la model card): `MLL-Lab/embodied-exam-runs`
- Benchmark RoboCasa (referenciado, commit `756598a`): no se proporciona URL directa en la informacion disponible
- Repositorio del benchmark Embodied First Exam (commit `5e7c183`): no se proporciona URL directa en la informacion disponible
