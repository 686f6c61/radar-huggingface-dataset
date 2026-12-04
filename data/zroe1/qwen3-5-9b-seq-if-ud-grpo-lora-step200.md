# zroe1/qwen3.5-9b-seq-if-ud-grpo-lora-step200

## Resumen

El modelo `zroe1/qwen3.5-9b-seq-if-ud-grpo-lora-step200` es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario zroe1 y publicado bajo licencia Apache 2.0. No se trata de un modelo completo, sino de un checkpoint intermedio (paso 200 de 300) de un entrenamiento con GRPO (Group Relative Policy Optimization) orientado a mejorar el seguimiento de instrucciones y el rendimiento en matematicas, codigo, conocimiento y contexto largo.

El entrenamiento se estructura en dos fases: los primeros 100 pasos se centran exclusivamente en instruction following usando filas de tipo IFEval filtradas de Dolci-Instruct-RL, y los pasos 101 a 200 (donde se situa este checkpoint) se dedican a UltraData-RL, que cubre matematicas, codigo, conocimiento y contexto largo. El adaptador se inicializa en caliente desde el adaptador del paso 100 con un optimizador nuevo.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de refuerzo ligero (0,1 GB, rango LoRA 16) que puede superponerse a Qwen3.5-9B sin duplicar los pesos del modelo base; por otro, expone resultados held-out que muestran la evolucion del reward a lo largo del entrenamiento. Es un artefacto de investigacion, no un modelo listo para produccion, dado que es un checkpoint intermedio y que el autor no publica especificaciones completas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-9B; entrenado con GRPO |
| Parametros totales | No disponible para el adaptador (repo de 0,1 GB); el modelo base Qwen3.5-9B tiene 9B nominales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso hasta 16.384 tokens de completion) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32, sin dropout, sobre las proyecciones q/k/v/o y gate/up/down del transformer Qwen3.5-9B. El entrenamiento usa GRPO con la variante de perdida Dr. GRPO: la ventaja se calcula como recompensa menos la media del grupo (sin normalizacion por desviacion estandar), cada token pesa lo mismo y la perdida se divide por una constante fija. No se aplica penalizacion KL. La tasa de aprendizaje es constante a 2e-5, con 16 prompts y 8 muestras por paso, temperatura 1.0 y hasta 16.384 tokens de completion. El modo thinking esta desactivado (`enable_thinking=False`) tanto en entrenamiento como en evaluacion. El framework empleado es prime-rl.

El entrenamiento se divide en dos fases. En los pasos 1 a 100 se usan filas de tipo IFEval de Dolci-Instruct-RL, filtradas para eliminar tipos de restriccion que el modelo base casi nunca satisfacia y filas con tasa de aprobacion Dolci igual a 0 (se conservaron 22.613 de 37.368 y se muestrearon 12.000). En los pasos 101 a 200 se entrena solo con UltraData-RL (matematicas, codigo, conocimiento y contexto largo), partiendo del adaptador del paso 100 con optimizador nuevo. Las recompensas provienen de verificadores de estilo IFEval para instruction following, math-verify para matematicas, tests stdin/stdout para codigo y un juez LLM de equivalencia para conocimiento y contexto largo.

## Capacidades

- Seguimiento de instrucciones con restricciones verificables (estilo IFEval): formato, longitud, inclusion/exclusion de palabras, etc.
- Razonamiento matematico verificado mediante math-verify.
- Generacion de codigo evaluada con tests de entrada/salida estandar.
- Conocimiento factual y tareas de contexto largo evaluadas con un juez LLM de equivalencia.
- Entrenamiento con modo thinking desactivado; el adaptador esta optimizado para respuestas directas sin cadena de razonamiento explicita.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible (el modelo base descrito es de texto).

## Casos de uso

