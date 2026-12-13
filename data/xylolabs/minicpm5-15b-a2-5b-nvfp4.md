# Xylolabs/MiniCPM5-15B-A2.5B-NVFP4

## Resumen

MiniCPM5-15B-A2.5B-NVFP4 es una versión cuantizada en formato NVFP4 del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por Xylolabs. Se trata de un modelo de arquitectura MoE (mixture of experts) con 15.002.556.640 parámetros totales y 2.500 millones de parámetros activos, según indica el nombre del modelo base, lo que lo sitúa en la categoría de modelos de lenguaje de gran tamaño con activación dispersa. La cuantización reduce el peso del repositorio a 10,3 GB, lo que facilita su despliegue en hardware con memoria limitada.

La relevancia de esta ficha radica en que Xylolabs ha aplicado una técnica de cuantización específica (Full-Hessian Block-OBS combinada con Intra-Block GPTQ) para preservar la precisión del modelo original en BF16, manteniendo en BF16/FP32 las proyecciones de atención, embeddings, lm_head, routers y normas. El resultado es un checkpoint de 10,282 GB que, según las mediciones del autor, conserva una divergencia KL baja frente a la referencia BF16 en WikiText-2, chat y un conjunto multilingüe/código.

El modelo está orientado a generación de texto conversacional y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial. No obstante, la información pública disponible sobre el modelo base (idiomas, contexto, datos de entrenamiento) es escasa en la documentación proporcionada, por lo que varios parámetros se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer; 28 bloques de atención y 27 capas MoE con expertos compartidos y enrutados (según model card) |
| Parametros totales | 15.002.556.640 (15,0 B) |
| Parametros activos | 2.500 millones (2,5 B, según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 evaluados); formato compressed-tensors nvfp4-pack-quantized; pesos empaquetados uint8 NVFP4 con escalas FP8 E4M3 y escalas globales FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 52.401 tensores, 10,282 GB); formato compressed-tensors nvfp4-pack-quantized |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 bloques de atención y 27 capas MoE. Cada capa MoE contiene expertos compartidos y 160 expertos enrutados, con proyecciones gate_proj y up_proj unificadas. La capa 0 corresponde a un MLP denso. La cuantización aplicada por Xylolabs afecta a 13.044 proyecciones lineales (MLP denso de la capa 0, expertos compartidos y expertos enrutados de las 27 capas MoE), mientras que los 28 bloques de atención completos, los embeddings, el lm_head, los routers y las normas se preservan en BF16/FP32 bit-exactos.

La técnica de cuantización empleada es Full-Hessian Block-OBS combinada con Intra-Block GPTQ, con refit de escalas E4M3 y descenso por coordenadas. Según el autor, esto logra una reducción del 74,88 % en el error cuadrático medio (MSE) Full-H frente a RTN del mismo tamaño. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF/DPO, ya que la model card remite a la ficha del modelo original openbmb/MiniCPM5-15B-A2.5B, cuyos detalles no se incluyen en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Razonamiento y generación de código: el conjunto de evaluación held-out incluye código y prosa multilingüe, lo que sugiere capacidad para estas tareas, aunque no se detallan métricas específicas.
- Capacidades multilingües: el conjunto de evaluación incluye texto multilingüe, pero no se especifica la lista de idiomas soportados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware con memoria limitada: al ocupar 10,282 GB en NVFP4, el modelo puede cargarse en GPUs de 16 GB o 24 GB (por ejemplo, RTX 4090 o A10G) siempre que el runtime soporte el formato compressed-tensors nvfp4-pack-quantized, lo que permite ejecutar un MoE de 15 B totales en hardware de gama media.
- Generación de texto conversacional en producción: el modelo está etiquetado como conversational y text-generation, por lo que puede integrarse en servicios de chat multi-turno, aunque la longitud de contexto no está documentada y debe validarse empíricamente.
- Evaluación de técnicas de cuantización: sirve como referencia para comparar NVFP4 frente a BF16 y Q4_K_M, ya que el autor publica métricas de KL y top-1 en WikiText-2, chat y held-out.
- Investigación en eficiencia de MoE: al mantener routers y atención en BF16, es útil para estudiar el impacto de cuantizar solo las proyecciones MLP y de expertos en modelos con activación dispersa.
- Prototipado de asistentes de código: el conjunto held-out incluye código, por lo que puede emplearse en tareas de generación y revisión de código en entornos de desarrollo, con validación adicional de calidad.
- Fine-tuning o adaptación con QLoRA: al ser un checkpoint cuantizado en NVFP4 con licencia Apache-2.0, puede servir de base para adaptaciones de bajo rango, siempre que la herramienta de entrenamiento soporte el formato compressed-tensors.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el checkpoint NVFP4 frente a la referencia BF16 en PyTorch sobre una NVIDIA H200 (SM90), con transformers 5.27.0.

| Metrica | NVFP4 (10,282 GB) | Referencia BF16 |
|---|---|---|
| WikiText-2 KL | 0,032656 | 0,000000 (control) |
| WikiText-2 top-1 | 91,42 % | 100,00 % |
| Chat KL | 0,073943 | — |
| Chat top-1 | 91,66 % | — |
| Held-out KL | 0,033454 | — |
| Held-out top-1 | 91,77 % | — |
| Answer check (33+7) | 36/40 (W4A16), 37/40 (W4A4) | 38/40 |

El autor indica además una reducción del 74,88 % en MSE Full-H frente a RTN del mismo tamaño, y valores de KL medio de 0,046684 para W4A16 y 0,116519 para W4A4 en el conjunto de tres textos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,3 GB solo para los pesos en NVFP4; hay que añadir memoria para el KV cache y activaciones, por lo que se recomienda un mínimo de 16 GB para contextos cortos.
- GPU recomendadas: NVIDIA H200 (SM90) fue la plataforma de evaluación del autor; también cabría en A100, H100, L40S y GPUs consumer con soporte para FP4 o para dequantización en runtime.
- GPU consumer: sí, en tarjetas con 16 GB o más (RTX 4090, RTX 4080 Super, RTX 5070 Ti) siempre que el runtime soporte compressed-tensors nvfp4-pack-quantized; en GPUs sin soporte nativo de FP4 la dequantización a BF16 puede aumentar los requisitos de memoria.
- Opciones de despliegue: transformers (librería declarada); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada. El autor indica que no se reclama ninguna ejecución en motor de serving externo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-15B-A2.5B-NVFP4 | 15,0 B | 2,5 B | no disponible | NVFP4 (W4A16/W4A4) | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B | 15,0 B | 2,5 B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Q4_K_M del mismo modelo base | 15,0 B | 2,5 B | no disponible | Q4_K_M | Apache-2.0 (heredada) | no disponible |

La comparativa con alternativas de otros fabricantes (por ejemplo, otros MoE de ~15 B con ~2-3 B activos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinación: no evaluado en la documentación; el answer check de 36/40 (W4A16) y 37/40 (W4A4) frente a 38/40 en BF16 indica una ligera degradación, con 0 regresiones y 2 empates cercanos según el autor.
- Limitaciones de contexto o idioma: la longitud de contexto y la lista de idiomas no están disponibles, lo que impide garantizar su comportamiento en escenarios multilingües o de contexto largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE; el modelo base también es Apache-2.0 según la información disponible.
- Caveats para producción: el formato compressed-tensors nvfp4-pack-quantized requiere runtimes compatibles; el autor no reclama ejecución en motores de serving externos, por lo que la latencia y el throughput reales deben medirse en el entorno de destino. Además, la cuantización W4A4 se evaluó con emulación software en SM90, no con aceleración nativa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de la técnica de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
