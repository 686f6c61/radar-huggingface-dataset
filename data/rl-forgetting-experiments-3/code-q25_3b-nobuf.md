# RL-Forgetting-Experiments-3/code-q25_3b-nobuf

## Resumen

code-q25_3b-nobuf es un ajuste por aprendizaje por refuerzo del modelo base Qwen/Qwen2.5-3B, desarrollado por el colectivo RL-Forgetting-Experiments-3. No se trata de un modelo de propósito general, sino de un artefacto de investigación: el resultado de aplicar GRPO (Group Relative Policy Optimization) sobre 320 problemas de MBPP para mejorar la generación de código, en una de las ramas de un estudio sobre olvido catastrófico durante el RL en tareas de programación.

El repositorio contiene una rejilla de checkpoints completos (global_step_30 hasta global_step_300, en pasos de 30) que permiten trazar la evolución del modelo a lo largo del entrenamiento. La variante "nobuf" se distingue de su gemela con buffer de replay por no reutilizar rollouts antiguos, lo que la convierte en el brazo de control del experimento: sirve para medir cuánto se degrada el conocimiento previo del modelo cuando solo se optimiza la recompensa de ejecución.

Por su tamaño (3B parámetros) y su licencia Apache 2.0, el modelo es fácilmente desplegable, pero su relevancia es principalmente metodológica: documenta cómo el RL sobre código afecta al rendimiento en benchmarks estrictos como MBPP+ y qué papel juega el replay de datos SFT. No debe evaluarse como un asistente de código listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B) |
| Parametros totales | 3B (modelo base Qwen2.5-3B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B soporta hasta 32 768 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un subdirectorio completo por checkpoint) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-3B original: un transformer decoder-only denso con atención de causalidad estándar, sin mezcla de expertos. El ajuste se realiza con GRPO, un algoritmo de optimización de política que estima la ventaja relativa dentro de un grupo de rollouts, con 8 rollouts por prompt, batch de 64, learning rate del actor de 1e-6 y longitud máxima de respuesta de 3072 tokens. La recompensa es binaria y se obtiene ejecutando el programa generado contra los asserts de cada tarea.

El conjunto de entrenamiento son 320 problemas de MBPP, seleccionados explícitamente fuera tanto de MBPP+ (378 problemas) como del split de test canónico de MBPP (276), de modo que ambos puedan usarse como evaluación limpia. La rama "nobuf" no aplica replay: no reintroduce rollouts pasados en el batch. La rama con buffer, en cambio, replica 128 rollouts previos por paso con peso lambda=0.1 y muestreo hard_cooldown. La innovación destacable no es arquitectónica sino experimental: la publicación de la rejilla completa de checkpoints permite estudiar la dinámica de olvido a lo largo del entrenamiento.

## Capacidades

- Generación de código Python a partir de enunciados en lenguaje natural, entrenada específicamente contra los asserts de problemas de MBPP.
- Razonamiento de tipo code completion con ejecución verificable: el modelo aprende a producir programas que pasan tests unitarios.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la generación de un programa único.
- Capacidades multilingües: no disponibles en la información proporcionada; el entrenamiento RL se limita a Python.
- Capacidades especiales: ninguna declarada (sin visión, sin audio, sin modo de razonamiento explícito con etiquetas think).
- Capacidad de checkpoint intermedio: cada global_step_N es un modelo completo y usable de forma independiente.

## Casos de uso

- Investigación sobre olvido catastrófico: comparar los checkpoints 30 a 300 de esta rama con los de la rama con buffer para cuantificar cuánto conocimiento general se pierde al optimizar solo la recompensa de ejecución en código.
- Reproducción de experimentos de RL para código: el repositorio incluye los hiperparámetros completos (GRPO, 8 rollouts, lr 1e-6, respuesta de 3072 tokens), lo que permite replicar el pipeline con el mismo dataset de 320 problemas.
- Estudio de la curva de aprendizaje en pass@k: la rejilla de diez checkpoints permite graficar la evolución de pass@1 y pass@k en MBPP+ sin reentrenar.
- Generación de código Python en entornos controlados: para tareas de tipo MBPP con tests unitarios disponibles, el modelo puede generar candidatos y validarlos por ejecución, útil en pipelines de síntesis de datos.
- Baseline para ablaciones de replay: sirve como referencia "sin buffer" frente a la que medir la contribución del replay SFT con lambda=0.1 y 128 rollouts.
- Docencia y divulgación: ejemplo práctico y reproducible de cómo se comporta GRPO sobre un modelo de 3B en una tarea de código con recompensa verificable.

