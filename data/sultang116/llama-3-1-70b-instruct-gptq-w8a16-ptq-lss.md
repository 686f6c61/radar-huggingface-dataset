# Sultang116/Llama-3.1-70B-Instruct-GPTQ-W8A16-PTQ-LSS

## Resumen

Llama-3.1-70B-Instruct-GPTQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-70B-Instruct, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantización post-entrenamiento (PTQ) con GPTQ en modo weight-only de 8 bits (W8A16), es decir, los pesos se almacenan en enteros de 8 bits mientras que las activaciones permanecen en bfloat16. El checkpoint forma parte de una coleccion controlada (PTQ-LSS) construida para estudiar como la cuantizacion afecta al comportamiento de los LLM en tareas de simulacion social, como la prediccion de respuestas a encuestas y de efectos de tratamiento.

El modelo conserva la arquitectura Transformer decoder-only de Llama 3.1 con 70B parametros nominales, aunque el dato real de safetensors del repositorio es de 19.750.200.416 parametros, lo que sugiere una discrepancia entre el tamano nominal del modelo base y los tensores efectivamente almacenados en este checkpoint cuantizado. El contexto nativo de Llama 3.1 es de 128.000 tokens y la licencia es la Llama 3.1 Community License.

Su relevancia es fundamentalmente metodologica: no es un modelo pensado para produccion general, sino una celda de una rejilla experimental disenada para medir el impacto de la cuantizacion (RTN, GPTQ, AWQ a 8 y 4 bits) frente al modelo base en bfloat16. La model card reporta una perplexity de 3,781 tokens en WikiText-2 frente a 3,778 del bf16, un incremento del 0,10%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 19.750.200.416 (segun safetensors del repo); modelo base nominal de 70B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | GPTQ weight-only W8A16: pesos int8, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head excluido en bf16 |
| Idiomas soportados | no disponible en la model card (el modelo base Llama 3.1 soporta principalmente ingles y varios idiomas, pero no se detalla aqui) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del Llama-3.1-70B-Instruct original (revision `1605565b47bb9346c5515c34102e054115b4f98b`), que es un Transformer decoder-only con atencion por grupos (GQA) y RoPE, entrenado por Meta con RLHF y DPO para alineamiento de instrucciones. No se ha reentrenado ningun componente: la unica transformacion es la cuantizacion de pesos.

La receta GPTQ emplea `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`, con datos de calibracion C4 en ingles (128 secuencias de 2048 tokens, ventanas aleatorias como en el cargador C4 del paper de GPTQ). Las herramientas usadas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico con vLLM 0.25.0 usando el kernel Marlin. La innovacion tecnica destacable es la propia metodologia de control experimental: todos los checkpoints de la coleccion comparten receta, datos de calibracion y versiones de herramientas, variando solo el metodo, el bit-width y el modelo base, lo que permite aislar el efecto de la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del Llama-3.1-70B-Instruct base.
- Respuesta a instrucciones y conversaciones multi-turno (modelo Instruct).
- Generacion de codigo y matematicas (capacidades del modelo base, no re-evaluadas en este checkpoint).
- Soporte de tool calling y function calling (heredado del modelo base, no verificado en la model card).
- Capacidades multilingues del modelo base (no detalladas en esta ficha).
- Modo de razonamiento explicito: no disponible (Llama 3.1 no incorpora modo thinking nativo).
- Vision y audio: no disponibles.
- Uso previsto especifico: simulacion social, prediccion de respuestas a encuestas y estimacion de efectos de tratamiento en estudios de cuantizacion.

## Casos de uso

- Estudio de cuantizacion: comparar el comportamiento del modelo frente al bf16 en tareas de simulacion social, usando el checkpoint como variable independiente en una rejilla experimental controlada.
- Prediccion de respuestas a encuestas: generar respuestas sinteticas de agentes simulados para estudios de opinion, aprovechando el contexto largo de 128.000 tokens para incluir perfiles detallados.
- Estimacion de efectos de tratamiento: simular contrafactuales en experimentos sociales y medir como la cuantizacion altera las estimaciones frente al modelo completo.
- Reproducibilidad de investigacion: el checkpoint incluye fingerprint `ckpt_sha` y hashes SHA-256 por fichero, lo que permite verificar la integridad de los pesos en replicaciones.
- Despliegue con vLLM: servir el modelo con `vllm serve` para experimentos a escala con paralelismo de pipeline (PP=2, Ray) en dos maquinas NVIDIA GB10, como en el estudio original.
- Evaluacion de perplexity: medir la degradacion de calidad en WikiText-2 con ventanas de 2048 tokens para validar la receta de cuantizacion.
- Baseline cuantizado en pipelines de investigacion: usar el checkpoint como referencia de 8 bits frente a variantes de 4 bits (RTN, AWQ) de la misma coleccion.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw test) | Incremento de PPL |
|---|---|---|
| Llama-3.1-70B-Instruct (bf16) | 3,778 | — |
| Este modelo (GPTQ W8A16) | 3,781 | +0,10% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 73,7 GB, por lo que se necesita al menos esa cantidad de VRAM para cargar los pesos en una sola GPU; con overhead de activaciones y cache KV conviene reservar 80 GB o mas.
- GPU recomendadas: NVIDIA A100 80GB, H100 80GB o GB10 para despliegue en una sola GPU; el estudio original uso dos NVIDIA GB10 con pipeline parallelism (PP=2, Ray).
- Cabe en consumer GPU: no en configuracion de una sola GPU de 24 GB (RTX 4090) sin offloading o sharding; requiere multiples GPU consumer o una GPU profesional de 80 GB.
- Opciones de despliegue: vLLM (verificado con 0.25.0 y kernel Marlin); llama.cpp y Ollama no estan verificados para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GPTQ W8A16) | 19,75B reales (70B nominal) | 128.000 | 3,781 | Llama 3.1 Community | Hugging Face |
| Llama-3.1-70B-Instruct (bf16) | 70B | 128.000 | 3,778 | Llama 3.1 Community | Hugging Face (Meta) |
| Otras celdas de la coleccion PTQ-LSS (RTN/AWQ, 8 y 4 bits) | variable | 128.000 | no disponible en esta ficha | Llama 3.1 Community | Hugging Face (coleccion Sultang116) |

No se dispone de datos de benchmarks comparativos con otros modelos cuantizados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social y el estudio de cuantizacion.
- Discrepancia de parametros: el dato real de safetensors (19,75B) no coincide con el tamano nominal de 70B del modelo base; conviene verificar la integridad y el contenido del checkpoint antes de usarlo en produccion.
- Riesgo de alucinacion: heredado del modelo base Instruct; no se ha evaluado en este checkpoint.
- Sesgos conocidos: no documentados especificamente para este checkpoint; el modelo base puede presentar sesgos de los datos de entrenamiento.
- Limitaciones de idioma: la calibracion se hizo con C4 en ingles, por lo que el comportamiento en otros idiomas puede degradarse respecto al bf16.
- Restricciones de licencia: Llama 3.1 Community License, con obligaciones de la Acceptable Use Policy de Meta; revisar `LICENSE`, `USE_POLICY.md` y `NOTICE` antes de uso comercial.
- Formato especifico: el checkpoint usa compressed-tensors `pack-quantized` y esta verificado solo con vLLM; otros motores de inferencia pueden no cargarlo.
- Sin evaluacion de capacidades: no hay datos de MMLU, HumanEval ni GSM8K para este checkpoint, solo perplexity.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-70B-Instruct-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
