# replayRL/qwen3-1.7b-rlve-replay-lastbatch-x100

## Resumen

qwen3-1.7b-rlve-replay-lastbatch-x100 es un checkpoint de investigacion publicado por replayRL, un proyecto centrado en estudiar el replay de rollouts (rollout replay) en el contexto del aprendizaje por refuerzo. El modelo parte de Qwen3-1.7B-Base, el modelo base de 1.720 millones de parametros de la familia Qwen3, y se obtiene mediante entrenamiento por maxima verosimilitud sobre los rollouts archivados de una ejecucion online previa, sin interaccion con el entorno ni terminos de recompensa en la funcion de perdida. En concreto, replica 100 veces el lote de rollout del paso 100 de una ejecucion online y lo entrena con un learning rate de 1e-6, con el objetivo de comprobar si la trayectoria completa de la ejecucion online es realmente necesaria para obtener mejoras.

El modelo no es un modelo de produccion ni un lanzamiento oficial de Alibaba; es un artefacto experimental de un repositorio de investigacion con cero descargas y cero likes en el momento de redactar esta ficha. Su interes es metodologico: permite aislar el efecto del replay frente al aprendizaje online con recompensas, un tema relevante en la literatura reciente de RL para modelos de lenguaje. La arquitectura subyacente es la de Qwen3-1.7B-Base, un transformer denso con ventana de contexto nativa de 32.768 tokens (ampliable), y el checkpoint se distribuye en formato safetensors con un tamano de repositorio de 6,9 GB.

Dado que la model card es muy escueta y no incluye informacion sobre licencia, idiomas ni detalles de arquitectura mas alla del modelo base, esta ficha se apoya en lo que se conoce publicamente de Qwen3-1.7B-Base y en los datos explicitos del autor, marcando como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen3-1.7B soporta 32.768 tokens nativos |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, es cuantizable con herramientas estandar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,9 GB |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Tipo de checkpoint | Replay de rollouts (maxima verosimilitud, sin recompensas en la perdida) |
| Learning rate de replay | 1e-6 |
| Repeticiones del lote | 100 |
| Optimizador | AdamW, weight decay 0.01, gradient clip 1.0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B-Base, un transformer denso de 1.720 millones de parametros con atencion por cabezas y las innovaciones propias de la familia Qwen3 (entre ellas, la alternancia de modos de razonamiento en los modelos instruct, aunque el base no incorpora el modo thinking de forma explicita). La model card no detalla la composicion del dataset de preentrenamiento del modelo base, por lo que no se puede aportar el numero de tokens ni la mezcla de datos.

El entrenamiento especifico de este checkpoint es un replay por maxima verosimilitud (token-mean NLL) sobre los rollouts archivados de la ejecucion online "Online MaxRL" realizada con verl. La receta online original uso Qwen3-1.7B-Base, 256 prompts x 16 rollouts por paso, learning rate 1e-6, gradient clip 0.3, sin termino KL, temperatura de muestreo 1.0 y un limite de respuesta de 4.096 tokens. El entorno RLVE contiene aproximadamente 53.000 problemas verificables generados proceduralmente. Para este checkpoint concreto se toma unicamente el lote de rollout del paso 100 y se replica 100 veces, con un update por cada paso archivado, AdamW con weight decay 0.01 y gradient clip 1.0. Las recompensas se usan solo para seleccionar que respuestas se replican, no como senal de perdida. El autor plantea explicitamente la pregunta de investigacion: comprobar si la trayectoria de la ejecucion online es necesaria. El archivo de rollouts esta disponible en el dataset replayRL/rollouts-qwen3-1.7b-rlve-maxrl.

## Capacidades

- Generacion de texto conversacional y de respuesta a instrucciones, heredada del modelo base.
- Razonamiento matematico y resolucion de problemas verificables, dado que el entorno RLVE se compone de problemas con respuesta comprobable.
- Generacion de codigo y respuesta a preguntas de tipo STEM, capacidades tipicas de Qwen3-1.7B-Base.
- Soporte de tool calling y function calling: no confirmado en la model card; el modelo base Qwen3 lo soporta en sus variantes instruct, pero este checkpoint no lo documenta.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Capacidades multilingues: no disponibles; el modelo base Qwen3 es multilingue, pero este checkpoint no especifica idiomas.
- Modo thinking con etiquetas think: no documentado para este checkpoint (el base no lo incorpora de forma nativa).

