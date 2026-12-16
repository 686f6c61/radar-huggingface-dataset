# twanghcmut/svgar-libero-adapters

## Resumen

SV-GAR LoRA adapters es un conjunto de adaptadores LoRA de rango 32 (aproximadamente 40 millones de parametros, unos 160 MB cada uno) entrenados sobre el modelo base congelado SANA-Robot-AR 4.5B, un world action model orientado a robotica. El desarrollo corre a cargo del usuario twanghcmut y el repositorio se publica bajo la etiqueta de pipeline `robotics` con licencia `other`. Los adaptadores no incluyen los pesos base: solo contienen los pesos LoRA y los artefactos de entrenamiento (`adapter.pt`, `args.json`, `holdout.json`, `log.jsonl`).

El problema que abordan es el de la recuperacion en tareas manipulativas del benchmark LIBERO-Recovery, concretamente la tarea LIVING_ROOM_SCENE2 ("put both the alphabet soup and the tomato sauce in the basket") cuando el objeto de inicio aparece volcado. Cada adaptador se entrena para un unico estado de recuperacion, y el repositorio documenta una comparativa de rondas de entrenamiento con resultados de exito medidos sobre 148 rollouts (37 estados iniciales volcados x 4 semillas).

Su relevancia es metodologica mas que de producto: el repositorio expone de forma inusual la variabilidad entre semillas de entrenamiento (dos adaptadores con datos y receta identicos obtienen 96/148 y 59/148, McNemar p < 0.001), lo que lo convierte en una referencia util para quien evalue tecnicas de ajuste fino en world action models y quiera interpretar correctamente las diferencias entre rondas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre el modelo base SANA-Robot-AR 4.5B (world action model) |
| Parametros totales | ~40 M por adaptador (solo pesos LoRA; el base de 4.5B no se incluye) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (la del modelo base SANA-Robot-AR) |
| Formato de pesos | `adapter.pt` (PyTorch); ~160 MB por adaptador |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 32 acoplados a un modelo base congelado SANA-Robot-AR de 4.5B de parametros, descrito por el autor como world action model. El repositorio no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atencion, representacion de acciones), por lo que ese dato queda como no disponible. El entrenamiento se realizo con el script `tools/train_dream.py` con los siguientes hiperparametros: `--lam 0`, `--p-drop 1.0`, `--init wam_r0/adapter.pt`, `--repeat-first 2`, `--steps 600`, `--budget 16`, `--lr 3e-4`. Se ejecuto sobre una unica A100 de 80 GB, con aproximadamente 35 minutos por adaptador.

El procedimiento sigue un esquema de "flywheel" iterativo: se parte de `wam_r0` (solo demos emparejadas), se anaden recuperaciones generadas por el planificador (`wam_flat`), se prueban variantes de la ronda 1 (`wam_r1n`, `wam_r1m`, `wam_r1x`) y se acumulan recuperaciones de los propios rollouts del modelo en las rondas 2 y 3 (`wam_r2a`, `wam_r2b`, `wam_r3a`, `wam_r3c`). Las evaluaciones son sim-to-sim con renderizado de aspecto Gaussian-splat (`gs`), sobre 37 estados iniciales volcados, 4 semillas de rollout por estado (148 rollouts) y un maximo de 400 pasos de control. Los resultados por rollout se publican en el dataset `twanghcmut/svgar-libero-recovery`, bajo `eval/`.

## Capacidades

- Control de robotica manipulativa en simulacion para la tarea LIBERO-Recovery LIVING_ROOM_SCENE2 (colocar sopa de letras y salsa de tomate en la cesta cuando uno de los objetos aparece volcado).
- Recuperacion desde estados iniciales degradados: el adaptador esta especializado en el estado volcado, no en la tarea completa en condiciones nominales.
- Aprendizaje por refuerzo iterativo con datos autogenerados (flywheel): los adaptadores de rondas superiores incorporan recuperaciones extraidas de los propios rollouts del modelo.
- Compatibilidad con el pipeline de entrenamiento `tools/train_dream.py` del modelo base, incluyendo inicializacion desde un adaptador previo (`--init`) y repeticion de la primera transicion (`--repeat-first`).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes, razonamiento multi-paso ni multilingue: el artefacto es especificamente un adaptador de politica para robotica.

## Casos de uso

- Investigacion en recuperacion de fallos en manipulacion: el adaptador permite evaluar politicas especializadas en estados iniciales volcados dentro de LIBERO-Recovery, comparando el exito frente a la politica base sin adaptar.
- Estudio de la variabilidad por semilla en ajuste fino: `wam_r2a` y `wam_r2b` comparten datos y receta y difieren solo en la semilla (96/148 frente a 59/148), lo que sirve como caso de control para disenar protocolos de evaluacion con multiples semillas.
- Validacion de tecnicas de flywheel: las rondas r1, r2 y r3 permiten medir si anadir recuperaciones generadas por el propio modelo mejora el exito o lo degrada (`wam_r3c` cae a 54/148 pese a anadir 39 recuperaciones).
- Reproducibilidad de experimentos: el repositorio incluye `args.json`, `holdout.json` y `log.jsonl` por adaptador, lo que permite reconstruir el particionado de episodios y la curva de perdida de cada entrenamiento.
- Punto de partida para nuevos adaptadores: cualquier grupo puede inicializar desde `wam_r0/adapter.pt` o `wam_r2a` con `--init` y continuar el entrenamiento sobre su propia tarea LIBERO.
- Analisis de coste computacional en robotica: el repositorio documenta 35 minutos en A100 80 GB por adaptador de 600 pasos, dato util para planificar presupuestos de experimentacion con world action models.
- Docencia y revision de metodologia: el caso ilustra por que no deben compararse rondas con una sola ejecucion por configuracion, con una prueba estadistica explicita (McNemar) incluida.

