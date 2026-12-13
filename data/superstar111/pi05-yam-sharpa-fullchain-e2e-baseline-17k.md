# Superstar111/pi05-yam-sharpa-fullchain-e2e-baseline-17k

## Resumen

π0.5 aplicado a un brazo YAM con mano Sharpa Wave (28 articulaciones: 6 de brazo y 22 de mano) para una tarea de manipulacion simulada con cuchara y garbanzos. El modelo ejecuta una cadena completa de habilidades bajo una sola instruccion en lenguaje natural: "coger la cuchara, recoger los garbanzos, verterlos en la olla y remover". Se trata de un fine-tune del modelo base pi05_base de Physical Intelligence realizado con la libreria openpi, entrenado exclusivamente en simulacion y que no ha sido probado en un robot fisico.

El checkpoint corresponde al paso 17.299 de un entrenamiento de 17.300 pasos, con un ajuste fino completo sobre 300 trayectorias simuladas de 900 pasos cada una (269.389 filas de entrenamiento). Es un baseline de investigacion: el propio autor lo describe como un checkpoint de referencia, no como una politica recomendada ni publicada previamente. El repositorio ocupa 12,4 GB y contiene unicamente los parametros EMA y las estadisticas de normalizacion.

Su relevancia es acotada: ilustra el flujo de trabajo de openpi para politicas vision-language-action (VLA) de cadena completa y documenta de forma transparente los resultados de evaluacion, que muestran un exito muy bajo en la tarea completa (0 a 5 exitos sobre 50 episodios segun la lectura) pese a completar con frecuencia las subtareas individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5 sobre transformer, fine-tune completo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento) |
| Idiomas soportados | no disponible (instrucciones en ingles en los datos) |
| Licencia | no disponible (sujeta a los terminos de openpi y pi05_base) |
| Formato de pesos | parametros openpi (carpeta `checkpoint/params`), con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo del π0.5 de Physical Intelligence, un VLA que combina un backbone vision-language con una cabeza de acciones. La configuracion usada (`pi05_..._2skill_hcw_nojit`) emplea entrada de estado discreta, horizonte de accion de 10 pasos a 10 Hz y 28 articulaciones: 6 del brazo como offsets respecto al comando anterior y 22 de la mano en valores absolutos. La observacion incluye el estado medido y los ultimos objetivos enviados (28 + 28 valores en radianes), tres imagenes RGB de 160 x 284 (cabecera, muneca y cam1) y el prompt de texto; la salida son 10 x 28 acciones.

El entrenamiento partio de pi05_base con openpi en el commit `eca022d` (una version modificada que anade las configs y que no se incluye en el repositorio). Se ejecutaron 17.300 pasos con batch 32, semilla 43 y una unica NVIDIA H200, usando las estadisticas de normalizacion del propio dataset. Los datos son 300 trayectorias simuladas generadas por una sesion de agente de codificacion autonomo que recibio la descripcion de la tarea y el simulador; no hay videos humanos y no se aplicaron las reglas de agarre del laboratorio. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de secuencias de acciones de 10 pasos a 10 Hz para 28 articulaciones (6 de brazo, 22 de mano).
- Ejecucion de una cadena de habilidades bajo una sola instruccion: coger, recoger, verter y remover.
- Percepcion multimodal a partir de tres camaras simuladas (cabecera, muneca, cam1) a 160 x 284.
- Condicionamiento por prompt de texto en lenguaje natural.
- Control de lazo cerrado en simulacion con ejecucion parcial del chunk predicho (2, 5 o 7 filas por consulta).
- No soporta tool calling ni function calling.
- No se documentan capacidades de agente multi-paso fuera del bucle de control, ni capacidades multilingues, ni modo thinking, vision general o audio.

## Casos de uso

