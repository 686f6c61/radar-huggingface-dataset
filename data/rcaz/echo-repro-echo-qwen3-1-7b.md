# RCaz/echo-repro-echo-qwen3-1.7b

## Resumen

Echo-repro-echo-qwen3-1.7b es un ajuste fino de Qwen/Qwen3-1.7B publicado por el usuario RCaz como reproducción a escala reducida del artículo "ECHO: Terminal Agents Learn World Models for Free" (arXiv:2605.24517). El modelo aplica GRPO (Group Relative Policy Optimization) con una pérdida auxiliar de entropía cruzada sobre los tokens de respuesta del entorno (peso lambda = 0,05), reutilizando el forward pass de la política. El objetivo es que el agente de terminal aprenda un modelo del mundo del entorno (predicción de la salida de comandos bash) sin coste adicional de cómputo.

El entrenamiento se realizó durante 120 pasos sobre 150 tareas mini-bash multirretorno generadas proceduralmente, con un máximo de 7 turnos de herramienta y una recompensa de coincidencia exacta gestionada por el entorno. El modelo base Qwen3-1.7B aporta una arquitectura transformer densa de 1.720.574.976 parámetros y licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en hardware de consumo.

La relevancia de esta ficha es doble: por un lado, documenta una receta de RL con modelado del entorno aplicada a agentes de terminal; por otro, sirve como referencia metodológica para investigadores que quieran reproducir o extender el experimento ECHO con recursos limitados. El modelo tiene 41 descargas y 0 likes en el momento de la consulta, y su repo ocupa 3,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Dataset de entrenamiento | RCaz/echo-repro-terminal-tasks |
| Metodo de ajuste | GRPO + ECHO (lambda = 0,05) |
| Pasos de entrenamiento | 120 |
| Tareas de entrenamiento | 150 mini-bash multirretorno |
| Longitud maxima de completion | 768 tokens |
| Turnos de herramienta maximos | 7 |
| Generaciones por prompt | 8 |
| Learning rate | 1e-5 constante |
| Temperatura | 0,8 |
| Framework | TRL 1.19.0 (EchoGRPOTrainer) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1.720 millones de parámetros. Sobre esa base se aplica un ajuste con GRPO, un algoritmo de optimización de política que estima ventajas relativas dentro de un grupo de generaciones por prompt (8 generaciones por prompt en este caso). La innovación ECHO añade una pérdida de entropía cruzada sobre los tokens que corresponden a la respuesta del entorno (salida de comandos bash), con peso lambda = 0,05, calculada reutilizando el mismo forward pass de la política. Esto incentiva al modelo a predecir la respuesta del entorno además de optimizar la recompensa de la tarea.

El entrenamiento se ejecutó durante 120 pasos sobre 150 tareas mini-bash generadas proceduralmente, con batch de 8, learning rate constante de 1e-5, temperatura 0,8, longitud máxima de completion de 768 tokens y hasta 7 turnos de herramienta por episodio. La recompensa la otorga el propio entorno mediante `get_reward` con coincidencia exacta de la respuesta. El script de entrenamiento está disponible en el bucket del autor y se controla con la variable de entorno `WORLD_MODEL_COEFF=0.05`. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las 150 tareas sintéticas.

## Capacidades

- Generación de texto y razonamiento general heredados de Qwen3-1.7B.
- Ejecución de tareas de terminal mini-bash multirretorno con hasta 7 turnos de herramienta.
- Tool calling / function calling en el contexto de agentes de terminal (el entorno proporciona la recompensa y las observaciones).
- Razonamiento multi-paso orientado a agentes (planificación de comandos, interpretación de salidas, corrección de errores).
- Modelado del entorno (world model): predicción de la salida de comandos bash, con mejora medida en la entropía cruzada sobre tokens de respuesta del entorno en sondas deterministas (5,403 → 5,048 nats/token frente al baseline).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Agentes de terminal automatizados: el modelo puede encadenar hasta 7 turnos de comandos mini-bash, interpretar la salida y corregir la estrategia, lo que lo hace adecuado para tareas de administración de sistemas en entornos controlados y sintéticos.
- Investigación en RL para agentes: sirve como reproducción de referencia de la receta ECHO con lambda = 0,05, permitiendo comparar curvas de aprendizaje frente al baseline GRPO puro (0,500 → 0,729 en 120 pasos sobre 24 tareas held-out).
- Evaluación de world models en agentes: las sondas de entropía cruzada sobre tokens de entorno permiten medir si el modelo aprende a predecir salidas de comandos, con tablas por comando disponibles en `probe_eval.json`.
- Generación de scripts de shell en pipelines de CI/CD: el modelo puede proponer comandos y validar su salida esperada antes de ejecutarlos, reduciendo errores en tareas repetitivas.
- Docencia y formación en RL: al ser un modelo pequeño (1,7B) con receta reproducible y script público, es útil para cursos y talleres sobre GRPO, recompensas basadas en entorno y ajuste fino con TRL.
- Prototipado de asistentes de línea de comandos: con licencia Apache 2.0 y pesos safetensors, se puede integrar en herramientas internas de asistencia a desarrolladores sin restricciones comerciales.
- Benchmarking de métodos de RL: el par ECHO vs baseline permite aislar el efecto de la pérdida auxiliar de modelado del entorno en tareas de terminal.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 24 tareas held-out, 2 generaciones por tarea, evaluadas cada 20 pasos:

