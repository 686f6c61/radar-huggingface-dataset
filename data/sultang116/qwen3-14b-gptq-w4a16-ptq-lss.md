# Sultang116/Qwen3-14B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-14B-GPTQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-14B, publicado por el usuario Sultang116 (identidad anonimizada para revisión) como parte de un conjunto controlado de experimentos sobre cuantización post-entrenamiento. No es un modelo nuevo: es una derivación del Qwen3-14B original de Alibaba Qwen, cuantizado a 4 bits en pesos con GPTQ y activaciones en bfloat16 (esquema W4A16). Su propósito es servir como variable independiente en un estudio sobre cómo la cuantización afecta el comportamiento de modelos usados en simulación social (predicción de respuestas a encuestas y efectos de tratamiento).

El modelo base Qwen3-14B es un transformer denso de 14.768.307.200 parámetros con capacidades de razonamiento, código, matemáticas y multilingüismo, y ventana de contexto de 32.768 tokens (extensible hasta 131.072 mediante YaRN). Esta versión cuantizada conserva la arquitectura y el tokenizador intactos, pero reduce el peso del repositorio a 9,9 GB y permite servir el modelo con vLLM usando el kernel Marlin.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con 26 descargas, sin pipeline declarado y sin evaluación fuera del estudio para el que fue creado. Su interés práctico radica en que demuestra un flujo reproducible de cuantización GPTQ W4A16 con receta, datos de calibración y huellas de integridad documentadas, lo que lo convierte en un ejemplo útil para quien quiera replicar el proceso sobre Qwen3-14B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-14B |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en esta ficha; el modelo base Qwen3-14B soporta 32.768 tokens nativos (131.072 con YaRN) |
| Tipos de cuantizacion | GPTQ weight-only W4A16: pesos int4, grupo de 128, simétrico, observer memoryless_minmax; activaciones bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponible en la model card del checkpoint; hereda los del modelo base Qwen3-14B |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-14B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; compatible con vLLM |

## Arquitectura y entrenamiento

El checkpoint mantiene la arquitectura del Qwen3-14B original: un transformer denso con atención completa, sin mezcla de expertos. La model card no describe la arquitectura interna del modelo base, por lo que los detalles sobre número de capas, dimensión oculta o configuración de atención no están disponibles en la información proporcionada. Lo que sí se documenta es el proceso de cuantización, que es el objeto real de este artefacto.

