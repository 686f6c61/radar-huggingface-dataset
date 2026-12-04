# Superstar111/pi05-yam-sharpa-knot14-clean-h50-6k

## Resumen

π0.5 two-arm knot student es una política vision-language-action (VLA) derivada de π0.5, el modelo base de robótica de Physical Intelligence, y ajustada mediante el framework openpi por el usuario Superstar111. El modelo está especializado en una única tarea: atar un nudo corredizo (overhand knot) con una cuerda que parte como arco sobre la mesa, usando dos brazos YAM, cada uno equipado con una mano Sharpa Wave (56 articulaciones en total). La orden es constante durante todo el episodio: "tie an overhand knot in the rope".

Se trata de un checkpoint intermedio de investigación: 6.000 pasos de entrenamiento sobre el modelo base pi05_base, con datos simulados "clean" (sin vídeos humanos) generados por un agente autónomo de programación que construyó un controlador para la tarea. El resultado declarado por el autor es de 0 nudos reales de 8 episodios evaluados en simulación MuJoCo-Warp, lo que lo sitúa como un experimento de escalado de entrenamiento más que como un modelo listo para uso práctico.

Su relevancia es acotada pero interesante para quien investiga VLA y manipulación diestra: documenta de forma transparente el protocolo de evaluación, la progresión entre checkpoints (6k, 10k, 15k, 20k, 25k) y la comparación entre datos "clean" y datos con vídeos humanos. No es un modelo de propósito general ni un modelo de lenguaje: es un artefacto de robótica experimental, entrenado y evaluado exclusivamente en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5 de openpi); transformer multimodal con proyecciones de acción ampliadas de 32 a 56 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreta limitada a 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instrucción de la tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi (checkpoint/params) con norm_stats.json y SHA256SUMS; compatible con el ecosistema openpi |
| Horizonte de acción | 50 pasos a 10 Hz |
| Anchura de acción | 56 (28 articulaciones por brazo: 6 de brazo + 22 de mano) |
| Entradas | observation/image (cámara de cabeza), observation/right_wrist_image, observation/left_wrist_image (uint8 RGB 160x284x3); observation/state (56 ángulos en rad); observation/previous_command_rad (56 objetivos previos); prompt |
| Salida | actions (50, 56) a 10 Hz; columnas de brazo como offsets respecto a previous_command_rad, columnas de mano como objetivos absolutos en rad |
| Tamaño del repo | 12,4 GB |

## Arquitectura y entrenamiento

El modelo parte de π0.5, la arquitectura VLA de Physical Intelligence implementada en openpi, y añade una política específica de nudo a dos brazos junto con una proyección de acción ampliada de 32 a 56 dimensiones (manteniendo los valores originales). La configuración de entrenamiento es `pi05_knot_h50`: entrada de estado discreta con máximo 512 tokens, horizonte de acción 50 a 10 Hz, AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64. El checkpoint corresponde al final de la primera etapa de entrenamiento (paso 5.999 de 6.000), con decaimiento coseno de la tasa de aprendizaje de 5e-5 a 5e-6 y 500 pasos de warm-up, ejecutado en 4 GPU H200.

Los datos de entrenamiento son 300 trayectorias simuladas exitosas de la tarea, generadas por un agente autónomo de programación que construyó y ajustó un controlador a partir de una descripción de tarea de una frase. En la variante "clean" el agente trabajó sin vídeos humanos; los modelos "video" usan 300 trayectorias de una segunda ejecución del agente con vídeos humanos de atado de nudos. Cada trayectoria se re-renderizó a partir de sus articulaciones y de la cuerda: ambos robots y la cuerda con path tracing sobre fotografías del banco de laboratorio, en tres vistas (cabeza y una por muñeca), a 284x160 píxeles en JPEG calidad 95. El conjunto resultante son 290.180 filas de entrenamiento, cada una con un fragmento de 50 filas de objetivos articulares. No se menciona RLHF ni DPO; el ajuste es supervisado sobre trayectorias de controlador.

## Capacidades

- Generación de acciones motoras para dos brazos YAM con manos Sharpa Wave (56 articulaciones) a partir de tres vistas de cámara y del estado articular.
- Ejecución de una tarea de manipulación diestra de largo horizonte: atar un nudo corredizo en una cuerda, con hasta 2.000 pasos (200 s) por episodio.
- Seguimiento de una instrucción textual fija en inglés ("tie an overhand knot in the rope").
- Control en bucle cerrado con reconsultas cada 50 pasos y ejecución de las 50 filas predichas sin recorte.
- Manejo de estado discreto y de comandos previos (observation/previous_command_rad) para acciones de brazo relativas y de mano absolutas.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito.
- Capacidad de generalización limitada por diseño: solo se ha evaluado en simulación sobre 50 arranques de cuerda distintos de los de entrenamiento.

## Casos de uso

- Investigación en VLA para manipulación diestra: sirve como punto de partida reproducible para estudiar cómo escala el rendimiento con pasos de entrenamiento (6k, 10k, 15k, 20k, 25k) en una tarea de deformables.
- Comparación de estrategias de datos: permite contrastar la variante "clean" (sin vídeos humanos) frente a la "video" (con vídeos humanos) bajo el mismo protocolo de evaluación en MuJoCo-Warp.
- Estudio de transferencia sim-a-real: el modelo está entrenado y evaluado solo en simulación, por lo que es útil para analizar la brecha antes de intentar un despliegue físico, que el autor no ha realizado.
- Benchmark de control de cuerdas y nudos: la tarea de overhand knot con criterios estrictos (3 cruces vistos desde arriba, sin manos sujetando al final, nudo mantenido en los últimos 10 pasos) es un caso de prueba exigente para políticas de manipulación de deformables.
- Base para fine-tuning con openpi: al estar en formato openpi con norm_stats.json y SHA256SUMS, se puede continuar el entrenamiento o adaptar a otras tareas de dos brazos con manos diestras.
- Docencia y divulgación técnica: el repositorio documenta de forma detallada el protocolo, las vistas de cámara y el pipeline de generación de datos, lo que lo hace útil como ejemplo de metodología experimental en robótica con VLA.