- Evaluacion de investigacion en RLHF/GRPO: el adaptador sirve como referencia reproducible de un pipeline de dos fases (instruction following y luego math/code/knowledge) sobre Qwen3.5-9B, util para comparar variantes de perdida y recompensas.
- Generacion de respuestas con formato estricto: en pipelines que exigen salidas con restricciones verificables (longitud, palabras prohibidas, estructura), el adaptador mejora el reward IFEval de 0,430 a 0,578 respecto al base.
- Tareas de matematicas con verificacion automatica: integrable en entornos donde la respuesta se valida con math-verify, por ejemplo generacion de problemas resueltos o correccion automatica.
- Generacion de codigo con tests: el adaptador puede emplearse en pipelines que ejecutan tests stdin/stdout para filtrar soluciones, ya que fue entrenado con esa senal de recompensa.
- Respuestas de conocimiento y contexto largo con juez LLM: adecuado para prototipos de QA documental donde la evaluacion se hace por equivalencia semantica y no por coincidencia exacta.
- Servicio de inferencia con LoRA dinamico en vLLM: al ser un adaptador de 0,1 GB, se puede cargar junto al base mediante `--enable-lora` y servir multiples adaptadores sobre una sola instancia, reduciendo coste de VRAM frente a modelos completos.
- Ablacion de modo thinking: util para estudiar el comportamiento del modelo con `enable_thinking=False` en tareas de instruction following, ya que el autor entreno y evaluo exclusivamente en ese regimen.

## Benchmarks y rendimiento

Resultados held-out publicados por el autor: 200 prompts por conjunto, 4 muestras cada uno, temperatura 1.0, thinking off. Metrica: recompensa media con error estandar de ±1 SE entre prompts.

| Paso | Dolci IF held-out | UltraData held-out |
|---|---|---|
| 0 (modelo base) | 0,430 | 0,470 |
| 100 (fin de fase IF) | 0,585 ± 0,021 | 0,446 ± 0,028 |
| 150 | 0,572 ± 0,021 | 0,519 ± 0,030 |
| 200 (este checkpoint) | 0,578 ± 0,021 | 0,575 ± 0,030 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB en disco; la VRAM depende enteramente del modelo base Qwen3.5-9B.
- Para el base en bfloat16 se estiman del orden de 18 GB de pesos, mas overhead de activaciones y cache KV; se recomienda GPU con 24 GB o mas (RTX 4090, A100 40 GB, H100).
- En cuantizacion de 8 bits el base cabe en GPUs de 16 GB; en 4 bits, en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070), aunque la cuantizacion del base no esta documentada por el autor.
- Despliegue recomendado: vLLM con `--enable-lora --max-lora-rank 16` y `--lora-modules seq-step200=<ruta>`; tambien es posible cargar con PEFT y Transformers en bfloat16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zroe1/qwen3.5-9b-seq-if-ud-grpo-lora-step200 | Adaptador LoRA sobre 9B | No disponible | Apache 2.0 | Safetensors (PEFT) | Checkpoint intermedio (paso 200/300), thinking off |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible en la informacion | Safetensors | Punto de partida; reward IF 0,430 y UltraData 0,470 |
| Dolci-Instruct-RL (dataset) | No aplica | No aplica | No disponible | No aplica | Fuente de las filas IF usadas en la fase 1 |
| UltraData-RL (dataset) | No aplica | No aplica | No disponible | No aplica | Fuente de las filas de math/code/knowledge de la fase 2 |

No se dispone de comparativas con otros adaptadores GRPO de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 200 de 300), guardado mientras el entrenamiento seguia en ejecucion; no es una version final ni validada para produccion.
- El autor documenta un efecto secundario conocido: las respuestas a prompts de instruction following son mucho mas cortas que las del modelo base (aproximadamente 190 frente a 750 tokens en el conjunto IF held-out), lo que puede ser problematico si se esperan respuestas extensas.
- Entrenado y evaluado con thinking desactivado; el comportamiento con thinking activado no esta documentado y podria degradarse.
- El UltraData held-out bajó ligeramente en el paso 100 (0,446) respecto al base (0,470), lo que sugiere un posible olvido catastrofico parcial durante la fase de instruction following.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni rendimiento multilingue.
- La licencia Apache 2.0 se aplica al adaptador; conviene verificar la licencia del modelo base Qwen3.5-9B antes de uso comercial.
- Al ser un adaptador LoRA, requiere cargar el modelo base completo, por lo que los requisitos de hardware son los del base, no los del adaptador.
- El repositorio tiene muy pocas descargas (24) y ningun like, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/zroe1/qwen3.5-9b-seq-if-ud-grpo-lora-step200
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Framework de entrenamiento prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