| Paso de evaluacion | 20 | 40 | 60 | 80 | 100 | 120 |
|---|---|---|---|---|---|---|
| GRPO baseline (lambda = 0) | 0,500 | 0,500 | 0,500 | 0,500 | 0,500 | 0,500 |
| GRPO + ECHO (este modelo) | 0,500 | 0,667 | 0,667 | 0,708 | 0,708 | 0,729 |

Entropía cruzada sobre tokens de entorno en sondas fijas (nats/token, menor es mejor):

| Sonda | Baseline | ECHO |
|---|---|---|
| Media de sondas deterministas | 5,403 | 5,048 |
| Salida de `ls` | 2,814 | 2,128 |
| Sondas de aleatoriedad irreducible | 3,056 | 3,049 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,7-2 GB de pesos; en 4 bits, alrededor de 0,9-1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, L4); A100/H100 no son necesarias para inferencia, pero sí útiles para reentrenar con GRPO.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y superiores.
- Opciones de despliegue: transformers, text-generation-inference (TGI, etiqueta `text-generation-inference` en el repo), vLLM, llama.cpp y Ollama previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RCaz/echo-repro-echo-qwen3-1.7b (este) | 1,72 B | no disponible | 0,729 a paso 120 | Apache 2.0 | Hugging Face |
| RCaz/echo-repro-grpo-baseline-qwen3-1.7b | 1,72 B | no disponible | 0,500 constante | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72 B | no disponible | no evaluado en este entorno | Apache 2.0 | Hugging Face |

La comparativa se limita al baseline GRPO del mismo autor y al modelo base, ya que no se dispone de datos de otros modelos en el mismo entorno de tareas mini-bash. No se han publicado comparaciones con modelos de tamaño similar en benchmarks estándar.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre 150 tareas mini-bash sintéticas; la generalización a terminales reales, shells distintas de bash o comandos no vistos no está validada.
- El rendimiento en tareas held-out es de 0,729, lo que implica que aproximadamente un 27 % de las tareas no se resuelven correctamente; no es adecuado para producción sin supervisión.
- Riesgo de alucinación en la predicción de salidas de comandos: el world model mejora en sondas deterministas, pero las sondas de aleatoriedad irreducible apenas cambian (3,056 → 3,049), lo que indica que el modelo no distingue bien entre salidas deterministas y aleatorias.
- Idiomas soportados no documentados; el ajuste se realizó sobre tareas en inglés técnico (comandos bash), por lo que el comportamiento multilingüe no está garantizado.
- Longitud de contexto no documentada en la información disponible; el entrenamiento usó `max_completion_length` de 768 tokens y 7 turnos de herramienta, lo que limita la ventana práctica en agentes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B conserva sus propios términos; conviene revisar la licencia del base model antes de redistribuir.
- Sin cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ); el despliegue en llama.cpp u Ollama requiere conversión manual.
- Sin datos de sesgos conocidos ni evaluaciones de seguridad publicadas por el autor.
- El repositorio tiene 41 descargas y 0 likes, lo que sugiere poca validación externa de la receta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RCaz/echo-repro-echo-qwen3-1.7b
- Baseline GRPO: https://huggingface.co/RCaz/echo-repro-grpo-baseline-qwen3-1.7b
- Bucket del proyecto: https://huggingface.co/buckets/RCaz/echo-repro
- Script de entrenamiento: https://huggingface.co/buckets/RCaz/echo-repro/resolve/main/scripts/train.py
- Sondas de evaluación: https://huggingface.co/RCaz/echo-repro-echo-qwen3-1.7b/resolve/main/probe_eval.json
- Dataset: https://huggingface.co/datasets/RCaz/echo-repro-terminal-tasks
- Artículo ECHO: https://arxiv.org/abs/2605.24517
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
