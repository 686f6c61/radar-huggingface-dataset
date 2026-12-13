# Superstar111/pour_clean_1cmd_b64_restart_10k

## Resumen

`Superstar111/pour_clean_1cmd_b64_restart_10k` es un checkpoint de investigacion de una politica vision-language-action (VLA) basada en π0.5 de Physical Intelligence, entrenada con el framework openpi. El modelo recibe una unica instruccion en lenguaje natural ("pick up the spoon, scoop the beans and pour them into the pot") junto con tres imagenes de camaras simuladas y el estado articular de un brazo YAM con mano Sharpa Wave de 28 articulaciones, y devuelve un horizonte de 10 acciones a 10 Hz. Lo desarrolla el usuario Superstar111 y esta pensado exclusivamente para un experimento de manipulacion robotica en simulacion.

Se trata de un fine-tune completo (no LoRA) sobre `pi05_base`, con entrada de estado discreta, horizonte de accion 10 y 28 articulaciones (6 del brazo como offsets respecto al comando anterior, 22 de la mano en absoluto). El entrenamiento se realizo sobre 300 trayectorias simuladas generadas por un agente de codificacion autonomo, con 99.623 filas de entrenamiento, batch 64 y 2 GPU NVIDIA H200.

El checkpoint es un artefacto de investigacion ya superado ("superseded"), parte de un experimento de tamano de batch del 27 de noviembre de 2026, y no se ha probado en un robot real. Su relevancia es acotada: documenta un resultado negativo de exito multi-habilidad (7 de 50 episodios) en un pipeline de entrenamiento VLA con openpi, util para quien investigue recetas de entrenamiento y evaluacion en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 de openpi, con entrada de estado discreta |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje de contexto largo; procesa prompt + 3 imagenes + estado) |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento, pesos EMA) |
| Idiomas soportados | no disponible (prompts en ingles en los datos de entrenamiento) |
| Licencia | no disponible |
| Formato de pesos | parametros de openpi en `checkpoint/params/` (pesos EMA), mas `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de π0.5 (openpi commit `eca022d`, config `pi05_…_2skill_hcw_nojit`) con estado discreto como entrada, horizonte de accion de 10 pasos a 10 Hz y 28 articulaciones: 6 del brazo como offsets respecto al comando previo y 22 de la mano en valores absolutos. La observacion incluye el estado de 28 angulos medidos seguidos de los 28 objetivos enviados previamente (en radianes), tres imagenes RGB uint8 de 160 x 284 (camara de cabeza, muneca y cam1) y el prompt. La salida es un tensor `actions` de forma (10, 28).

El entrenamiento uso 300 trayectorias simuladas (las mismas que el modelo `stir_clean_1cmd`), cada una recortada al final del vertido, con 99.623 filas de entrenamiento tras el filtro de inactividad del empaquetador. Se aplico un warm restart: el run parte de los pesos finales de un run previo de 3.200 pasos con el mismo batch y datos, y entrena 6.800 pasos adicionales con warm-up y schedule coseno nuevos (sin conservar el estado del optimizador), totalizando 10.000 pasos. Batch 64, semilla 43, estadisticas de normalizacion del propio dataset y 2 GPU NVIDIA H200. El checkpoint publicado corresponde al paso 6.799 de este run (10.000 en total).

## Capacidades

- Generacion de acciones motoras de 10 pasos a 10 Hz para un brazo YAM con mano Sharpa Wave de 28 articulaciones.
- Ejecucion de una instruccion compuesta de tres habilidades en un solo episodio: coger la cuchara, recoger los garbanzos y verterlos en la olla.
- Percepcion visual multimodal a partir de tres camaras simuladas (cabeza, muneca y cam1) a 160 x 284.
- Condicionamiento por prompt en lenguaje natural (un unico comando en los datos de entrenamiento).
- Entrada de estado articular completa (28 angulos medidos + 28 objetivos previos).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual: es una politica de control, no un modelo conversacional.
- No dispone de modo thinking, vision general, audio ni capacidades multilingues documentadas.

## Casos de uso

- Investigacion en recetas de entrenamiento VLA: sirve como punto de comparacion documentado para estudiar el efecto del tamano de batch (64 frente a 32) y del warm restart sobre el exito en tareas de manipulacion compuestas.
- Reproduccion de experimentos openpi: el checkpoint incluye `norm_stats.json` y `SHA256SUMS`, lo que permite verificar la integridad de los pesos y reproducir la inferencia en simulacion con la misma normalizacion.
- Evaluacion de politicas multi-habilidad en simulacion: util para medir tasas de exito por habilidad (coger, recoger, verter) con un juez automatizado y 25 posiciones iniciales reservadas.
- Estudio de degradacion de habilidades encadenadas: el resultado (50 aciertos al coger, 10 al recoger, 10 al verter, 7 de exito completo) es un caso de referencia sobre como se pierde rendimiento al encadenar subtareas.
- Base para ablaciones de datos: al compartir las 300 trayectorias con `stir_clean_1cmd`, permite aislar el efecto del prompt y del recorte de la fase de removido.
- Docencia y formacion en robotica basada en aprendizaje: ejemplo concreto de pipeline completo (datos simulados, fine-tune, evaluacion cerrada) sin necesidad de hardware fisico.
- No es adecuado para despliegue en produccion ni para control de robots reales, ya que nunca se ha ejecutado fuera del simulador.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Episodios evaluados | 50 (25 posiciones iniciales reservadas x 2 muestras, 900 pasos a 10 Hz) |
| Habilidad "pick up" (coger la cuchara) | 50 de 50 |
| Habilidad "scoop" (recoger los garbanzos) | 10 de 50 |
| Habilidad "pour" (verter en la olla) | 10 de 50 |
| Exito de las 3 habilidades | 7 de 50 |

Protocolo: bucle cerrado en simulacion, ejecutando 7 de las 10 filas predichas por consulta, con un unico comando. El exito de 3 habilidades exige superar todas las comprobaciones del juez excepto la de removido (no aplicable en esta tarea), incluida la comprobacion del recuento de garbanzos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario; la VRAM dependera del framework openpi y de la precision de carga.
- GPU de entrenamiento utilizadas: 2 NVIDIA H200.
- GPU recomendadas para inferencia: no documentadas; por el tamano del checkpoint, se requiere una GPU con memoria suficiente para cargar los pesos completos, probablemente de gama profesional (A100/H100 o similar).
- Compatibilidad con GPU de consumo: no confirmada. Un checkpoint de este tamano no cabe en GPUs de consumo de 8-12 GB sin cuantizacion o particionado, y no se documentan opciones de cuantizacion.
- Opciones de despliegue: openpi (commit `eca022d` o compatible) como framework de referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles; el modelo opera a 10 Hz en simulacion segun el protocolo de evaluacion, pero no se publican cifras de latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pour_clean_1cmd_b64_restart_10k` (este) | no disponible | no aplica | 7/50 exito de 3 habilidades | no disponible | Hugging Face |
| `Superstar111/pour_clean_1cmd_b64` | no disponible | no aplica | no disponible en la informacion | no disponible | Hugging Face |
| `Superstar111/stir_clean_1cmd` | no disponible | no aplica | no disponible en la informacion | no disponible | Hugging Face |
| `pi05_base` (Physical Intelligence) | no disponible | no aplica | no disponible | terminos de openpi | openpi |