## Casos de uso

- Investigacion en RL para LLM: el checkpoint sirve como control experimental para medir cuanto del rendimiento de una ejecucion online se puede recuperar solo con replay de rollouts, sin interaccion con el entorno ni recompensas en la perdida.
- Reproducibilidad de experimentos: al estar el archivo de rollouts publicado en un dataset aparte, permite replicar el entrenamiento y comparar recetas de replay con distintas tasas de repeticion y learning rates.
- Estudio de estabilidad del entrenamiento: con 100 repeticiones del mismo lote y learning rate bajo, es util para analizar sobreajuste a un lote concreto y deriva de la distribucion de salida.
- Evaluacion de tecnicas de RL sin entorno: sirve para comparar replay por maxima verosimilitud frente a metodos online en tareas de matematicas verificables (math500, rlve_test).
- Generacion de respuestas matematicas de un solo paso: con 1.720 millones de parametros y contexto de 32.768 tokens del base, puede usarse en pipelines de generacion de soluciones a problemas de matematicas cuando no se requiere la maxima calidad.
- Prototipado en entornos con recursos limitados: al ser un modelo pequeno, se puede desplegar en una sola GPU consumer para experimentos de investigacion y validacion de hipotesis antes de escalar a modelos mayores.
- Analisis de sesgos inducidos por replay: permite estudiar como la replicacion de un unico lote afecta a la diversidad de las respuestas y a la calibracion del modelo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| rlve_test | mean@8 | 17,5 % |
| rlve_test | pass@4 | 34,2 % |
| math500 | mean@16 | 65,9 % |
| math500 | pass@16 | 89,4 % |

Muestreo: temperatura 0,6, top-p 0,95. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 5-6 GB con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de investigacion con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB en cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| replayRL/qwen3-1.7b-rlve-replay-lastbatch-x100 | 1.720 M | no disponible (base: 32.768) | no disponible | safetensors | Checkpoint de investigacion, replay de rollouts |
| Qwen/Qwen3-1.7B-Base | 1.720 M | 32.768 | Apache 2.0 (segun el modelo base) | safetensors | Modelo base original, sin ajuste de RL |
| Qwen/Qwen3-1.7B | 1.720 M | 32.768 | Apache 2.0 (segun el modelo base) | safetensors | Variante instruct con modo thinking |
| Modelos de ~1-2B de otras familias (p. ej. Llama 3.2 1B, Gemma 3 1B) | 1.000-2.000 M | variable | licencias propias | safetensors, GGUF | Alternativas de mismo orden de magnitud |

La comparativa con modelos de otras familias es orientativa: no se dispone de resultados de benchmarks comparables en la informacion proporcionada, por lo que no se pueden establecer comparaciones de rendimiento fiables.

## Limitaciones y advertencias

- Modelo de investigacion sin validacion externa: cero descargas y cero likes en el momento de la ficha, sin revision por pares ni uso documentado en produccion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen3-1.7B-Base y del repositorio replayRL antes de cualquier uso.
- Riesgo de sobreajuste al lote replicado: al entrenar 100 veces el mismo lote del paso 100, la distribucion de salida puede colapsar hacia las respuestas archivadas, reduciendo diversidad y aumentando el riesgo de alucinacion fuera de ese dominio.
- Entrenamiento sin recompensas en la perdida: las recompensas solo seleccionan respuestas, por lo que el modelo no esta optimizado directamente para maximizar la recompensa; su rendimiento en tareas fuera del entorno RLVE no esta garantizado.
- Idiomas no especificados: no se puede confirmar el soporte multilingue ni el comportamiento en castellano.
- Capacidades de tool calling, agentes y modo thinking no documentadas: no asumir su disponibilidad en produccion.
- Contexto efectivo no verificado: aunque el base soporta 32.768 tokens, el entrenamiento con respuestas de hasta 4.096 tokens puede limitar el rendimiento en contextos largos.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo, toxicidad ni seguridad para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-rlve-replay-lastbatch-x100
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-rlve-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio verl (framework de RL usado en la receta online): https://github.com/volcengine/verl
