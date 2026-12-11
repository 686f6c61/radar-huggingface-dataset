# Superstar111/pour_videoprior_limits_meascam_nopause_cw_1cmd_zedaug_10k

## Resumen

Este repositorio contiene un checkpoint de politica vision-lenguaje-accion (VLA) basado en π0.5, el modelo de Physical Intelligence, afinado mediante el framework openpi para una tarea robotica concreta de manipulacion. El modelo ha sido entrenado por el usuario Superstar111 para controlar un brazo YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones, ejecutando tres habilidades encadenadas en un solo episodio: coger una cuchara, recoger garbanzos y verterlos en una olla.

Se trata de una variante de dos vistas de un modelo anterior de tres vistas del mismo autor, entrenada sobre las mismas 299 trayectorias y 133.343 filas de entrenamiento, pero alimentando a la red solo la camara fija cam1 y la camara de muneca, dejando el slot de la muneca derecha a ceros con su mascara desactivada. El entrenamiento es exclusivamente en simulacion y el checkpoint corresponde al paso 10.000 de un calendario planificado de 17.000 pasos que fue detenido anticipadamente.

Es relevante como ejemplo de flujo de trabajo de afinamiento de VLA de proposito general para tareas de manipulacion especificas, y por documentar de forma transparente el estado de un entrenamiento truncado y no evaluado. No obstante, al no existir evaluacion registrada ni bundle de servicio, su utilidad practica inmediata es limitada fuera del contexto de investigacion del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π0.5 (openpi), transformer multimodal con entrada de estado discreto y horizonte de accion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo openpi) |
| Idiomas soportados | no disponible (comandos en ingles en la model card; no se declaran idiomas) |
| Licencia | no disponible (sujeta a los terminos de openpi y pi05_base de Physical Intelligence) |
| Formato de pesos | parametros openpi en `checkpoint/params/` (no safetensors ni GGUF declarados) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de π0.5 (`pi05_base`) con entrada de estado discreto, horizonte de accion de 10 pasos a 10 Hz y 28 articulaciones: 6 articulaciones de brazo expresadas como offsets respecto al comando anterior y 22 articulaciones de mano en valores absolutos. La configuracion de entrenamiento es `pi05_maggie_2skill_cw_openpiaug` sobre el commit `5eaae0d` de openpi (una version modificada que anade estas configuraciones de vertido, no incluida en el repositorio). Se alimenta con dos vistas: cam1 en el slot de imagen base y la camara de muneca en el slot de muneca izquierda, con el slot derecho a ceros y su mascara desactivada.

El entrenamiento usa 299 trayectorias y 133.343 filas, lote de 64, AdamW con recorte de gradiente a 1.0, EMA de 0.999, semilla 43 y estadisticas de normalizacion propias del dataset. El calendario coseno estaba planificado de 5e-5 a 5e-6 con 500 pasos de calentamiento sobre 17.000 pasos, pero el run se detuvo tras guardar el checkpoint del paso 10.000, por lo que la tasa de aprendizaje no completo su decaimiento. Se ejecuto en 2 NVIDIA H200. La aumentacion de imagen aplica color jitter en cada vista y, solo en el slot base (cam1), un recorte aleatorio al 95 % con rotacion de hasta 5 grados.

## Capacidades

- Generacion de acciones de robot a partir de comandos en lenguaje natural e imagenes (VLA), no generacion de texto libre.
- Ejecucion de una secuencia de tres habilidades bajo un unico comando de episodio: coger la cuchara, recoger garbanzos y verterlos en la olla.
- Control de un brazo de 28 articulaciones (6 de brazo + 22 de mano) con horizonte de accion de 10 pasos a 10 Hz.
- Fusion de dos vistas de camara (fija y de muneca) con enmascaramiento del slot de muneca derecha.
- Entrenado en simulacion exclusivamente; no se declara soporte de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles; los comandos documentados estan en ingles.

## Casos de uso