La comparativa se limita a checkpoints del mismo autor y al modelo base, ya que no se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint superado ("superseded") y no publicado previamente: no debe tratarse como un modelo final ni como referencia de calidad.
- Entrenado exclusivamente en simulacion y nunca ejecutado en un robot real; el transfer a hardware fisico no esta validado.
- Rendimiento bajo en habilidades encadenadas: solo 7 de 50 episodios completan las tres habilidades, con caida acusada entre "coger" (50/50) y "recoger" (10/50).
- Entrenado con un unico prompt y una unica tarea; no generaliza a otras instrucciones ni a otros objetos.
- Dataset de solo 300 trayectorias generadas por un agente autonomo, sin videos humanos, lo que limita la diversidad de comportamientos.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, el modelo base `pi05_base` se rige por los terminos de openpi, que deben consultarse.
- El run de entrenamiento no incluye el registro completo del job (nombra maquinas del cluster), lo que dificulta la auditoria.
- Riesgo de sobreajuste al simulador y a las condiciones de iluminacion y camaras concretas del entorno de entrenamiento.
- No es un modelo de lenguaje: no admite tool calling, agentes multi-paso ni conversacion; usarlo fuera de su tarea de control no tiene sentido.
- El juez de evaluacion es propio del autor y excluye la comprobacion de removido; los resultados no son directamente comparables con otros benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pour_clean_1cmd_b64_restart_10k
- Checkpoint previo (run de 3.200 pasos, batch 64): https://huggingface.co/Superstar111/pour_clean_1cmd_b64
- Modelo con las mismas trayectorias (tarea de removido): https://huggingface.co/Superstar111/stir_clean_1cmd
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
