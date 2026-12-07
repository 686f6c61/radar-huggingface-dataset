# Space0code/act_redblue_v2

## Resumen

act_redblue_v2 es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada para el brazo robótico SO-101 en el contexto del Bilbao Physical AI Hackathon. Su tarea concreta es recoger una pelota objetivo rayada de un cuenco lleno de pelotas rojas y azules, desenterrando la pelota si está cubierta por otras. No es un modelo de lenguaje: es un modelo de imitación (imitation learning) que mapea observaciones visuales y de estado del robot a secuencias de acciones motoras.

El modelo se entrenó desde cero (inicialización aleatoria) sobre el dataset `molnrb/so101_pick_rb_mixed`, compuesto por 201 episodios y 131.706 fotogramas, con un 5% de episodios reservados para evaluación. Utiliza la librería LeRobot 0.7.0 y cuenta con 51.668.614 parámetros en formato safetensors, con un tamaño de repositorio de 0,8 GB.

Es relevante como ejemplo de política de manipulación entrenada con receta reproducible (aumento de datos, bf16, entrenamiento en Modal L40S) y porque documenta explícitamente una lección práctica: la pérdida de evaluación no predice el rendimiento real del brazo, por lo que la selección de checkpoints debe hacerse sobre hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación que combina un codificador visual con un transformer que predice trozos de acciones (action chunks) en lugar de acciones individuales, lo que reduce el error acumulado y mejora la suavidad del control. El modelo parte de inicialización aleatoria, es decir, se entrenó desde cero sin pesos preentrenados.

El entrenamiento se realizó con LeRobot 0.7.0, batch de 32, learning rate de 2e-5, precisión bf16 y 20.000 pasos sobre una GPU Modal L40S. Se aplicó aumento de datos de brillo, contraste, nitidez y transformaciones afines, desactivando el aumento de tono y saturación (hue y saturation off), presumiblemente para preservar la distinción cromática entre pelotas rojas y azules, que es la señal clave de la tarea. El dataset contiene 201 episodios (131.706 fotogramas) con un 5% reservado para evaluación (eval_split=0.05, semilla 1000). La receta está en `scripts/modal_train.py` del repositorio del equipo.

## Capacidades

- Manipulación robótica de picking: recoger una pelota objetivo rayada de un cuenco con pelotas rojas y azules.
- Desenterramiento: capacidad de apartar pelotas para extraer la objetivo si está cubierta.
- Control visomotor a partir de observaciones de cámara y estado del brazo SO-101.
- Predicción de secuencias de acciones (action chunking) para control continuo.
- No soporta tool calling, function calling, generación de texto, razonamiento lingüístico ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión generales más allá del uso como entrada de política.

## Casos de uso

- Investigación en imitation learning: servir como referencia reproducible de una política ACT entrenada desde cero con receta documentada (LeRobot, aumento de datos, bf16) para comparar metodologías.
- Benchmark de manipulación en el brazo SO-101: evaluar el rendimiento de picking con pelotas de colores como tarea estandarizada en laboratorio.
- Selección de checkpoints en hardware real: el modelo ilustra el flujo de evaluar checkpoints (5K, 10K, 15K, 20K pasos) directamente sobre el brazo en lugar de guiarse por la pérdida de evaluación.
- Demostración educativa de robótica física: uso en talleres y hackathons para mostrar el ciclo completo de captura de datos, entrenamiento y despliegue en un brazo de bajo coste.
- Estudio de robustez cromática: analizar cómo el aumento de datos sin modificación de tono/saturación afecta a la discriminación de objetos rojos y azules.
- Base para fine-tuning en tareas similares de picking: reutilizar los pesos como punto de partida para variantes con otros objetos o entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. La model card únicamente reporta pérdida de evaluación sobre episodios reservados:

| Paso | Pérdida de evaluación (episodios reservados) |
|---|---|
| 5.000 | 0,3498 |
| 10.000 | 0,3392 |
| 15.000 | 0,3398 |
| 20.000 | 0,3313 |

El autor advierte explícitamente que la pérdida de evaluación no predice el rendimiento del brazo para este tipo de políticas, por lo que estos valores no deben interpretarse como una medida de éxito en la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors (0,8 GB de repositorio), la huella es reducida y cabe en GPUs de consumo.
- GPU recomendadas: el entrenamiento se realizó en Modal L40S; para inferencia es probable que baste una GPU de gama media, aunque no se documenta.
- Cabe en GPU de consumo: sí, por el tamaño del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia de categoría, se trata de una política ACT para SO-101, pero no se han encontrado métricas que permitan una comparación rigurosa con otras políticas de manipulación.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| act_redblue_v2 | 51.668.614 | no aplica | no disponible | Hugging Face |
| Alternativas ACT para SO-101 | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de tarea: solo está entrenado para recoger una pelota rayada de un cuenco con pelotas rojas y azules; no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- La pérdida de evaluación no correlaciona con el éxito real del brazo, según advierte el autor; la validación debe hacerse en hardware físico.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Entrenado desde cero con 201 episodios: la cobertura de condiciones de iluminación, posiciones y oclusiones puede ser limitada.
- Riesgo de sobreajuste al entorno de captura del dataset `molnrb/so101_pick_rb_mixed`.
- No es un modelo de lenguaje ni multimodal general: no admite instrucciones en lenguaje natural ni tool calling.
- Sin datos publicados sobre sesgos, robustez o comportamiento fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Space0code/act_redblue_v2
- Dataset: https://huggingface.co/datasets/molnrb/so101_pick_rb_mixed
- LeRobot (librería): https://github.com/huggingface/lerobot
- Receta de entrenamiento: `scripts/modal_train.py` del repositorio del equipo (no se proporciona URL directa)
