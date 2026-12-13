# Superstar111/pour_videoprior_1cmd_b64_s17k_10k

## Resumen

π0.5 es un modelo de visión-lenguaje-acción (VLA) desarrollado originalmente por Physical Intelligence, y este repositorio contiene un ajuste fino del mismo realizado por el usuario Superstar111 mediante el framework openpi. El modelo resultante es una política robótica entrenada para ejecutar una tarea concreta de manipulación: coger una cuchara, recoger garbanzos y verterlos en una olla, todo ello a partir de una única instrucción en lenguaje natural. La tarea se desarrolla íntegramente en simulación sobre un brazo YAM con una mano Sharpa Wave de 22 articulaciones.

Se trata de un checkpoint intermedio de investigación, no publicado previamente, que forma parte de un experimento de tamaño de lote (batch 64) iniciado el 27 de noviembre de 2026 sobre el modelo base pi0.5. El entrenamiento estaba programado para 17.000 pasos, pero se detuvo alrededor del paso 12.300, por lo que este guardado corresponde al paso 10.000 y está marcado explícitamente como superado por versiones posteriores. El repositorio ocupa 12,4 GB y contiene los pesos en formato openpi (EMA) junto con las estadísticas de normalización y sumas de verificación SHA256.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de ajuste fino de un VLA para una tarea de múltiples habilidades con una sola orden; por otro, ilustra las limitaciones típicas de estos checkpoints intermedios (entrenamiento solo en simulación, sin validación en robot real, licencia no especificada y rendimiento parcial). No debe confundirse con el modelo base pi0.5 oficial, cuyos términos y documentación se encuentran en el repositorio de openpi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 de Physical Intelligence, ajustada con openpi; entrada de estado discreto, horizonte de acción 10 a 10 Hz, 28 articulaciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato openpi, presumiblemente bfloat16/float32; no se especifica) |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento están en inglés) |
| Licencia | no disponible (sujeta a los términos del modelo base pi0.5 de openpi) |
| Formato de pesos | Parámetros openpi (EMA) en `checkpoint/params/`, más `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) del modelo base pi0.5 de openpi, configurado como `pi05_…_2skill_hcw_nojit`. La arquitectura subyacente es un transformer de visión-lenguaje-acción que recibe como entrada tres imágenes de cámaras simuladas (cabeza, muñeca y cam1) de 284 x 160 píxeles en RGB uint8, un vector de estado de 28 articulaciones (6 del brazo como offsets respecto al comando anterior y 22 de la mano en valores absolutos) y un prompt de texto. La salida es un bloque de acciones de forma (10, 28) a 10 Hz. El estado de entrada es discreto y el horizonte de acción es de 10 pasos.

El entrenamiento se realizó con el commit `eca022d` de openpi (una versión modificada que añade estas configuraciones, no incluida en el repositorio), con batch 64, semilla 43 y estadísticas de normalización del propio dataset, sobre 2 NVIDIA H200. El schedule era de 17.000 pasos desde el modelo base pi0.5, pero la ejecución se detuvo en torno al paso 12.300; este checkpoint corresponde al paso 10.000. Los datos de entrenamiento consisten en 300 trayectorias simuladas generadas los días 25 y 26 de noviembre de 2026 por una sesión autónoma de agente de código, a la que se le proporcionaron la tarea, el simulador y 20 clips de vídeo humano cortos de los que extrajo priors para su controlador. Cada trayectoria se corta al final del vertido (se elimina la parte de remover). En total hay 115.135 filas de entrenamiento, una por instante de consulta tras el filtro de inactividad del empaquetador, cada una con un bloque de 10 filas de objetivos articulares a 10 Hz.

## Capacidades

- Ejecución de una tarea de manipulación de tres habilidades encadenadas con una sola instrucción: coger la cuchara, recoger los garbanzos y verterlos en la olla.
- Control de un brazo YAM de 6 articulaciones y una mano Sharpa Wave de 22 articulaciones (28 articulaciones en total).
- Procesamiento multimodal: tres cámaras simuladas (cabeza, muñeca, cam1) a 284 x 160 y estado articular como entrada.
- Generación de bloques de acción de 10 pasos a 10 Hz, con ejecución parcial (7 de las 10 filas predichas por consulta en la evaluación).
- Seguimiento de instrucciones en lenguaje natural en inglés (prompt de entrenamiento único).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, matemáticas, código ni modo de razonamiento explícito.
- No se documentan capacidades multilingües ni de audio.

## Casos de uso

- Investigación en políticas VLA para manipulación encadenada: el modelo sirve como referencia para estudiar cómo un VLA ajustado con openpi aborda una secuencia de tres habilidades (coger, recoger, verter) con una única orden, y para comparar con otros checkpoints del mismo experimento de batch.
- Reproducción de experimentos de ajuste fino: al incluir `norm_stats.json` y `SHA256SUMS`, permite verificar la integridad de los pesos y reproducir la normalización exacta usada en el entrenamiento, lo que facilita la comparación con otros guardados del mismo schedule.
- Estudio de priors extraídos de vídeo humano: el dataset se generó a partir de 20 clips humanos procesados por un agente autónomo, por lo que el modelo es útil para analizar cómo esos priors influyen en el comportamiento final en simulación.
- Evaluación de robustez en simulación: con 25 arranques retenidos y 2 muestras por arranque (50 episodios de 900 pasos a 10 Hz), sirve como banco de pruebas para medir la tasa de éxito por habilidad y la tasa de éxito de las tres habilidades.
- Línea base para experimentos de tamaño de lote y warm restarts: al ser un control del experimento de batch 64 del 27 de noviembre de 2026, permite comparar el efecto de distintas estrategias de entrenamiento sobre el mismo modelo base.
- Docencia y divulgación técnica: como ejemplo didáctico de cómo se estructura un checkpoint de openpi (parámetros, estadísticas de normalización, sumas de verificación) y de las precauciones necesarias al usar checkpoints intermedios no validados en robot real.

## Benchmarks y rendimiento

Los únicos datos de evaluación disponibles son los reportados en la model card, medidos en bucle cerrado en simulación sobre 25 arranques retenidos x 2 muestras (50 episodios de 900 pasos a 10 Hz), ejecutando 7 de las 10 filas predichas por consulta y con una sola orden:

| Metrica | Resultado |
|---|---|
| Coger la cuchara (pick up) | 45 de 50 |
| Recoger garbanzos (scoop) | 43 de 50 |
| Verter en la olla (pour) | 34 de 50 |
| Éxito de las tres habilidades | 26 de 50 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB, lo que da una cota inferior aproximada del espacio necesario para cargar los pesos, pero no se especifica el consumo real en inferencia ni el tipo de dato de los pesos.
- GPU recomendadas: el entrenamiento se realizó sobre 2 NVIDIA H200; para inferencia no se documentan requisitos específicos.
- ¿Cabe en GPU de consumo? No disponible. Dado el tamaño del repositorio (12,4 GB) y la ausencia de datos de cuantización, no puede confirmarse que quepa en GPU de consumo convencionales.
- Opciones de despliegue: el modelo está pensado para usarse con openpi (commit `eca022d` o compatible), que es el framework con el que se entrenó. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para políticas VLA de este tipo.
- Latencia y throughput: no disponibles. La evaluación se realizó a 10 Hz ejecutando 7 de las 10 filas predichas por consulta, pero no se reportan tiempos de inferencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Superstar111/pour_videoprior_1cmd_b64_s17k_10k | no disponible | no disponible | 26/50 éxito de tres habilidades en simulación | no disponible | Hugging Face, 0 descargas |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible en esta información | términos de openpi | openpi (GitHub) |
| Superstar111/stir_videoprior_1cmd | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación se limita a los modelos mencionados en la información proporcionada. No se dispone de datos de rendimiento del modelo base pi0.5 ni del checkpoint `stir_videoprior_1cmd` en esta ficha, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint intermedio y superado: corresponde al paso 10.000 de un schedule de 17.000 pasos que se detuvo en torno al paso 12.300; la model card lo marca explícitamente como "superseded" y no publicado previamente.
- Entrenado solo en simulación: no se ha ejecutado en un robot real, por lo que no hay evidencia de transferencia al mundo físico (sim-to-real gap).
- Tarea única y estrecha: solo se entrenó con un prompt ("pick up the spoon, scoop the beans and pour them into the pot"); no se documenta generalización a otras instrucciones, objetos o entornos.
- Dataset pequeño y sintético: 300 trayectorias simuladas y 115.135 filas de entrenamiento, generadas por un agente autónomo a partir de 20 clips de vídeo humano; la diversidad es limitada.
- Licencia no disponible: no se especifica licencia propia; el uso queda sujeto a los términos del modelo base pi0.5 de openpi, que deben consultarse antes de cualquier uso comercial.
- Idiomas: no se documentan; el prompt de entrenamiento está en inglés y no hay evidencia de soporte multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; en políticas VLA el riesgo se manifiesta como acciones erróneas o incompletas, no como texto inventado.
- Reproducibilidad parcial: el registro de ejecución del entrenamiento no se incluye (nombra máquinas del clúster) y la configuración modificada de openpi (`pi05_…_2skill_hcw_nojit`) no está en el repositorio, lo que dificulta reproducir el entrenamiento exacto.
- Sin datos de cuantización ni de requisitos de hardware para inferencia, lo que complica planificar un despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Superstar111/pour_videoprior_1cmd_b64_s17k_10k
- Checkpoint relacionado: https://huggingface.co/Superstar111/stir_videoprior_1cmd
- Framework openpi (GitHub): https://github.com/Physical-Intelligence/openpi