## Benchmarks y rendimiento

El autor reporta un único resultado de evaluación en simulación (a 4 de diciembre de 2026): 0 nudos reales de 8 episodios evaluados. El protocolo completo incluye 50 arranques de cuerda distintos de los de entrenamiento; cada checkpoint se evalúa sobre los primeros 8, los primeros 16 o los 50. La tabla siguiente recoge los resultados publicados de la familia de checkpoints:

| Datos | Pasos | Repositorio | Nudos reales en simulación |
|---|---|---|---|
| video | 6.000 | pi05-yam-sharpa-knot14-video-h50-6k | 0 de 8 |
| video | 10.000 | pi05-yam-sharpa-knot14-video-h50-10k | 2 de 50 (1 de los primeros 16) |
| video | 15.000 | pi05-yam-sharpa-knot14-video-h50-15k | 4 de 16 (los otros 34 en evaluación) |
| video | 20.000 | pi05-yam-sharpa-knot14-video-h50-20k | en evaluación |
| video | 25.000 | pi05-yam-sharpa-knot14-video-h50-25k | en evaluación |
| clean | 6.000 | este repositorio | 0 de 8 |
| clean | 10.000 | pi05-yam-sharpa-knot14-clean-h50-10k | 0 de 16 |
| clean | 15.000 | pi05-yam-sharpa-knot14-clean-h50-15k | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible, lo que es coherente con la naturaleza de política robótica del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 12,4 GB, lo que da una idea del orden de magnitud del checkpoint, pero no se especifica el consumo en inferencia.
- GPU recomendadas: el entrenamiento se realizó en 4 GPU H200; para inferencia no se documentan requisitos. Por el tamaño del checkpoint, es probable que requiera GPU de datacenter (A100, H100, H200) o GPUs de consumo de gama alta con suficiente memoria, aunque no se confirma.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: el modelo está pensado para el ecosistema openpi (commit modificado cf1fba9, no incluido en el repo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a una política VLA con entradas multimodales y salidas de acciones.
- Latencia y throughput: no disponibles. La política se consulta cada 50 pasos y ejecuta 50 filas a 10 Hz, pero no se publican tiempos de inferencia por consulta.
- Simulación: la evaluación requiere MuJoCo-Warp con el modelo de los dos robots y la cuerda, y el mismo código de renderizado de las vistas de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (clean, 6k) | no disponible | no disponible | Atar nudo corredizo con dos brazos YAM y manos Sharpa Wave | no disponible | Hugging Face (Superstar111) |
| π0.5 two-arm knot student (video, 15k) | no disponible | no disponible | Misma tarea, datos con vídeos humanos | no disponible | Hugging Face (Superstar111); 4 de 16 nudos en simulación |
| π0.5 base (openpi) | no disponible | no disponible | Política VLA generalista de Physical Intelligence | no disponible en esta ficha | openpi (GitHub) |

La comparación más directa es con los otros checkpoints de la misma familia, que comparten arquitectura y datos y solo difieren en la estrategia de datos y el número de pasos. El modelo base π0.5 de openpi es el punto de partida común. No se dispone de datos de benchmarks comparables con otros VLA de la literatura (por ejemplo, RT-2, OpenVLA o π0) en la información proporcionada, por lo que no se incluye una comparación cuantitativa con ellos.

## Limitaciones y advertencias

- Resultado declarado de 0 nudos reales de 8 episodios en simulación: el modelo no completa la tarea en la evaluación publicada.
- Entrenado y evaluado exclusivamente en simulación; el autor indica que no se ha ejecutado en un robot real.
- Especializado en una única tarea y una única instrucción fija en inglés; no es un modelo de propósito general.
- Requiere un fork modificado de openpi (commit cf1fba9) que no se incluye en el repositorio, lo que complica la reproducibilidad.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución.
- Riesgo de sobreajuste a los 50 arranques de evaluación y a las condiciones de renderizado sintético; la generalización a otras cuerdas, mesas o iluminación no está medida.
- Las cámaras de muñeca se renderizan desde posiciones no medidas en un robot real (la cámara izquierda es la imagen espejo de la derecha), lo que añade incertidumbre a cualquier transferencia física.
- No se documentan sesgos de idioma, sesgos sociales ni tasas de alucinación en el sentido de modelos de lenguaje; el riesgo relevante es de fallo de control y de daño físico en un despliegue real.
- El checkpoint es un punto intermedio (6.000 pasos) de una serie; los resultados de los checkpoints de 20k y 25k están aún en evaluación, por lo que las conclusiones sobre escalado son preliminares.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-6k
- Checkpoint "video" 6k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-6k
- Checkpoint "video" 10k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-10k
- Checkpoint "video" 15k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-15k
- Checkpoint "video" 20k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-20k
- Checkpoint "video" 25k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-video-h50-25k
- Checkpoint "clean" 10k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-10k
- Checkpoint "clean" 15k: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-15k
- openpi (framework): https://github.com/Physical-Intelligence/openpi
