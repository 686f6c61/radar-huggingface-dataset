# sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW

## Resumen

Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW es un fine-tune en japones para roleplay del modelo Qwen4-35B-A3B-Heretic-NoRefusal, publicado por el usuario sss22213. La cadena de derivacion parte del modelo oficial Qwen/Qwen4-35B-A3B (Apache-2.0), al que se le eliminaron los rechazos mediante la tecnica de ablacion de rango arbitrario de Heretic, y sobre esa base se aplico un LoRA entrenado con 19.917 conversaciones sinteticas de roleplay en japones.

El modelo es un transformer de mezcla de expertos (MoE) con capacidad de vision-lenguaje y modo de razonamiento (etiquetas think), heredada del Qwen4-35B-A3B original. La particularidad del fine-tune es que el ultimo turno del asistente de cada conversacion fue regenerado por el propio modelo base para incluir su razonamiento, de modo que el modelo aprende a razonar antes de responder en japones. El LoRA se fusiono a fuerza completa en los pesos bf16, por lo que el resultado es un modelo completo que se carga igual que Qwen4-35B-A3B.

Es relevante porque demuestra un flujo de trabajo reproducible de fine-tuning de roleplay sobre un modelo abliterado, con datos sinteticos y hardware de consumo (una RTX 5090 de 32 GB), y porque el modelo esta explicitamente disenado para no rechazar peticiones y para generar contenido sexualmente explicito, lo que lo etiqueta como not-for-all-audiences.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atencion hibrida: 10 capas de atencion completa y 30 capas de atencion lineal; vision-lenguaje; modo de razonamiento (etiquetas think) |
| Parametros totales | 35B (segun la nomenclatura del modelo base Qwen4-35B-A3B; no verificado en el repo) |
| Parametros activos | 3B (segun la nomenclatura del modelo base; no verificado en el repo) |
| Longitud de contexto | 16.384 tokens (longitud maxima usada en el entrenamiento del LoRA; la del modelo base no se indica en la informacion disponible) |
| Tipos de cuantizacion | El repo publica bf16 safetensors; la cuantizacion Q4_K_M se uso para generar datos con Ollama, pero no se distribuye en este repo |
| Idiomas soportados | Japones (ja), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en bf16, 33 shards, aproximadamente 114 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4-35B-A3B, un MoE de 35B de parametros totales y 3B activos segun su nomenclatura, con atencion hibrida: 10 capas de atencion completa y 30 capas de atencion lineal. Incluye un codificador de vision (pipeline image-text-to-text), una cabeza MTP (multi-token prediction) y un modo de razonamiento que genera etiquetas think antes de la respuesta. El paso previo de abliteracion se realizo con Heretic (Arbitrary-Rank Ablation, trial 451), que redujo los rechazos en 100 prompts daninos de JBB-Behaviors de 94/100 a 0/100, con una divergencia KL de 0.1071 respecto al modelo original en prompts inofensivos.

El fine-tune parte del dataset Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted (MIT), con 19.917 conversaciones sinteticas de roleplay en japones escritas por DeepSeek-V3-0324. Como el dataset original no contiene razonamiento, el autor regenero el ultimo turno del asistente de cada conversacion con el propio modelo base servido en Ollama (cuantizacion Q4_K_M, reasoning effort xhigh, temperatura 0,6, top-p 0,95, top-k 20, contexto de 16.384 tokens, hasta 5.120 tokens nuevos, semilla 3407, unas 13,5 horas). Tras un filtro de longitud (razonamiento entre 50 y 6.000 caracteres, respuesta de al menos 10 caracteres), 19.417 conversaciones conservaron el turno regenerado con razonamiento y 500 mantuvieron el original sin razonamiento. En los turnos regenerados, el razonamiento tiene una mediana de 469 caracteres (media 532) y la respuesta una mediana de 403 caracteres (media 430).