## Benchmarks y rendimiento

La model card describe la metodología de evaluación (MBPP+, 378 problemas, n=160 muestras, temperatura 0.6, top_p 0.95, pass@k no sesgado) y advierte que puntuar contra la suite completa de MBPP+ es entre 8 y 10 puntos de pass@1 más estricto que los 3 asserts originales de MBPP. Sin embargo, no se publican los valores numéricos de pass@k en la información disponible.

| Benchmark | Resultado |
|---|---|
| MBPP+ pass@1 | no disponible (no se publican cifras) |
| MBPP+ pass@k | no disponible (no se publican cifras) |
| Comparación con la rama con buffer | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6-7 GB para los 3B parámetros más overhead de activaciones; en 8 bits, en torno a 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación por lotes con n=160 muestras y respuestas de hasta 3072 tokens; RTX 4090 (24 GB) o RTX 3090 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4 bits, y con 12-16 GB en bf16.
- Opciones de despliegue: transformers (carga por subfolder, como muestra la model card), vLLM y TGI para serving, llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles; dependen del hardware y del checkpoint elegido. El tamaño del repo (68 GB) obliga a descargar todos los checkpoints si se clona completo; conviene usar descarga selectiva por subfolder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| code-q25_3b-nobuf | 3B | no disponible (base: 32 768) | GRPO sobre MBPP, sin replay | Apache 2.0 | Hugging Face, 10 checkpoints |
| Qwen2.5-3B (base) | 3B | 32 768 | Preentrenamiento + SFT/RLHF general | Apache 2.0 | Hugging Face |
| Rama con buffer del mismo estudio | 3B | no disponible | GRPO sobre MBPP con replay SFT | Apache 2.0 | Hugging Face (mismo colectivo) |
| Qwen2.5-Coder-3B | 3B | 32 768 | Preentrenamiento específico de código | Apache 2.0 | Hugging Face |

La comparación de rendimiento numérico entre estas alternativas no está disponible en la información proporcionada. La diferencia clave frente a Qwen2.5-Coder-3B es que este último se entrena con datos masivos de código, mientras que code-q25_3b-nobuf solo aplica RL sobre 320 problemas de MBPP.

## Limitaciones y advertencias

- El modelo está entrenado sobre solo 320 problemas de MBPP, por lo que su generalización a código fuera de ese dominio es limitada y no está caracterizada.
- El objetivo del estudio es precisamente el olvido catastrófico: es esperable una degradación del conocimiento general del modelo base, y la rama "nobuf" es la que más lo sufre por diseño experimental.
- Riesgo elevado de alucinación en código: la recompensa binaria por ejecución no garantiza corrección semántica fuera de los tests vistos.
- No se documentan sesgos conocidos ni evaluación multilingüe; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción y su naturaleza experimental lo desaconseja.
- El repo ocupa 68 GB por incluir diez checkpoints completos; hay que descargar solo el subfolder deseado.
- No se publican cifras de benchmarks, lo que impide verificar empíricamente las afirmaciones de rendimiento.
- La fecha de creación del repositorio (2026) y la ausencia de descargas o likes sugieren un artefacto de investigación sin adopción comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RL-Forgetting-Experiments-3/code-q25_3b-nobuf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Perfil del autor: https://huggingface.co/RL-Forgetting-Experiments-3
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Benchmark MBPP+: https://huggingface.co/datasets/evalplus/mbppplus
- Dataset MBPP original: https://huggingface.co/datasets/google-research-datasets/mbpp
