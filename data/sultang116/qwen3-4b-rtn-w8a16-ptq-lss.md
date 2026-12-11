# Sultang116/Qwen3-4B-RTN-W8A16-PTQ-LSS

## Resumen

Qwen3-4B-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado derivado de Qwen/Qwen3-4B, publicado por el usuario Sultang116. Se trata de una cuantización de solo pesos (weight-only) mediante RTN (round-to-nearest, sin calibración) a 8 bits, dejando las activaciones en bfloat16. El modelo conserva la arquitectura y los 4.022.468.096 parámetros del modelo base; lo que cambia es la representación numérica de los pesos, no la topología.

El checkpoint no se ha creado como un modelo de propósito general, sino como una celda de una cuadrícula experimental controlada para estudiar cómo la cuantización post-entrenamiento (PTQ) afecta al comportamiento de modelos usados en simulación social: predicción de respuestas a encuestas y estimación de efectos de tratamiento. Forma parte de la colección PTQ-LSS, donde todos los checkpoints comparten receta, datos de calibración y versiones de herramientas, variando únicamente el método (RTN/GPTQ/AWQ), el ancho de bits y el modelo base.

Su relevancia es metodológica: ofrece una referencia reproducible con huella criptográfica verificable y una medición de degradación de perplejidad (+0,48 % sobre bf16 en WikiText-2), lo que permite aislar el efecto de la cuantización en estudios comparativos. No está ajustado ni evaluado para otros usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | W8A16: pesos int8 simétricos por grupo (group size 128), activaciones bfloat16; `lm_head` excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint Qwen/Qwen3-4B en la revisión `1cfa9a7208912126459214e8b04321603b3df60c`. La arquitectura subyacente es la del modelo base (transformer decoder-only de Qwen3); esta ficha no dispone de detalles adicionales sobre capas, atención o composición del dataset de preentrenamiento del original.

La receta de cuantización es RTN (round-to-nearest) sin datos de calibración, con observador `memoryless_minmax`, cuantización simétrica por grupo de 128 elementos y `lm_head` excluido de la cuantización. Las activaciones permanecen en bfloat16, por lo que el esquema es weight-only (A16). El proceso se realizó con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se validó para cargar y generar con vLLM 0.25.0 usando el kernel Marlin. No hubo entrenamiento adicional, RLHF ni DPO: es una transformación numérica del modelo base.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3-4B original, si bien no se han evaluado en este checkpoint.
- Generación de código y matemáticas: presumiblemente equivalentes al base, sin evaluación específica publicada para esta variante.
- Tool calling / function calling: no evaluado en este checkpoint; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no evaluado en este checkpoint.
- Capacidades multilingües: no documentadas en la información disponible.
- Capacidades especiales (modo thinking, visión, audio): no documentadas para este checkpoint; cualquier capacidad del base no ha sido verificada aquí.
- Inferencia eficiente: compatible con vLLM y kernel Marlin, lo que permite servir el modelo con pesos de 8 bits.

## Casos de uso

- Estudio de simulación social: el caso de uso declarado por el autor. Se emplea para predecir respuestas a encuestas y estimar efectos de tratamiento, comparando el comportamiento frente al modelo bf16 para medir el impacto de la cuantización.
- Ablación controlada de cuantización: sirve como celda de referencia RTN-W8 dentro de la cuadrícula PTQ-LSS, permitiendo aislar el efecto del método y del ancho de bits frente a GPTQ y AWQ.
- Validación de pipelines de cuantización: útil para verificar que una receta RTN con llm-compressor y compressed-tensors produce checkpoints que cargan correctamente en vLLM con kernel Marlin.
- Reproducibilidad de experimentos: la huella `ckpt_sha` y los hashes por fichero permiten comprobar la integridad de los pesos en estudios replicables.
- Despliegue de bajo coste en investigación: al ocupar 4,5 GB en el repositorio, permite servir un modelo de 4B con pesos de 8 bits en GPUs de gama media para experimentos internos.
- Docencia y formación: como ejemplo práctico de cuantización weight-only y de cómo medir la degradación con perplejidad en WikiText-2.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw, ventanas de 2048) | Incremento de PPL |
|---|---|---|
| Qwen3-4B (bf16) | 13.645 | — |
| Qwen3-4B-RTN-W8A16-PTQ-LSS | 13.712 | +0,48 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 4 GB (4,5 GB de repositorio, con `lm_head` en bf16); con caché KV y overhead de runtime, se recomienda al menos 6-8 GB de VRAM para contextos moderados.
- GPU recomendadas: A100, H100 o L40S para serving con vLLM; también válidas GPUs consumer con suficiente VRAM.
- ¿Cabe en GPU consumer? Sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090), siempre que el contexto y el tamaño de lote no sean grandes.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin es la ruta validada por el autor. No se documenta compatibilidad con llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-RTN-W8A16-PTQ-LSS | 4,02 B | no disponible | W8A16, RTN | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (bf16) | 4,02 B | no disponible | ninguna | Apache-2.0 | Hugging Face |
| Otras celdas de la colección PTQ-LSS (GPTQ/AWQ, 8 y 4 bits) | 4,02 B y otros bases | no disponible | GPTQ/AWQ | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, más allá de la comparación de perplejidad con el base bf16.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no está ajustado ni evaluado para usos distintos de la simulación social.
- Degradación por cuantización: la perplejidad aumenta un 0,48 % frente a bf16; el impacto en tareas concretas (razonamiento, código) no se ha medido.
- Sesgos: no documentados para este checkpoint; hereda los del modelo base, no evaluados aquí.
- Riesgo de alucinación: no evaluado en esta variante; presente en el modelo base en la medida en que lo esté.
- Idiomas: no se especifican los idiomas soportados en la información disponible.
- Licencia: Apache-2.0, lo que permite uso comercial, pero al ser un derivado cuantizado conviene conservar los avisos de licencia del modelo base.
- Compatibilidad: la ruta validada es vLLM 0.25.0 con kernel Marlin; otros runtimes no están verificados.
- Integridad: conviene comprobar `ckpt_sha` y `SHA256SUMS` antes de usar el checkpoint en experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-RTN-W8A16-PTQ-LSS
- Colección PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
