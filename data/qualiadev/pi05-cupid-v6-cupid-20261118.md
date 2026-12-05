# qualiadev/pi05-cupid-v6-cupid-20261118

## Resumen

pi05-cupid-v6-cupid-20261118 es un checkpoint de investigación de un modelo vision-language-action (VLA) afinado a partir de pi0.5, la arquitectura robótica de Physical Intelligence que combina un backbone Gemma de 2B parámetros con un experto de acción de 300M. Lo publica el usuario qualiadev bajo la librería openpi y está especializado en una única tarea de manipulación bimanual en simulación: devolver un cartón desde una estantería inferior hasta el tote de origen, usando el robot OpenArm con 16 canales de estado (14 articulaciones más dos pinzas).

El modelo forma parte de un estudio controlado de contaminación de datos denominado CUPID v6. Este checkpoint concreto es el "brazo cupid" del experimento, entrenado sobre el dataset qualiadev/cupid-v6-cupid-train-20261118 con contaminación sintética de tipo fallo de waypoint de pinza. Su relevancia es metodológica más que de producto: sirve para comparar el efecto de datos contaminados frente a otros brazos del mismo estudio, no como modelo listo para producción.

El checkpoint final corresponde al paso 4999 de un entrenamiento de 5000 pasos con un único seed. Emite chunks de 35 acciones a 30 Hz (1,17 s de horizonte) en espacio de articulaciones, con deltas respecto al estado actual en 14 dimensiones y objetivos absolutos en las dos pinzas. No se ha evaluado ni validado en robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action): Gemma 2B + experto de acción Gemma 300M, bfloat16 |
| Parametros totales | no disponible (composición 2B + 300M; total exacto no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 tokens máximos de entrada |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; sin GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | no disponible (condicionado a un único prompt en inglés) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (PyTorch) y JAX `params/`; `config.json` y `checkpoint.json` |
| Pipeline | robotics |
| Tarea | retorno de cartón de estantería inferior a tote de origen (simulación) |
| Cámaras de entrada | 3 RGB: `base_0_rgb` (top), `left_wrist_0_rgb`, `right_wrist_0_rgb` |
| Estado | 16 dimensiones (7+pinza por brazo), posiciones absolutas de articulación |
| Acción | chunk de 35 pasos; 14 dims delta + 2 pinzas absolutas; máscara `1111111011111110` |
| Frecuencia de control | 30 Hz |
| Pasos de entrenamiento | 4999 (run de 5000 pasos) |
| Tamaño del repo | 118,2 GB |
| Modelo base | qualiadev/pi05-openarm-restock-sequences @ 727526e |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño pi0.5 de Physical Intelligence: un modelo de lenguaje-visión Gemma de 2B parámetros que procesa las tres imágenes RGB y el prompt textual, acoplado a un experto de acción Gemma de 300M que genera las secuencias de acciones mediante flow matching. La pérdida configurada es flow matching con peso 1.0, con las cabezas de subtarea y FAST desactivadas (peso 0.0). El estado discreto se introduce como entrada y la longitud máxima de tokens es de 200.

El entrenamiento es un fine-tuning del checkpoint pi05-openarm-restock-sequences sobre el dataset LeRobot v2.1 qualiadev/cupid-v6-cupid-train-20261118 (55.221 frames, 80 episodios, un único prompt). Se ejecutaron 5000 pasos con batch size no especificado en la información disponible, guardando cada 1000 pasos, con conversión a PyTorch habilitada. La innovación relevante no es arquitectónica sino metodológica: el dataset incorpora contaminación sintética de fallos de waypoint de pinza para estudiar cómo afecta a la recuperación de la política, y las acciones se representan como deltas respecto al estado en la consulta (relativización activada), con el servidor reconstruyendo los objetivos absolutos al devolver.

## Capacidades

- Generación de trayectorias de acción bimanual en espacio de articulaciones para el robot OpenArm (16 canales).
- Percepción visual multi-cámara: procesa simultáneamente vista superior y dos muñecas.
- Condicionamiento por prompt de lenguaje natural, restringido a una única instrucción válida ("Return the carton from the lower shelf to the source tote.").
- Predicción de chunks de 35 acciones con horizonte temporal de 1,17 s a 30 Hz.
- Control de pinzas con objetivos absolutos y articulaciones con objetivos delta.
- No soporta tool calling, function calling, agentes multi-paso, matemáticas, código ni razonamiento general: es un modelo puramente motor.
- Capacidades multilingües: no disponibles; el servidor rechaza cualquier prompt distinto del entrenado.

## Casos de uso

- Estudio de contaminación de datos en robótica: comparar este brazo con los demás brazos del experimento CUPID v6 para cuantificar el impacto de fallos sintéticos de waypoint de pinza en la política aprendida.
- Reproducción de experimentos de investigación: servir el checkpoint con openpi y ejecutar rollouts en el simulador sobre las cuatro familias de condiciones reservadas.
- Línea base para fine-tuning: partir de este checkpoint para entrenar variantes sobre tareas de manipulación bimanual con OpenArm y tres cámaras.
- Validación de infraestructura de serving VLA: probar el servidor openpi, la conversión JAX→PyTorch y el protocolo de prompts restringidos antes de desplegar modelos mayores.
- Análisis de representación de acciones: estudiar la relativización delta frente a objetivos absolutos en tareas de recogida y colocación.
- Docencia e investigación académica: ejemplo reproducible de pipeline completo pi05 (dataset LeRobot, entrenamiento, conversión, servido) para cursos de aprendizaje por imitación.
- No es adecuado para despliegue en robot físico ni para tareas distintas de la entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Evaluation: Not evaluated" y el directorio `eval/` solo contendría resultados cuando se evalúe.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo pesa 118,2 GB e incluye pesos JAX y PyTorch duplicados, por lo que el checkpoint servible es una fracción de ese tamaño (los pesos en bfloat16 de un backbone 2B más 300M rondarían los 5-6 GB, estimación orientativa no confirmada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de modelo, una GPU con 16-24 GB sería suficiente en teoría, pero el autor no lo declara.
- Cabe en GPU de consumo: probablemente sí en tarjetas de 24 GB (RTX 3090/4090), sin confirmación del autor.
- Opciones de despliegue: servidor propio de openpi (`start_policy_server.sh`) con pesos PyTorch; también pesos JAX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la frecuencia de control objetivo es 30 Hz, lo que implica que el servidor debe producir un chunk de 35 acciones en menos de 1,17 s para operar en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-cupid-v6-cupid-20261118 | Gemma 2B + 300M | 200 tokens | Retorno de cartón, OpenArm, simulación | other | Hugging Face |
| pi05-openarm-restock-sequences (modelo base) | Gemma 2B + 300M | 200 tokens | Reposición OpenArm | no disponible | Hugging Face |
| pi0.5 original (Physical Intelligence) | no disponible | no disponible | Manipulación general | no disponible | no disponible en la información |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a arquitectura, tarea y disponibilidad.

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor advierte que el brazo de datos por sí solo no es evidencia de recuperación tras la contaminación.
- Un único seed de entrenamiento; los resultados pueden no ser representativos.
- Contaminación sintética deliberada de fallos de waypoint de pinza en los datos de entrenamiento.
- Sin validación en robot físico: todo el desarrollo es en simulación.
- Evaluación no realizada: no hay métricas de éxito publicadas.
- Prompt único: el servidor rechaza cualquier instrucción distinta de la entrenada, lo que impide generalización lingüística.
- Las estadísticas de normalización por brazo pueden diferir aunque se use la misma regla de envolvente del modelo padre.
- Licencia "other": no se especifican términos de uso comercial; debe consultarse al autor antes de cualquier uso productivo.
- Contexto de 200 tokens y un solo idioma efectivo: no apto para instrucciones largas ni multilingües.
- Riesgo de sobreajuste a las condiciones de la simulación y a las cuatro familias de condiciones reservadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/pi05-cupid-v6-cupid-20261118
- Modelo base: https://huggingface.co/qualiadev/pi05-openarm-restock-sequences
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/cupid-v6-cupid-train-20261118/tree/aa9e721ac11aa053d3b003dd5862a69575b09fa6
- Repositorio openpi (librería de serving): no disponible en la información proporcionada
- Paper de pi0.5: no disponible en la información proporcionada
