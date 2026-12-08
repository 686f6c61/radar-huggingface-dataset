# Sultang116/Qwen3-14B-GPTQ-W8A16-PTQ-LSS

## Resumen

Qwen3-14B-GPTQ-W8A16-PTQ-LSS es una versión cuantizada del modelo Qwen/Qwen3-14B, publicada por el usuario Sultang116. Se trata de una cuantización de solo pesos (weight-only) en formato GPTQ de 8 bits (W8A16), generada con llm-compressor y compressed-tensors y empaquetada para su uso con vLLM. El checkpoint conserva las activaciones en bfloat16 y mantiene la cabeza de salida (`lm_head`) sin cuantizar, lo que reduce el impacto sobre la calidad respecto al modelo original.

El modelo no introduce ninguna innovación arquitectónica propia: hereda íntegramente la arquitectura, el entrenamiento y las capacidades del Qwen3-14B original (14.768.307.200 parámetros). Su propósito declarado es servir como artefacto de investigación para estudiar cómo la cuantización post-entrenamiento (PTQ) afecta al comportamiento de los LLM en tareas de simulación social, como la predicción de respuestas a encuestas y de efectos de tratamiento. No está ajustado ni evaluado para otros usos.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint derivado con licencia Apache-2.0 que puede desplegarse directamente en vLLM con el kernel Marlin; por otro, advierte de que se trata de un artefacto de investigación con cero descargas y sin evaluación fuera de su dominio de estudio. El autor reporta una perplejidad de 8,641 en WikiText-2 frente a 8,643 del modelo base en bfloat16, una variación de -0,03 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | GPTQ W8A16: pesos int8, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16; formato compressed-tensors `pack-quantized` |
| Idiomas soportados | no disponible (los del modelo base Qwen3-14B) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-14B) |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized); compatible con vLLM |

## Arquitectura y entrenamiento

Este checkpoint no entrena un modelo nuevo: aplica cuantizacion post-entrenamiento GPTQ sobre Qwen/Qwen3-14B en la revision `40c069824f4251a91eefaf281ebe4c544efd3e18`. La receta concreta usa pesos de 8 bits con agrupacion de tamano 128, simetria estricta, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. Las activaciones permanecen en bfloat16 (weight-only), y la capa `lm_head` se excluye de la cuantizacion para preservar la calidad de la distribucion de salida.

El conjunto de calibracion es C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el autor verifico la carga y generacion con vLLM 0.25.0 usando el kernel Marlin. El repositorio incluye `recipe.yaml`, `agent30_build.json`, `SHA256SUMS` y un fingerprint de checkpoint (`ckpt_sha`) para verificacion de integridad.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-14B original, incluyendo modos de razonamiento con etiquetas think (segun la model card del modelo base, no verificadas en este checkpoint).
- Generacion de codigo y matematicas: capacidades propias de la familia Qwen3, no reevaluadas en esta version cuantizada.
- Soporte de tool calling y function calling: heredado del modelo base; no validado especificamente en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: heredado del modelo base; no validado en esta version.
- Capacidades multilingues: heredadas de Qwen3-14B; el autor no documenta evaluacion multilingue para esta cuantizacion.
- Capacidad especial: ninguna propia; el checkpoint esta orientado a experimentacion con PTQ en simulacion social.
- Inferencia eficiente en vLLM con kernel Marlin, gracias al formato compressed-tensors.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: el caso de uso declarado por el autor. Sirve para medir como GPTQ W8A16 altera el comportamiento del modelo en tareas de simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento) frente al modelo en bfloat16.
- Reproducibilidad de experimentos de PTQ: al incluir `recipe.yaml`, metadatos de build y hashes SHA-256, permite reconstruir y verificar el proceso de cuantizacion en un pipeline de investigacion.
- Despliegue de referencia en vLLM: el checkpoint se carga con `vllm serve` y el kernel Marlin, por lo que puede usarse como ejemplo funcional de cuantizacion W8A16 compatible con compressed-tensors.
- Evaluacion comparativa de kernels: util para comparar el rendimiento y la fidelidad de Marlin frente a otras rutas de inferencia sobre el mismo modelo base cuantizado.
- Benchmarking de perplejidad: el autor proporciona la metodologia (WikiText-2 raw test, ventanas de 2048 tokens no solapadas) y los resultados, lo que permite replicar la medicion en otros checkpoints.
- Base para estudios de sesgo y alucinacion bajo cuantizacion: permite analizar si la cuantizacion de 8 bits modifica sesgos o tasas de alucinacion respecto al modelo en bfloat16 en dominios acotados.

## Benchmarks y rendimiento

El autor solo reporta perplejidad de tokens en WikiText-2 raw test (ventanas de 2048 tokens no solapadas, siguiendo el protocolo de los papers de GPTQ y AWQ):

| Modelo | PPL de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-14B (bf16) | 8,643 | — |
| Este modelo (GPTQ W8A16) | 8,641 | -0,03 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,5 GB; con pesos int8 y activaciones bfloat16, se necesita aproximadamente esa cifra mas el espacio de cache KV y overhead del runtime. Una GPU de 24 GB (por ejemplo, RTX 4090 o L4) es un punto de partida razonable para contextos moderados; no hay mediciones publicadas.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor solo confirma compatibilidad con vLLM 0.25.0 y el kernel Marlin, que requiere GPUs NVIDIA con soporte de ese kernel.
- Cabe en GPU de consumo: probablemente si, en tarjetas de 24 GB o mas, aunque no esta verificado ni medido por el autor.
- Opciones de despliegue: vLLM (`vllm serve` o la API `LLM`), con compressed-tensors 0.19.0. No se documenta soporte para llama.cpp, Ollama, TGI u otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-14B GPTQ W8A16) | 14,77 B | no disponible | GPTQ W8A16, grupo 128 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-14B (bf16) | 14,77 B | no disponible | ninguna | Apache-2.0 | Hugging Face, modelo base de referencia |
| Otras cuantizaciones de Qwen3-14B (AWQ, GPTQ 4 bits, etc.) | 14,77 B | no disponible | segun checkpoint | Apache-2.0 (heredada) | no disponible en la informacion proporcionada |

La comparacion se limita al modelo base y a variantes de cuantizacion de la misma familia; no se dispone de datos de rendimiento en tareas para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social con PTQ.
- Sin evaluacion de tareas: no hay resultados de MMLU, HumanEval, GSM8K ni de tool calling en esta version cuantizada; las capacidades se asumen heredadas del modelo base.
- Calibracion solo en ingles: el conjunto C4 usado es en ingles, lo que puede afectar de forma desigual a idiomas distintos del ingles.
- Riesgo de alucinacion: heredado del modelo base y no medido tras la cuantizacion.
- Sesgos: no documentados para este checkpoint; los del modelo base no se reevaluan aqui.
- Licencia: Apache-2.0, lo que permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Madurez: cero descargas y cero likes en el momento de la consulta; sin comunidad ni soporte.
- Compatibilidad limitada: verificado solo con vLLM 0.25.0 y kernel Marlin; otros runtimes no estan documentados.
- Integridad: el autor publica `ckpt_sha` y `SHA256SUMS`, pero la verificacion corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion C4: https://huggingface.co/datasets/allenai/c4
- llm-compressor: no disponible en la informacion proporcionada
- compressed-tensors: no disponible en la informacion proporcionada
- vLLM: no disponible en la informacion proporcionada
