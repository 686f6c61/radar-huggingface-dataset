# Sultang116/Llama-3.1-8B-Instruct-GPTQ-W3A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-GPTQ-W3A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos con GPTQ a 3 bits (W3A16), es decir, los pesos se almacenan como enteros de 3 bits con grupo de 128 y simetria, mientras que las activaciones permanecen en bfloat16. El checkpoint forma parte de una coleccion controlada (PTQ-LSS) construida para un estudio sobre como la cuantizacion afecta al comportamiento de LLMs en simulacion social.

El modelo no introduce arquitectura nueva: hereda la del Llama 3.1 8B Instruct de Meta (transformer denso, 8.030.261.248 parametros). Su interes es metodologico: es una celda mas de una rejilla experimental que varia metodo (RTN, GPTQ, AWQ), ancho de bits (8, 6, 4, 3 y 2) y modelo base, manteniendo receta, datos de calibracion y versiones de herramientas. La model card reporta la degradacion de calidad frente al base bf16, lo que permite evaluar el coste real de bajar a 3 bits.

Es relevante ahora por dos motivos: por un lado, demuestra el uso de formato compressed-tensors con vLLM 0.25.0 y el kernel HummingLinearKernel para WNA16 a 3 bits (Marlin solo soporta 4 y 8 bits); por otro, advierte de que la perdida de calidad a 3 bits es notable (PPL +34,69%, recuperacion de MMLU del 84,69% respecto a bf16), lo que lo convierte en una referencia util para decidir si merece la pena ese ancho de bits en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), pesos cuantizados W3A16 con GPTQ |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | W3A16: pesos int3, grupo 128, simetrico, observer memoryless_minmax; activaciones bfloat16; `lm_head` excluido en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (calibracion en C4 ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` (libreria vllm) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B Instruct original: un transformer denso con atencion por grupos (GQA) y decodificacion autorregresiva. No hay cambios estructurales; la unica transformacion es la cuantizacion de pesos. El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, aplicando GPTQ con `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. Los pesos se empaquetan como enteros de 3 bits con estrategia de grupo de tamano 128 y cuantizacion simetrica, usando el observer `memoryless_minmax`. La capa `lm_head` se mantiene en bfloat16 para preservar la calidad de la proyeccion final.

Los datos de calibracion son 128 secuencias de 2048 tokens extraidas de C4 en ingles (`allenai/c4`, `en/c4-train.00000-of-01024.json.gz`), con ventanas aleatorias de 2048 tokens siguiendo el cargador C4 del paper de GPTQ. No se realizo ningun ajuste fino posterior ni RLHF adicional sobre el checkpoint cuantizado: es una transformacion puramente post-entrenamiento sobre el base bf16 en la revision `0e9e39f249a16976918f6564b8830bc894c89659`. El checkpoint incluye un fingerprint de integridad (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del Llama 3.1 8B Instruct base.
- Instrucciones y dialogo multi-turno (modelo Instruct).
- Soporte de tool calling / function calling, segun las capacidades del base.
- Capacidades multilingues del base (no verificadas especificamente en este checkpoint cuantizado).
- Inferencia eficiente en vLLM con el kernel HummingLinearKernel para WNA16 a 3 bits.
- No incluye vision, audio ni modo de razonamiento extendido (thinking mode).
- No esta ajustado ni evaluado para tareas distintas de la simulacion social objeto del estudio.

## Casos de uso

- Estudio de robustez frente a cuantizacion: sirve como punto de comparacion controlado frente a los checkpoints W8A16, W6A16, W4A16 y W2A16 de la misma coleccion para medir el impacto del ancho de bits en tareas de simulacion social.
- Simulacion social y prediccion de respuestas a encuestas: el checkpoint se construyo especificamente para medir como la PTQ altera tareas de survey-response y estimacion de efectos de tratamiento, por lo que es adecuado para replicar esos experimentos.
- Evaluacion de calidad en pipelines de investigacion: util para validar metricas de perplejidad y MMLU antes de adoptar 3 bits en un despliegue real.
- Despliegue con restricciones severas de memoria: al ocupar el repo 4,8 GB, permite servir un 8B en entornos donde un bf16 (unos 16 GB) no cabe, a costa de la degradacion documentada.
- Pruebas de integracion con vLLM: sirve para verificar el soporte de HummingLinearKernel y compressed-tensors WNA16 a 3 bits en pipelines de serving.
- Referencia negativa en seleccion de cuantizacion: util para justificar por que 4 u 8 bits suelen ser el punto de equilibrio en produccion frente a 3 bits.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2) | Incremento PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (W3A16 GPTQ) | 9,719 | +34,69% | 0,5781 | 84,69% |

Mediciones de la model card: perplejidad por token en WikiText-2 raw test con ventanas no solapadas de 2048 tokens y precision MMLU 5-shot, relativas al base bf16 en la revision indicada. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 4,8 GB, por lo que los pesos en int3 ocupan aproximadamente ese orden; con cache KV y overhead de vLLM conviene reservar al menos 6-8 GB para contextos moderados.
- GPU recomendadas: A100, H100 o L40S para serving con vLLM; tambien cabe en GPUs consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070, RTX 4090).
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM, siempre que el contexto y el batch sean moderados.
- Opciones de despliegue: vLLM 0.25.0 es la opcion documentada (`vllm serve`); el formato compressed-tensors `pack-quantized` esta pensado para vLLM. No se documenta soporte en llama.cpp, Ollama ni TGI para este formato concreto.
- Kernel: vLLM selecciona `HummingLinearKernel` para compressed-tensors WNA16; el kernel Marlin usado en W8A16/W4A16 solo soporta 4 y 8 bits.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (W3A16 GPTQ) | 8,03B | no disponible | PPL 9,719; MMLU 0,5781 | llama3.1 | Hugging Face, vLLM |
| Llama-3.1-8B-Instruct (bf16) | 8,03B | no disponible | PPL 7,216; MMLU 0,6827 | llama3.1 | Hugging Face |
| Otros checkpoints PTQ-LSS W4A16/W8A16 | 8,03B | no disponible | no disponible en esta ficha | llama3.1 | Coleccion PTQ-LSS |
| Checkpoints PTQ-LSS W2A16 | 8,03B | no disponible | no disponible en esta ficha | llama3.1 | Coleccion PTQ-LSS |

La comparacion directa disponible es con el base bf16 y con las otras celdas de la misma coleccion (W8A16, W6A16, W4A16, W2A16), que comparten receta y calibracion. No se dispone de datos de benchmarks frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad documentada: perplejidad +34,69% y recuperacion de MMLU del 84,69% respecto a bf16; a 3 bits la perdida es sustancial y no apta para tareas sensibles a la precision.
- Checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe asumirse comportamiento equivalente al base en produccion.
- Riesgo de alucinacion: heredado del base y potencialmente agravado por la cuantizacion agresiva.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del Llama 3.1 8B Instruct.
- Limitaciones de contexto e idioma: no verificadas en este checkpoint; la calibracion se hizo solo con C4 en ingles, lo que puede afectar de forma desigual a otros idiomas.
- Restricciones de licencia: Llama 3.1 Community License, con obligacion de cumplir la Acceptable Use Policy de Llama 3.1; revisar `LICENSE`, `USE_POLICY.md` y `NOTICE`.
- Soporte de herramientas limitado: el formato compressed-tensors `pack-quantized` a 3 bits esta pensado para vLLM 0.25.0; no hay evidencia de soporte en otros motores de inferencia.
- Integridad: verificar `ckpt_sha` y `SHA256SUMS` antes de usar el checkpoint en experimentos reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-GPTQ-W3A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
