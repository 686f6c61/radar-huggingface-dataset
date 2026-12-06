# replayRL/qwen3-1.7b-polaris-replay-all-chrono-step500

## Resumen

qwen3-1.7b-polaris-replay-all-chrono-step500 es un checkpoint de investigacion publicado por el usuario replayRL, derivado del modelo base Qwen/Qwen3-1.7B-Base de Alibaba Qwen. No se trata de un modelo entrenado con refuerzo online, sino de un "replay checkpoint": reproduce mediante maxima verosimilitud (NLL por token) las respuestas archivadas de una ejecucion online previa de MaxRL sobre el entorno Polaris-53K de matematicas. El objetivo es servir de linea base reproducible para el estudio de tecnicas de rollout replay descrito en el paper arXiv 2611.33102.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B-Base (1.720.574.976 parametros, transformer denso), de modo que hereda su ventana de contexto y sus capacidades generales, pero el ajuste se ha realizado exclusivamente sobre 500 pasos de respuestas archivadas de problemas matematicos. El repositorio ocupa 6,9 GB en safetensors y se distribuye con la libreria transformers, con soporte declarado para text-generation-inference y endpoints compatibles.

Su relevancia es acotada y experimental: no es un modelo de produccion ni un asistente general, sino una pieza de investigacion para comparar el efecto del replay offline frente al entrenamiento con recompensas. Los resultados publicados se limitan a math500 y aime25, con un rendimiento notable en math500 (68,5% mean@16) y muy bajo en aime25 (4,4% mean@64).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), segun modelo base Qwen/Qwen3-1.7B-Base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-1.7B-Base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Entorno de entrenamiento | Polaris-53K math (53.257 prompts) |
| Tamano del repositorio | 6,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-1.7B-Base: un transformer denso de 1.720.574.976 parametros. El checkpoint no introduce cambios estructurales; el entrenamiento consiste en un replay de maxima verosimilitud sobre las respuestas archivadas de una ejecucion online de MaxRL (implementada con verl) partiendo del modelo base. La funcion de perdida es NLL con media por token, optimizador AdamW, weight decay 0,01, gradient clip 1,0 y learning rate 1e-6, con una actualizacion por cada paso archivado, hasta un total de 500 actualizaciones. Las respuestas se reproducen en orden de generacion (chrono).

El archivo de rollouts procede de la receta online: 256 prompts por paso con 16 rollouts cada uno, learning rate 1e-6, gradient clip 0,3, sin termino KL, temperatura de muestreo 1,0 y limite de respuesta de 4.096 tokens. Un detalle tecnico importante es que las recompensas no entran en la perdida: se usan unicamente para seleccionar que respuestas se reproducen. El checkpoint, por tanto, no interactua con el entorno durante el entrenamiento y no optimiza directamente la recompensa, lo que lo convierte en una linea base de replay puro frente al entrenamiento por refuerzo.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-1.7B-Base.
- Razonamiento matematico, reforzado por el ajuste sobre el entorno Polaris-53K de problemas matematicos.
- Generacion de cadenas de razonamiento largas, con respuestas de hasta 4.096 tokens en la receta de origen.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; depende de lo que herede del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking con etiquetas think: no confirmado en la informacion proporcionada.
- Vision y audio: no soportados segun la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint sirve para replicar la linea base de replay del paper arXiv 2611.33102 y comparar el efecto de reproducir rollouts archivados frente a entrenar con recompensas online. Es su proposito principal y el unico documentado por el autor.
- Investigacion sobre tecnicas de replay: permite estudiar como la seleccion de respuestas por recompensa, sin usar la recompensa en la perdida, afecta a la calidad del modelo resultante en tareas de matematicas.
- Evaluacion comparativa de checkpoints intermedios: al ser el paso 500 de una secuencia, facilita analisis de curvas de aprendizaje frente a otros pasos del mismo proyecto.
- Generacion de soluciones matematicas paso a paso: el ajuste sobre Polaris-53K lo hace util para experimentar con razonamiento aritmetico y algebraico en entornos controlados de investigacion.
- Pruebas de pipelines de inferencia: al ser compatible con text-generation-inference y endpoints, sirve para validar despliegues de modelos de 1,7B en infraestructura propia antes de pasar a modelos mayores.
- Estudio de alucinacion y calibracion en modelos pequenos ajustados con datos sinteticos de RL, comparando sus respuestas con las del modelo base.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 68,5% |
| math500 | pass@16 | 90,0% |
| aime25 | mean@64 | 4,4% |
| aime25 | pass@64 | 36,7% |

Muestreo empleado en la evaluacion: temperatura 0,6 y top-p 0,95. No se han publicado en la informacion disponible resultados para MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 3,5 GB solo para pesos, mas memoria para el contexto y el runtime (aproximadamente 5-6 GB en total con contexto moderado).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB, aunque estas cuantizaciones no se distribuyen en el repositorio y habria que generarlas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) para fp16; A100 o H100 no son necesarias para este tamano, aunque aceleran el throughput en lotes grandes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, text-generation-inference (declarado en los tags), endpoints compatibles; llama.cpp, Ollama y vLLM requeririan conversion o verificacion adicional, no confirmada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-all-chrono-step500 | 1,72B | no disponible | math500 mean@16 68,5%; aime25 mean@64 4,4% | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible | no disponible | no disponible | Hugging Face (modelo base publico) |
| Qwen3-1.7B (instruct) | 1,72B | no disponible | no disponible | no disponible | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; solo se dispone de los resultados del checkpoint frente a si mismo en dos benchmarks.

## Limitaciones y advertencias

- Es un checkpoint de investigacion sin publicacion de licencia; el uso comercial no esta garantizado y debe consultarse con el autor.
- El ajuste se limita a matematicas (Polaris-53K); el rendimiento en otras tareas puede degradarse respecto al modelo base.
- El rendimiento en aime25 es muy bajo (4,4% mean@64), lo que indica poca generalizacion a problemas de competicion mas dificiles.
- Riesgo de alucinacion y de razonamientos plausibles pero incorrectos, especialmente fuera del dominio matematico entrenado.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- No se especifica la longitud de contexto efectiva tras el ajuste; las respuestas de entrenamiento se limitaron a 4.096 tokens.
- Sin datos de sesgos conocidos ni de evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.
- No debe usarse como asistente de produccion sin evaluacion previa en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-all-chrono-step500
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Paper de referencia: arXiv 2611.33102 (segun la model card)
