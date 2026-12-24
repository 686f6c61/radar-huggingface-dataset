# Perhovin/act-so101-tube-to-box

## Resumen

ACT for SO-101: tube to box es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada para controlar un brazo robótico SO-101 en una tarea concreta de manipulación: coger un tubo y depositarlo en una caja. Lo publica el usuario Perhovin en Hugging Face bajo licencia Apache 2.0, y forma parte del ecosistema LeRobot, la librería de robótica de Hugging Face, por lo que se distribuye en formato compatible con su flujo de entrenamiento e inferencia.

No es un modelo de lenguaje: es un modelo de política (visión + estado articular -> acciones), con 51.668.614 parámetros en pesos y un tamaño de repositorio de 0,2 GB. Toma como entrada dos cámaras de 640x480 (una frontal sobre la mesa y otra en la pinza) junto con seis posiciones articulares, y produce los siguientes 100 pasos de articulaciones en cada inferencia.

Su relevancia es la de un ejemplo reproducible de extremo a extremo: entrenado con 30 episodios, 10.000 pasos y batch de 8, en unos 55 minutos con una RTX 4060 Laptop usando LeRobot 0.7.1, y validado sobre un brazo real con una tasa de éxito de 4/4 en la posición habitual del tubo y 7/11 cuando se mueven tubo y caja. Es un caso útil para quien quiera replicar aprendizaje por imitación de bajo coste en robótica de mesa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación visión-lenguaje-acción sobre LeRobot |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de acción de 100 pasos articulares por inferencia |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada/salida de texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ACT (Action Chunking with Transformers), una política de imitación que combina codificadores visuales para las dos cámaras con el estado de las seis articulaciones y un transformer que predice un bloque (chunk) de acciones futuras. En este caso el modelo devuelve los siguientes 100 pasos de posiciones articulares, lo que reduce el error de acumulación y permite control a mayor frecuencia efectiva que una predicción paso a paso. La entrada visual son dos cámaras de 640x480: `front`, situada por encima de la mesa, y `gripper`, montada en la pinza.

El entrenamiento se hizo con el framework LeRobot 0.7.1 sobre el conjunto de datos propio `Perhovin/so101-tube-to-box`: 30 episodios, 10.000 pasos de optimización, batch size 8 y aproximadamente 55 minutos en una RTX 4060 Laptop GPU. La pérdida final de entrenamiento reportada es 0,171. No se documenta en la información disponible el uso de RLHF, DPO ni otros ajustes posteriores al entrenamiento por imitación, ni el número total de tokens u horas de demostración.

## Capacidades

- Control robótico de manipulación: mueve un brazo SO-101 para coger un tubo y colocarlo dentro de una caja.
- Política visión-acción: procesa dos imágenes de 640x480 y 6 posiciones articulares para emitir acciones.
- Predicción en bloques: salida de los 100 siguientes pasos de articulaciones por inferencia.
- Aprendizaje por imitación de bajo coste: entrenable en una GPU de portátil en menos de una hora con 30 episodios.
- Integración con LeRobot: compatible con la librería `lerobot` y el pipeline `robotics` de Hugging Face.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Automatización de laboratorio en tareas pick-and-place simples: el modelo ejecuta el ciclo completo de recoger un tubo y dejarlo en una caja, lo que sirve para prototipar una estación de trabajo sin programar trayectorias a mano.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, número de episodios o configuración de cámaras, dado que el autor documenta el coste de entrenamiento (30 episodios, 10.000 pasos, 55 minutos en RTX 4060 Laptop).
- Evaluación de fiabilidad en entornos cambiantes: con tasas de 4/4 en posición fija y 7/11 con tubo y caja desplazados, es útil para medir degradación por variación de posición y diseñar estrategias de recuperación.
- Docencia y formación en robótica: el modelo permite ilustrar el flujo completo de datos (dataset `so101-tube-to-box`), entrenamiento en LeRobot e inferencia sobre hardware real con material público y código en GitHub.
- Prototipado rápido de estaciones de reordenado de piezas: adaptando el mismo esquema (dos cámaras + estado articular + chunking de acciones) a otros objetos, este modelo actúa como plantilla de partida.
- Pruebas de robustez posicional: sus fallos documentados (tubo inclinado, tapón en el lado opuesto, tubo pegado a la pared de la caja) permiten diseñar conjuntos de test adversariales para políticas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta evaluaciones sobre el brazo real:

| Prueba | Exito |
|---|---|
| Posicion habitual del tubo | 4/4 |
| Tubo y caja movidos entre intentos | 7/11 |

Fallos observados: tubo inclinado, tapón en el lado opuesto, tubo junto a la pared de la caja y un fallo en la dirección habitual. Pérdida final de entrenamiento: 0,171.

## Requisitos de hardware

- Inferencia en tiempo real en GPU de consumo: entrenado y probado en una RTX 4060 Laptop, lo que indica que una GPU de portátil reciente es suficiente para la política de 51,7 M de parámetros.
- VRAM estimada: no se publica cifra; con 51,7 M de parámetros y pesos safetensors de 0,2 GB de repositorio, el modelo es muy pequeño frente a estándares de LLM y cabe holgadamente en GPUs de 4 GB o menos, aunque la memoria adicional la consumen los codificadores de imagen y los búferes de las dos cámaras de 640x480.
- GPU recomendadas: cualquier GPU consumer actual (RTX 4060 o superior) es suficiente; A100, H100 o RTX 4090 no son necesarias para este tamaño.
- Opciones de despliegue: LeRobot 0.7.1 en Python para ejecución sobre el brazo SO-101; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada; la salida es un chunk de 100 pasos articulares por inferencia, lo que amortiza el coste por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Perhovin/act-so101-tube-to-box | 51,7 M | Pick-and-place de un tubo en caja con brazo SO-101 | no disponible; chunk de 100 acciones | Apache 2.0 | Hugging Face + código en GitHub |
| Otras políticas ACT de LeRobot | no disponible | Tareas de manipulación comparables | no disponible | Apache 2.0 (según repositorio) | ecosistema LeRobot |
| Políticas basadas en difusión (p. ej. Diffusion Policy) | no disponible | Manipulación robótica | no disponible | no disponible | literatura y repositorios de investigación |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada, por lo que la comparación se limita a tamaño, tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo ha aprendido una mesa, un tubo, una caja y una configuración de cámaras concretos; con otro montaje probablemente necesitará reentrenamiento.
- Fallos documentados: tubo inclinado, tapón en el lado opuesto, tubo junto a la pared de la caja y algún fallo en la dirección habitual (éxito global 7/11 fuera de la posición fija).
- Riesgo de alucinación en el sentido de acciones incorrectas: al ser una política entrenada con solo 30 episodios, la generalización a posiciones u objetos no vistos es limitada.
- Seguridad: el autor advierte explícitamente de mantener las manos alejadas del brazo mientras se ejecuta.
- Idioma: no dispone de capacidades lingüísticas; no debe evaluarse como modelo de texto.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantía; el repositorio no incluye avisos adicionales de restricción en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y no se han publicado benchmarks estandarizados, por lo que no hay validación independiente del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Perhovin/act-so101-tube-to-box
- Dataset: https://huggingface.co/datasets/Perhovin/so101-tube-to-box
- Código y vídeo: https://github.com/Perhovin/so101-tube-to-box
