# Superstar111/pi05-yam-sharpa-knot16grip-video-h50-5k

## Resumen

π0.5 two-arm knot student es un checkpoint de politica robótica (vision-language-action) afinado con openpi sobre el modelo base `pi05_base` de Physical Intelligence. Lo desarrolla el usuario Superstar111 y resuelve una tarea muy concreta: atar un nudo corredizo (overhand knot) en una cuerda que descansa sobre una mesa, usando dos brazos YAM, cada uno equipado con una mano Sharpa Wave, sumando 56 articulaciones en total. Toda la tarea se ejecuta bajo una única instrucción textual fija: "tie an overhand knot in the rope".

El modelo se ha entrenado exclusivamente en simulacion, con 300 trayectorias exitosas generadas por un agente de codificacion autonomo que construyo y ajusto un controlador para la tarea. No consta ninguna evaluacion de este checkpoint, ni en simulacion ni en robot real. El repositorio ocupa 12,4 GB y corresponde al paso 5.000 de entrenamiento de la primera etapa (de 6.000 pasos), antes de que terminase el decaimiento coseno de la tasa de aprendizaje.

Por su naturaleza, es un artefacto de investigacion muy especializado: no es un modelo de proposito general ni un asistente conversacional, sino una politica de control motor entrenada para una tarea de manipulacion bimanual concreta. Su interes esta en documentar el pipeline completo de openpi aplicado a un escenario de cuerdas y nudos con hardware especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5 de openpi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (estado discreto de hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompt fijo en ingles) |
| Licencia | no disponible (sujeta a los terminos de openpi y `pi05_base`) |
| Formato de pesos | parametros openpi (checkpoint en `checkpoint/params/`, pesos EMA) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se afina con la configuracion `pi05_knot_h50`, que anade a los configs π0.5 de openpi una politica especifica para nudos bimanuales y una proyeccion de acciones ensanchada de 32 a 56 dimensiones (manteniendo los valores originales). La entrada de estado es discreta (maximo 512 tokens), el horizonte de accion es de 50 pasos a 10 Hz y la anchura de accion es de 56 articulaciones.

El entrenamiento uso 300 trayectorias simuladas exitosas de la tarea, generadas por un agente autonomo a partir de una descripcion de tarea (version `knot16grip`) y una unica demostracion humana en video (atar los cordones de un zapato). Cada trayectoria se re-rendering desde sus articulaciones y cuerda registradas, con path tracing sobre fotografias de la mesa del laboratorio, en tres vistas: camara de cabeza y una camara por muneca. Imagenes de 284 x 160 en JPEG calidad 95, con 250.008 filas de entrenamiento (una por instante de consulta), cada una con un bloque de 50 objetivos de articulaciones. Se uso AdamW con recorte de gradiente a 1.0, EMA 0.999, augmentacion de imagen por defecto de openpi, batch 64, tasa de aprendizaje coseno de 5e-5 a 5e-6 con 500 pasos de warm-up, sobre 4 GPUs H200. Este checkpoint corresponde al paso 5.000 de una etapa de 6.000 pasos.

## Capacidades

- Generacion de acciones motoras para dos brazos YAM con manos Sharpa Wave (56 articulaciones: 6 de brazo y 22 de mano por lado).
- Control bimanual coordinado a 10 Hz con horizonte de accion de 50 pasos.
- Percepcion visual multimodal a partir de tres camaras: cabeza y dos munecas (imagenes uint8 RGB de 160 x 284 x 3).
- Condicionamiento por instruccion textual fija ("tie an overhand knot in the rope").
- Entrada de estado articular medido (56 angulos en radianes) y de comando previo (`previous_command_rad`).
- Salida de acciones con columnas de brazo como offsets respecto al comando previo y columnas de mano como objetivos absolutos.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Investigacion en manipulacion bimanual con cuerdas: sirve como punto de partida para estudiar politicas de nudos con dos brazos y manos antropomorficas, aprovechando el pipeline documentado de openpi.
- Reproduccion de experimentos de openpi: el checkpoint incluye estadisticas de normalizacion y sumas de verificacion, lo que permite reproducir el entrenamiento y comparar variantes (por ejemplo, el checkpoint de 6k).
- Base para fine-tuning en tareas de cordones y nudos: al estar entrenado con la version `knot16grip`, puede reutilizarse para adaptar la politica a otras configuraciones de agarre o de cuerda.
- Estudio de generacion sintetica de datos: las 300 trayectorias renderizadas con path tracing y superpuestas a fotografias permiten analizar el impacto del dominio visual sintetico en el aprendizaje.
- Evaluacion de robustez ante vistas de camara no medidas: la camara de muneca izquierda se coloco en espejo de la derecha y no se ha medido en robot, lo que constituye un caso de estudio sobre calibracion.
- Docencia y divulgacion: como ejemplo completo de configuracion de openpi (estado discreto, horizonte 50, proyeccion de 56 acciones) para cursos de robotica aprendida.
- No es adecuado para atencion al cliente, generacion de codigo, matematicas ni tareas de lenguaje general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no consta ninguna evaluacion de este checkpoint, ni en simulacion ni en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario).
- GPU recomendadas: no disponible; el entrenamiento uso 4 GPUs H200.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del checkpoint (12,4 GB) sugiere que podria caber en GPUs de 24 GB o mas, pero no hay datos oficiales.
- Opciones de despliegue: el modelo esta pensado para ejecutarse con openpi (commit `cf1fba9`, no incluido en el repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles; la politica opera a 10 Hz con horizonte de 50 pasos, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este) | no disponible | no disponible | Nudo corredizo bimanual en simulacion | no disponible | Hugging Face, 0 descargas |
| `Superstar111/pi05-yam-sharpa-knot16grip-video-h50-6k` | no disponible | no disponible | Misma tarea, paso 5.999 | no disponible | Hugging Face |
| `pi05_base` (openpi, Physical Intelligence) | no disponible | no disponible | Politica VLA general | terminos de openpi | openpi |

No se dispone de datos de rendimiento comparables entre estos checkpoints; la unica diferencia documentada es el numero de pasos de entrenamiento.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion; no se ha ejecutado en un robot real.
- Sin evaluacion registrada: no hay evidencia de exito de la tarea ni en simulacion ni en hardware.
- Checkpoint intermedio: corresponde al paso 5.000 de 6.000, antes de completar el decaimiento de la tasa de aprendizaje; el checkpoint de 6k es el final de la etapa.
- Una unica instruccion textual fija; no admite variaciones de prompt ni multilingue.
- Depende de una version modificada de openpi (commit `cf1fba9`) no incluida en el repositorio, lo que complica la reproducibilidad.
- La camara de muneca izquierda se coloco en espejo de la derecha y no se ha medido en robot, lo que puede introducir sesgos de calibracion.
- Los datos de entrenamiento son sinteticos (renderizados con path tracing sobre fotografias), con posible brecha de dominio respecto al mundo real.
- Licencia no disponible; el uso comercial queda sujeto a los terminos de openpi y de `pi05_base`, que deben consultarse.
- Riesgo de sobreajuste a la tarea y al hardware concretos (brazos YAM y manos Sharpa Wave); no es transferible a otras morfologias sin reentrenamiento.
- No apto para tareas de lenguaje, codigo, matematicas ni conversacion.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot16grip-video-h50-5k
- Checkpoint relacionado (paso 5.999): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot16grip-video-h50-6k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Resultado de busqueda web: https://cfccharities.opm.gov/app/#!/home (no relacionado con el modelo)
