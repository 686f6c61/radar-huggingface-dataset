# RainyBot/SeGo-pi

## Resumen

SeGo-pi es una coleccion de politicas de robotica (policies) ajustadas mediante fine-tuning sobre el modelo base pi0, distribuidas en formato PyTorch con pesos safetensors. Lo desarrolla el usuario RainyBot y esta orientado a dos plataformas roboticas concretas: RealMan y xTrainer2. El repositorio no contiene un modelo de lenguaje general, sino un conjunto de checkpoints especializados por tarea y por robot, junto con las instrucciones de carga y las estadisticas de normalizacion necesarias para su uso.

El modelo se enmarca en el ecosistema openpi (la libreria de Physical Intelligence para politicas de robotica basadas en pi0), y hereda la arquitectura de ese modelo base. Las tareas cubiertas son de manipulacion: entrega de botella con la mano derecha y clasificacion de cubos en RealMan; tareas de telefono y "Transfer Dropper" en xTrainer2. Para cada tarea se publican varios checkpoints correspondientes a distintas epocas de entrenamiento (40, 50 y 60 en RealMan; siete checkpoints repartidos entre las dos tareas de xTrainer2).

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion y despliegue para robotica de manipulacion, no de un modelo conversacional. El repositorio ocupa 84,3 GB, lo que refleja la presencia de multiples checkpoints de un modelo de vision-lenguaje-accion (VLA). La licencia es compuesta: Apache 2.0 combinada con los terminos de uso de Gemma, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en pi0 (openpi); transformer con entrada visual y de lenguaje y salida de acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors, presumiblemente en precision de entrenamiento) |
| Idiomas soportados | no disponible (las instrucciones de tarea son en ingles segun los nombres de tarea de la model card) |
| Licencia | other (Apache 2.0 y terminos de Gemma) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

SeGo-pi se construye sobre pi0, el modelo de vision-lenguaje-accion de openpi, que combina un codificador visual, un modelo de lenguaje preentrenado y un cabezal de acciones que genera comandos motores de forma continua. El autor no detalla en la model card el numero de parametros, la composicion del dataset de fine-tuning ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible.

Lo que si se documenta es la organizacion del entrenamiento por plataforma y tarea. En RealMan se publican checkpoints en las epocas 40, 50 y 60 para cada una de las dos tareas (entrega de botella con la mano derecha y clasificacion de cubos), con un cargador compartido bajo `realman/shared/` y un catalogo en `realman/catalog.json`. En xTrainer2 se publican siete checkpoints repartidos entre las tareas "Phone" y "Transfer Dropper", con catalogo en `xtrainer/tasks.json`. Se conserva una revision anterior del layout de xTrainer2 (`1c9c223`). La existencia de estadisticas de normalizacion por robot y tarea es un requisito tecnico relevante: sin ellas, las acciones generadas no son interpretables por el controlador del robot.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica a partir de observaciones visuales e instrucciones de tarea.
- Ejecucion de tareas especificas de manipulacion: entrega de botella con la mano derecha y clasificacion de cubos (RealMan); telefono y Transfer Dropper (xTrainer2).
- Integracion con la pila openpi y el cargador PyTorch del autor.
- Multiples checkpoints por tarea para seleccionar el punto de entrenamiento mas adecuado (epocas 40, 50 y 60 en RealMan).
- Soporte de normalizacion por robot y tarea, necesaria para la correcta interpretacion de las acciones.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito; no disponibles.

## Casos de uso

- Manipulacion en laboratorio con RealMan: usar los checkpoints de la tarea de entrega de botella para reproducir el experimento de handover con la mano derecha, seleccionando la epoca 40, 50 o 60 segun la curva de exito observada.
- Clasificacion de objetos con RealMan: emplear los checkpoints de "cube ranking" para tareas de ordenacion de cubos en entornos controlados de investigacion.
- Despliegue en xTrainer2 para tareas de telefono: cargar los checkpoints correspondientes y aplicar las estadisticas de normalizacion del robot para evaluar el comportamiento en la tarea "Phone".
- Tarea "Transfer Dropper" en xTrainer2: comparar los siete checkpoints disponibles para identificar la configuracion con menor error de seguimiento.
- Reproducibilidad de experimentos: el catalogo JSON y las instrucciones por plataforma permiten descargar un unico checkpoint y replicar resultados sin bajar los 84,3 GB completos.
- Base para nuevo fine-tuning: partir de estos pesos ajustados como inicializacion para tareas de manipulacion similares en las mismas plataformas roboticas.
- Evaluacion comparativa de politicas VLA: usar los checkpoints de distintas epocas para estudiar el efecto del numero de pasos de entrenamiento en el exito de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (84,3 GB) incluye multiples checkpoints, no un unico modelo; la huella de un checkpoint individual es menor pero no se especifica.
- GPU recomendadas: no disponibles. Por la naturaleza de pi0 y el volumen de pesos, se requiere una GPU con memoria suficiente para el checkpoint completo; no se confirma compatibilidad con GPUs de consumo.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: carga via PyTorch y la pila openpi, con el cargador compartido `realman/shared/` para RealMan y las instrucciones de `xtrainer/README.md` para xTrainer2. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeGo-pi | no disponible | no disponible | Politicas VLA para RealMan y xTrainer2 | Apache 2.0 + terminos Gemma | Hugging Face (RainyBot/SeGo-pi) |
| pi0 (openpi) | no disponible | no disponible | Politica VLA general de robotica | no disponible | openpi (Physical Intelligence) |
| Otros fine-tunes de pi0 | no disponible | no disponible | Manipulacion robotica | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en dos plataformas roboticas concretas y en cuatro tareas; no es un modelo de proposito general y fallara fuera de ese dominio.
- Sin las estadisticas de normalizacion correctas por robot y tarea, las acciones generadas no son utilizables por el controlador.
- No se documentan sesgos, pero al ser un fine-tune sobre pi0 hereda las limitaciones del modelo base, no detalladas aqui.
- Riesgo de alucinacion en el sentido de generar acciones no validas fisicamente; no se documenta ningun mecanismo de seguridad o filtrado.
- Licencia compuesta: Apache 2.0 y terminos de uso de Gemma. Es imprescindible revisar `LICENSE` y `LICENSE_GEMMA.txt` antes de cualquier uso comercial, que puede estar restringido por los terminos de Gemma.
- El autor no publica numero de parametros, contexto, dataset de entrenamiento ni metricas; la evaluacion en produccion requiere validacion propia.
- Repositorio de 84,3 GB con multiples checkpoints; conviene descargar solo el checkpoint necesario mediante el catalogo.
- Sin descargas ni likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RainyBot/SeGo-pi
- Revision anterior del layout de xTrainer2: https://huggingface.co/RainyBot/SeGo-pi/tree/1c9c223674eb70e746fd5b77d90f869ef0af041a
- Licencia: https://huggingface.co/RainyBot/SeGo-pi/blob/main/LICENSE
- Terminos de uso de Gemma: https://huggingface.co/RainyBot/SeGo-pi/blob/main/LICENSE_GEMMA.txt
- README de RealMan: realman/README.md (dentro del repositorio)
- README de xTrainer2: xtrainer/README.md (dentro del repositorio)
- openpi (libreria base): no disponible en la informacion proporcionada
