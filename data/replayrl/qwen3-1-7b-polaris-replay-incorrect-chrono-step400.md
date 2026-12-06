# replayRL/qwen3-1.7b-polaris-replay-incorrect-chrono-step400

## Resumen

qwen3-1.7b-polaris-replay-incorrect-chrono-step400 es un checkpoint intermedio publicado por el usuario replayRL dentro de su proyecto de investigacion replayRL, centrado en el replay (repeticion) de rollouts archivados. Se construye a partir del modelo base Qwen/Qwen3-1.7B-Base de Alibaba Qwen y representa el paso 400 de un entrenamiento de replay cronologico que reutiliza unicamente las respuestas incorrectas generadas por una ejecucion online previa sobre el entorno de matematicas Polaris-53K. No es un modelo final ni un asistente conversacional afinado para produccion: es una pieza de investigacion sobre metodos de aprendizaje por refuerzo sin interaccion con el entorno.

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, con 1.720.574.976 parametros totales y un repositorio de 6,9 GB en formato safetensors. Su relevancia es metodologica: explora si el replay de maximo verosimil sobre trayectorias ya archivadas (sin recompensas en la funcion de perdida, usando las recompensas solo para seleccionar que respuestas se repiten) puede reproducir o aproximar el efecto del entrenamiento online con RL. El checkpoint esta etiquetado como "incorrect-only", es decir, se entreno solo con las respuestas fallidas de los pasos online 1-400.

Al ser un checkpoint intermedio de investigacion, la informacion disponible es escasa: no se declara licencia, no se listan idiomas soportados y no hay model card extensa mas alla de los detalles de entrenamiento y cuatro resultados de evaluacion en matematicas. Debe tratarse como material de laboratorio, no como un modelo listo para despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), segun modelo base Qwen3-1.7B-Base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-1.7B soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Tamano del repositorio | 6,9 GB |
| Entorno de entrenamiento | Polaris-53K math (53.257 prompts) |
| Paso de entrenamiento | 400 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer denso de la familia Qwen3. Sobre esa base, replayRL aplica un entrenamiento de replay de maxima verosimilitud (maximum-likelihood replay) sobre los rollouts archivados de una ejecucion online previa. El proceso concreto: se parte de Qwen3-1.7B-Base, se calcula la NLL (negative log-likelihood) con media por token, se usa AdamW con weight decay 0,01 y gradient clipping de 1,0, y se realiza una actualizacion por cada paso archivado. Las recompensas no entran en la funcion de perdida: se usan unicamente para seleccionar que respuestas se repiten. En este checkpoint concreto se reutilizan solo las respuestas incorrectas de los pasos online 1-400, con learning rate 1e-6 y 400 actualizaciones.

La receta online que genero el archivo de rollouts fue Online MaxRL implementado con verl: Qwen3-1.7B-Base, 256 prompts por paso con 16 rollouts cada uno, learning rate 1e-6, gradient clipping de 0,3, sin termino KL, temperatura de muestreo 1,0 y limite de respuesta de 4.096 tokens. El checkpoint es, por tanto, un experimento controlado sobre si el replay offline de trayectorias (y en particular de las fallidas) aproxima el aprendizaje que produciria el RL online. No hay innovaciones de arquitectura propias: la novedad es el procedimiento de entrenamiento, no el modelo.

## Capacidades

- Generacion de texto y razonamiento matematico: el entrenamiento se realizo exclusivamente sobre el entorno Polaris-53K math, por lo que su especialidad declarada es la resolucion de problemas de matematicas.
- Razonamiento multi-paso: los rollouts tienen un limite de 4.096 tokens de respuesta, lo que sugiere cadenas de razonamiento de longitud media.
- Generacion de codigo: no documentada especificamente; heredada potencialmente del modelo base, sin garantias.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible; el modelo no se entreno con interaccion con el entorno (el replay es sin interaccion).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles. No se documenta modo de razonamiento explicito ni etiquetas think en la informacion proporcionada.

## Casos de uso

