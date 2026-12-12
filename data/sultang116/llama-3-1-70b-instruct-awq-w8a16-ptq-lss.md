# Sultang116/Llama-3.1-70B-Instruct-AWQ-W8A16-PTQ-LSS

## Resumen

Llama-3.1-70B-Instruct-AWQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-70B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) por el metodo AWQ en modo weight-only W8A16: los pesos se almacenan en enteros de 8 bits con grupo de 128 y simetria, mientras que las activaciones permanecen en bfloat16. El objetivo declarado no es ofrecer un modelo de proposito general, sino servir como una celda de un grid experimental controlado para estudiar como la cuantizacion afecta a simulaciones sociales basadas en LLM.

El checkpoint forma parte de la coleccion PTQ-LSS, en la que todos los modelos se generan desde los pesos bfloat16 con la misma receta, datos de calibracion y versiones de herramientas; solo varian el metodo (RTN, GPTQ, AWQ), el ancho de bits y el modelo base. Esto lo convierte en una pieza util para investigadores que necesiten reproducir experimentos de cuantizacion con trazabilidad completa (fingerprint del checkpoint, hashes SHA-256 por fichero y metadatos de construccion).

La relevancia actual es metodologica: permite medir el impacto de una cuantizacion W8A16 casi sin perdida de calidad (incremento de perplejidad del +0,01 % frente a bf16) en tareas de simulacion social, con un modelo de 70B que cabe en hardware mas modesto que su version completa en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados con compressed-tensors |
| Parametros totales | 19.750.200.416 (segun safetensors del repo; el modelo base declara 70B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128k tokens) |
| Tipos de cuantizacion | AWQ weight-only W8A16: pesos int8, grupo 128, simetrico, observer memoryless_minmax; activaciones bf16; lm_head en bf16 |
| Idiomas soportados | no disponible (el modelo base es multilingue, pero la model card no lo detalla) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors con compressed-tensors en formato pack-quantized |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint meta-llama/Llama-3.1-70B-Instruct en su revision 1605565b47bb9346c5515c34102e054115b4f98b. La arquitectura subyacente es la de Llama 3.1: transformer decoder-only con atencion por grupos (GQA) y RoPE, sin modificaciones estructurales. La cuantizacion se aplico con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, usando AWQ con duo_scaling activado y n_grid 20, y los mapeos de suavizado por defecto (input_layernorm a q/k/v, v_proj a o_proj, post_attention_layernorm a gate/up, up_proj a down_proj). La capa lm_head se excluyo de la cuantizacion y se mantiene en bfloat16.

Los datos de calibracion son C4 en ingles (allenai/c4, en/c4-train.00000-of-01024.json.gz), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Durante la calibracion se aplico un cambio solo en memoria en AWQModifier._run_samples (conservar unicamente output[0]), documentado en agent30_build.json. No hay entrenamiento adicional ni ajuste fino: es una transformacion PTQ pura sobre los pesos del modelo base. La model card reporta que el checkpoint se verifico cargando y generando con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Llama-3.1-70B-Instruct original, incluido el modo instructivo.
- Codigo y matematicas: el modelo base esta entrenado para tareas de programacion y razonamiento matematico; la cuantizacion W8A16 apenas altera la perplejidad (+0,01 % en WikiText-2).
- Soporte de tool calling / function calling: disponible a traves del modelo base Llama 3.1 Instruct, que incluye plantillas para function calling.
- Razonamiento multi-paso y uso como agente: el modelo base soporta conversaciones multi-turno y flujos de agente; no se han evaluado especificamente en este checkpoint.
- Capacidades multilingues: el modelo base es multilingue, pero la model card no documenta idiomas ni evaluaciones por idioma.
- Capacidad especial: ninguna adicional; el checkpoint no incluye vision, audio ni modo thinking explicito.
- Inferencia eficiente: al ser W8A16, reduce el peso en memoria de los pesos aproximadamente a la mitad respecto a bf16, manteniendo activaciones en bf16.

## Casos de uso