- Investigacion en manipulacion robotica: sirve como punto de partida reproducible para estudiar el efecto del numero de vistas en politicas VLA, comparando este checkpoint de dos vistas con el de tres vistas del mismo autor sobre datos identicos.
- Experimentos de vertido y trasvase de graneles: el modelo esta especializado en coger cuchara, recoger garbanzos y verterlos en una olla, por lo que es adecuado para reproducir esa secuencia en simulacion con el mismo brazo YAM Ultra 2 y mano Sharpa Wave.
- Estudio de entrenamientos truncados: al haberse detenido en el paso 10.000 de 17.000 con el decaimiento de la tasa de aprendizaje incompleto, permite analizar el impacto de la interrupcion temprana en la calidad de la politica.
- Base para nuevo afinamiento: al ser un fine-tune completo de pi05_base, puede reutilizarse como inicializacion para tareas de vertido relacionadas con el mismo montaje fisico.
- Evaluacion de aumentacion de imagen en VLA: la configuracion aplica color jitter y recorte con rotacion solo en la vista base, lo que permite aislar el efecto de la aumentacion por vista.
- Referencia de configuracion openpi: el repositorio documenta config, vistas, filas, lote, pasos y semilla en `RUN_INFO.txt`, util para replicar el pipeline de entrenamiento en openpi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido evaluado, ni en simulacion ni en robot, y que no consta ninguna evaluacion de este run.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 12,4 GB, lo que da una cota inferior aproximada del peso de los parametros en el formato nativo.
- GPU recomendadas: el entrenamiento se realizo en 2 NVIDIA H200; no se documentan requisitos de inferencia.
- Cabe en GPU de consumo: no disponible; sin datos de cuantizacion ni de parametros totales no puede confirmarse.
- Opciones de despliegue: inferencia mediante openpi (el repositorio no incluye bundle de servicio ni comprobacion de consulta grabada, a diferencia del modelo de tres vistas). No se declaran soportes de vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a un formato de politica VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vistas | Estado | Licencia |
|---|---|---|---|---|---|
| Este modelo (2 vistas, paso 10k) | no disponible | no disponible | 2 (cam1 + muneca) | Entrenamiento truncado, sin evaluar | no disponible |
| `pour_videoprior_limits_meascam_nopause_1cmd_zedaug_10k` (3 vistas) | no disponible | no disponible | 3 (incluye cabeza) | Mismo run, con bundle de servicio | no disponible |
| `pour_videoprior_limits_meascam_nopause_cw_1cmd_zedaug_5k` | no disponible | no disponible | 2 | Mismo run, paso 5.000 | no disponible |
| `pi05_base` (Physical Intelligence) | no disponible | no disponible | no disponible | Modelo base de proposito general | segun openpi |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido evaluado ni en simulacion ni en robot; no hay evidencia de que la politica funcione.
- El entrenamiento se detuvo en el paso 10.000 de un calendario de 17.000, con la tasa de aprendizaje sin completar su decaimiento; los pesos pueden estar por debajo de su calidad potencial.
- Entrenado exclusivamente en simulacion, sin validacion en hardware real; el salto de simulacion a realidad no esta caracterizado.
- Especifico de un montaje concreto (YAM Ultra 2 + Sharpa Wave, 28 articulaciones) y de una tarea concreta; no es un modelo de proposito general.
- El repositorio no incluye bundle de servicio ni comprobacion de consulta grabada, lo que complica su despliegue directo.
- Licencia no declarada en el repositorio; el uso comercial queda sujeto a los terminos de openpi y de `pi05_base`, que deben consultarse por separado.
- Riesgo de alucinacion y sesgos: no documentados para este checkpoint; al ser una politica de accion, el riesgo se traduce en acciones fisicas incorrectas mas que en texto erroneo.
- Idiomas soportados no declarados; los comandos documentados estan en ingles.
- La informacion sobre cuantizacion, parametros y contexto no esta disponible, lo que impide estimar con precision los requisitos de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pour_videoprior_limits_meascam_nopause_cw_1cmd_zedaug_10k
- Modelo de tres vistas del mismo autor: https://huggingface.co/Superstar111/pour_videoprior_limits_meascam_nopause_1cmd_zedaug_10k
- Checkpoint del paso 5.000 del mismo run: https://huggingface.co/Superstar111/pour_videoprior_limits_meascam_nopause_cw_1cmd_zedaug_5k
- Repositorio openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
