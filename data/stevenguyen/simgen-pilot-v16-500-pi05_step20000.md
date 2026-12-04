# SteveNguyen/simgen-pilot-v16-500-pi05_step20000

## Resumen

simgen-pilot-v16-500-pi05_step20000 es un checkpoint de politica Vision-Language-Action (VLA) obtenido por fine-tuning supervisado del modelo base lerobot/pi05_base, la implementacion en LeRobot de π₀.₅ (Pi05) de Physical Intelligence. El autor del fine-tuning es SteveNguyen y el resultado es un policy especializado en una unica tarea de manipulacion robotica: "put the red cube in the green box" sobre un robot de tipo `grabette` con una sola camara (`cam0`).

El modelo no es un LLM de proposito general, sino una politica de imitacion que mapea observaciones (una imagen RGB de 3x360x480 y un vector de estado de 2 dimensiones) a un vector de accion de 8 dimensiones. Con 4.143.404.816 parametros y un repositorio de 9,4 GB en safetensors, hereda la arquitectura VLA de Pi05, disenada para generalizacion en entornos abiertos, pero el fine-tuning lo ha especializado en un escenario simulado concreto.

Es relevante como ejemplo de flujo de trabajo completo en LeRobot: generacion de dataset sintetico (500 episodios, 145.143 frames a 30 FPS), entrenamiento de 20.000 pasos con AdamW y publicacion del checkpoint en el Hub. Su utilidad practica esta acotada al dominio entrenado y no se han publicado evaluaciones de exito en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) Pi05, implementacion LeRobot de π₀.₅ |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de imitacion, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/pi05_base, la adaptacion en LeRobot de π₀.₅ de Physical Intelligence, un modelo Vision-Language-Action que combina un backbone vision-lenguaje con un cabezal de acciones para control robotico. La entrada del policy son las features `observation.images.cam0` (VISUAL, 3x360x480) y `observation.state` (STATE, 2 dimensiones); la salida es `action` (ACTION, 8 dimensiones). El tipo de robot declarado es `grabette` con una unica camara.

El fine-tuning se realizo sobre el dataset SteveNguyen/simgen-pilot-v16-500-pi05, compuesto por 500 episodios y 145.143 frames a 30 FPS de la tarea "put the red cube in the green box". La configuracion de entrenamiento fue: 20.000 pasos, batch size 32, optimizador AdamW, learning rate 2.5e-05, semilla 1000 y LeRobot 0.6.1. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de refuerzo adicionales; se trata de aprendizaje por imitacion supervisado. Tampoco se detalla la composicion exacta del dataset ni si hubo aumentos de datos o variaciones de dominio.

## Capacidades

- Control robotico por imitacion: genera acciones de 8 dimensiones a partir de una imagen y un estado de 2 dimensiones, condicionado a la tarea indicada en el prompt.
- Manipulacion pick-and-place: especializado en la tarea "put the red cube in the green box" en el entorno simulado del dataset.
- Percepcion visual monocamara: procesa imagenes RGB de 360x480 procedentes de `cam0`.
- Ejecucion de politicas en robot real o simulado mediante `lerobot-rollout` con `--strategy.type=base`.
- Fine-tuning adicional: puede reentrenarse sobre nuevos datasets usando `lerobot-train` partiendo de lerobot/pi05_base o de este checkpoint.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual, matematicas, codigo, vision general, audio ni modos de pensamiento.

## Casos de uso