- Estudio de robustez frente a cuantizacion: usar este checkpoint como una celda del grid PTQ-LSS para medir como AWQ W8A16 altera respuestas en tareas de simulacion social (encuestas, prediccion de efectos de tratamiento) frente a bf16.
- Simulacion social a escala: ejecutar agentes LLM que representan encuestados o poblaciones sinteticas en experimentos academicos, aprovechando el contexto largo del modelo base y la reduccion de memoria del checkpoint cuantizado.
- Reproducibilidad de experimentos de PTQ: el fingerprint ckpt_sha, los hashes SHA-256 por fichero y agent30_build.json permiten verificar que los pesos usados en un estudio son exactamente los publicados.
- Despliegue en vLLM con paralelismo de pipeline: la model card documenta su uso en dos maquinas NVIDIA GB10 con PP=2 y Ray, un escenario util para servir un 70B cuantizado en infraestructura de dos nodos.
- Evaluacion comparativa de metodos de cuantizacion: comparar AWQ W8A16 con RTN y GPTQ del mismo grid para decidir que metodo usar en produccion de simulaciones.
- Generacion de texto instructivo de calidad casi bf16 en entornos con VRAM limitada: al mantener activaciones en bf16 y pesos en int8, se puede servir el modelo con menos memoria que la version completa, manteniendo una perplejidad practicamente identica.
- Base para estudios de sesgo en simulacion: usar el checkpoint para analizar si la cuantizacion amplifica sesgos en respuestas simuladas respecto al modelo bf16.

## Benchmarks y rendimiento

La model card solo reporta perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, como en los papers de GPTQ y AWQ):

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Llama-3.1-70B-Instruct (bf16) | 3,778 | — |
| Este modelo (AWQ W8A16) | 3,778 | +0,01 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos int8 de un 70B ocupan aproximadamente 70 GB; con activaciones bf16, cache KV y overhead de vLLM conviene prever del orden de 80-90 GB para contexto moderado. El tamano del repo es de 73,7 GB.
- GPU recomendadas: la model card documenta su ejecucion en dos NVIDIA GB10 con pipeline parallelism PP=2 y Ray. Para una sola GPU, se necesitan aceleradores con al menos 80 GB (A100 80GB, H100 80GB) para servir el modelo completo con comodidad.
- Cabe en consumer GPU: no de forma completa. En una RTX 4090 (24 GB) no cabe el checkpoint tal cual; requeriria tecnicas adicionales de offload o sharding no documentadas.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor); el formato compressed-tensors pack-quantized esta pensado para vLLM. No se documenta soporte en llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad (PPL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (AWQ W8A16) | 70B (repo: 19,75B segun safetensors) | no disponible | AWQ int8 weight-only | 3,778 (+0,01 %) | llama3.1 | Hugging Face, 26 descargas |
| Llama-3.1-70B-Instruct (bf16) | 70B | 128k | ninguna | 3,778 | llama3.1 | Hugging Face (oficial Meta) |
| Otros checkpoints del grid PTQ-LSS (RTN / GPTQ, 8 y 4 bits) | 70B | no disponible | RTN / GPTQ | no disponible en esta ficha | llama3.1 | Coleccion PTQ-LSS en Hugging Face |

No se dispone de datos de benchmarks de tareas (MMLU, HumanEval) para comparar rendimiento funcional con alternativas; la unica metrica publicada es la perplejidad.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para usos distintos del estudio de simulacion social; no debe asumirse calidad de produccion general.
- Sesgos conocidos: no documentados en la model card; el modelo base Llama 3.1 tiene sesgos conocidos que la cuantizacion no corrige y podria alterar de forma no medida.
- Riesgo de alucinacion: inherente al modelo base; no se han realizado evaluaciones de factualidad sobre este checkpoint.
- Limitaciones de contexto e idioma: la model card no documenta la longitud de contexto efectiva ni los idiomas soportados; la calibracion se hizo solo con datos en ingles (C4), lo que puede afectar de forma desigual a otros idiomas.
- Restricciones de licencia: Llama 3.1 Community License; el uso comercial esta sujeto a los terminos de Meta, incluida la Acceptable Use Policy y los requisitos de atribucion ("Built with Llama").
- Trazabilidad: el fingerprint ckpt_sha se calculo sobre el fichero original de construccion, no sobre los ficheros subidos; SHA256SUMS lista los ficheros tal como se subieron, por lo que la verificacion debe hacerse contra ese fichero.
- Numero de parametros: el dato de safetensors del repo (19.750.200.416) no coincide con los 70B nominales del modelo base; conviene verificar la integridad de los ficheros antes de usarlo en produccion.
- Soporte de herramientas limitado: solo se ha verificado vLLM 0.25.0 con Marlin; otros runtimes no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-70B-Instruct-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
