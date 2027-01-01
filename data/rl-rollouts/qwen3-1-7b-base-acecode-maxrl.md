# rl-rollouts/Qwen3-1.7B-Base-AceCode-MaxRL

## Resumen

`rl-rollouts/Qwen3-1.7B-Base-AceCode-MaxRL` es el checkpoint final (paso 900) de un entrenamiento de aprendizaje por refuerzo en línea aplicado sobre el modelo base `Qwen/Qwen3-1.7B-Base`. Lo publica la organizacion `rl-rollouts` como material reproducible del articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*, en el que se estudia el algoritmo MaxRL sobre el escenario Qwen3-1.7B-Base / AceCode-87K.

El modelo conserva la arquitectura transformer densa del base, con 1.720.574.976 parametros y pesos en formato safetensors (repositorio de 3,5 GB). Su interes no es tanto el rendimiento de producto como la trazabilidad cientifica: permite examinar la politica final de una ejecucion de RL concreta y cruzar sus pesos con el conjunto de rollouts publicado por separado.

Por su tamano, es un modelo apto para inferencia en GPU de consumo y para experimentos de post-entrenamiento con verl. La licencia Apache 2.0 del modelo base se mantiene. No obstante, la model card no documenta datos de contexto, idiomas, benchmarks ni hiperparametros del algoritmo, por lo que esas especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa del Qwen3 base (no se detalla configuracion interna en la informacion disponible) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B-Base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el resto depende de herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportacion `global_step_900/actor/huggingface` de verl) |

## Arquitectura y entrenamiento

El punto de partida es `Qwen/Qwen3-1.7B-Base`, un modelo de lenguaje causal de 1,7 mil millones de parametros publicado por Qwen con licencia Apache 2.0. Sobre el se ejecuta una politica de RL en linea con el algoritmo MaxRL, hasta el paso 900, que es el ultimo reportado en el articulo. El checkpoint publicado es la exportacion directa a Hugging Face del actor de verl correspondiente a ese paso.

La model card no detalla los datos de entrenamiento del RL (tamano del prompt set, composicion de AceCode-87K, numero de rollouts por prompt, recompensa utilizada) ni si hubo fases previas de SFT, DPO o RLHF en el base. Tampoco se describen innovaciones tecnicas adicionales del procedimiento. La pieza de reproducibilidad asociada es el dataset de rollouts `rl-rollouts/Qwen3-1.7B-Base-AceCode-MaxRL-rollouts`, que permite estudiar el comportamiento de la politica durante el entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en inglés y en los idiomas que el modelo base soporte; la model card no enumera idiomas.
- Razonamiento y generacion de codigo en el dominio de los prompts de entrenamiento (AceCode-87K), presumiblemente tareas de codigo, aunque no se detalla el conjunto.
- Uso con `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer`, segun el ejemplo de la model card.
- Capacidades de tool calling, uso de agentes, razonamiento multi-paso o modo de pensamiento: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Estudios de reproducibilidad de RL: el checkpoint permite reproducir la politica final del paso 900 del articulo y comparar sus salidas con los rollouts publicados en el dataset asociado.
- Investigacion sobre MaxRL: sirve como punto de comparacion frente a otras politicas del mismo base entrenadas con PPO, GRPO u otros algoritmos en el mismo entorno AceCode-87K.
- Analisis de colapso o diversidad de rollouts: con 1,7B de parametros y pesos safetensors es facil de cargar para medir entropia de salida, tasa de respuestas duplicadas y deriva respecto al base.
- Experimentos de post-entrenamiento academicos: al ser un modelo pequeno, cabe en una GPU de consumo y permite iterar rapidamente sobre variantes del algoritmo sin gran infraestructura.
- Generacion de codigo en entornos de prototipado: pese a no haber benchmarks, el ajuste sobre 87K ejemplos de codigo puede aportar ganancias en tareas cercanas a ese dominio; requiere validacion propia antes de uso productivo.
- Evaluacion de tecnicas de inferencia (decodificacion especulativa, cuantizacion): el tamano permite ejecutar pruebas comparativas con llama.cpp o vLLM para estudiar el efecto de la cuantizacion en un modelo post-entrenado con RL.
- Servido ligero en entornos con GPU de 8-16 GB para demos o pipelines internos, siempre que se acepte la ausencia de datos de rendimiento publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el paso 900 es el ultimo reportado en el articulo; no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de codigo en AceCode.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: unos 3,4-4 GB solo para pesos, mas cache KV; en la practica entre 5 y 8 GB segun longitud de contexto.
- VRAM en cuantizacion 8 bits: aproximadamente 2 GB de pesos; en 4 bits, alrededor de 1,2 GB, aunque no se publican cuantizaciones GGUF oficiales.
- GPU recomendadas para produccion: A10, L4, A100 o H100 si se necesita lots de peticiones en paralelo; para pruebas, cualquier RTX con 8 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB (RTX 3060 Ti/4060 Ti en adelante) para contexto moderado en bf16, y en tarjetas de 6 GB con cuantizacion.
- Opciones de despliegue: `transformers` (segun la model card), vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF, y entrenamiento/servido RL con verl.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rl-rollouts/Qwen3-1.7B-Base-AceCode-MaxRL | 1.720.574.976 | no disponible | Base Qwen3-1.7B tras RL con MaxRL (paso 900) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-1.7B-Base | 1.720.574.976 aprox. | no disponible en esta ficha | Modelo base sin RL | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen3-1.7B (instruct) | 1.720.574.976 aprox. | no disponible en esta ficha | Base con post-entrenamiento instructivo | Apache 2.0 | Hugging Face |
| Otras politicas RL sobre Qwen3-1.7B-Base (p. ej. en la misma familia rl-rollouts) | 1,7B aprox. | no disponible | RL con otros algoritmos o configuraciones | Apache 2.0 | Hugging Face, segun cada publicacion |

La diferencia principal frente al base y al instruct es el procedimiento de RL MaxRL en el entorno AceCode-87K; no hay datos de rendimiento que permitan cuantificar la mejora.

## Limitaciones y advertencias

- Ausencia total de evaluaciones publicadas: no se puede asumir que el modelo supere al base o al instruct sin medirlo.
- Sesgos: siguen los del modelo base Qwen3-1.7B-Base; no se documentan analisis especificos de sesgo.
- Riesgo de alucinacion: es propio de un modelo causal de 1,7B sin datos de calibracion ni evaluaciones de veracidad.
- Contexto e idiomas no especificados en la model card; no se debe asumir una ventana concreta.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del base Qwen3-1.7B-Base y las del articulo asociado.
- El checkpoint es el paso 900 de una ejecucion de investigacion; la ausencia de hiperparametros de RL publicados dificulta su reproducibilidad exacta.
- Es un modelo base ajustado con RL sobre un dominio concreto (AceCode-87K); su comportamiento fuera de ese dominio es incierto.
- No dispone de cuantizaciones oficiales en GGUF; cualquier cuantizacion requerira conversiones externas no verificadas por el autor.

## Enlaces

- Modelo: https://huggingface.co/rl-rollouts/Qwen3-1.7B-Base-AceCode-MaxRL
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de rollouts: https://huggingface.co/datasets/rl-rollouts/Qwen3-1.7B-Base-AceCode-MaxRL-rollouts
- Articulo de referencia: *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (autores TBD, arXiv ID pendiente de asignar segun la model card)
