# Sultang116/Llama-3.1-8B-Instruct-GPTQ-W4A16-PTQ-LSS

## Resumen

Este checkpoint es una cuantizacion GPTQ de solo pesos (W4A16) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el usuario Sultang116. No se trata de un modelo nuevo entrenado desde cero, sino de una version comprimida del Llama 3.1 8B Instruct de Meta, pensada como una celda dentro de un estudio controlado sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulaciones sociales basadas en LLM.

El modelo conserva la arquitectura transformer decoder-only del Llama 3.1 original, con 8.030.261.248 parametros totales, pero almacena los pesos en enteros de 4 bits con grupo de 128 y simetria, dejando las activaciones en bfloat16. La capa `lm_head` se mantiene en bfloat16 para preservar la calidad de la proyeccion final. El resultado es un repositorio de 5,7 GB frente a los aproximadamente 16 GB del modelo en bfloat16.

Su relevancia es fundamentalmente metodologica: forma parte de una coleccion (PTQ-LSS) donde todos los checkpoints comparten receta, datos de calibracion y versiones de herramientas, variando solo el metodo (RTN, GPTQ, AWQ), el numero de bits y el modelo base. Esto permite aislar el efecto de la cuantizacion sobre el comportamiento del modelo. Esta etiquetado explicitamente como checkpoint de investigacion y no esta ajustado ni evaluado para otros usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1, 128k, no confirmada en la card) |
| Tipos de cuantizacion | GPTQ W4A16: pesos int4, grupo 128, simetrico, observer memoryless_minmax; activaciones bfloat16 |
| Idiomas soportados | no disponible (calibrado con C4 en ingles) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct en su revision `0e9e39f249a16976918f6564b8830bc894c89659`, un transformer decoder-only con atencion causal estandar. Sobre el se aplico cuantizacion GPTQ de solo pesos: los pesos se almacenan en enteros de 4 bits con tamaño de grupo 128, simetria activada, observer `memoryless_minmax`, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. Las activaciones permanecen en bfloat16 (A16) y la capa `lm_head` queda excluida de la cuantizacion, manteniendose en bfloat16.

La calibracion se realizo con el dataset C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), usando 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico para cargar y generar con vLLM 0.25.0. No hubo entrenamiento adicional, RLHF ni DPO: es exclusivamente un proceso de compresion post-entrenamiento sobre el modelo ya instruido de Meta.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del Llama 3.1 8B Instruct original.
- Razonamiento y respuesta a instrucciones en formato chat (el base es un modelo instruct).
- Generacion de codigo y matematicas, en la medida en que lo soporta el modelo base.
- Soporte de tool calling y function calling, heredado del base Instruct.
- Capacidades multilingues del base Llama 3.1 (no verificadas ni documentadas en esta card).
- No incluye vision, audio ni modo thinking explicito.
- Orientado a simulacion social: respuesta a encuestas y prediccion de efectos de tratamiento, segun el uso previsto declarado.

## Casos de uso

- Estudio de cuantizacion controlada: usar este checkpoint como una celda del grid PTQ-LSS para medir como el metodo y el numero de bits afectan al comportamiento del modelo frente al bfloat16, manteniendo constantes receta y calibracion.
- Simulacion social y de encuestas: replicar experimentos de respuesta a encuestas y prediccion de efectos de tratamiento, el escenario para el que fue creado, comparando resultados con el base bf16.
- Despliegue con vLLM en memoria reducida: servir el modelo con `vllm serve` aprovechando el formato compressed-tensors para ocupar menos VRAM que el bf16.
- Prototipado de agentes conversacionales: usar el modelo como backend de chat multi-turno en entornos de desarrollo donde el ahorro de memoria importa mas que la calidad maxima.
- Evaluacion de robustez a la compresion: medir la degradacion en perplejidad y MMLU (+5,73% de PPL, 96,49% de recuperacion en MMLU) y extrapolarla a otras tareas.
- Reproducibilidad de pipelines de cuantizacion: servir de referencia verificable gracias al fingerprint `ckpt_sha` y a los hashes por fichero en `SHA256SUMS`.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre WikiText-2 raw test (ventanas de 2048 tokens) y MMLU 5-shot:

| Modelo | Token PPL | Aumento de PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo | 7,629 | +5,73% | 0,6587 | 96,49% |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 5,7 GB en int4; con overhead de activaciones y cache KV en bfloat16, el consumo practico ronda los 7-9 GB segun longitud de contexto y batch.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM para contextos moderados.
- Opciones de despliegue: vLLM (verificado con 0.25.0, formato compressed-tensors); llama.cpp y Ollama no estan confirmados para este formato `pack-quantized`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GPTQ W4A16) | 8,03B | no disponible | safetensors compressed-tensors int4 | Llama 3.1 Community | Hugging Face, 25 descargas |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8,03B | 128k (segun Meta) | safetensors bf16 | Llama 3.1 Community | Hugging Face, ampliamente usado |
| Otras celdas de la coleccion PTQ-LSS (RTN / AWQ, 4 y 8 bits) | 8,03B | no disponible | safetensors compressed-tensors | Llama 3.1 Community | Coleccion Sultang116 en Hugging Face |

No se dispone de datos de rendimiento de las alternativas dentro de la informacion proporcionada mas alla de la comparacion con el base bf16.

## Limitaciones y advertencias

- Checkpoint de investigacion: no esta ajustado ni evaluado para usos distintos de la simulacion social; su uso en produccion no esta validado.
- Degradacion medible frente al bf16: +5,73% de perplejidad y 96,49% de recuperacion en MMLU, con posible perdida adicional en tareas no medidas.
- Riesgo de alucinacion heredado del modelo base, potencialmente amplificado por la cuantizacion.
- Idiomas: la calibracion se hizo solo con C4 en ingles; el comportamiento multilingue no esta documentado ni verificado.
- Sesgos: no se documentan evaluaciones de sesgo; se heredan los del Llama 3.1 Instruct de Meta.
- Licencia Llama 3.1 Community: uso comercial permitido bajo condiciones, con obligacion de cumplir la Acceptable Use Policy y mantener los avisos de licencia.
- Formato especifico `pack-quantized` de compressed-tensors: puede no ser compatible con todos los runtimes; verificado solo con vLLM 0.25.0.
- Longitud de contexto no confirmada en la card; conviene validar el comportamiento en contextos largos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
