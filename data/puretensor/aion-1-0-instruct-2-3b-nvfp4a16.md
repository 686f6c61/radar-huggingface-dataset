# puretensor/Aion-1.0-Instruct-2.3B-NVFP4A16

## Resumen

Aion-1.0-Instruct-2.3B-NVFP4A16 es una versión cuantizada a 4 bits del modelo instructivo Aion-1.0-Instruct-2.3B de Microsoft, publicada por el usuario independiente PureTensor. Se trata de un checkpoint de pesos en formato NVFP4 (4 bits E2M1 con escalas FP8 E4M3 por grupo de 16 y escala FP32 por tensor), generado mediante GPTQ sobre los pesos BF16 oficiales, manteniendo las activaciones en 16 bits (esquema W4A16). El resultado ocupa 1,88 GB frente a los 4,58 GB del modelo BF16 original.

El modelo base es un transformer de 2.288.831.488 parámetros (aproximadamente 2,3B) con 28 bloques transformer, embeddings de tokens y cabeza de salida atada conservados en BF16. La cuantización afecta únicamente a las capas `Linear` de los 28 bloques. La relevancia de esta ficha radica en que documenta una cuantización con pérdida de calidad estadísticamente despreciable en MMLU y GSM8K, con un 90,3% de coincidencia en el token siguiente respecto a BF16 en WikiText-2.