- Investigacion sobre replay en RL: el caso de uso principal es reproducir y analizar el experimento. Un investigador puede cargar este checkpoint y compararlo con el modelo base y con otros pasos del mismo run para medir cuanto del efecto del RL online captura el replay de respuestas incorrectas.
- Estudio de ablacion de datos de entrenamiento: al ser "incorrect-only", permite aislar el efecto de entrenar solo con trayectorias fallidas frente a mezclas con respuestas correctas, usando el archivo de rollouts publico como referencia.
- Evaluacion de metodos de seleccion por recompensa: sirve para estudiar como la seleccion de respuestas basada en recompensas (sin usarlas en la perdida) afecta al comportamiento final del modelo.
- Benchmarking de razonamiento matematico en modelos pequenos: con 1,7B parametros y resultados declarados en math500 y aime25, es util como punto de comparacion de tecnicas de post-entrenamiento en el rango de modelos pequenos.
- Reproducibilidad de pipelines verl/MaxRL: el checkpoint documenta la ruta local y la receta exacta, lo que facilita replicar el pipeline en otros entornos o con otros modelos base.
- Analisis de calibracion y errores: al derivar de respuestas incorrectas, puede emplearse para estudiar patrones de error y calibracion en tareas de matemticas, comparando su distribucion de fallos con la del modelo base.

## Benchmarks y rendimiento

Resultados declarados en la model card, con muestreo a temperatura 0,6 y top-p 0,95:

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 67,1% |
| math500 | pass@16 | 89,4% |
| aime25 | mean@64 | 5,7% |
| aime25 | pass@64 | 36,7% |

No se proporcionan resultados comparativos con otros modelos ni del modelo base en la informacion disponible, por lo que no es posible establecer la ganancia atribuible al replay.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, los 1,72B parametros ocupan aproximadamente 3,4 GB de pesos, mas overhead de activaciones y cache KV; en la practica, unos 5-6 GB en bf16 para contextos moderados.
- Cuantizacion: al no publicarse variantes GGUF/AWQ/GPTQ, seria necesario convertir los safetensors para usar cuantizacion de 8 o 4 bits, lo que reduciria el uso a unos 2-3 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 8 GB, RTX 4060 Ti, RTX 4070, RTX 4090) es suficiente en bf16 para contextos cortos; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: si, con holgura en modelos de 8 GB o superiores en bf16, y en 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM y llama.cpp tras conversion a GGUF, aunque esto ultimo no esta confirmado en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-incorrect-chrono-step400 | 1,72B | no disponible | Replay de RL sobre matematicas (checkpoint intermedio) | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible en esta ficha | Modelo base generalista | no disponible en esta ficha | Hugging Face (modelo base publico) |
| Alternativas de ~1,7B afinadas para matematicas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion significativa es contra su propio modelo base Qwen3-1.7B-Base; no se dispone de datos de benchmarks del base en la informacion proporcionada para cuantificar la diferencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (step 400), no un modelo final; su calidad no debe asumirse representativa del proyecto completo.
- Entrenado exclusivamente con respuestas incorrectas del entorno Polaris-53K math: el sesgo hacia dominios matematicos es fuerte y su comportamiento fuera de matematicas es incierto.
- Riesgo elevado de alucinacion y de razonamientos erroneos en dominios no matematicos, dado el dataset de entrenamiento y el tamano del modelo.
- No se declara licencia: no hay autorizacion explicita para uso comercial; debe consultarse la licencia del modelo base Qwen3-1.7B-Base, que tampoco se detalla aqui.
- Idiomas no declarados: no se garantiza un rendimiento multilingue solido.
- Longitud de contexto no confirmada en esta ficha; los rollouts de entrenamiento se limitaron a 4.096 tokens de respuesta.
- Sin soporte documentado de tool calling ni de agentes.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Fecha de creacion registrada en 2026-12-06, posterior a la mayoria de referencias actuales; verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-incorrect-chrono-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Archivo de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Perfil del autor: https://huggingface.co/replayRL
