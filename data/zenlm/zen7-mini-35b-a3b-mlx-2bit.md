# zenlm/zen7-mini-35b-a3b-mlx-2bit

## Resumen

Zen 7 Mini 35B-A3B MLX 2-bit Mixed es una cuantización mixta de 2 bits del modelo Zen 7 Mini 35B-A3B de zenlm (Hanzo AI), optimizada específicamente para Apple Silicon mediante la librería MLX. El modelo base es un Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, 40 capas y 256 expertos enrutados con top-8 más un experto compartido. La cuantización mixta emplea 3,363 bits por peso (bpw) y ocupa 23,38 GB, con expertos enrutados a 2 bits, capas densas de alineación L24-L39 a 8 bits y atención/experto compartido a 4 bits, pensada para Macs de 32 GB de memoria unificada.

La arquitectura incorpora atención híbrida full/linear con Hyper-Connections, una tabla PLE (Per-Layer Embedding) FP8 de n-gramas en la capa 1, codificador de visión, cabeza de predicción multi-token y pesos de bucle de recurrencia 1-9x, con una arquitectura de contexto de hasta 1 millón de tokens. El modelo se distribuye bajo licencia Apache 2.0 y está orientado a inglés.

Su relevancia radica en que demuestra que un MoE de 35B puede ejecutarse en hardware de consumo Apple con cuantización agresiva manteniendo, según la model card, un rendimiento competitivo frente a referencias BF16 en la suite de paridad Qwen4 de 1.214 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención full/linear con Hyper-Connections), 40 capas, 256 expertos enrutados top-8 + experto compartido |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens (arquitectura); en despliegue se reportan configuraciones de 32K y 131K KV |
| Tipos de cuantizacion | MLX mixed 2-bit (3,363 bpw): expertos 2 bits, capas densas L24-L39 a 8 bits, atención/compartido a 4 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 40 capas con 256 expertos enrutados mediante top-8 y un experto compartido, con 35B parámetros totales y 3B activos por token. La arquitectura combina atención híbrida full/linear con Hyper-Connections, una tabla PLE (Per-Layer Embedding) FP8 de n-gramas en la capa 1, un codificador de visión, una cabeza de predicción multi-token (MTP) y pesos de bucle de recurrencia de 1 a 9 pasadas. La ventana de contexto arquitectónica alcanza 1M tokens.

La cuantización es de tipo QAT (quantization-aware training) con KL-QAT, aplicada de forma mixta: los expertos enrutados se comprimen a 2 bits, mientras que las capas densas de alineación L24-L39 se mantienen a 8 bits y la atención y el experto compartido a 4 bits, resultando en 3,363 bpw y 23,38 GB de pesos. La model card menciona variantes especializadas (Zen7-Coder y Zen7-Cyber) con overlays PLE de 3-gramas dispersos sobre 863 repositorios OSS, aunque esta ficha corresponde a la variante mini cuantizada. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y matemáticas (evaluado en GSM8K y ARC-Challenge).
- Generación de código (evaluado en HumanEval).
- Capacidades de visión mediante el codificador de visión integrado en la arquitectura.
- Modo de razonamiento configurable mediante bucles de recurrencia 1-9x (equivalente a un "thinking mode" con `reasoning_effort` en el motor de Hanzo).
- Predicción multi-token (MTP) para acelerar la decodificación.
- Soporte de tool calling / function calling (se reportan pruebas de tool calls en el motor de Hanzo).
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- Integración con MCP (Model Context Protocol) según las etiquetas del modelo.

## Casos de uso

- Asistente local en Mac de 32 GB: el modelo cabe en memoria unificada con 23,38 GB de pesos, permitiendo ejecutar un MoE de 35B en un portátil Apple sin GPU dedicada, con decodificación reportada de hasta ~30 t/s en M4 Max 128 GB (variante 4-bit) y ~48 t/s en Strix Halo (variante MIXED).
- Generación de código en editor local: con HumanEval reportado en el entorno del 90% en la suite de paridad, puede integrarse en asistentes de código que requieran privacidad total sin enviar datos a la nube.
- Atención al cliente automatizada: la arquitectura de contexto de 1M tokens permite gestionar conversaciones multi-turno con historiales extensos y documentos de referencia largos.
- Razonamiento matemático asistido: GSM8K reportado en torno al 95-96% en la suite de paridad, adecuado para tutores o asistentes de resolución de problemas.
- Agentes autónomos con tool calling: el soporte de function calling y MCP permite construir agentes que invoquen herramientas externas en flujos multi-paso.
- Procesamiento de documentos con visión: el codificador de visión integrado habilita tareas de comprensión de imágenes y documentos escaneados en local.
- Prototipado e investigación en IA local: al ser un MoE pequeño con cuantización agresiva y licencia Apache 2.0, es útil para experimentar con arquitecturas MoE y bucles de recurrencia en hardware de consumo.