- Investigacion en politicas VLA de cadena completa: sirve como baseline reproducible para comparar metodos que encadenen multiples habilidades bajo un unico comando en lugar de politicas por subtarea.
- Experimentacion con openpi: el checkpoint y las estadisticas de normalizacion permiten reproducir el pipeline de inferencia y evaluacion en simulacion con el mismo protocolo.
- Estudio de ejecucion parcial de chunks: los resultados con 2, 5 y 7 filas por consulta permiten analizar el compromiso entre reactividad y estabilidad del control.
- Generacion de datos sinteticos de referencia: las 300 trayectorias y 269.389 filas documentadas sirven para comparar estrategias de recogida de datos con agentes autonomos frente a teleoperacion.
- Analisis de fallos en manipulacion de granulos: las comprobaciones de recuento de garbanzos y de permanencia en la olla permiten estudiar derrames y perdida de objetos.
- Docencia y prototipado en robotica simulada: ejemplo completo de fine-tune de un VLA con un solo comando, util para cursos y talleres sobre openpi.
- No es adecuado para despliegue en produccion ni en robot fisico: el autor indica que no se ha ejecutado en un robot y que no es una politica recomendada.

## Benchmarks y rendimiento

Evaluacion en lazo cerrado en simulacion sobre 25 inicios reservados x 2 muestras (50 episodios de 900 pasos a 10 Hz), con una sola instruccion y juicio por comprobaciones de coger, recoger, verter, remover, holguras, limites y recuento de garbanzos.

| Filas por consulta | Exito (a) | Exito (b) | Exito (c) | Cogio | Recogio | Vertio |
|---|---|---|---|---|---|---|
| 2 | 0 de 50 | 0 de 50 | 2 de 50 | 38 | 26 | 22 |
| 5 | 2 de 50 | 1 de 50 | 5 de 50 | 46 | 43 | 43 |
| 7 | 3 de 50 | 2 de 50 | 4 de 50 | 37 | 33 | 33 |

Las tres lecturas de exito corresponden a la comprobacion de remover: (a) el garbanzo mediano recorre al menos 10 cm por el fondo de la olla; (b) la fila de remover del juez; (c) el borde del cuenco de la cuchara recorre al menos 5 cm dentro de la olla tras verter. Cada una exige ademas que al menos el 90 % de los garbanzos que entraron en la olla permanezcan en ella. No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio necesario para los pesos.
- Entrenamiento documentado: 1 NVIDIA H200 con batch 32 durante 17.300 pasos.
- GPU recomendadas para inferencia: no disponibles; por tamano del checkpoint, se requiere una GPU con al menos 16-24 GB de memoria, aunque no se especifica.
- Cabe en GPU de consumo: no confirmado; probablemente en modelos con 24 GB o mas, sin datos del autor.
- Opciones de despliegue: openpi (commit `eca022d` con las configs correspondientes, no incluidas en el repositorio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles; el control opera a 10 Hz y el chunk predicho es de 10 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 YAM + Sharpa (este) | no disponible | no disponible | 0-5 exitos de 50 en tarea completa | no disponible | Hugging Face (12,4 GB) |
| pi05_base (Physical Intelligence) | no disponible | no disponible | no disponible en esta ficha | terminos de openpi | via openpi |
| Otros VLA de openpi | no disponible | no disponible | no disponible | terminos de openpi | via openpi |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Entrenado solo en simulacion y nunca ejecutado en un robot fisico; el propio autor lo califica de baseline de investigacion y no de politica recomendada.
- Rendimiento muy bajo en la tarea completa: como maximo 5 exitos de 50 episodios en la lectura (c) con 5 filas por consulta, y 0 en varias combinaciones.
- Datos generados por un agente autonomo sin videos humanos y sin aplicar las reglas de agarre del laboratorio, lo que puede introducir sesgos en las trayectorias.
- Dependencia de una version modificada de openpi (commit `eca022d`) cuyas configs no se incluyen en el repositorio, lo que complica la reproducibilidad directa.
- El registro de ejecucion del entrenamiento no se incluye (nombra maquinas del cluster).
- Licencia no especificada: el uso comercial queda sujeto a los terminos de openpi y del modelo base pi05_base, que deben consultarse por separado.
- Sin datos sobre sesgos, alucinacion, cobertura idiomatica ni robustez fuera del simulador.
- Cero descargas y cero likes en el momento de la consulta; sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-fullchain-e2e-baseline-17k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Modelo base pi05_base (via openpi): https://github.com/Physical-Intelligence/openpi
