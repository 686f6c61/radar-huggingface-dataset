# Sultang116/Qwen3-8B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-8B-AWQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-8B, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) en 4 bits mediante AWQ (Activation-aware Weight Quantization), manteniendo las activaciones en bfloat16 (esquema W4A16). El modelo no es un desarrollo original, sino un derivado experimental del Qwen3-8B de Alibaba, con licencia Apache-2.0 heredada.

El checkpoint forma parte de una coleccion controlada de experimentos (PTQ-LSS) disenada para medir como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) afecta al comportamiento de LLMs en tareas de simulacion social, como prediccion de respuestas a encuestas y estimacion de efectos de tratamiento. Todos los checkpoints de la coleccion se generaron con la misma receta, datos de calibracion y versiones de herramientas, variando solo el metodo, el numero de bits y el modelo base.

El modelo base Qwen3-8B es un transformer denso de 8.190 millones de parametros con capacidades de razonamiento, generacion de codigo y soporte multilingue. Esta version cuantizada ocupa 6,1 GB en el repositorio y esta pensada para servirse con vLLM. Su relevancia es acotada: es un artefacto de investigacion, no un modelo afinado ni evaluado para uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | AWQ W4A16: pesos int4, grupo de 128, simetrico, observer memoryless_minmax; activaciones en bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponible (calibrado con C4 en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized); libreria vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-8B: un transformer denso de aproximadamente 8.190 millones de parametros. Sobre esa base se aplico una cuantizacion post-entrenamiento AWQ de solo pesos. Los pesos se almacenan como enteros de 4 bits en grupos de 128 elementos, con escala simetrica y observer de tipo memoryless_minmax. Las activaciones no se cuantizan y permanecen en bfloat16. La capa `lm_head` se excluye de la cuantizacion y se mantiene en bfloat16.

La receta AWQ emplea `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up y up_proj hacia down_proj), documentados en `recipe.yaml`. La calibracion se realizo con C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), usando 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico con vLLM 0.25.0. No se realizo ningun ajuste fino posterior a la cuantizacion; el modelo base se tomo en la revision `b968826d9c46dd6066d109eabc6255188de91218`.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-8B original, aunque no se han evaluado de forma especifica en esta version cuantizada.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no verificadas en el checkpoint cuantizado.
- Soporte multilingue: no documentado en la model card; la calibracion fue exclusivamente en ingles.
- Tool calling y function calling: no documentado en la model card de esta version.
- Razonamiento multi-paso y agentes: no documentado ni evaluado.
- Modo thinking: no documentado en la model card de esta version.
- Vision o audio: no soportado (el modelo base es solo texto).
- Uso previsto: exclusivamente investigacion sobre efectos de la cuantizacion en simulacion social.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el caso de uso principal y documentado. Se emplea para medir como la cuantizacion AWQ W4A16 altera predicciones de respuestas a encuestas y estimaciones de efectos de tratamiento frente al modelo bf16.
- Comparativa de metodos de cuantizacion: al formar parte de una cuadricula controlada (RTN, GPTQ, AWQ a 8 y 4 bits), permite aislar el efecto del metodo y del ancho de bits manteniendo constantes los datos de calibracion y las herramientas.
- Reproduccion de experimentos de PTQ: la inclusion de `recipe.yaml`, `agent30_build.json`, `SHA256SUMS` y un fingerprint `ckpt_sha` permite verificar la integridad y reproducir la construccion del checkpoint.
- Despliegue de bajo coste en vLLM: al ocupar 6,1 GB y requerir solo pesos en 4 bits, permite servir el modelo base con menor huella de memoria en GPUs modestas para pruebas de inferencia.
- Linea base cuantizada en pipelines de evaluacion: util como referencia en tareas de evaluacion de perplexity (WikiText-2) y MMLU 5-shot para calibrar el impacto de la cuantizacion.
- Pruebas de integracion con compressed-tensors: sirve para validar el soporte de formatos `pack-quantized` en versiones concretas de vLLM y compressed-tensors.

## Benchmarks y rendimiento

Resultados reportados en la model card (perplexity de tokens en WikiText-2 raw test con ventanas no solapadas de 2048 tokens, y MMLU 5-shot):

| Modelo | Token PPL | Incremento PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| este modelo | 10,375 | +6,72% | 0,7322 | 97,70% |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,1 GB para los pesos cuantizados, mas memoria adicional para el contexto KV y overhead del motor de inferencia; en la practica, un margen de 8 a 12 GB suele ser suficiente para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para inferencia basica; A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: vLLM (verificado con la version 0.25.0), mediante `vllm serve Sultang116/Qwen3-8B-AWQ-W4A16-PTQ-LSS`; el formato compressed-tensors pack-quantized esta orientado a vLLM. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | PPL WikiText-2 | MMLU | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-8B (bf16) | 8,19 B | ninguna | no disponible | 9,722 | 0,7494 | Apache-2.0 |
| Qwen3-8B-AWQ-W4A16-PTQ-LSS (este) | 8,19 B | AWQ W4A16 | no disponible | 10,375 | 0,7322 | Apache-2.0 |
| Otros checkpoints de la coleccion PTQ-LSS (RTN, GPTQ) | 8,19 B | RTN / GPTQ 4-8 bits | no disponible | no disponible | no disponible | Apache-2.0 |

La comparativa con alternativas fuera de la coleccion (por ejemplo, otras cuantizaciones AWQ de Qwen3-8B publicadas por terceros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social; no debe asumirse su calidad en produccion general.
- Perdida de calidad medible: incremento de perplexity del 6,72% y recuperacion de MMLU del 97,70% respecto al bf16, lo que implica una degradacion no despreciable.
- Riesgo de alucinacion: inherente al modelo base y potencialmente agravado por la cuantizacion; no se ha caracterizado en esta version.
- Sesgos: no documentados; la calibracion se realizo solo con C4 en ingles, lo que puede introducir sesgo linguistico y cultural en el proceso de cuantizacion.
- Limitaciones de idioma: no se documentan idiomas soportados; el modelo base es multilingue, pero la calibracion en ingles no garantiza un comportamiento equivalente en otros idiomas.
- Contexto: la longitud de contexto no se especifica en la model card de esta version.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base y el autor no ofrece garantias; conviene revisar la licencia original de Qwen3-8B.
- Compatibilidad: el formato compressed-tensors pack-quantized esta pensado para vLLM; otros motores de inferencia pueden no cargarlo.
- Integridad: conviene verificar el fingerprint `ckpt_sha` y los hashes de `SHA256SUMS` antes de usar el checkpoint en experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion (C4): https://huggingface.co/datasets/allenai/c4