## Benchmarks y rendimiento

La model card reporta resultados en la suite de paridad Qwen4 de 1.214 preguntas (MMLU 500 + ARC-Challenge 300 + GSM8K 250 + HumanEval 164, greedy temp=0, thinking OFF). Los datos corresponden a las variantes de referencia del modelo base y especializadas; no se publican cifras específicas para esta cuantización MLX 2-bit.

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

En rendimiento de servicio, la model card reporta para la variante mini MIXED-v2 en AMD Strix Halo (ROCm): 48,91 t/s en decodificación por stream con concurrencia 1 y 47,65 t/s agregados con concurrencia 4. En NVIDIA DGX Spark GB10 con NVFP4: 26,98 t/s en c=1 y 75,16 t/s agregados en c=8 (variante 3-in-1). En Apple M4 Max 128 GB con MLX 4-bit: 30,11 t/s de decodificación y 152,80 t/s de prefill. No se reportan cifras de throughput específicas para esta cuantización MLX 2-bit.

## Requisitos de hardware

- VRAM/memoria estimada: 23,38 GB de pesos en cuantización 2-bit mixta; la model card indica que está diseñado para Macs de 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con Metal vía MLX; la model card menciona ejecuciones en M4 Max 128 GB. También se reportan despliegues en AMD Strix Halo (ROCm) y NVIDIA DGX Spark GB10, aunque para otras variantes de cuantización.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de 32 GB o más. No se reportan pruebas en GPUs NVIDIA de consumo para esta cuantización MLX.
- Opciones de despliegue: MLX (librería nativa para Apple Silicon); la model card menciona compatibilidad con vLLM y `hanzoai/engine` para otras variantes del modelo base, pero esta cuantización MLX está orientada a MLX.
- Latencia y throughput: no se reportan cifras específicas para esta cuantización 2-bit; como referencia, la variante MLX 4-bit en M4 Max reporta 30,11 t/s de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (suite 1.214) | Disponibilidad |
|---|---|---|---|---|---|
| Zen7 Mini 35B-A3B MLX 2-bit (esta ficha) | 35B totales / 3B activos | 1M (arquitectura) | Apache 2.0 | No reportado para 2-bit | Hugging Face (zenlm) |
| Zen7-35B-A3B MLX 4-bit | 35B / 3B activos | 1M | Apache 2.0 | 87,4% | Hugging Face (zenlm) |
| Zen7-35B-A3B MLX 8-bit | 35B / 3B activos | 1M | Apache 2.0 | 89,5% | Hugging Face (zenlm) |
| Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B activos | No disponible | No disponible | 84,8% | Referencia de la model card |

La comparativa se limita a variantes del mismo modelo base y a la referencia Qwen4 citada en la model card; no se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Cuantización agresiva: los expertos enrutados a 2 bits pueden degradar la calidad frente a las variantes 4-bit y 8-bit; no se publican benchmarks específicos para esta cuantización, por lo que la pérdida de precisión no está cuantificada.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar contenido incorrecto; la model card reporta métricas de "zero-bleed" y alineación en variantes especializadas, pero no hay garantías para esta cuantización.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución.
- Hardware: la cuantización MLX está orientada a Apple Silicon; su uso en otras plataformas requiere conversión o variantes alternativas.
- Contexto: aunque la arquitectura soporta 1M tokens, el despliegue práctico en Mac de 32 GB puede requerir reducir la ventana KV (la model card reporta configuraciones de 32K y 131K en otros backends).
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Madurez: el modelo se marca como "Official Launch Release" con fecha de diciembre de 2026 y pocas descargas (131), lo que sugiere un ecosistema aún incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Página del proyecto: https://hanzo.ai/zen7
- Organización en Hugging Face: https://huggingface.co/zenlm
- API: api.hanzo.ai (Alpha Opt-In, según la model card)