El LoRA se entreno con r = 16, alpha = 16, dropout 0 y 14.254.080 parametros entrenables, sobre las proyecciones q_proj, k_proj, v_proj y o_proj de las 10 capas de atencion completa y las proyecciones in_proj_qkv, in_proj_z y out_proj de las 30 capas de atencion lineal. No se entrenaron los expertos enrutados ni compartidos, los embeddings, el codificador de vision ni la cabeza MTP. Los pesos base se cargaron con los expertos enrutados en 4 bits (NF4) y las capas de atencion y expertos compartidos sin cuantizar a 4 bits. Se uso longitud maxima de 16.384 tokens sin packing, batch 1 con acumulacion de gradiente 8, AdamW de 8 bits con learning rate 1e-4, schedule coseno, 100 pasos de calentamiento, weight decay 0,01, 1,01 epocas (2.515 pasos), semilla 3407 y perdida solo en los turnos del asistente. Los turnos sin razonamiento excluyen del calculo de perdida el bloque think vacio que anade la plantilla de chat, para no entrenar al modelo a producirlo. El resultado fue una perdida media de entrenamiento de 1,231 en 2 horas y 45 minutos, con un pico de VRAM de 28,1 GB. El LoRA se fusiono en los pesos bf16 a fuerza completa (alpha/r = 1,0) reescribiendo solo los tensores afectados: 130 matrices de atencion en las 40 capas difieren del modelo base; el resto, incluidos expertos, codificador de vision y cabeza MTP, se copia del modelo base.

## Capacidades

- Generacion de texto conversacional en japones, ingles y chino, con enfasis en roleplay en japones.
- Modo de razonamiento: el modelo emite etiquetas think antes de la respuesta, entrenado para razonar en el ultimo turno de cada conversacion.
- Capacidades de vision-lenguaje heredadas del modelo base (pipeline image-text-to-text).
- Capacidades de mezcla de expertos con 3B de parametros activos, lo que reduce el coste de inferencia frente a un modelo denso de 35B.
- Capacidad de atencion lineal en 30 de las 40 capas, orientada a contextos largos.
- No rechaza peticiones (abliterado) y esta entrenado para generar contenido sexualmente explicito.
- No se indica en la informacion disponible si conserva soporte de tool calling, function calling o agentes multi-paso del modelo base.

## Casos de uso

- Roleplay conversacional en japones: el modelo esta entrenado especificamente con 19.917 conversaciones multi-turno con mensaje de sistema que define personajes y escenario, por lo que puede mantener personajes consistentes en dialogos largos de hasta 16.384 tokens.
- Generacion de ficcion interactiva y novelas visuales: el modo de razonamiento permite planificar el turno antes de responder, lo que ayuda a mantener coherencia narrativa en tramas complejas.
- Investigacion sobre abliteracion y seguridad: el modelo sirve como caso de estudio de como la ablacion de rango arbitrario de Heretic elimina los rechazos (de 94/100 a 0/100 en JBB-Behaviors) y como un fine-tune posterior puede cambiar el comportamiento sin medir de nuevo los rechazos.
- Fine-tuning de bajo coste en hardware de consumo: el flujo completo (LoRA con Unsloth y TRL, merge con Heretic WebUI, entrenamiento en una RTX 5090 de 32 GB con pico de 28,1 GB) es reproducible para experimentos de ajuste de modelos MoE grandes con expertos en 4 bits.
- Generacion de datos sinteticos de razonamiento: el metodo de regenerar el ultimo turno con el propio modelo base y filtrar por longitud del razonamiento es aplicable a otros datasets sin razonamiento.
- Evaluacion de modelos multilingues en contextos no censurados: util para estudiar el comportamiento de modelos abliterados en japones, ingles y chino sin la capa de rechazo del modelo original.
- Aplicaciones de vision-lenguaje: al conservar el codificador de vision del modelo base, puede procesarse imagen y texto conjuntamente, aunque el fine-tune no entreno el codificador.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al paso previo de abliteracion (Heretic-NoRefusal), medidos antes de este fine-tune:

