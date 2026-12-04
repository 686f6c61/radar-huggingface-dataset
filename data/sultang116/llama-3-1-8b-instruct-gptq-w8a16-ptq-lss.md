# Sultang116/Llama-3.1-8B-Instruct-GPTQ-W8A16-PTQ-LSS

## Resumen

Este repositorio contiene una cuantizacion GPTQ de solo pesos (W8A16) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el usuario Sultang116. Se trata de un checkpoint de investigacion creado para estudiar como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje utilizados en simulacion social, concretamente en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. No es un modelo afinado ni evaluado para usos generales.

El modelo base es un transformer decoder-only denso de 8.030.261.248 parametros (8B) desarrollado por Meta, con una ventana de contexto de 128.000 tokens y entrenamiento de instrucciones. Esta version mantiene los pesos en enteros de 8 bits con grupo de 128 y simetria, mientras que las activaciones permanecen en bfloat16, lo que reduce el espacio de almacenamiento a 9,2 GB sin degradar de forma medible la perplejidad ni el rendimiento en MMLU.

Su relevancia es doble: por un lado, demuestra que una cuantizacion W8A16 bien calibrada conserva practicamente intacta la calidad del modelo original (incremento de perplejidad del 0,01 % y recuperacion del 99,91 % en MMLU); por otro, sirve como artefacto reproducible para investigacion sobre robustez de la cuantizacion en dominios de simulacion social, con receta, huellas criptograficas y metadatos de construccion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantizacion | GPTQ W8A16: pesos int8 con grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 3.1 8B Instruct de Meta: un transformer decoder-only denso con atencion por grupos (GQA) y normalizacion RMSNorm, entrenado por Meta sobre un corpus multilingue masivo y posteriormente alineado mediante instrucciones y preferencias. Esta publicacion no reentrena ni afina el modelo; solo aplica cuantizacion post-entrenamiento sobre la revision `0e9e39f249a16976918f6564b8830bc894c89659` del checkpoint original.

La cuantizacion se realizo con GPTQ mediante llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. Los pesos se cuantizan a int8 con estrategia de grupo (tamano 128), simetria y observer `memoryless_minmax`; las activaciones no se cuantizan. Se excluye la capa `lm_head`, que permanece en bfloat16. Los hiperparametros de GPTQ son `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. La calibracion utiliza 128 secuencias de 2048 tokens extraidas del split ingles de C4 (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con ventanas aleatorias de 2048 tokens siguiendo el cargador de C4 del paper de GPTQ. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Llama 3.1 8B Instruct.
- Respuesta a instrucciones en formato conversacional multi-turno.
- Generacion de codigo y resolucion de problemas matematicos basicos e intermedios (capacidades del modelo base, no reevaluadas en esta publicacion).
- Soporte de tool calling y function calling segun el formato de Llama 3.1 Instruct (no verificado de forma especifica en este checkpoint).
- Capacidades multilingues del modelo base (no documentadas en esta ficha).
- No incluye modo thinking explicito ni capacidades de vision o audio.
- Uso previsto limitado a investigacion sobre cuantizacion en simulacion social; no se ha evaluado para otras tareas.

## Casos de uso

- Estudio de robustez de la cuantizacion: comparar las respuestas de este checkpoint W8A16 con las del modelo bfloat16 en tareas de simulacion social (encuestas, efectos de tratamiento) para medir el impacto de la PTQ en el comportamiento del modelo.
- Prediccion de respuestas a encuestas: emplear el modelo como agente simulador que genera respuestas verosimiles a preguntas de cuestionario, aprovechando que la cuantizacion W8A16 apenas altera la distribucion de salida frente al original.
- Estimacion de efectos de tratamiento en experimentos simulados: generar contrafactuales textuales para escenarios de investigacion social, con la ventaja de que el checkpoint ocupa 9,2 GB y puede servirse en una unica GPU.
- Despliegue de bajo coste en vLLM: usar `vllm serve` para servir el modelo en produccion de investigacion con menor huella de memoria que la version bf16, manteniendo una calidad practicamente identica.
- Reproducibilidad de experimentos: el repositorio incluye `SHA256SUMS`, `recipe.yaml` y `agent30_build.json`, lo que permite reconstruir y verificar el proceso de cuantizacion en estudios comparativos.
- Evaluacion comparativa de metodos PTQ: integrar este checkpoint en un banco de pruebas junto con variantes RTN y AWQ a 8 y 4 bits para analizar el compromiso entre tamano y fidelidad conductual.
- Prototipado de pipelines de agentes conversacionales en entornos de investigacion donde no se requiere la maxima calidad del modelo completo pero si fidelidad estadistica.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son perplejidad de tokens en WikiText-2 raw (ventanas no solapadas de 2048 tokens) y precision MMLU 5-shot, comparados con el modelo base en bfloat16.

| Modelo | Perplejidad de tokens | Incremento de perplejidad | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (W8A16) | 7,217 | +0,01 % | 0,6820 | 99,91 % |

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, MT-Bench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 9,2 GB; con overhead de activaciones y cache KV en bfloat16, se recomienda al menos 12-16 GB de VRAM para contextos moderados.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 para servir con vLLM; tambien cabe en GPUs consumer de 16 GB o mas con contextos reducidos.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB), RTX 4080 (16 GB) y modelos con 16 GB o mas, siempre que se limite la longitud de contexto.
- Opciones de despliegue: vLLM 0.25.0 (verificado por el autor); al ser un checkpoint compressed-tensors W8A16, la compatibilidad con llama.cpp u Ollama no esta garantizada y no se documenta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GPTQ W8A16) | 8,03B | no disponible | W8A16, grupo 128 | Llama 3.1 Community | Hugging Face, vLLM |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128.000 tokens | bf16 | Llama 3.1 Community | Hugging Face |
| Otras variantes PTQ del mismo base (RTN, AWQ 8/4 bits) | 8,03B | 128.000 tokens | 8 o 4 bits | Llama 3.1 Community | Referenciadas en el estudio del autor, no disponibles en esta ficha |

La comparativa se limita al modelo base y a las variantes mencionadas en la model card; no se dispone de datos de rendimiento de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social; su uso en produccion general no esta validado.
- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento de Llama 3.1; no se documentan analisis especificos de sesgo para esta cuantizacion.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de 8B; la cuantizacion W8A16 no lo elimina ni lo agrava de forma medible segun los datos de perplejidad.
- Limitaciones de contexto e idioma: no documentadas en esta publicacion; se asume el comportamiento del modelo base, pero no se ha verificado.
- Restricciones de licencia: Llama 3.1 Community License, con obligaciones de atribucion ("Built with Llama") y sujeta a la Acceptable Use Policy de Meta; el uso comercial esta permitido bajo los terminos de dicha licencia.
- Compatibilidad: verificado con vLLM 0.25.0; otros motores de inferencia pueden no soportar el formato compressed-tensors `pack-quantized`.
- Integridad: el autor publica `ckpt_sha` y hashes por fichero en `SHA256SUMS`, pero no hay validacion independiente de los mismos.
- Popularidad muy baja (25 descargas, 0 likes) y fecha de creacion futura en los metadatos, lo que aconseja precaucion antes de adoptarlo en entornos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- Dataset de calibracion C4: https://huggingface.co/datasets/allenai/c4
