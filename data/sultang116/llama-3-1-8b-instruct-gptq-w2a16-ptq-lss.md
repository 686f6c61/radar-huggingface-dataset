# Sultang116/Llama-3.1-8B-Instruct-GPTQ-W2A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-GPTQ-W2A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) con GPTQ en modo weight-only de 2 bits (W2A16): los pesos se almacenan como enteros de 2 bits con grupo de 128 y simetria, mientras que las activaciones permanecen en bfloat16. El modelo se creo como parte de un estudio (paper en revision) sobre como la cuantizacion afecta a simulaciones sociales basadas en LLM, dentro de una extension de anchos de bit (W6A16, W3A16, W2A16) sobre los checkpoints principales W8A16 y W4A16.

La relevancia de esta ficha es fundamentalmente documental y de investigacion: el propio autor advierte de que es un registro de investigacion y no debe usarse en produccion. La degradacion es severa: la perplejidad de tokens en WikiText-2 sube de 7,216 (bf16) a 1621,032, y la precision MMLU 5-shot cae a 0,2383, practicamente el nivel de azar de una pregunta de cuatro opciones (0,25). El checkpoint sirve como evidencia empirica del limite practico de la cuantizacion a 2 bits en modelos de 8B.

Arquitectonicamente hereda el transformer decoder-only denso de Llama 3.1 8B Instruct, con 8.030.261.248 parametros totales. El repositorio ocupa 4,0 GB y se distribuye en formato compressed-tensors pack-quantized sobre safetensors, pensado para ejecutarse con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1 8B Instruct, 128k tokens, no confirmada en la model card) |
| Tipos de cuantizacion | GPTQ weight-only W2A16: pesos int2, grupo 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head excluido en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors pack-quantized |
| Herramientas de construccion | llm-compressor 0.14.0.1, compressed-tensors 0.19.0 |
| Runtime recomendado | vLLM 0.25.0 (kernel HummingLinearKernel) |
| Tamano del repositorio | 4,0 GB |
| Revision del modelo base | 0e9e39f249a16976918f6564b8830bc894c89659 |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct, un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y RoPE, afinado por instrucciones mediante SFT y RLHF por Meta. Sobre ese checkpoint se aplico GPTQ weight-only a 2 bits con `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`, usando como calibracion 128 secuencias de 2048 tokens de C4 en ingles (ventanas aleatorias de 2048 tokens, segun el cargador C4 del paper de GPTQ). No hay reentrenamiento ni destilacion: es una cuantizacion post-entrenamiento pura.

La innovacion tecnica relevante no esta en el modelo sino en el pipeline: el uso de compressed-tensors pack-quantized y la seleccion por parte de vLLM de `HummingLinearKernel` para WNA16, ya que el kernel Marlin empleado en los checkpoints W8A16/W4A16 solo soporta pesos de 4 y 8 bits. El autor documenta la receta exacta en `recipe.yaml` y los metadatos de construccion en `agent38_build.json`, ademas de un fingerprint del checkpoint (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generacion de texto y razonamiento: teoricamente heredadas del base, pero en la practica degradadas de forma severa por la cuantizacion a 2 bits.
- Codigo y matematicas: no evaluadas en la model card; no se debe asumir un rendimiento util.
- Tool calling / function calling: no documentado para este checkpoint; el base lo soporta, pero la cuantizacion no ha sido validada para ello.
- Soporte de agentes y razonamiento multi-paso: no documentado ni evaluado.
- Capacidades multilingues: no disponibles; la calibracion se hizo solo con C4 en ingles.
- Capacidades especiales: no dispone de vision ni audio; no se menciona modo thinking.
- Uso previsto: exclusivamente como registro de investigacion para medir el impacto de PTQ en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento).

## Casos de uso

