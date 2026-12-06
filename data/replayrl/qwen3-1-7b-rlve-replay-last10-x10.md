# replayRL/qwen3-1.7b-rlve-replay-last10-x10

## Resumen

qwen3-1.7b-rlve-replay-last10-x10 es un checkpoint de ajuste fino derivado de Qwen/Qwen3-1.7B-Base, publicado por el proyecto replayRL. No se trata de un modelo nuevo entrenado desde cero, sino de un experimento de "replay" (repetición) de rollouts: se toman las trayectorias de generación archivadas durante los pasos online 91-100 de un entrenamiento de aprendizaje por refuerzo previo y se reentrenan mediante máxima verosimilitud, repitiendo cada lote 10 veces durante 100 actualizaciones con una tasa de aprendizaje de 1e-6.

El entorno de entrenamiento original es RLVE, un conjunto de aproximadamente 53.000 problemas verificables generados de forma procedural. La relevancia de este checkpoint es metodológica: sirve para estudiar si el replay supervisado de rollouts seleccionados por recompensa puede reproducir o aproximar el efecto de un entrenamiento RL online completo, sin necesidad de interacción con el entorno ni de calcular recompensas en la pérdida.

El modelo conserva la arquitectura y el tamaño del Qwen3-1.7B-Base (1.720.574.976 parámetros reales según safetensors) y está orientado a generación de texto y razonamiento matemático verificable. Es un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, y su model card no documenta licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso un tope de respuesta de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B-Base, un transformer decoder-only denso de aproximadamente 1.700 millones de parámetros. Sobre esa base, replayRL aplica un ajuste supervisado por máxima verosimilitud (token-mean NLL) sobre los rollouts archivados del entrenamiento online MaxRL ejecutado con verl: 256 prompts por paso, 16 rollouts por prompt, tasa de aprendizaje 1e-6, gradient clip 0.3, sin término KL, temperatura de muestreo 1.0 y tope de respuesta de 4.096 tokens.

El detalle técnico diferenciador es que el replay no interactúa con el entorno y no incluye recompensas en la función de pérdida: las recompensas del run online se usan únicamente para seleccionar qué respuestas se repiten. El reentrenamiento toma los lotes de los pasos 91-100, los replica 10 veces cada uno (de ahí "last10-x10") y aplica 100 actualizaciones con AdamW, weight decay 0.01 y gradient clip 1.0, una actualización por paso archivado. El archivo de rollouts está disponible públicamente en el dataset replayRL/rollouts-qwen3-1.7b-rlve-maxrl.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-1.7B-Base.
- Razonamiento matemático y resolución de problemas verificables, entrenado específicamente sobre el entorno RLVE de unos 53.000 problemas procedurales.
- Generación de cadenas de razonamiento extensas, con respuestas de hasta 4.096 tokens durante el entrenamiento.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del propio razonamiento matemático.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking mode, visión, audio) en la model card.

## Casos de uso

- Investigación sobre replay de rollouts: el modelo permite estudiar si el reentrenamiento supervisado de trayectorias seleccionadas por recompensa aproxima el efecto de un RL online, comparando directamente contra el checkpoint online del mismo run.
- Reproducción de experimentos de RL: al publicarse el archivo de rollouts y la receta exacta (pasos 91-100, x10, lr 1e-6, 100 updates), otros equipos pueden replicar el pipeline y medir la sensibilidad a hiperparámetros como el número de repeticiones o la tasa de aprendizaje.
- Evaluación de métodos de selección de datos: las recompensas se usan solo para filtrar respuestas, por lo que el modelo sirve como banco de pruebas para comparar criterios de selección (top-k, umbral, diversidad) en el replay.
- Razonamiento matemático de dominio acotado: con un 65,2% de mean@16 en MATH500, puede emplearse en entornos de práctica o generación de soluciones paso a paso donde se requiera verificación posterior.
- Generación de datos sintéticos matemáticos: útil para producir soluciones candidatas que después se filtran con un verificador, dado el formato de problemas verificables del entorno RLVE.
- Línea base ligera para ablaciones: con 1.700 millones de parámetros puede ejecutarse en hardware modesto y servir como referencia frente a modelos mayores en estudios de eficiencia de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| rlve_test | mean@8 | 17,2% |
| rlve_test | pass@4 | 33,6% |
| math500 | mean@16 | 65,2% |
| math500 | pass@16 | 89,0% |

Muestreo empleado en la evaluación: temperatura 0.6, top-p 0.95. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en fp16 para los 1.720 millones de parámetros, más overhead de activaciones y caché KV; en cuantización de 8 bits rondaría los 2 GB y en 4 bits alrededor de 1,2 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060/4060, RTX 4070/4080 y RTX 4090 son suficientes. Para despliegue de alto throughput, A100 o H100 con vLLM.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente vLLM y llama.cpp/Ollama si se generan conversiones, aunque no se documentan pesos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-rlve-replay-last10-x10 | 1,72B | no disponible | 65,2% mean@16 | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible | no disponible | no disponible | Hugging Face |
| Checkpoint online MaxRL del mismo run | 1,72B | no disponible | no disponible | no disponible | no disponible en la informacion |

La comparación más directa es contra el propio Qwen3-1.7B-Base y contra el checkpoint online que generó los rollouts, pero la model card no incluye sus métricas en RLVE ni en MATH500, por lo que no es posible cuantificar la ganancia del replay. No se dispone de datos de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación con cero descargas y cero likes; no hay evidencia de uso en producción ni validación externa.
- La licencia no está documentada, lo que impide determinar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen3-1.7B-Base antes de cualquier despliegue.
- El entrenamiento se limita a 100 actualizaciones sobre 10 pasos archivados replicados; el riesgo de sobreajuste a esos rollouts concretos es alto y la generalización más allá del entorno RLVE no está evaluada.
- El rendimiento en rlve_test es bajo en términos absolutos (17,2% mean@8), lo que sugiere capacidad limitada en problemas verificables fuera de la distribución de entrenamiento.
- No se documentan sesgos conocidos, comportamiento multilingüe ni tasas de alucinación; al derivar de un modelo base sin ajuste de alineación conversacional explícito, puede producir respuestas plausibles pero incorrectas.
- La ausencia de recompensas en la pérdida implica que el modelo imita rollouts seleccionados, no que optimice directamente la recompensa; puede reproducir errores sistemáticos presentes en las trayectorias archivadas.
- No se documentan pesos cuantizados ni soporte de tool calling, lo que limita su integración directa en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-rlve-replay-last10-x10
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-rlve-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
