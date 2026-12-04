# Sultang116/Llama-3.1-8B-Instruct-AWQ-W4A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-AWQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion post-entrenamiento (PTQ) por pesos de 4 bits con activaciones en 16 bits (W4A16) mediante el algoritmo AWQ, empaquetada en formato compressed-tensors y pensada para su uso con vLLM. El modelo conserva la arquitectura y el comportamiento del Llama 3.1 8B Instruct original, pero reduce el peso de los pesos a aproximadamente 5,7 GB en el repositorio.

El checkpoint no es un modelo nuevo ni un fine-tuning: es una version comprimida del modelo base de Meta, creada como parte de un estudio sobre como la cuantizacion post-entrenamiento afecta al comportamiento de los LLM en simulacion social (por ejemplo, prediccion de respuestas a encuestas y de efectos de tratamiento). Por tanto, su interes tecnico reside en la receta de cuantizacion documentada y en las metricas de calidad reportadas, no en capacidades nuevas.

Es relevante ahora porque demuestra un flujo reproducible de cuantizacion AWQ con llm-compressor y compressed-tensors que se integra directamente en vLLM, con trazabilidad de la receta, hashes de integridad y una evaluacion de perplejidad y MMLU frente al modelo en bfloat16. Su adopcion, no obstante, es muy limitada (19 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados AWQ W4A16 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | AWQ weight-only 4 bits (int4), grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Llama 3.1 con 8.030 millones de parametros, en su variante Instruct afinada por Meta. Sobre esa base, el autor aplico cuantizacion AWQ de solo pesos: pesos en enteros de 4 bits con grupo de 128 y simetria, activaciones sin cuantizar en bfloat16, y la capa lm_head excluida de la cuantizacion y mantenida en bfloat16. El empaquetado usa compressed-tensors en formato pack-quantized.

La calibracion se realizo con datos C4 en ingles (allenai/c4, en/c4-train.00000-of-01024.json.gz), con 128 secuencias de 2048 tokens muestreadas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Los ajustes AWQ incluyen duo_scaling activado y n_grid 20, con los mapeos de suavizado por defecto (input_layernorm a q/k/v, v_proj a o_proj, post_attention_layernorm a gate/up, up_proj a down_proj). Durante la calibracion se aplico un cambio en memoria en AWQModifier._run_samples que conserva solo output[0], documentado en agent30_build.json. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y la carga y generacion se verificaron con vLLM 0.25.0.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del Llama 3.1 8B Instruct original.
- Respuesta a instrucciones en formato chat, con soporte de plantilla de chat de Llama 3.1.
- Generacion de codigo y resolucion de tareas de matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente en este checkpoint cuantizado).
- Capacidades multilingues del modelo base (el conjunto de idiomas no se detalla en la informacion disponible).
- No incorpora vision, audio ni modo thinking explicito; es un modelo de texto.
- No se ha validado ninguna capacidad adicional especifica de este checkpoint mas alla de la generacion con vLLM.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el proposito declarado del checkpoint es medir como la PTQ (RTN, GPTQ, AWQ a 8 y 4 bits) altera el comportamiento del LLM en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento, comparandolo con el modelo en bfloat16. Es su uso principal y el unico evaluado por el autor.
- Despliegue de bajo coste en vLLM: al ocupar aproximadamente 5,7 GB en disco, permite servir un Llama 3.1 8B Instruct en GPUs con menos VRAM que la version bfloat16, usando `vllm serve` con el identificador del repositorio.
- Prototipado de asistentes conversacionales: para entornos de desarrollo donde se necesita un modelo Instruct de 8B con contexto amplio y no se dispone de hardware para la version completa en bfloat16.
- Generacion de codigo en pipelines internos: el modelo base soporta generacion de codigo; la version cuantizada puede integrarse en herramientas de autocompletado o revision, asumiendo la perdida de calidad medida (MMLU al 96,91% de recuperacion).
- Evaluacion comparativa de tecnicas de compresion: sirve como referencia AWQ W4A16 frente a variantes RTN y GPTQ del mismo estudio, con receta y hashes reproducibles.
- Experimentacion academica con modelos abiertos: util para trabajos que necesiten un Llama 3.1 8B Instruct ligero y con trazabilidad de integridad (SHA256SUMS y ckpt_sha).

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, medidos sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens) y MMLU 5-shot, relativos al modelo base en bfloat16:

| Modelo | Perplejidad de token | Incremento de PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (AWQ W4A16) | 7,747 | +7,37% | 0,6616 | 96,91% |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB solo para pesos; con cache KV y overhead de vLLM, el consumo real sera mayor y dependera de la longitud de contexto y del tamano de lote.
- GPU recomendadas: A100, H100 o L40S para produccion; tambien cabe en GPUs de consumo con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o superiores, siempre que se ajuste el contexto y el lote.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para contextos moderados; para contextos largos se recomienda 12-16 GB.
- Opciones de despliegue: vLLM 0.25.0 (verificado por el autor); el formato compressed-tensors pack-quantized esta pensado para vLLM. No se documenta soporte en llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (AWQ W4A16) | 8,03B | AWQ int4 W4A16 | no disponible | 0,6616 (5-shot) | Llama 3.1 Community | Hugging Face, 19 descargas |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8,03B | ninguna | no disponible en la informacion | 0,6827 (5-shot) | Llama 3.1 Community | Hugging Face, oficial de Meta |
| Otras variantes PTQ del mismo estudio (RTN, GPTQ a 8 y 4 bits) | 8,03B | RTN / GPTQ | no disponible | no disponible | Llama 3.1 Community | Referenciadas en el estudio, no detalladas |

No se dispone de datos de benchmarks de las variantes RTN y GPTQ del estudio en la informacion proporcionada, por lo que la comparacion cuantitativa con ellas no es posible.

## Limitaciones y advertencias

- Perdida de calidad medible: incremento de perplejidad del +7,37% y recuperacion de MMLU del 96,91% respecto al modelo base en bfloat16; no es equivalente al original.
- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para otros usos distintos de la simulacion social.
- Riesgo de alucinacion: heredado del modelo base y potencialmente agravado por la cuantizacion de 4 bits.
- Sesgos conocidos: no documentados especificamente para este checkpoint; se heredan los del Llama 3.1 8B Instruct.
- Limitaciones de idioma: el conjunto de idiomas no esta detallado; la calibracion se hizo solo con C4 en ingles, lo que puede afectar mas a idiomas no ingleses.
- Restricciones de licencia: Llama 3.1 Community License, con obligacion de cumplir la Acceptable Use Policy de Llama 3.1; revisar los terminos para uso comercial.
- Adopcion muy baja y autor individual: 19 descargas y 0 likes; no hay validacion independiente de la calidad mas alla de las metricas del autor.
- Soporte de herramientas limitado: solo se verifico la carga con vLLM 0.25.0; no se documenta compatibilidad con otros runtimes.
- El campo de pipeline no esta disponible y la fecha de creacion registrada (2026-11-30) resulta anomala, por lo que conviene verificar la procedencia antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- Herramienta de cuantizacion (llm-compressor): no disponible en la informacion proporcionada
- Repositorio de compressed-tensors: no disponible en la informacion proporcionada
