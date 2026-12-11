# Sultang116/Llama-3.1-8B-Instruct-RTN-W3A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-RTN-W3A16-PTQ-LSS es un checkpoint de investigación publicado por el usuario Sultang116 en Hugging Face: una cuantización de solo pesos (weight-only) a 3 bits del modelo meta-llama/Llama-3.1-8B-Instruct, aplicada mediante el método RTN (round-to-nearest, sin calibración). Forma parte de una rejilla controlada de checkpoints (la colección PTQ-LSS) construida para estudiar cómo la cuantización post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje empleados en simulación social, con anchos de bit que abarcan W8A16, W6A16, W4A16, W3A16 y W2A16.

El modelo conserva la arquitectura original de Llama 3.1 8B Instruct (transformer denso, 8.030.261.248 parámetros) y solo cuantiza los pesos a enteros de 3 bits con grupo de tamaño 128, simétrico, manteniendo las activaciones en bfloat16 y la capa lm_head sin cuantizar. No es un modelo pensado para producción: es una celda experimental de un estudio en revisión, y su calidad medida cae de forma drástica respecto a la base en bf16 (perplejidad +119,76% y recuperación de MMLU del 64,32%).

Su relevancia es metodológica: permite a investigadores reproducir y comparar el impacto de la cuantización agresiva a 3 bits frente a otros métodos (GPTQ, AWQ) y otros anchos de bit sobre una misma base, con receta, datos de calibración y versiones de herramientas idénticas. El repositorio incluye huellas SHA-256 para verificar la integridad de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B Instruct), pesos cuantizados a 3 bits con compressed-tensors |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1 8B Instruct: 128.000 tokens, segun la documentacion oficial de Meta) |
| Tipos de cuantizacion | Weight-only W3A16: pesos int3, grupo 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; libreria vllm |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer denso decoder-only con atención por grupos (GQA) y RoPE, entrenado por Meta con datos multilingües y ajustado por instrucciones. Este checkpoint no reentrena el modelo: aplica cuantización post-entrenamiento de solo pesos mediante RTN (round-to-nearest), sin calibración, con pesos a 3 bits enteros, estrategia de grupo de tamaño 128, simetría y observer memoryless_minmax. Las activaciones permanecen en bfloat16 (A16) y la capa lm_head se excluye de la cuantización y se conserva en bfloat16.

La receta exacta está en `recipe.yaml` y los metadatos de construcción en `agent38_build.json`. Las herramientas empleadas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y la inferencia se valida con vLLM 0.25.0; con este ancho de bit, vLLM selecciona el kernel `HummingLinearKernel` para compressed-tensors WNA16, ya que el kernel Marlin usado en los checkpoints W8A16/W4A16 solo soporta pesos de 4 y 8 bits. La revisión base es `0e9e39f249a16976918f6564b8830bc894c89659` de meta-llama/Llama-3.1-8B-Instruct.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.1 8B Instruct, aunque degradados por la cuantización a 3 bits.
- Generación de código y matemáticas a nivel de la base, con pérdida de calidad no medida de forma específica en la información disponible.
- Soporte de tool calling y function calling heredado del modelo base (no evaluado en este checkpoint).
- Capacidades multilingües heredadas del modelo base (idiomas no declarados en la model card).
- Modo instruct con plantilla de chat de Llama 3.1.
- No incluye visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación sobre cuantización post-entrenamiento: usar este checkpoint como celda W3A16 en experimentos controlados que comparan RTN, GPTQ y AWQ a distintos anchos de bit sobre la misma base.
- Simulación social basada en LLM: reproducir tareas de respuesta a encuestas y predicción de efectos de tratamiento, que es el propósito declarado del estudio.
- Análisis de robustez de kernels de cuantización: probar el comportamiento de `HummingLinearKernel` en vLLM 0.25.0 con pesos de 3 bits frente a Marlin en W4A16.
- Verificación de integridad y reproducibilidad: validar los ficheros con `SHA256SUMS` y `ckpt_sha` antes de incluirlos en pipelines de evaluación.
- Estudio de degradación de calidad: medir perplejidad en WikiText-2 y MMLU 5-shot para cuantificar la pérdida frente a bf16.
- Docencia y formación: ilustrar de forma práctica el impacto de cuantizaciones agresivas en un modelo de referencia ampliamente conocido.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens en WikiText-2 raw test con ventanas no solapadas de 2048 tokens y precisión MMLU 5-shot):

| Modelo | Token PPL | Incremento PPL | MMLU | Recuperación MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (RTN W3A16) | 15,858 | +119,76% | 0,4391 | 64,32% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,8 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 8 GB o más, sumando overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU compatible con vLLM 0.25.0 y el kernel `HummingLinearKernel`; para pruebas de investigación basta una RTX 3090, RTX 4090 o A10. Para servir a varios usuarios, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante).
- Opciones de despliegue: vLLM 0.25.0 es la vía documentada (`vllm serve Sultang116/Llama-3.1-8B-Instruct-RTN-W3A16-PTQ-LSS`). No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RTN W3A16) | 8,03 B | no disponible | 0,4391 | Llama 3.1 Community | Hugging Face, vLLM |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8,03 B | no disponible en la info | 0,6827 | Llama 3.1 Community | Hugging Face |
| Otros checkpoints de la colección PTQ-LSS (W8A16 / W6A16 / W4A16 / W2A16, RTN/GPTQ/AWQ) | 8,03 B | no disponible | no disponible | Llama 3.1 Community | Hugging Face |

No se dispone de datos de benchmarks de los demás checkpoints de la colección en la información proporcionada; la comparación cuantitativa entre métodos queda pendiente de consultar sus respectivas model cards.

## Limitaciones y advertencias

- Degradación severa de calidad: perplejidad +119,76% y recuperación de MMLU del 64,32% respecto a bf16; no apto para producción sin validación específica.
- Riesgo elevado de alucinación y errores de razonamiento debido a la cuantización a 3 bits.
- Sesgos heredados del modelo base Llama 3.1 8B Instruct, no evaluados en este checkpoint.
- Idiomas soportados no declarados; el comportamiento multilingüe puede diferir del modelo base.
- Licencia Llama 3.1 Community License: uso comercial sujeto a la política de uso aceptable de Llama 3.1 y a las condiciones de la licencia de Meta.
- Checkpoint de investigación (paper en revisión); no está ajustado ni evaluado para otros usos distintos de la simulación social.
- Requiere vLLM 0.25.0 con `HummingLinearKernel`; el kernel Marlin no soporta pesos de 3 bits, lo que limita las opciones de despliegue.
- Solo se han documentado pruebas con vLLM; no hay soporte confirmado en llama.cpp, Ollama o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-RTN-W3A16-PTQ-LSS
- Colección PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Código del estudio (anónimo, en revisión): https://anonymous.4open.science/r/ptq-lss-6112
- Política de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
