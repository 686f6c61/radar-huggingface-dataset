# Sultang116/Llama-3.1-8B-Instruct-GPTQ-W2A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-GPTQ-W2A16-PTQ-LSS es un checkpoint cuantizado a 2 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) con GPTQ en modalidad weight-only, es decir, los pesos se almacenan en enteros de 2 bits mientras que las activaciones permanecen en bfloat16 (W2A16). Forma parte de una bateria controlada de checkpoints (la coleccion PTQ-LSS) construida para un estudio sobre el efecto de la cuantizacion en simulacion social basada en LLM.

El modelo no esta pensado para uso practico. El propio autor lo etiqueta como "research record only": la perplejidad de tokens en WikiText-2 se dispara hasta 1621,0 frente a 7,216 del modelo base en bfloat16, y la precision MMLU 5-shot cae a 0,2383, practicamente el nivel de azar de una pregunta de cuatro opciones. Es, por tanto, un artefacto de investigacion para medir la degradacion a muy bajo ancho de bit, no un modelo desplegable en produccion.

La relevancia actual es metodologica: documenta de forma reproducible (receta, calibracion, huellas SHA-256) como un Llama 3.1 8B colapsa cuando se comprime a 2 bits con GPTQ, sirviendo de referencia negativa en estudios de cuantizacion extrema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados con GPTQ W2A16 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1: 128k, no confirmado en esta ficha) |
| Tipos de cuantizacion | GPTQ weight-only 2 bits (int2, group size 128, simetrico), activaciones bfloat16 |
| Idiomas soportados | no disponible (calibrado con C4 en ingles) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso de 8.030 millones de parametros. Sobre esa base se aplica GPTQ como cuantizacion post-entrenamiento, con pesos en enteros de 2 bits agrupados de 128 en 128, esquema simetrico, observer `memoryless_minmax`, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. La capa `lm_head` se mantiene en bfloat16. Las activaciones no se cuantizan.

Los datos de calibracion son 128 secuencias de 2048 tokens extraidas de C4 en ingles (ventanas aleatorias de 2048 tokens, siguiendo el cargador de C4 del paper de GPTQ). La herramienta de construccion es llm-compressor 0.14.0.1 con compressed-tensors 0.19.0, y la inferencia esta pensada para vLLM 0.25.0, que con este ancho de bit selecciona `HummingLinearKernel` (el kernel Marlin usado en W8A16/W4A16 solo soporta 4 y 8 bits). No hay informacion sobre RLHF/DPO adicional: se hereda el alineamiento del modelo base Instruct.

## Capacidades

- Generacion de texto y razonamiento: teoricamente heredadas del base, pero en la practica degradadas severamente por la cuantizacion a 2 bits.
- Codigo y matematicas: no evaluadas en la informacion disponible; el MMLU de 0,2383 sugiere un colapso general del conocimiento factual.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el checkpoint no esta evaluado para ello.
- Capacidades multilingues: no disponibles; la calibracion es solo en ingles.
- Capacidades especiales (thinking mode, vision, audio): ninguna; el modelo base no las tiene.

## Casos de uso

- Estudio de cuantizacion extrema: usar el checkpoint como celda W2A16 en una matriz controlada para medir la degradacion de perplejidad y accuracy frente a variantes W8/W6/W4/W3 y frente al bfloat16.
- Referencia negativa en publicaciones: citar el colapso a 2 bits como evidencia de que GPTQ weight-only no es viable por debajo de cierto umbral en modelos de 8B.
- Validacion de pipelines de cuantizacion: comprobar que la receta (llm-compressor, compressed-tensors, vLLM) produce artefactos reproducibles con huellas SHA-256 verificables.
- Pruebas de integracion de vLLM con `HummingLinearKernel`: validar el soporte de WNA16 a 2 bits en el runtime antes de desplegar otros checkpoints.
- Analisis de simulacion social: reproducir los experimentos del paper (prediccion de respuestas a encuestas y efectos de tratamiento) comparando contra el base bf16.
- Docencia e investigacion sobre cuantizacion: ejemplo practico de como el ancho de bit afecta a la fidelidad del modelo en tareas de multiple choice.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2) | Incremento PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (W2A16) | 1621,032 | +22365,12 % | 0,2383 | 34,91 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,0 GB; en vLLM con pesos empaquetados a 2 bits y activaciones bf16, el peso ronda los 2 GB mas overhead de runtime y cache KV.
- GPU recomendadas: cualquier GPU con soporte de vLLM 0.25.0 y suficiente memoria; una RTX 4090 (24 GB) o superior es mas que suficiente para el checkpoint.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas, dado el reducido tamano de pesos.
- Opciones de despliegue: vLLM (`vllm serve Sultang116/Llama-3.1-8B-Instruct-GPTQ-W2A16-PTQ-LSS`); llama.cpp/Ollama no estan indicados en la informacion disponible para este formato compressed-tensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | PPL WikiText-2 | MMLU | Licencia |
|---|---|---|---|---|---|
| Este modelo | 8,03B | GPTQ W2A16 | 1621,032 | 0,2383 | Llama 3.1 Community |
| Llama-3.1-8B-Instruct (bf16) | 8,03B | ninguna | 7,216 | 0,6827 | Llama 3.1 Community |
| Variantes W8A16/W4A16 de la coleccion PTQ-LSS | 8,03B | GPTQ/AWQ/RTN 8 y 4 bits | no disponible en esta ficha | no disponible en esta ficha | Llama 3.1 Community |

Las variantes W8A16 y W4A16 de la misma coleccion existen y son el punto de comparacion natural; sus cifras no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa: PPL 1621,0 (unas 225 veces el base) y MMLU 0,2383, a nivel de azar; no es util para tareas reales.
- El autor lo declara explicitamente como "research record only, not for practical use".
- Riesgo alto de alucinacion y de respuestas incoherentes por el colapso de los pesos a 2 bits.
- Calibracion solo en ingles (C4); comportamiento multilingue no evaluado.
- Licencia Llama 3.1 Community: uso comercial sujeto a los terminos de Meta y a la Acceptable Use Policy; requiere atribucion "Built with Llama".
- No hay garantia de que el checkpoint sea estable en versiones de vLLM distintas de 0.25.0 ni con otros kernels.
- Verificar integridad con `ckpt_sha` (`0f4782e16d36177ed9762d66b19ad85cba2946de058a86d21387c6227f1fbdcf`) y `SHA256SUMS` antes de usarlo en experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-GPTQ-W2A16-PTQ-LSS
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
