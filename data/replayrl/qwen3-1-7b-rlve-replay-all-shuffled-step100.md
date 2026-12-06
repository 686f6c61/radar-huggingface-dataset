# replayRL/qwen3-1.7b-rlve-replay-all-shuffled-step100

## Resumen

qwen3-1.7b-rlve-replay-all-shuffled-step100 es un checkpoint de investigacion publicado por el usuario replayRL dentro de su proyecto de "rollout replay". Se trata de un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base (1.720.574.976 parametros) obtenido mediante entrenamiento por maxima verosimilitud sobre trayectorias (rollouts) archivadas de una ejecucion de aprendizaje por refuerzo previa, sin interaccion con el entorno ni senal de recompensa en la funcion de perdida.

El modelo no es un asistente listo para produccion, sino una pieza de un experimento metodologico: el autor compara el replay de todas las respuestas de los pasos 1-100 de una ejecucion online (MaxRL sobre el entorno RLVE, unas 53.000 problemas verificables generados proceduralmente), barajadas entre pasos, frente a otras variantes de replay. El checkpoint corresponde al paso 100 y sirve como control de orden para el replay de todas las respuestas.

Por su tamano (1,7B parametros) y su naturaleza de checkpoint intermedio de investigacion, resulta relevante para quienes estudian tecnicas de reutilizacion de rollouts en RL para LLM, no tanto para despliegues de producto. La model card no documenta licencia, idiomas soportados ni detalles de composicion del dataset mas alla del entorno RLVE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso un tope de respuesta de 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only denso de 1,7B parametros, y se obtiene por ajuste fino supervisado sobre las respuestas archivadas de una ejecucion de RL online. El entrenamiento es un replay de maxima verosimilitud: se minimiza la NLL media por token (token-mean NLL) con AdamW, weight decay 0,01, gradient clipping de 1,0 y una actualizacion por cada paso archivado, con learning rate 1e-6 y 100 actualizaciones en total. Las recompensas de la ejecucion original solo se usan para seleccionar que respuestas se reproducen, no entran en la perdida.

La receta online que genero el archivo de rollouts fue MaxRL (implementado con verl) sobre Qwen3-1.7B-Base, con 256 prompts x 16 rollouts por paso, learning rate 1e-6, gradient clip 0,3, sin termino KL, temperatura de muestreo 1,0 y tope de respuesta de 4096 tokens. El entorno RLVE consta de aproximadamente 53.000 problemas verificables generados proceduralmente. En esta variante concreta las respuestas de los pasos 1-100 se barajan entre pasos antes del replay, lo que constituye un control de orden frente al replay secuencial. No se documentan innovaciones arquitectonicas propias: el interes esta en el procedimiento de entrenamiento, no en el modelo.

## Capacidades

- Generacion de texto autoregresiva y razonamiento de tipo cadena de pensamiento, heredados del modelo base Qwen3.
- Resolucion de problemas matematicos verificables, que es el dominio del entorno RLVE empleado en el entrenamiento.
- Generacion de codigo y respuestas conversacionales, segun las capacidades del Qwen3-1.7B-Base subyacente.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente; el entrenamiento se limita a reproducir respuestas de un solo turno con tope de 4096 tokens.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el checkpoint no documenta ninguna.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para LLM: sirve como punto de comparacion para medir el efecto del replay de rollouts barajados frente a otras variantes de replay sobre el mismo archivo de trayectorias.
- Reproducibilidad de experimentos: al estar vinculado a un dataset publico de rollouts (replayRL/rollouts-qwen3-1.7b-rlve-maxrl) y a una receta online documentada, permite replicar el pipeline completo y auditar el efecto del paso 100.
- Estudio de destilacion implicita de politicas: el checkpoint materializa el conocimiento contenido en las respuestas seleccionadas por recompensa, util para analizar cuanto senal de RL se conserva sin interaccion con el entorno.
- Evaluacion de tecnicas de ordenamiento de datos: al ser un control de orden (shuffled), permite aislar el impacto de la secuencia de entrenamiento en el rendimiento final sobre rlve_test y math500.
- Base para ajustes posteriores en dominios matematicos: con 1,7B parametros y resultados de 62,5% mean@16 en math500, puede servir como inicializacion ligera para tareas de razonamiento numerico con recursos limitados.
- Experimentos docentes y de laboratorio: su tamano permite ejecutarlo en una unica GPU de gama alta consumer, lo que facilita practicas sobre RL, replay y evaluacion de modelos sin infraestructura de cluster.

## Benchmarks y rendimiento

Resultados publicados en la model card (muestreo con temperatura 0,6 y top-p 0,95):

| Benchmark | Metrica | Valor |
|---|---|---|
| rlve_test | mean@8 | 16,2% |
| rlve_test | pass@4 | 33,1% |
| math500 | mean@16 | 62,5% |
| math500 | pass@16 | 89,8% |

No se proporcionan resultados comparativos con otros modelos ni del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en fp16/bf16 para los 1,72B parametros, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits alrededor de 2 GB y en 4 bits alrededor de 1,2-1,5 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o L40S para despliegues con concurrencia alta.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantizacion.
- Opciones de despliegue: transformers (formato nativo), text-generation-inference (el modelo lleva el tag endpoints_compatible), y previsiblemente vLLM y llama.cpp/Ollama tras conversion a GGUF, aunque el autor no publica esos formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-rlve-replay-all-shuffled-step100 | 1,72B | no disponible | math500 mean@16 62,5%; rlve_test mean@8 16,2% | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible en esta ficha | no disponible | licencia Qwen (consultar model card original) | Hugging Face |
| Qwen/Qwen3-1.7B | 1,72B | no disponible en esta ficha | no disponible | licencia Qwen (consultar model card original) | Hugging Face |

La comparacion cuantitativa con el modelo base no es posible con los datos proporcionados, ya que la model card no incluye las metricas del base en rlve_test ni en math500.

## Limitaciones y advertencias

- Checkpoint de investigacion sin licencia declarada: no se puede asumir uso comercial permitido; hay que verificar la licencia del modelo base Qwen3-1.7B-Base y la del propio repositorio antes de cualquier despliegue.
- Sin datos de sesgos, idiomas ni evaluaciones de seguridad; el modelo no ha pasado por un proceso documentado de alineamiento tipo RLHF/DPO en esta fase.
- Riesgo de alucinacion inherente a un modelo de 1,7B ajustado por maxima verosimilitud sobre rollouts, sin verificacion en produccion.
- Entrenado sobre un unico entorno (RLVE, problemas matematicos verificables) y con tope de respuesta de 4096 tokens; el rendimiento fuera de ese dominio no esta caracterizado.
- El "replay" no incorpora recompensas en la perdida, por lo que no debe interpretarse como un modelo optimizado por RL en esta version.
- Sin cuantizaciones oficiales ni pesos GGUF publicados; el usuario debe generarlas por su cuenta.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en la comunidad ni validacion independiente de los resultados.
- El nombre del checkpoint (step100) indica que es un estado intermedio de un experimento; no es necesariamente la version final ni la mejor del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-rlve-replay-all-shuffled-step100
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-rlve-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Perfil del autor: https://huggingface.co/replayRL