- Automatizacion de pick-and-place en simulacion: ejecutar la politica sobre el robot `grabette` para depositar un cubo rojo en una caja verde, usando `lerobot-rollout` con la tarea indicada y una duracion fija de 60 segundos.
- Banco de pruebas de pipelines de imitacion: servir como referencia de fine-tuning completo en LeRobot (dataset, entrenamiento de 20.000 pasos, publicacion en el Hub) para validar herramientas y configuraciones antes de escalar a tareas reales.
- Generacion de datos sinteticos y evaluacion de robustez: comparar el comportamiento del checkpoint frente a variaciones de posicion del cubo o iluminacion en el simulador, ya que el dataset es de origen simulado (`simgen`).
- Prototipado rapido de robotica de bajo coste: el modelo cabe en una GPU consumer y permite iterar sobre una tarea sencilla con una sola camara y un estado de 2 dimensiones, sin infraestructura de gran escala.
- Docencia y demos de VLA: ilustrar el flujo observacion-accion de π₀.₅ en talleres o cursos, con comandos reproducibles de LeRobot y un dataset publico visualizable.
- Punto de partida para fine-tuning en tareas nuevas: reutilizar los pesos como inicializacion en `lerobot-train` para tareas de manipulacion similares con el mismo tipo de robot y camara.
- Validacion de integracion hardware-software: probar la calibracion de `grabette`, puertos y camaras OpenCV antes de desplegar politicas mas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet"). No hay tasas de exito en robot real, ni comparaciones con otras politicas, ni metricas de perdida de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, 4.143 millones de parametros en FP16 requieren aproximadamente 8,3 GB solo para pesos, mas memoria para activaciones y buffers de imagen; en FP32 serian unos 16,6 GB. Estas cifras son estimaciones de calculo, no datos publicados.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 16-24 GB de VRAM (RTX 4090, A100 40 GB, H100) es un punto de partida razonable; no confirmado.
- GPU consumer: probablemente viable en RTX 4090 o similar con 24 GB en FP16, segun la estimacion anterior; no verificado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion, `lerobot-train` para reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica VLA de este tipo.
- Latencia y throughput: no disponibles. El dataset se capturo a 30 FPS, pero no se publica la frecuencia de inferencia del policy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simgen-pilot-v16-500-pi05_step20000 | 4.143.404.816 | no disponible | Pick-and-place "red cube in green box" (grabette, cam0) | apache-2.0 | Hugging Face, 6 descargas |
| lerobot/pi05_base | no disponible | no disponible | VLA base para generalizacion en entornos abiertos | no disponible en la informacion | Hugging Face (modelo base) |
| π₀ (Pi0) de Physical Intelligence | no disponible | no disponible | VLA predecesor de π₀.₅ | no disponible en la informacion | Repositorio OpenPI |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a la relacion de fine-tuning y licencia.

## Limitaciones y advertencias

- Especializacion extrema: entrenado unicamente para "put the red cube in the green box" con el robot `grabette` y la camara `cam0`; no se espera generalizacion fuera de ese dominio.
- Sin evaluacion publicada: no hay tasas de exito ni validacion en robot real, por lo que su fiabilidad en produccion es desconocida.
- Origen simulado: el dataset (`simgen`) sugiere datos sinteticos; puede existir una brecha sim-a-real no cuantificada.
- Dependencia de configuracion hardware: los nombres de camara y las dimensiones de observacion deben coincidir exactamente con los del entrenamiento; cualquier cambio invalida la politica.
- Sesgos: no documentados; al ser un modelo de control robotico, los sesgos relevantes serian de distribucion de datos (posiciones, iluminacion, objetos), no linguisticos.
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero si en forma de acciones erroneas o inseguras fuera de la distribucion de entrenamiento.
- Licencia apache-2.0: permite uso comercial y modificacion, pero el modelo base y el dataset pueden tener condiciones propias que conviene revisar.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje; no debe usarse para generacion de texto, codigo ni conversacion.
- Baja traccion: 6 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SteveNguyen/simgen-pilot-v16-500-pi05_step20000
- Dataset de entrenamiento: https://huggingface.co/datasets/SteveNguyen/simgen-pilot-v16-500-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de π₀.₅ (Pi05) de Physical Intelligence: https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento de politicas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SteveNguyen/simgen-pilot-v16-500-pi05
- Repositorio OpenPI (referencia de la implementacion): no disponible como enlace directo en la informacion proporcionada
