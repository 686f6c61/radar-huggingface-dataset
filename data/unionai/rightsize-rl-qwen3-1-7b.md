# unionai/rightsize-rl-qwen3-1.7b

## Resumen

RightSize rl-pointer es un adaptador LoRA de tipo pointer network construido sobre el torso de Qwen3-1.7B, desarrollado por Union.ai para una tarea muy concreta: decidir las peticiones de recursos (memoria, CPU y GPU) de un pod de Kubernetes a partir del codigo de la tarea, su pod spec, sus entradas y el historial de ejecuciones anteriores. No es un modelo de proposito general, sino un cabezal de decision especializado que sustituye la generacion de texto libre por un mecanismo de puntuacion de candidatos escrito en el propio contexto.

El modelo parte del checkpoint Qwen/Qwen3-1.7B al que se le elimina la cabeza de lenguaje y se le anade un adaptador LoRA (rango 16, alpha 32, en todas las proyecciones) junto con cabezas pointer independientes para cada eje de decision. Cada cabeza compara el estado oculto del ultimo token del prompt con el de cada opcion candidata, de modo que el modelo puntua las alternativas disponibles en lugar de generarlas. Se ha entrenado adicionalmente con GRPO (group-relative policy optimization) contra el simulador de costes del benchmark RightSize Bench, muestreando grupos de 16 peticiones conjuntas en un solo forward pass.

Es relevante porque aborda un problema de infraestructura con impacto economico directo (sobreaprovisionamiento de recursos en clusters), y lo hace con un modelo pequeno de 1.700 millones de parametros que cabe en hardware modesto. La propia model card advierte que la variante RL no supera al modelo de decision supervisado en coste esperado (metrica joint-emp) y que se publica principalmente para reproducir los numeros de RL del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-1.7B) sin cabeza de lenguaje, con adaptador LoRA y cabezas pointer por eje |
| Parametros totales | 1.700 millones (modelo base); el adaptador LoRA es un subconjunto adicional sobre el torso |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.072 tokens (prompts mas largos se truncan por la izquierda) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, tamano del repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo reutiliza el torso de Qwen3-1.7B (transformer decoder) con la cabeza de lenguaje eliminada. Sobre el se monta un adaptador LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones. La innovacion principal es la sustitucion de la decodificacion generativa por un pointer network: el prompt termina con las opciones disponibles para cada eje (memoria, CPU, GPU), y para cada eje una cabeza pointer compara el estado oculto del ultimo token del prompt con el estado oculto del ultimo token de cada opcion. Esa comparacion pasa por LayerNorm y proyecciones query/key de 2.048 a 256 dimensiones, produciendo una puntuacion sobre los candidatos presentes en el contexto. Las temperaturas de calibracion por eje, ajustadas sobre el split de validacion, son 5,00 para memoria, 5,00 para CPU y 5,00 para GPU.

El entrenamiento combina una fase supervisada (el modelo de decision de referencia del paper) con un refinamiento mediante GRPO contra el simulador de costes de RightSize Bench (release k8s-3). En cada forward pass se muestrea un grupo de 16 peticiones conjuntas. El repositorio `main` corresponde a la semilla 1; las ramas `seed-2` y `seed-3` contienen los otros dos entrenamientos, y `k8s3-fold-0` a `k8s3-fold-2` los modelos de los folds de k8s-3. Los datos de entrenamiento provienen del dataset unionai/rightsize-bench; no se detalla en la informacion disponible el numero exacto de tokens ni la composicion completa del dataset.

## Capacidades

- Clasificacion/decision tabular: elige una peticion de memoria, una de CPU y una de GPU (o ninguna) para un pod, en un solo forward pass.
- Puntuacion de candidatos mediante pointer network: no genera texto libre, sino que puntua las opciones escritas en el contexto.
- Aprovechamiento de contexto operativo: lee codigo de la tarea, pod spec, entradas e historial de ejecuciones previas.
- Decision conjunta multi-eje: produce las tres dimensiones de recursos de forma coordinada en la misma pasada.
- Salida calibrada por eje mediante temperaturas ajustadas en validacion.
- Soporte de tool calling / function calling: no disponible (no es un modelo conversacional ni de agentes).
- Capacidades multilingues: solo ingles.
- Capacidades especiales: muestreo de grupos de 16 peticiones para estimacion de coste esperado; variantes por semilla y por fold para evaluacion de robustez.

## Casos de uso

