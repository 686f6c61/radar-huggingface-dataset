# yashpanchal1012/so101-laya-moves

## Resumen

SO-101 Laya Moves es un ajuste fino del modelo de decisión Laya de Convai Innovations, desarrollado por Yashwardhan Panchal y Shubham Panchal en el marco de un proyecto académico de la Universidad de Minnesota (CSCI 5551 Intelligent Robotic Systems). El modelo actúa como capa de decisión en un pipeline de robótica de manipulación: recibe un registro de texto con la telemetría del brazo robótico simulado SO-101 y devuelve, en un único forward pass, una de nueve acciones posibles (MOVE_FORWARD, MOVE_BACK, MOVE_LEFT, MOVE_RIGHT, MOVE_UP, MOVE_DOWN, CLOSE, OPEN y DONE).

La arquitectura subyacente es ModernBERT-large, un transformer encoder de 421 millones de parámetros con una cabeza de decisión de dos capas. El modelo no genera texto libre: formula la decisión como una clasificación entre opciones etiquetadas con probabilidades calibradas. Esto lo hace adecuado para bucles de control robótico de baja latencia, donde cada decisión tarda entre 50 y 60 ms en una GPU de portátil de 8 GB.

Su relevancia radica en la separación de responsabilidades: un modelo visión-lenguaje planifica la tarea una vez por episodio, mientras que este checkpoint toma todas las decisiones de movimiento posteriores a partir de la telemetría, evitando que el bucle de control dependa de la latencia del VLM. El modelo se entrenó sobre 3.000 filas sintéticas balanceadas y alcanza un 97,6% de coincidencia con la regla heurística escrita a mano en el conjunto de test sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (transformer encoder) con cabeza de decisión de dos capas |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | convaiinnovations/laya |
| Tamaño del repo | 0,8 GB |
| Pipeline | robotics |
| Librería | laya |

## Arquitectura y entrenamiento

El modelo parte de Laya, un modelo de decisión basado en ModernBERT-large que lee un registro de texto corto junto con un conjunto de opciones etiquetadas y devuelve una opción con probabilidades calibradas en un solo forward pass. Sobre el encoder se añade una cabeza de decisión de dos capas. El ajuste fino se realizó con `laya.train.finetune` (laya 0.4.34) en dos pasadas de una época cada una: la primera desde el modelo Laya publicado con filas generadas antes de un cambio en la altura de liberación, y la segunda continuando desde la primera con las filas actuales.

Los datos de entrenamiento son 3.000 filas sintéticas balanceadas entre las nueve acciones, generadas por `ddvla/evaluation/synth_moves.py`: se muestrea un estado aleatorio del brazo, se etiqueta con la regla de movimiento escrita a mano del proyecto y se serializa como el mismo texto que envía el bucle en vivo. El muestreo pondera en exceso los estados cercanos a los umbrales de decisión (alineación a menos de 5 mm o 12 mm de la altura de agarre), donde las acciones vecinas se confunden fácilmente. No interviene ningún simulador ni modelo visión-lenguaje en la generación, por lo que cada fila tarda unos dos segundos.

Hiperparámetros: micro-batch 1 con acumulación de gradiente 16 en bf16 para caber en una GPU de portátil de 8 GB; learning rate de 2,5e-5 para el encoder y 1e-4 para la cabeza; weight decay 0,01; clipping de gradiente en 1,0; orden de opciones barajado cada época para que el modelo aprenda el significado de cada opción y no su posición; objetivo `rlcd` por defecto de Laya. Se reservaron 300 filas para ajustar una temperatura de calibración de 4,0. Cada pasada tardó unos 50 minutos en la GPU de portátil.

## Capacidades