La cuantización se realizó con GPTQ sobre los pesos en bfloat16 del Qwen3-14B en la revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`. Los parámetros concretos son: 4 bits por peso con tipo entero, estrategia de grupo con tamaño 128, simetría activada, observer `memoryless_minmax`, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. La capa `lm_head` se excluyó de la cuantización y se mantiene en bfloat16. Los datos de calibración son C4 en inglés (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraídas como ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se validó con vLLM 0.25.0 usando el kernel Marlin.

La innovación metodológica no está en el modelo sino en el diseño experimental: todos los checkpoints de la colección PTQ-LSS se generaron desde los modelos base en bfloat16 con la misma receta, los mismos datos de calibración y las mismas versiones de herramientas, variando únicamente el método (RTN, GPTQ, AWQ), el ancho de bits (8 y 4) y el modelo base. Cada tarjeta reporta la revisión base, la calidad relativa al bf16 y una huella de integridad (`ckpt_sha`), lo que permite comparaciones controladas entre celdas de la matriz.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3-14B base, incluyendo modos de razonamiento extendido con etiquetas think (según la documentación del modelo original; no verificadas en esta ficha).
- Generación de código y matemáticas: el Qwen3-14B base está entrenado para tareas de programación y resolución de problemas matemáticos; esta versión cuantizada conserva esas capacidades con una degradación medida de +1,86 % en perplejidad.
- Soporte multilingüe: no documentado en la model card del checkpoint; depende del modelo base.
- Tool calling y function calling: no documentado en la model card del checkpoint; el modelo base Qwen3-14B lo soporta según su documentación oficial.
- Razonamiento multi-paso y uso como agente: no evaluado en este checkpoint; la model card restringe el uso previsto a investigación en simulación social.
- Capacidades especiales (visión, audio): no disponibles; el Qwen3-14B es un modelo de texto.
- Inferencia eficiente: compatible con vLLM 0.25.0 y kernel Marlin, lo que permite despliegue con pesos int4 y activaciones bf16.

## Casos de uso

- Estudio de cuantización controlada: el caso de uso principal y documentado. Se emplea como una celda de la matriz experimental PTQ-LSS para medir el efecto de GPTQ W4A16 frente a RTN, AWQ y bf16 en tareas de simulación social, manteniendo constantes receta, calibración y herramientas.
- Predicción de respuestas a encuestas: el modelo se usó para predecir respuestas de encuestados simulados; su contexto de 32.768 tokens (heredado del base) permite incluir perfiles demográficos extensos y preguntas múltiples en un mismo prompt.
- Estimación de efectos de tratamiento: en el estudio se emplea para predecir el efecto de intervenciones en poblaciones simuladas, comparando la salida cuantizada con la del modelo bf16 para aislar el sesgo introducido por la cuantización.
- Servicio de inferencia económica con vLLM: al ocupar 9,9 GB en disco y usar pesos int4 con kernel Marlin, permite desplegar un modelo de 14B en GPUs con menos VRAM que la versión bf16, útil para prototipos y entornos de investigación con presupuesto limitado.
- Evaluación de robustez de pipelines: sirve para comprobar si un pipeline de evaluación existente (por ejemplo, uno que ya funciona con Qwen3-14B bf16) se comporta de forma equivalente al sustituir el checkpoint cuantizado, gracias a la huella `ckpt_sha` y a los hashes por fichero en `SHA256SUMS`.
- Reproducción de recetas de cuantización: la receta `recipe.yaml` y el fichero de metadatos `agent30_build.json` permiten replicar exactamente el proceso sobre Qwen3-14B, útil para equipos que quieran validar su propio flujo de cuantización contra una referencia documentada.

## Benchmarks y rendimiento

La única métrica publicada en la model card es la perplejidad de tokens sobre WikiText-2 raw test, con ventanas no solapadas de 2048 tokens, siguiendo el protocolo de los papers de GPTQ y AWQ.

| Modelo | Perplejidad de tokens | Incremento relativo |
|---|---|---|
| Qwen3-14B (bf16) | 8,643 | — |
| Qwen3-14B-GPTQ-W4A16-PTQ-LSS | 8,804 | +1,86 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se aportan métricas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 9,9 GB en el repositorio; con overhead de activaciones, caché KV y el `lm_head` en bfloat16, se puede servir en GPUs de 16-24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para despliegues cómodos; RTX 4080/3090 (24 GB) para contextos más cortos.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090, siempre que se ajuste la longitud de contexto y el número de secuencias concurrentes.
- Opciones de despliegue: vLLM 0.25.0 es la opción validada por el autor (`vllm serve Sultang116/Qwen3-14B-GPTQ-W4A16-PTQ-LSS`), con kernel Marlin. El formato compressed-tensors `pack-quantized` no es directamente compatible con llama.cpp ni Ollama, que requieren GGUF; habría que reconvertir.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-GPTQ-W4A16-PTQ-LSS (este) | 14,77 B | no disponible en esta ficha (base: 32.768) | GPTQ W4A16, grupo 128, simétrico | Apache-2.0 | Hugging Face, 26 descargas |
| Qwen/Qwen3-14B (bf16) | 14,77 B | 32.768 (131.072 con YaRN) | ninguna (bf16) | Apache-2.0 | Hugging Face, modelo base oficial |
| Otras celdas de la colección PTQ-LSS | 14,77 B (mismo base) | no disponible | RTN y AWQ, 8 y 4 bits | Apache-2.0 | Hugging Face, colección PTQ-LSS |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoría. La comparación relevante es interna a la colección PTQ-LSS, donde este checkpoint representa la celda GPTQ 4 bits.

## Limitaciones y advertencias

- Uso previsto restringido: la model card lo define explícitamente como checkpoint de investigación para medir el efecto de la cuantización en simulación social; no está ajustado ni evaluado para otros usos.
- Degradación medible: +1,86 % de perplejidad frente al bf16 en WikiText-2; el impacto en tareas específicas (razonamiento, código, matemáticas) no está evaluado.
- Datos de calibración solo en inglés: la calibración usó C4 en inglés, lo que puede introducir un sesgo adicional en idiomas distintos del inglés no cuantificado.
- Riesgo de alucinación: no evaluado en este checkpoint; se hereda el del modelo base y puede verse alterado por la cuantización.
- Sesgos conocidos: no documentados en la model card; dependen del modelo base y de los datos de calibración.
- Longitud de contexto: no verificada en esta versión cuantizada; el comportamiento con contextos largos puede diferir del bf16 y no se ha medido.
- Compatibilidad limitada: el formato compressed-tensors `pack-quantized` requiere vLLM; no es directamente usable con llama.cpp, Ollama o TGI sin reconversión.
- Madurez: 26 descargas y 0 likes en el momento de la consulta; sin pipeline declarado y con identidad del autor anonimizada, lo que limita la trazabilidad más allá de los hashes publicados.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para producción; la responsabilidad de validación recae en quien lo despliegue.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-GPTQ-W4A16-PTQ-LSS
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Colección PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Repositorio de código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibración C4: https://huggingface.co/datasets/allenai/c4
