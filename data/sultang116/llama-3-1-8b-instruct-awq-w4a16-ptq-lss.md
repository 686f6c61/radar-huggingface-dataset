# Sultang116/Llama-3.1-8B-Instruct-AWQ-W4A16-PTQ-LSS

## Resumen

Este checkpoint es una cuantizacion AWQ de solo pesos (W4A16) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el usuario Sultang116. No se trata de un modelo nuevo, sino de una version comprimida del Llama 3.1 8B Instruct de Meta, generada con llm-compressor 0.14.0.1 y almacenada en formato compressed-tensors. Forma parte de una coleccion controlada de checkpoints (PTQ-LSS) construida para estudiar como la cuantizacion post-entrenamiento afecta al comportamiento de los LLM en tareas de simulacion social.

El interes de esta ficha no reside en capacidades nuevas, sino en la trazabilidad experimental: el autor documenta la revision exacta del modelo base, la receta de cuantizacion, los datos de calibracion y un fingerprint de integridad del checkpoint. Es un artefacto de investigacion, no un modelo orientado a produccion, y asi lo declara explicitamente la model card.

El modelo conserva la arquitectura y el conocimiento del Llama 3.1 8B Instruct original (8.030.261.248 parametros), pero reduce el peso de los pesos a 4 bits enteros con grupo de 128, dejando las activaciones en bfloat16. La perdida de calidad medida es moderada: un incremento de perplejidad del 7,37 % en WikiText-2 y una recuperacion del 96,91 % en MMLU respecto al base en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados con AWQ |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1, 128k tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | W4A16: pesos int4 simetricos, group size 128, observer memoryless_minmax; activaciones bfloat16; lm_head excluida y mantenida en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (calibracion solo en ingles C4) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors en formato compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Llama 3.1 8B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y las innovaciones del base de Meta. No se ha reentrenado ni ajustado: la unica transformacion es la cuantizacion de pesos. El proceso se realizo con AWQ sobre los pesos en bfloat16 del base, con `duo_scaling: true` y `n_grid: 20`, y con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up y up_proj hacia down_proj). La capa lm_head se excluyo de la cuantizacion.

Los datos de calibracion son 128 secuencias de 2048 tokens extraidas de C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con ventanas aleatorias de 2048 tokens siguiendo el cargador de C4 del paper de GPTQ. Durante la calibracion se aplico un cambio solo en memoria en `AWQModifier._run_samples` (conservar unicamente `output[0]`, sin alterar los valores de retorno), documentado en `agent30_build.json`. El autor indica que todos los checkpoints de la coleccion comparten receta, datos de calibracion y versiones de herramientas; solo varian metodo, bits y modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del Llama 3.1 8B Instruct en bfloat16, con la degradacion propia de la cuantizacion W4A16.
- Respuesta a instrucciones y conversacion multi-turno (modelo Instruct).
- Generacion de codigo y matematicas basicas, segun las capacidades del base.
- Soporte de tool calling y function calling heredado del base (no verificado en esta cuantizacion).
- Capacidades multilingues del base, aunque no evaluadas en este checkpoint y con calibracion solo en ingles.
- No incorpora vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: el proposito declarado es medir como RTN, GPTQ y AWQ a 8 y 4 bits alteran el comportamiento de LLM en simulacion social, comparando con el bfloat16. Este checkpoint es la celda AWQ 4 bits de esa rejilla.
- Prediccion de respuestas a encuestas: el autor lo emplea en tareas de simulacion social donde el modelo imita respuestas de encuestados; la cuantizacion permite ejecutar muchos agentes simultaneos con menos VRAM.
- Estimacion de efectos de tratamiento: en experimentos contrafactuales, el modelo genera resultados bajo distintos escenarios; la reduccion de memoria facilita barrer configuraciones a gran escala.
- Reproducibilidad de experimentos: el fingerprint `ckpt_sha` y los hashes por fichero permiten verificar que el checkpoint usado coincide con el documentado.
- Despliegue de bajo coste en investigacion: al ocupar 5,7 GB en repositorio y requerir menos VRAM que el bf16, permite servir el modelo en una unica GPU consumer para prototipos academicos.
- Inferencia con vLLM: la model card confirma carga y generacion con vLLM 0.25.0, lo que permite integrarlo en pipelines de evaluacion por lotes con `vllm serve` o la API `LLM`.
- Base para comparativas controladas: sirve como referencia cuantizada frente a las versiones RTN y GPTQ de la misma coleccion para aislar el efecto del metodo.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son perplejidad en WikiText-2 (ventanas no solapadas de 2048 tokens) y MMLU 5-shot, comparados con el base en bfloat16 en la misma revision.

| Modelo | Token PPL | Incremento PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (AWQ W4A16) | 7,747 | +7,37 % | 0,6616 | 96,91 % |

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 5,7 GB; en inferencia con vLLM hay que sumar cache KV y overhead del runtime, por lo que una GPU de 8-12 GB es suficiente para contextos moderados.
- GPU recomendadas: A100, H100 o L40S para throughput alto; RTX 4090 y RTX 3090 para uso individual.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB), siempre que el contexto no sea muy largo.
- Opciones de despliegue: vLLM (verificado en 0.25.0) es la via documentada; llama.cpp y Ollama no estan confirmados para este formato compressed-tensors, que no es GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | MMLU | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (AWQ W4A16) | 8,03 B | int4 W4A16 | no disponible | 0,6616 | Llama 3.1 Community |
| Llama-3.1-8B-Instruct (bf16) | 8,03 B | ninguna | 128k (segun base) | 0,6827 | Llama 3.1 Community |
| Otros checkpoints de la coleccion PTQ-LSS | 8,03 B | RTN/GPTQ, 8 y 4 bits | no disponible | no disponible | Llama 3.1 Community |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: +7,37 % de perplejidad y 96,91 % de recuperacion en MMLU frente al bf16; no es equivalente al modelo original.
- Modelo de investigacion: el autor declara que no esta ajustado ni evaluado para usos distintos de la simulacion social con cuantizacion como variable independiente.
- Calibracion solo en ingles (C4): el comportamiento en castellano u otros idiomas puede degradarse mas de lo medido.
- Sesgos y alucinaciones: hereda los del Llama 3.1 8B Instruct, sin mitigaciones adicionales; la cuantizacion puede ampliar la tasa de alucinacion en tareas de razonamiento largo, aunque no se aportan datos.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones, obligacion de cumplir la Acceptable Use Policy y de atribuir "Built with Llama".
- Formato no portable a GGUF: al usar compressed-tensors `pack-quantized`, no se puede cargar directamente en llama.cpp u Ollama sin conversion.
- Sin garantias de integridad mas alla de los hashes: el fingerprint permite verificar los ficheros, pero no certifica el proceso de construccion.
- Fecha de creacion futura en los metadatos (2026-11-30), lo que conviene tener en cuenta al citar el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-AWQ-W4A16-PTQ-LSS
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