- Ajuste automatico de resource requests en Kubernetes: el modelo recibe el pod spec y el codigo de la tarea y propone memoria, CPU y GPU, reduciendo el sobreaprovisionamiento que infla el coste del cluster.
- Planificacion de capacidad en plataformas de orquestacion de workflows (tipo Flyte): dado el historial de ejecuciones previas y las entradas de la tarea, estima los recursos necesarios antes del despliegue.
- Politica de admision en clusters multiusuario: integrado como servicio de decision, valida o corrige las peticiones de recursos que envian los equipos antes de que lleguen al scheduler.
- Optimizacion de coste en pipelines de datos por lotes: para jobs recurrentes, el modelo usa el historial para ajustar peticiones y evitar reservas sobredimensionadas.
- Evaluacion de configuraciones alternativas: gracias al muestreo de grupos de 16 peticiones conjuntas, permite estimar el coste esperado de distintas asignaciones y comparar escenarios.
- Investigacion sobre RL aplicado a decision de recursos: las ramas por semilla y por fold permiten reproducir los numeros del paper y estudiar la varianza del entrenamiento con GRPO.
- Deteccion de configuraciones anomalas: al puntuar candidatos frente a un historial, puede senalar peticiones muy alejadas de lo observado en ejecuciones comparables.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (metrica: regret medio, menor es mejor; `verified: false`). Dataset unionai/rightsize-bench, configuraciones `flyte_tasks` y `jobs`, splits `test` y `unseen`.

| Variante | Config | Split | Mean regret |
|---|---|---|---|
| rl-pointer | flyte_tasks | test | 19,26 |
| rl-pointer | jobs | test | 19,65 |
| rl-pointer | flyte_tasks | unseen | 44,64 |
| rl-pointer | jobs | unseen | 43,58 |
| rl-pointer-argmax | flyte_tasks | test | 13,57 |
| rl-pointer-argmax | jobs | test | 13,51 |
| rl-pointer-argmax | flyte_tasks | unseen | 50,68 |
| rl-pointer-argmax | jobs | unseen | 50,94 |
| rl-pointer\|joint-emp | flyte_tasks | test | 10,76 |
| rl-pointer\|joint-emp | jobs | test | 12,25 |
| rl-pointer\|joint-emp | flyte_tasks | unseen | 32,40 |
| rl-pointer\|joint-emp | jobs | unseen | 32,39 |

La lectura por coste esperado (joint-emp) es la mejor en todos los splits, seguida de argmax en test; en el split `unseen` el argmax empeora notablemente (50,68 y 50,94). La model card indica que el modelo supervisado de decision iguala o mejora a esta variante RL en coste esperado.

## Requisitos de hardware

- VRAM estimada para inferencia: el torso de 1.700 millones de parametros en FP16 requiere aproximadamente 3,4 GB solo para pesos; con overhead de activaciones y el adaptador, un entorno practico ronda los 5-8 GB en FP16.
- En cuantizacion de 8 bits, alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 3070, 4060, 4070) es suficiente en FP16; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, con holgura en modelos de 8 GB o superiores.
- Opciones de despliegue: el modelo se carga via PEFT y un script propio (`rightsize_pointer.py`) descargado del repo; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo estas herramientas no encajan de forma directa.
- Latencia y throughput: no disponible. Al resolver la decision en un unico forward pass con contexto de hasta 3.072 tokens, la latencia esperada es baja, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada. La comparacion natural es con el modelo de decision supervisado del mismo paper (referenciado como base de la variante RL) y con las demas variantes publicadas en este repositorio (ramas por semilla y por fold), pero no se aportan sus especificaciones completas.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| rightsize-rl-qwen3-1.7b | 1.700 M (base) + LoRA | 3.072 tokens | Pointer network sobre Qwen3 + GRPO | Apache 2.0 |
| Modelo de decision supervisado (paper) | no disponible | no disponible | Supervisado | no disponible |
| Qwen3-1.7B base | 1.700 M | no disponible en esta ficha | LLM generativo | Apache 2.0 |

## Limitaciones y advertencias

- La propia model card indica que esta variante RL no se recomienda sobre el modelo de decision supervisado: leido por coste esperado, el supervisado iguala o mejora el rendimiento.
- Degradacion clara en el split `unseen`: el regret sube de aproximadamente 19 a 44 en la lectura por muestreo y de 13 a 50 en argmax, lo que sugiere poca generalizacion a configuraciones no vistas.
- El modelo solo maneja ingles y esta especializado en un unico dominio (dimensionado de recursos en Kubernetes); no es util para tareas generales de texto.
- No es un modelo conversacional ni soporta tool calling ni razonamiento multi-paso; su salida es una puntuacion sobre opciones predefinidas en el contexto.
- Riesgo de alucinacion no aplicable en el sentido habitual (no genera texto libre), pero si riesgo de decisiones erroneas cuando el prompt se aleja de la distribucion de entrenamiento.
- Los prompts de mas de 3.072 tokens se truncan por la izquierda, lo que puede eliminar informacion relevante en tareas con codigo o historial muy largos.
- Los resultados de benchmarks estan declarados por el autor y no verificados (`verified: false`); conviene tratarlos con cautela.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende del checkpoint base Qwen3-1.7B, cuya licencia debe respetarse igualmente.
- El despliegue requiere cargar un script Python propio del repositorio, lo que anade superficie de mantenimiento y revision de codigo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionai/rightsize-rl-qwen3-1.7b
- Dataset RightSize Bench: https://huggingface.co/datasets/unionai/rightsize-bench
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del autor en Hugging Face: https://huggingface.co/unionai
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
