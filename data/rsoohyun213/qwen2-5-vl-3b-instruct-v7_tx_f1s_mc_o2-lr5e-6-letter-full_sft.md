# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_mc_o2-lr5e-6-letter-full_SFT

## Resumen

Este repositorio contiene un ajuste fino supervisado (SFT) de Qwen2.5-VL-3B-Instruct, el modelo multimodal de 3.000 millones de parametros desarrollado por Qwen (Alibaba). El ajuste lo firma el usuario rsoohyun213 y se ha entrenado con TRL 1.3.0 y Transformers 4.57.6 sobre el checkpoint base en version instruct. El identificador del modelo incluye referencias a "SFT-full", "lr5e-6" y "spatial_reasoning", lo que sugiere un entrenamiento orientado a razonamiento espacial sobre imagenes.

La relevancia de esta ficha es limitada: se trata de un experimento personal sin descargas ni likes publicados (0 y 0), sin licencia declarada de forma valida y con una model card generica autogenerada por TRL. Aun asi, se documenta como caso de fine-tuning ligero de un VLM de 3B orientado a tareas de percepcion y razonamiento sobre imagen, un nicho util para quienes trabajan con modelos pequenos desplegables en GPU de consumo.

El modelo es de tipo image-text-to-text, con arquitectura Qwen2.5-VL (transformer multimodal con codificador visual y bloque de lenguaje), biblioteca transformers y pesos en safetensors. El tamano del repositorio (45,1 GB) indica que se han subido multiples artefactos de entrenamiento, no solo los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el base es Qwen2.5-VL; codificador visual + LLM transformer) |
| Parametros totales | no disponible (el recuento no esta verificado; el tag base indica 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio con safetensors y artefactos de entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (el campo "licence: license" de la model card no es una licencia valida) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen2.5-VL-3B-Instruct, un VLM que combina un codificador visual con un backbone de lenguaje transformer. El coupling multimodal permite procesar una o varias imagenes junto con texto en la entrada y generar texto como salida. No se documenta en la informacion disponible ningun cambio estructural respecto al checkpoint base.

El entrenamiento consistio en SFT con TRL 1.3.0, usando Learning Rate de 5e-6 segun el identificador del modelo. El nombre del experimento ("spatial_reasoning@SFT-full", referenciado en el enlace de Weights & Biases) apunta a un dataset orientado a razonamiento espacial. No se especifican el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO posterior. Tampoco se detalla si se congelaron algunos bloques del codificador visual o del LLM (el sufijo "only_blocks_ver7" sugiere entrenamiento parcial de bloques, pero no se confirma documentalmente).

## Capacidades

- Generacion de texto condicionada a imagen (pipeline image-text-to-text).
- Razonamiento espacial y perceptual sobre escenas, segun la orientacion declarada del dataset de SFT ("spatial_reasoning").
- Conversacion multi-turno mediante formato de chat (tags conversational en el repo).
- Capacidades heredadas del checkpoint base Qwen2.5-VL-3B-Instruct, que incluyen OCR, comprension de tablas y grounding visual; no obstante, no se documenta explicitamente que el fine-tuning las preserve.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no se especifica para esta build).
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Analisis de imagenes en entornos con GPU limitada: el tamano del modelo base (3B) permite ejecutar inferencia de un VLM en una sola GPU de consumo, util para prototipado de aplicaciones de vision-lenguaje.
- Razonamiento espacial sobre capturas o fotografias: la orientacion del dataset de SFT sugiere utilidad en tareas como interpretar posiciones y relaciones entre objetos, aunque no hay benchmarks que lo confirmen.
- Extraccion de informacion de documentos e imagenes: se puede usar el pipeline image-text-to-text para describir o resumir imagenes de forma conversacional.
- Asistente multimodal de chat: integrable en backends compatibles con text-generation-inference (el repo incluye tag endpoints_compatible), permitiendo exponer el modelo como endpoint HTTP.
- Investigacion de metodos de fine-tuning SFT: el repositorio incluye configuracion de entrenamiento TRL, util como referencia de reproducibilidad para otros experimentos con Qwen2.5-VL.
- Evaluacion comparativa de fine-tunings personalizados: permite contrastar como afecta un SFT especifico al rendimiento del base en tareas de vision-lenguaje.
- Educacion y demos en notebooks: su despliegue sencillo con transformers pipeline facilita usarlo en sesiones practicas de VLM de tamano pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa (el recuento de parametros no esta verificado). Como referencia, un modelo de tipo 3B en bf16 suele requerir del orden de 6-8 GB de VRAM para pesos, mas overhead de activaciones y del codificador visual; en cuantizacion de 4 bits el rango baja a 3-4 GB. Son estimaciones orientativas basadas en el tag "3B" del base, no en datos publicados del repo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabida en GPU de consumo: probable en tarjetas de 12-24 GB si se ejecuta en bf16 o cuantizado; no confirmado por el autor.
- Opciones de despliegue: transformers (pipeline documentado en la model card), text-generation-inference (tag endpoints_compatible), y en principio llama.cpp/Ollama si existieran conversiones GGUF, aunque no se publican en este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-VL-3B-Instruct (base) | 3B (tag) | no disponible | no disponible en esta ficha | Apache-2.0 (segun el modelo original) | Hugging Face publico |
| rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_mc_o2-lr5e-6-letter-full_SFT | 3B (tag, no verificado) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| Alternativas de otros VLM 3B (p. ej. Florence-2, PaliGemma 3B) | no disponibles en esta ficha | no disponible | no disponible | no disponible | no disponible |

Comparativa limitada: no se documentan benchmarking ni licencia del fine-tuning, y no se seleccionan cifras de terceros por no estar en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no declara una licencia efectiva ("licence: license" no es un identificador valido), lo que impide confirmar el uso comercial y la redistribucion; es un bloqueo serio para produccion.
- No hay descargas ni likes, ni model card redactada por el autor: el contenido es autogenerado por TRL y no documenta el dataset, el alcance del ajuste ni el rendimiento resultante.
- Al ser un SFT sobre "spatial_reasoning", existe riesgo de degrading en otras capacidades del base (OCR, tablas, grounding) por sobreajuste al dataset de ajuste; no hay forma de verificarlo.
- El tamano de 45,1 GB del repo, muy superior al de un modelo de 3B en bf16, sugiere que se han subido checkpoints y artefactos de entrenamiento; conviene descargar solo los archivos necesarios para inferencia.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en descripciones detalladas de imagenes; no se documenta calibracion.
- No se especifican idiomas soportados tras el SFT; no asumir el multilingue del base.
- El pipeline de ejemplo de la model card usa model="None", lo que indica que la documentacion no es funcional tal cual; hay que sustituir por el identificador real.
- El recuento de parametros no esta verificado: no se debe inferir VRAM a partir de un simple "3B" sin confirmar el tamaano real de los pesos descargados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_mc_o2-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
- Enlace W&B de entrenamiento (referenciado en la model card): https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/6ff2jlto