## Benchmarks y rendimiento

Evaluacion sobre 37 estados iniciales volcados, 4 semillas de rollout por estado (148 rollouts), maximo 400 pasos de control, sim-to-sim con render `gs`:

| Adaptador | Datos de entrenamiento | Exito |
|---|---|---|
| wam_r0 | solo demos emparejadas | 37/148 |
| wam_flat | demos emparejadas + recuperaciones del planificador (`tip_train`, `tip2_*`) | 75/148 |
| wam_r1n | ronda 1, anade rollouts guiados de r0 | 50/148 |
| wam_r1m | variante de ronda 1 | 56/148 |
| wam_r1x | variante de ronda 1 | 54/148 |
| wam_r2a | datos flat + recuperaciones `r2src_*`, semilla 0 | 96/148 |
| wam_r2b | mismos datos y receta que r2a, semilla 1 | 59/148 |
| wam_r3a | datos de r2a + 14 recuperaciones de rollouts de r2a (`r3src_*`) | 90/148 |
| wam_r3c | datos de r3a + 39 recuperaciones adicionales de rollouts de r2a (`r3c*`) | 54/148 |

Nota del autor: `wam_r2a` y `wam_r2b` difieren unicamente en la semilla de entrenamiento y obtienen 96 y 59 (McNemar pareado, p < 0.001), por lo que cualquier diferencia de una sola ejecucion entre rondas debe interpretarse con esa variabilidad en mente. Las mayores ganancias se concentran en estados iniciales ya practicados por el flywheel.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada. Los adaptadores ocupan ~160 MB cada uno, pero la inferencia requiere cargar el modelo base SANA-Robot-AR de 4.5B, cuyo requisito de memoria no se documenta.
- GPU de entrenamiento documentada: una A100 de 80 GB por adaptador, ~35 minutos para 600 pasos.
- Cabe en GPU de consumo: no disponible; no se indica si el modelo base de 4.5B se ha probado en GPUs de gama consumer.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama). El flujo previsto es el script de entrenamiento/evaluacion `tools/train_dream.py` del modelo base con `--init` apuntando al `adapter.pt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparativa interna entre adaptadores del propio repositorio se recoge en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SV-GAR LoRA adapters (este) | ~40 M por adaptador sobre base 4.5B | no disponible | 37-96/148 en LIBERO-Recovery LIVING_ROOM_SCENE2 | other | Hugging Face, repo de 1.4 GB |
| Alternativas de robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos base no se incluyen: el repositorio solo contiene adaptadores LoRA, por lo que no es utilizable sin acceso a SANA-Robot-AR 4.5B.
- Especializacion extrema: cada adaptador se entrena para una unica tarea (LIVING_ROOM_SCENE2) y un unico estado inicial volcado; no hay evidencia de generalizacion a otras tareas, escenas o condiciones nominales.
- Evaluacion exclusivamente sim-to-sim: no se reportan resultados sim-to-real ni en hardware fisico.
- Alta varianza por semilla: dos ejecuciones con datos y receta identicos difieren en 37 puntos de exito (96/148 frente a 59/148, p < 0.001). Cualquier conclusion basada en una sola ejecucion es fragil.
- Degradacion al anadir datos: `wam_r3c`, con mas recuperaciones que `wam_r3a`, obtiene peor resultado (54/148 frente a 90/148), lo que sugiere que el flywheel no mejora de forma monotona.
- Sesgo hacia estados practicados: el autor indica que las mayores ganancias se dan en estados iniciales que el flywheel ya habia practicado.
- Licencia `other` heredada de SANA-Robot-AR: no se detallan los terminos concretos, por lo que el uso comercial no puede asumirse sin revisar la licencia del modelo base.
- Idioma y contexto: no disponibles; el artefacto no es un modelo de lenguaje y no aplican las metricas habituales de MMLU, HumanEval o GSM8K.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de terceros.

## Enlaces

- Repositorio de adaptadores: https://huggingface.co/twanghcmut/svgar-libero-adapters
- Dataset de evaluacion: `twanghcmut/svgar-libero-recovery` (resultados por rollout en `eval/`)
- Modelo base: SANA-Robot-AR 4.5B (world action model; enlace no disponible en la informacion proporcionada)
- Paper, blog o demo: no disponibles en la informacion proporcionada
