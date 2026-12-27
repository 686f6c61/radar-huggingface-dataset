# RutamBhagat/pusht-diffusion

## Resumen

`pusht-diffusion` es una politica de imitacion basada en Diffusion Policy, implementada con la libreria LeRobot (v0.7.1) y publicada por el usuario RutamBhagat. El modelo aprende a controlar un brazo robotico en la tarea PushT del entorno `gym_pusht/PushT-v0` a partir del conjunto de datos `lerobot/pusht`, y se distribuye como checkpoint listo para inferencia en formato safetensors.

El repositorio tiene un tamano de 0,3 GB y los metadatos del Hub declaran 76.070.452 parametros en los pesos. Se trata de un modelo especializado de robonica y aprendizaje por imitacion, no de un modelo de lenguaje: su salida es una trayectoria de acciones (horizonte de 16 pasos, 8 acciones ejecutadas, 2 observaciones de historial) generada mediante difusion con un backbone de dimensiones `[256, 512, 1024]` y GroupNorm.

Su relevancia actual es limitada pero concreta: sirve como referencia reproducible dentro del proyecto `pusht-imitation-bench`, con un checkpoint seleccionado sobre semillas de validacion disjuntas (`1000..1009`) y un benchmark de 50 semillas que compara variantes de muestreo DDIM y DDPM con intervalos de confianza. Es util para quienes evaluan politicas de difusion en tareas de manipulacion estandarizadas antes de escalar a robots reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (politica de difusion con backbone convolucional y GroupNorm, libreria LeRobot) |
| Parametros totales | 76.070.452 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion de `n_obs_steps=2`, horizonte de prediccion `horizon=16` |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors con EMA warmup) |
| Idiomas soportados | no disponibles (modelo de robonica, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

La politica sigue el esquema Diffusion Policy: un modelo generativo que produce secuencias de acciones mediante denoising iterativo. El checkpoint corresponde al paso `050000/pretrained_model_ema` con pesos EMA de tipo warmup. La configuracion de entrenamiento documentada incluye `horizon=16`, `n_action_steps=8`, `n_obs_steps=2`, `drop_n_last_frames=7`, `crop_shape=[84, 84]`, `use_group_norm=true`, `down_dims=[256, 512, 1024]`, `batch_size=64`, `pretrained_backbone_weights=null` y un schedule coseno con `steps=100000`.

El modelo se entreno de forma nativa sobre `lerobot/pusht`. No se documenta el numero total de tokens (no aplica) ni la composicion detallada del dataset mas alla de su identificador en el Hub. No hay informacion sobre RLHF, DPO ni refuerzo por retroalimentacion humana; el paradigma es puramente aprendizaje por imitacion supervisado sobre demostraciones. El checkpoint se eligio usando semillas de validacion disjuntas (`1000..1009`) para evitar fuga de informacion respecto al conjunto de evaluacion `0..49`.

## Capacidades

- Generacion de trayectorias de accion para la tarea PushT a partir de observaciones de imagen (crop de 84x84) y estado.
- Prediccion con horizonte de 16 pasos y ejecucion de 8 acciones por inferencia (`n_action_steps=8`).
- Muestreo configurable: DDPM-100, DDIM-20 y DDIM-10, con distintos compromisos entre latencia y calidad.
- Integracion nativa con la libreria LeRobot para entrenamiento, evaluacion y despliegue.
- No soporta: generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling, function calling, agentes, capacidades multilingues, vision general ni audio.
- No implementa modo de razonamiento extendido ni decodificacion especulativa.

## Casos de uso

- Evaluacion reproducible de politicas de imitacion: el checkpoint permite comparar variantes de muestreo (DDIM-20 frente a DDPM-100 frente a DDIM-10) sobre el mismo entorno `gym_pusht/PushT-v0` con 50 semillas, usando los intervalos de confianza publicados como linea base.
- Simulacion de control de manipulacion en investigacion academica: sirve como punto de partida para estudiar el efecto de hiperparametros como `horizon`, `n_action_steps` o `down_dims` sobre la tasa de exito en PushT.
- Generacion de datos sinteticos de trayectorias: ejecutando el modelo en simulacion se obtienen rollouts de acciones utiles para augmentar datasets de imitacion o para preentrenar politicas en tareas relacionadas.
- Integracion en pipelines de LeRobot: el formato safetensors y la libreria asociada permiten cargar el checkpoint directamente en scripts de entrenamiento o evaluacion existentes sin conversion intermedia.
- Validacion de infraestructura de inferencia robotica: por su tamano reducido (0,3 GB) y latencia medida (24,12 ms p95 con DDIM-10 y 46,86 ms p95 con DDIM-20), es adecuado para probar cadenas de despliegue en entornos simulados antes de migrar a politicas mayores.
- Referencia para despliegue en robot real de bajo coste: un modelo de ~76 millones de parametros y latencias por debajo de 50 ms p95 en regimen DDIM-20 es candidato razonable para bucles de control a baja frecuencia, siempre que la tarea destino sea compatible con el espacio de acciones de PushT.
- Estudio de compromiso calidad-latencia: el par de puntos DDIM-20 (64,0% de exito, 46,86 ms p95) y DDIM-10 (60,0% de exito, 24,12 ms p95) permite cuantificar cuanto rendimiento se sacrifica al reducir pasos de muestreo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark de 50 semillas (`0..49`, `gym_pusht/PushT-v0`):

| Variante | Tasa de exito | Intervalo de confianza | Recompensa maxima media | Cobertura de recompensa | Latencia p95 | Latencia por paso |
|---|---|---|---|---|---|---|
| DDIM-20 (Pareto optimo) | 64,0% | [50,1%, 75,9%] | 0,9890 | 94,0% | 46,86 ms | 6,17 ms |
| DDPM-100 | 64,0% | [50,1%, 75,9%] | 0,9772 | no disponible | 229,19 ms | 29,24 ms |
| DDIM-10 | 60,0% | [46,2%, 72,4%] | 0,9569 | no disponible | 24,12 ms | 3,29 ms |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni equivalentes, dado que el modelo no es linguistico. Tampoco se proporcionan comparaciones directas contra otras politicas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 76.070.452 parametros, en precision completa (fp32) los pesos ocupan aproximadamente 304 MB, y en fp16/bf16 alrededor de 152 MB, a lo que hay que sumar la memoria de activaciones durante el proceso de denoising.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cualquier GPU consumer con al menos 2-4 GB de VRAM deberia ser suficiente para inferencia; se desconoce si se probo en algun modelo concreto (A100, H100, RTX 4090, etc.).
- Consumer GPU: si, el modelo cabe con holgura en tarjetas consumer modernas por su escala (~0,3 GB de repo). No hay confirmacion oficial de GPUs concretas probadas.
- Opciones de despliegue: libreria LeRobot (indicada en `library_name`), carga directa de safetensors. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: latencias p95 publicadas de 46,86 ms (DDIM-20), 229,19 ms (DDPM-100) y 24,12 ms (DDIM-10), con coste amortizado de 6,17 ms/paso, 29,24 ms/paso y 3,29 ms/paso respectivamente. No se detalla el hardware empleado en la medicion, por lo que estos valores son orientativos y no comparables sin la plataforma concreta.

## Comparativa con modelos similares

No se dispone de comparativas con otras politicas Diffusion Policy en la informacion proporcionada. Los unicos puntos de comparacion internos son las variantes de muestreo del propio checkpoint:

| Modelo | Parametros | Contexto / horizonte | Tasa de exito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pusht-diffusion (DDIM-20) | 76.070.452 | horizon 16, n_action_steps 8 | 64,0% | no disponible | Hugging Face (0 descargas, 0 likes) |
| pusht-diffusion (DDIM-10) | 76.070.452 | horizon 16, n_action_steps 8 | 60,0% | no disponible | mismo repo |
| pusht-diffusion (DDPM-100) | 76.070.452 | horizon 16, n_action_steps 8 | 64,0% | no disponible | mismo repo |
| Politicas alternativas de PushT | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, por lo que no se puede asumir uso comercial sin contactar con el autor.
- El checkpoint esta especializado exclusivamente en la tarea PushT del entorno `gym_pusht/PushT-v0`; no se documenta capacidad de generalizacion a otras tareas, morfologias de robot ni entornos reales.
- Los intervalos de confianza son amplios: con 50 semillas, la tasa de exito del 64,0% tiene un intervalo [50,1%, 75,9%], lo que implica incertidumbre considerable en la estimacion.
- El modelo se entreno sobre un unico dataset (`lerobot/pusht`); se desconocen sesgos, cobertura de condiciones y posible sobreajuste al simulador.
- Las latencias publicadas no indican la GPU ni el hardware empleado, lo que limita su utilidad como referencia de rendimiento.
- El repositorio no registra descargas ni likes en el momento de la consulta; no hay evidencia externa de uso en produccion.
- Al ser un modelo de difusion con muestreo iterativo, la latencia crece linealmente con el numero de pasos; variantes con mas pasos pueden comprometer bucles de control en tiempo real.
- No se documenta ningun tipo de cuantizacion, por lo que las opciones de reduccion de memoria no estan validadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RutamBhagat/pusht-diffusion
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/pusht
- Repositorio del benchmark: https://github.com/RutamBhagat/pusht-imitation-bench
- Libreria LeRobot: no disponible como enlace en la informacion proporcionada