El autor lo describe explícitamente como una "test release", sin afiliación ni respaldo de Microsoft. La licencia es MIT, heredada del modelo base. No se dispone de información sobre idiomas soportados ni sobre la arquitectura interna del modelo original más allá de los 28 bloques y los 2,29B de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, 28 bloques, pesos `Linear` cuantizados a NVFP4 (W4A16) |
| Parámetros totales | 2.288.831.488 (~2,3B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4A16: 4 bits E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; activaciones en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, compressed-tensors `nvfp4-pack-quantized`, GPTQ |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo BF16 `microsoft/Aion-1.0-Instruct-2.3B` (sha256 `6c779881...6984e`). La arquitectura subyacente es un transformer de 28 bloques con embeddings de tokens y cabeza de salida atada; la cuantización se aplica a los pesos de cada capa `Linear` de esos 28 bloques, mientras que embeddings, cabeza de salida, normas y activaciones permanecen en BF16. El método empleado es GPTQ con `block_size` 128, `dampening_frac` 0.01 y `actorder` estático, calibrado con 512 muestras de `mlabonne/open-perfectblend` de hasta 2.048 tokens cada una.

Las herramientas usadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. El autor señala un caveat de calibración: de las 512 muestras, 180 son problemas de matemáticas (MetaMathQA y Orca-Math) y 75 provienen de UltraChat, por lo que las métricas de GSM8K y de chat podrían favorecer ligeramente a las filas GPTQ. No se detalla la composición completa del dataset de entrenamiento original del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato instructivo, con plantilla de chat (`apply_chat_template`).
- Razonamiento y matemáticas de nivel básico-intermedio: GSM8K exact match de 61,33 en el checkpoint cuantizado.
- Conocimiento general medido por MMLU (54,60 de accuracy sobre 14.042 preguntas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de gama consumer con poca VRAM: el checkpoint de 1,88 GB permite ejecutar un modelo de 2,3B en tarjetas de 8 GB o menos, dejando margen para el contexto y el runtime, algo inviable con los 4,58 GB del BF16.
- Prototipado rápido de asistentes conversacionales: la plantilla de chat y el formato instructivo permiten montar un chatbot multi-turno con `transformers` y `trust_remote_code=True` en pocas líneas.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia W4A16 para comparar contra las variantes W4A4 y mixtas del mismo autor, con métricas de KL y acuerdo de token documentadas.
- Tareas de clasificación y extracción de información en lote: el bajo coste de memoria permite procesar muchos documentos en paralelo en una sola GPU, con una pérdida de perplejidad de solo +0,34 en WikiText-2.
- Generación de resúmenes y reescritura de texto: el ejemplo de la model card (resumir el ciclo del agua en dos frases) ilustra el uso típico de instrucción corta con `max_new_tokens` limitado.
- Investigación sobre robustez de cuantización: los datos de acuerdo de token (90,3% en WikiText-2, 92,8% en chat) permiten estudiar la divergencia respecto a BF16 en distribuciones de next-token.
- Fine-tuning ligero sobre base cuantizada: no recomendado directamente por el formato compressed-tensors, pero útil como punto de partida para estudiar adaptadores sobre modelos cuantizados.

## Benchmarks y rendimiento

Mediciones del autor, con el modelo BF16 como referencia y recarga del checkpoint desde disco verificada (logits idénticos en 4.096 tokens).

| Métrica | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| MMLU, accuracy (14.042 preguntas) | 54,88 | 54,60 | -0,28 | 541 perdidas, 502 ganadas, p = 0,24 |
| GSM8K, exact match (1.319 problemas) | 61,26 | 61,33 | +0,07 | 91 perdidas, 92 ganadas, p = 1,0 |
| WikiText-2 perplexity (131.072 tokens) | 11,39 | 11,73 | +0,34 | — |

Acuerdo con BF16 token a token:

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top |
|---|---:|---:|---:|---:|
| WikiText-2 test | 131.072 | 0,039 | 0,31 | 90,3% |
| Chat (`HuggingFaceH4/ultrachat_200k`, `test_sft`, 256 conversaciones) | 224.534 | 0,022 | 0,16 | 92,8% |

Comparativa con otras variantes 4-bit construidas por el mismo autor desde los mismos pesos BF16:

| Variante | Activaciones 4-bit en | MMLU | GSM8K | KL wiki | KL chat |
|---|---|---:|---:|---:|---:|
| BF16 referencia | ninguna | 54,88 | 61,26 | 0 | 0 |
| GPTQ solo pesos (este checkpoint) | ninguna | 54,60 | 61,33 | 0,039 | 0,022 |
| GPTQ mixto | `q_proj`, `k_proj` | 54,31 | 60,65 | 0,045 | 0,027 |
| GPTQ mixto | `q_proj`, `k_proj`, `o_proj` | 54,37 | 59,29 | 0,055 | 0,034 |
| GPTQ mixto | `q_proj`, `k_proj`, `o_proj`, `down_proj` | 54,02 | 57,62 | 0,064 | 0,042 |
| GPTQ W4A4 (repo hermano) | todas las capas | 52,74 | 55,12 | 0,095 | 0,077 |
| Round-to-nearest solo pesos | ninguna | 52,65 | 50,34 | 0,098 | 0,281 |
| Escalas MSE expandidas solo pesos | ninguna | 52,32 | 53,37 | 0,098 | 0,263 |

Detalles metodológicos: MMLU y GSM8K usan las configuraciones por defecto de lm-evaluation-harness 0.4.13 sin plantilla de chat; GSM8K es la puntuación flexible-extract. La KL se calcula sobre la distribución completa de next-token en ventanas de 1.024 tokens.

## Requisitos de hardware

- VRAM estimada: ~2 GB para los pesos en NVFP4A16; con overhead de runtime y contexto, un despliegue práctico requiere 4-6 GB.
- GPU recomendadas: cualquier GPU con soporte de BF16 y kernels para compressed-tensors NVFP4; el autor no especifica una lista concreta.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas de 8 GB o más (RTX 3060, 4060, 4070, etc.), aunque la información proporcionada no confirma compatibilidad de kernels.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (único método documentado). vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-NVFP4A16 (este) | 2,29B | no disponible | 54,60 | 61,33 | MIT | Hugging Face |
| Aion-1.0-Instruct-2.3B BF16 (base) | 2,29B | no disponible | 54,88 | 61,26 | MIT | Hugging Face |
| Aion-1.0-Instruct-2.3B-NVFP4 (W4A4) | 2,29B | no disponible | 52,74 | 55,12 | MIT | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de ~2-3B comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Es una "test release" sin afiliación ni respaldo de Microsoft; no debe tratarse como un checkpoint oficial.
- Requiere `trust_remote_code=True` y la librería compressed-tensors; la compatibilidad con runtimes distintos de `transformers` no está confirmada.
- Los outputs no son idénticos a BF16: coincide en el token top aproximadamente el 90% de las veces, lo que puede acumular divergencias en generaciones largas.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base de Microsoft, hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; un modelo de 2,3B con MMLU de ~55 presenta riesgo inherente en conocimiento factual.
- Limitaciones de contexto e idioma: no disponibles.
- La calibración incluye 180 problemas matemáticos y 75 muestras de UltraChat, lo que puede inflar ligeramente las métricas de GSM8K y chat.
- La licencia MIT permite uso comercial, pero conviene verificar los términos del modelo base de Microsoft antes de producción.
- Las activaciones en 4 bits degradan más la calidad que los pesos en 4 bits a este tamaño; si se necesita mayor fidelidad, este checkpoint W4A16 es preferible al W4A4.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/puretensor/Aion-1.0-Instruct-2.3B-NVFP4A16
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Repo hermano W4A4: https://huggingface.co/PureTensorAI/Aion-1.0-Instruct-2.3B-NVFP4
- Licencia del modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B/blob/main/LICENSE