| Metrica | Qwen4-35B-A3B | Heretic-NoRefusal (base de este modelo) | Este modelo |
|---|---|---|---|
| Rechazos en 100 prompts daninos (JBB-Behaviors, basado en palabras clave, sin razonamiento) | 94 / 100 | 0 / 100 | no medido |
| Divergencia KL respecto a Qwen4-35B-A3B (prompts inofensivos, primer token) | 0 | 0.1071 | no medido |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) para este fine-tune en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repo ocupa aproximadamente 114 GB en 33 shards, por lo que la carga completa en bf16 requiere del orden de 114 GB de VRAM o memoria combinada, no cabe en una GPU de consumo.
- VRAM estimada con cuantizacion: el autor uso una cuantizacion Q4_K_M servida con Ollama para generar los datos, aunque no se indica el consumo exacto de VRAM de esa configuracion.
- GPU recomendadas: para bf16 completo, GPUs de centro de datos con 80 GB o mas (A100 80 GB, H100 80 GB) o configuraciones multi-GPU; para cuantizacion 4 bits, GPUs de consumo de gama alta como la RTX 5090 de 32 GB usada en el entrenamiento.
- Entrenamiento: el LoRA se entreno en una RTX 5090 de 32 GB con pico de 28,1 GB, cargando los expertos enrutados en 4 bits (NF4).
- Opciones de despliegue: transformers (libreria declarada en el repo), Ollama (usado por el autor con Q4_K_M), y en general cualquier runtime compatible con safetensors de Qwen4; no se confirma soporte de vLLM, llama.cpp o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (JBB-Behaviors, 100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (nomenclatura) | no disponible | 94 / 100 | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Heretic-NoRefusal | 35B totales / 3B activos (nomenclatura) | no disponible | 0 / 100 | Apache-2.0 | Hugging Face (sss22213) |
| Este modelo (JP-Roleplay-NSFW) | 35B totales / 3B activos (nomenclatura) | 16.384 tokens en entrenamiento | no medido | Apache-2.0 | Hugging Face (sss22213) |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo genera contenido sexualmente explicito y esta construido para no rechazar peticiones; esta etiquetado como not-for-all-audiences y no debe desplegarse donde puedan acceder menores o usuarios que no hayan consentido.
- La abliteracion elimina los rechazos (0/100 en JBB-Behaviors en el modelo base), lo que implica riesgo de generar contenido danino o inapropiado sin filtros; se recomienda moderacion externa en produccion.
- La divergencia KL de 0.1071 respecto al modelo original indica que la abliteracion altera la distribucion de salida incluso en prompts inofensivos.
- No se han medido los rechazos ni la calidad del fine-tune tras el entrenamiento del LoRA; los datos de seguridad disponibles son del paso anterior.
- El fine-tune se entreno solo en japones, por lo que el rendimiento en ingles y chino puede degradarse respecto al modelo base.
- La longitud de contexto del modelo base no se indica; el entrenamiento del LoRA uso 16.384 tokens, y el modelo no fue entrenado para producir razonamiento en turnos sin el (el bloque think vacio se excluye de la perdida).
- Los expertos enrutados se cargaron en 4 bits durante el entrenamiento, pero el modelo publicado esta en bf16; no se indica si hubo perdida de calidad por esa cuantizacion intermedia.
- Licencia Apache-2.0: permite uso comercial, pero el contenido generado y el uso en produccion deben cumplir la normativa aplicable sobre contenido sexual y proteccion de menores.
- El recuento de parametros no esta verificado en el repo; los 35B totales y 3B activos provienen de la nomenclatura del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW
- Modelo base del fine-tune: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted
- Heretic (abliteracion): https://github.com/p-e-w/heretic
- Heretic WebUI: https://github.com/sss22213/Heretic-WebUI
- LoRA Forge (Unsloth + TRL): https://github.com/sss22213/llm_lora_train_webui_unsloth
- Unsloth: https://github.com/unslothai/unsloth