- Clasificación de decisiones robóticas: elige una de nueve acciones de movimiento a partir de un registro de telemetría textual del brazo SO-101.
- Salida con probabilidades calibradas por opción (temperatura de calibración ajustada a 4,0).
- Decisión en un único forward pass, sin generación autoregresiva, lo que reduce la latencia.
- Comprensión de registros estructurados en inglés con campos como tarea, objetivo, estado de las pinzas, altura del gripper, alineación y distancia al objetivo.
- Integración con el pipeline `discriminative-decision-vla` como capa de decisión de bajo nivel.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes autónomos por sí mismo; su función es puntual dentro de un bucle externo.
- Capacidad multilingüe limitada al inglés, idioma de los registros de entrenamiento.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Control de bucle cerrado en manipulación simulada: el modelo recibe la telemetría del brazo en cada paso y devuelve la siguiente acción, sustituyendo a la regla heurística escrita a mano con una latencia de 50-60 ms por decisión.
- Sustitución de heurísticas en pipelines de investigación: permite comparar una política aprendida frente a la regla manual en tareas de pick and place, como demuestra el resultado de 16 de 18 tareas completadas en el setup C.
- Desacoplamiento de la latencia del VLM: al planificar una vez por episodio con un modelo visión-lenguaje y delegar cada movimiento a este checkpoint, el bucle de control no espera al VLM en cada paso.
- Prototipado rápido en robótica educativa: el modelo se puede cargar con `pip install laya` y ejecutar en una GPU de portátil de 8 GB, lo que facilita su uso en cursos y proyectos académicos.
- Evaluación de políticas de decisión: sirve como referencia para medir la calidad de nuevas políticas frente a la regla del proyecto en estados cercanos a los umbrales de decisión.
- Generación de datos de decisión: el mismo generador sintético que produjo el entrenamiento puede emplearse para crear conjuntos etiquetados de estados del brazo para otros experimentos.
- Investigación en calibración de probabilidades: el ajuste de temperatura sobre 300 filas permite estudiar la fiabilidad de las confianzas emitidas en decisiones robóticas.

## Benchmarks y rendimiento

| Test | Filas | Coincidencia con la accion de la regla |
|---|---|---|
| Conjunto de test sintético | 900 | 97,6% |
| Estados reales registrados en ejecuciones simuladas del setup D | 521 | 97,1% |
| Laya zero-shot publicado (referencia) | 180 sintéticas | 19% |

En 18 tareas simuladas de pick and place de cubos, el setup C completó 16, el mismo número que la regla escrita a mano. Una decisión tarda aproximadamente 50-60 ms en la GPU de portátil. El conjunto de test sintético no es estrictamente held out: 11 de sus 900 filas aparecen también en las filas de entrenamiento o calibración, porque las distancias se redondean a 0,1 cm y los registros idénticos pueden repetirse.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 421 millones de parámetros; en bf16 ocupa aproximadamente 0,85 GB de pesos, y el repo completo pesa 0,8 GB. El entrenamiento cupo en una GPU de portátil de 8 GB con micro-batch 1 y acumulación de gradiente 16.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM es suficiente para inferencia; el autor entrenó en una GPU de portátil de 8 GB. Para producción de mayor throughput, una RTX 4090 o A100 aportarían margen sobrado.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB o más.
- Opciones de despliegue: la librería `laya` (`pip install laya`) con `laya.load(repo)` y `model.predict(record, questions)`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 50-60 ms por decisión en la GPU de portátil del autor; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 Laya Moves | 421 M | no disponible | Clasificación de decisiones robóticas (fine-tune) | Apache-2.0 | Hugging Face |
| convaiinnovations/laya (base) | 421 M (ModernBERT-large) | no disponible | Modelo de decisión general zero-shot | Apache-2.0 | Hugging Face |
| Regla heurística del proyecto ddvla | no aplica | no aplica | Regla escrita a mano | no disponible | Código del proyecto |

La comparación directa con el Laya base es la más relevante: el ajuste fino eleva la coincidencia con la regla del 19% (zero-shot) al 97,6% en el test sintético. Frente a la regla heurística, el modelo iguala su número de tareas completadas (16 de 18) pero añade probabilidades calibradas por opción. No se dispone de comparación con otros modelos de decisión robótica en la información proporcionada.

## Limitaciones y advertencias

- El modelo imita la regla escrita a mano, por lo que como máximo puede igualarla; no supera la política de referencia.
- Solo ha visto los cinco objetos del simulador (tres cubos, un bolígrafo y una lata de refresco) y sus alturas y umbrales; no se ha probado en el brazo real ni con objetos nuevos.
- Los registros o textos de opción que difieran del formato de entrenamiento no están probados; el registro debe seguir exactamente el formato que escribe `move_record` en `ddvla/decision/direction.py` y las opciones deben ser los nueve textos de `questions.json`.
- El conjunto de test sintético no es estrictamente held out (11 de 900 filas se solapan con entrenamiento o calibración), lo que puede inflar ligeramente la métrica reportada.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de confusión entre acciones vecinas en estados cercanos a los umbrales de decisión.
- Idioma limitado al inglés; los registros en otros idiomas no están soportados.
- Licencia Apache-2.0, que permite uso comercial, pero la aplicabilidad fuera del simulador y del formato exacto no está validada.
- Para producción en un brazo real sería necesario reentrenar o validar con telemetría real y objetos nuevos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yashpanchal1012/so101-laya-moves
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Repositorio del proyecto discriminative-decision-vla: https://github.com/YashPanchal1012/discriminative-decision-vla
- Librería laya: no disponible (se instala con `pip install laya`)
- ModernBERT (Answer.AI y LightOn): no disponible en la información proporcionada