- Estudio empirico del limite de la cuantizacion a 2 bits: usar el checkpoint como punto de comparacion frente a los checkpoints W8A16, W6A16, W4A16 y W3A16 del mismo estudio para cuantificar la perdida de calidad en funcion del ancho de bit.
- Analisis de robustez de simulaciones sociales: reproducir las tareas de prediccion de respuestas a encuestas y de efectos de tratamiento del paper y medir como cambia el comportamiento frente al base bf16.
- Validacion de pipelines de cuantizacion: servir como caso de prueba de llm-compressor y compressed-tensors en configuraciones W2A16 con kernel HummingLinearKernel en vLLM.
- Pruebas de integracion de vLLM: verificar el arranque, la carga de pesos pack-quantized y el rendimiento del kernel HummingLinearKernel en entornos de evaluacion.
- Docencia y divulgacion: ilustrar de forma cuantitativa por que 2 bits es un umbral practico para modelos de 8B, con cifras concretas de perplejidad y MMLU.
- Auditoria de integridad de checkpoints: usar `SHA256SUMS` y `ckpt_sha` como ejemplo de verificacion de artefactos cuantizados en un registro de investigacion.
- No se recomienda ningun caso de uso en produccion, atencion al cliente, generacion de codigo ni despliegue real.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens en WikiText-2 raw con ventanas no solapadas de 2048 tokens; MMLU 5-shot):

| Modelo | PPL de tokens | Incremento de PPL | MMLU | Recuperacion de MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (W2A16) | 1621,032 | +22365,12 % | 0,2383 | 34,91 % |

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 4,0 GB; con overhead de activaciones en bfloat16 y cache KV, el consumo real dependera de la longitud de contexto y del batch. Como referencia, un checkpoint int2 de 8B requiere del orden de 2 GB para pesos mas overhead, pero no se dispone de mediciones publicadas.
- GPU recomendadas: no especificadas en la model card. Por tamano, cabria en GPUs consumer con suficiente VRAM, pero el kernel HummingLinearKernel de vLLM 0.25.0 puede imponer requisitos de compatibilidad no documentados.
- Cabe en GPU consumer: previsiblemente si por tamano de pesos, aunque no hay confirmacion oficial ni pruebas publicadas.
- Opciones de despliegue: vLLM 0.25.0 es el runtime documentado (`vllm serve Sultang116/Llama-3.1-8B-Instruct-GPTQ-W2A16-PTQ-LSS`). No se documenta soporte en llama.cpp, Ollama ni TGI; el formato compressed-tensors pack-quantized no es directamente compatible con esos runtimes sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU 5-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (W2A16) | 8,03B | no disponible | GPTQ int2 weight-only | 0,2383 | Llama 3.1 Community | Hugging Face |
| Llama-3.1-8B-Instruct (bf16) | 8,03B | 128k (segun model card de Meta) | ninguna | 0,6827 | Llama 3.1 Community | Hugging Face |
| Checkpoints W8A16 / W4A16 del mismo estudio | 8,03B | no disponible | GPTQ int8 / int4 weight-only | no disponible en la informacion proporcionada | Llama 3.1 Community | Referenciados en el estudio, no enlazados en la model card |

No se dispone de datos de benchmarks de los checkpoints W8A16, W6A16, W4A16 y W3A16 del mismo estudio en la informacion proporcionada, por lo que la comparativa cuantitativa completa no es posible.

## Limitaciones y advertencias

- Degradacion severa de calidad: PPL de 1621,032 frente a 7,216 del base bf16 (unas 225 veces mayor) y MMLU en 0,2383, por debajo del azar de cuatro opciones (0,25). El modelo no es util para tareas reales.
- El propio autor lo etiqueta como "research record only, not for practical use".
- Riesgo elevado de alucinacion y de salidas incoherentes derivado de la cuantizacion a 2 bits.
- Calibracion unicamente en ingles (C4 en ingles); el comportamiento en otros idiomas, incluido el castellano, no esta evaluado y previsiblemente sera peor.
- No evaluado para tool calling, agentes, codigo, matematicas ni vision; no se debe asumir ninguna de esas capacidades.
- Restricciones de licencia: Llama 3.1 Community License, con obligacion de cumplir la Acceptable Use Policy de Llama 3.1; el uso comercial esta sujeto a los terminos de dicha licencia.
- Requiere vLLM 0.25.0 y el kernel HummingLinearKernel; no hay soporte documentado en otros runtimes, lo que limita su portabilidad.
- Sin descargas ni likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- El checkpoint forma parte de un paper en revision; los resultados pueden cambiar en la version final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-GPTQ-W2A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo del estudio (anonimo, en revision): https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
