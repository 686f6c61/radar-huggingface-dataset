# themohal/saraiki-libero-smolvla

## Resumen

Saraiki-libero-smolvla es un ajuste fino (fine-tune) del modelo base SmolVLA de Hugging Face, un modelo compacto de vision-lenguaje-accion (VLA) orientado al control de robots. Lo desarrolla el usuario themohal y se distribuye bajo licencia Apache 2.0. El modelo resuelve el problema de mapear observaciones visuales y de estado del robot a comandos de accion de bajo nivel, es decir, convierte instrucciones en lenguaje natural combinadas con imagenes de camara en trayectorias de accion ejecutables por un brazo robotico.

La relevancia de este ajuste concreto radica en su especializacion linguistica: ha sido entrenado sobre el dataset themohal/saraiki-libero, compuesto por 1.693 episodios y 273.465 fotogramas a 10 FPS, con instrucciones en idioma saraiki (una lengua indoaria hablada principalmente en Pakistan). Esto lo convierte en un ejemplo poco habitual de VLA adaptado a una lengua de bajos recursos y a tareas domesticas concretas (colocar tazas, abrir cajones, manipular utensilios de cocina).

El modelo cuenta con 604.934.176 parametros y se apoya en la arquitectura SmolVLA, disenada para despliegue en hardware de consumo. El repositorio ocupa 61,6 GB, lo que incluye los pesos en formato safetensors junto con los artefactos de entrenamiento de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion compacto, transformer multimodal) |
| Parametros totales | 604.934.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de observacion multimodal, no contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | instrucciones en saraiki (dataset de entrenamiento); no se documentan otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un codificador visual, un codificador de lenguaje y un cabezal de prediccion de acciones. El modelo consume dos flujos de imagen de 3x256x256 pixeles (`observation.images.image` y `observation.images.image2`), un vector de estado del robot de dimension 8 (`observation.state`) y una instruccion en lenguaje natural, y produce un vector de accion de dimension 7 (`action`). El tipo de robot declarado en la model card es `panda`, un brazo manipulador de Franka Emika.

El ajuste fino se realizo sobre el dataset themohal/saraiki-libero, con 1.693 episodios y 273.465 fotogramas capturados a 10 FPS. Las tareas cubren manipulacion domestica: colocar tazas en platos, introducir objetos en el microondas, encender el fogon con una cafetera moka, guardar productos en una cesta, abrir y cerrar cajones, y colocar una botella de vino en una estanteria. No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base SmolVLA se describe en el paper arXiv:2506.01844.

## Capacidades

- Generacion de acciones roboticas a partir de instrucciones en lenguaje natural en saraiki y observaciones visuales de dos camaras.
- Control de un brazo manipulador tipo Panda con salida de accion de 7 dimensiones.
- Manipulacion de objetos domesticos: tazas, platos, cuencos, cajas, botellas, libros, utensilios de cocina.
- Ejecucion de tareas compuestas de varios pasos descritas en una sola instruccion (por ejemplo, colocar un objeto y cerrar un cajon).
- Percepcion visual multimodal mediante dos flujos de imagen simultaneos.
- Integracion con el ecosistema LeRobot para entrenamiento, evaluacion y despliegue.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en robótica de manipulacion: servir como punto de partida para estudiar el ajuste de VLA compactos a tareas domesticas concretas, comparando el rendimiento del modelo base frente al especializado.
- Demostracion de VLA en lenguas de bajos recursos: permite evaluar como un modelo preentrenado en ingles responde al ajuste fino con instrucciones en saraiki, un caso de interes para la comunidad de PLN multilingue.
- Automatizacion de tareas de cocina en laboratorio: el modelo puede ejecutar instrucciones como introducir una taza en el microondas o encender el fogon con una cafetera moka, util para prototipos de asistencia domestica.
- Benchmark de generalizacion linguistica: al disponer de multiples reformulaciones de la misma tarea en saraiki, permite medir la robustez del modelo ante variaciones de fraseo.
- Formacion y docencia: sirve como ejemplo didactico de pipeline completo LeRobot (captura de datos, entrenamiento, publicacion en el Hub y despliegue) con un modelo de menos de 1.000 millones de parametros.
- Prototipado rapido en hardware de consumo: al ser un modelo compacto, puede desplegarse en estaciones de trabajo con GPU consumer para iterar sobre politicas de manipulacion sin infraestructura de centro de datos.
- Evaluacion de seguridad en manipulacion: útil para estudiar el comportamiento del modelo ante instrucciones ambiguas o fuera de distribucion en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 604,9 millones de parametros, los pesos en precision completa (fp32) ocuparian aproximadamente 2,4 GB, y en fp16 alrededor de 1,2 GB; a ello hay que sumar el codificador visual y los buffers de activacion.
- GPU recomendadas: no se documentan en la model card. Por el tamano del modelo, es razonable esperar que quepa en GPU consumer, aunque no se confirma oficialmente.
- Despliegue: el modelo esta pensado para usarse con la libreria LeRobot (documentacion oficial de SmolVLA en Hugging Face). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no a politicas roboticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| themohal/saraiki-libero-smolvla | 604.934.176 | no disponible | apache-2.0 | Ajuste fino de SmolVLA sobre dataset en saraiki para robot Panda |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo base del que deriva este ajuste |
| Otros VLA de referencia (p. ej. OpenVLA, RT-2) | no disponible en la informacion | no disponible | no disponible | No se aportan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- El modelo esta especializado en un unico tipo de robot (`panda`) y en un conjunto cerrado de tareas domesticas; no se espera que generalice a otros robots o entornos sin reentrenamiento.
- Las instrucciones de entrenamiento estan en saraiki; el rendimiento con instrucciones en castellano, ingles u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion de acciones: como toda politica de imitacion, puede generar trayectorias plausibles pero incorrectas ante observaciones fuera de distribucion.
- No se documentan sesgos especificos, pero el dataset refleja un entorno y una configuracion de camaras concretos, lo que limita la transferencia.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El repositorio ocupa 61,6 GB, lo que puede dificultar su descarga y almacenamiento en entornos con recursos limitados.
- No se han publicado benchmarks ni evaluaciones cuantitativas en la informacion disponible, por lo que no es posible validar su rendimiento de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themohal/saraiki-libero-smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/themohal/saraiki-libero
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Paper arXiv:2306.03310: https://arxiv.org/abs/2306.03310
- Guia LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
