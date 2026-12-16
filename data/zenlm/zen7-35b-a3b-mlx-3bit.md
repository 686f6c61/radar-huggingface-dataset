# zenlm/zen7-35b-a3b-mlx-3bit

## Resumen

Zen 7 35B-A3B MLX 3-bit es una cuantizacion de 3 bits (3,529 bpw, 24,53 GB) del modelo Zen 7 35B-A3B, un Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos desarrollado por ZenLM (etiquetas hanzo-ai y zoo-labs). Esta variante esta empaquetada en formato MLX para Apple Silicon y preserva las capas densas de alineacion L24..L39 en 8 bits, segun la model card.

El modelo emplea una arquitectura MoE de 40 capas con 256 expertos enrutados (top-8 mas un experto compartido), atencion hibrida full/linear con Hyper-Connections, una tabla PLE n-gram en FP8 en la capa 1, encoder de vision, cabeza de prediccion multi-token y pesos de bucle de recurrencia de 1 a 9 pasadas. La arquitectura esta disenada para un contexto de hasta 1M de tokens y orientada a coding agentico y uso con MCP.

Su relevancia radica en ofrecer un modelo de 35B con solo 3B activos en un formato ejecutable en Apple Silicon con 3 bits, manteniendo segun el autor un rendimiento competitivo frente a referencias BF16 de la familia Qwen4 en un conjunto de evaluacion propio de 1.214 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas, 256 expertos enrutados top-8 + experto compartido, atencion hibrida full/linear con Hyper-Connections, PLE n-gram FP8, encoder de vision, cabeza MTP, bucle de recurrencia 1-9x) |
| Parametros totales | 35B (segun nombre y model card) |
| Parametros activos | 3B |
| Longitud de contexto | Arquitectura de hasta 1M tokens (la model card no detalla el contexto efectivo de esta cuantizacion) |
| Tipos de cuantizacion | MLX 3-bit (3,529 bpw, 24,53 GB), con capas L24..L39 en 8 bits |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el autor menciona tambien GGUF en tags |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 40 capas y 256 expertos enrutados mediante top-8 routing mas un experto compartido, lo que da 3B parametros activos sobre 35B totales. Combina atencion completa y atencion linear (hibrida) con Hyper-Connections, una tabla PLE n-gram en FP8 en la capa 1, un encoder de vision, una cabeza de prediccion multi-token (MTP) y pesos de bucle de recurrencia de 1 a 9 pasadas. La model card indica que la arquitectura soporta hasta 1M de tokens de contexto.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada. La model card menciona gates de alineacion (evaluacion Propaganda_Eval de 803 preguntas con 0% de bleed corporativo y 0% de respuestas vacias) y una variante Zen7-Cyber con capas de alineacion hanzoai/align (alpha=1,3), pero no describe el proceso de entrenamiento subyacente. Esta cuantizacion concreta es una conversion MLX 3-bit del modelo base, con las capas densas L24..L39 preservadas en 8 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y matematicas (GSM8K reportado en la suite del autor).
- Generacion de codigo y coding agentico (HumanEval reportado; tags agentic-coding).
- Soporte de tool calling y function calling (tags mcp; la model card reporta 9/9 en gates de tool calls para la familia).
- Capacidades de agente y razonamiento multi-paso, con bucle de recurrencia configurable de 1 a 9 pasadas.
- Capacidades multilingues (ingles, chino y multilingue).
- Vision: la arquitectura incluye un encoder de vision.
- Modo de razonamiento con etiquetas think (la model card menciona thinking ON/OFF en sus evaluaciones).
- Prediccion multi-token (MTP) para decodificacion especulativa.

## Casos de uso

- Asistente de coding en local en Apple Silicon: con 24,53 GB en 3 bits y 3B parametros activos, el modelo puede ejecutarse en un Mac con memoria unificada amplia para autocompletado, refactorizacion y generacion de codigo sin depender de la nube.
- Agentes de codigo con MCP: los tags mcp y agentic-coding, junto con soporte de tool calling, permiten integrarlo como agente que invoca herramientas y ejecuta flujos multi-paso en pipelines de desarrollo.
- Atencion al cliente multilingue: soporta ingles, chino y otros idiomas, con conversaciones multi-turno y contexto arquitectonico de hasta 1M de tokens para historiales largos.
- Procesamiento de documentos con vision: el encoder de vision permite tareas de comprension de imagenes y documentos escaneados junto con texto.
- Razonamiento con esfuerzo configurable: el bucle de recurrencia de 1 a 9 pasadas permite ajustar el coste computacional frente a la profundidad de razonamiento segun la tarea.
- Despliegue en portatiles y estaciones de trabajo: al estar en formato MLX, es adecuado para entornos de desarrollo en macOS con inferencia local y privacidad de datos.
- Evaluacion e investigacion: util como modelo de referencia MoE de 35B/3B activos para experimentos de cuantizacion y comparativas en hardware de consumo.

## Benchmarks y rendimiento

La model card del autor publica resultados sobre una suite propia de 1.214 preguntas (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164), con temperatura 0 y thinking OFF. Los datos corresponden a variantes MLX 8-bit y 4-bit, no a esta cuantizacion de 3 bits:

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

No se han publicado resultados de benchmarks especificos para la variante MLX 3-bit en la informacion disponible. Los datos de rendimiento de servicio de la model card corresponden a otras plataformas (DGX Spark GB10 NVFP4, AMD Strix Halo Q4_K_M, Apple M4 Max 128 GB con MLX 4-bit a 30,11 t/s), no a esta cuantizacion de 3 bits.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 57,6 GB y la model card indica 24,53 GB para la cuantizacion 3-bit; se requiere memoria unificada de Apple Silicon suficiente para pesos mas cache KV.
- GPU recomendadas: Apple Silicon con Metal (M-series); la model card reporta pruebas en Apple M4 Max 128 GB con la variante 4-bit a 30,11 t/s de decodificacion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada amplia (se recomienda al menos 32-64 GB para margen de contexto).
- Opciones de despliegue: MLX (libreria nativa de este repo); el autor menciona GGUF y hanzoai/engine para otras plataformas.
- Latencia y throughput: no disponible para esta cuantizacion 3-bit; la model card solo publica 30,11 t/s de decodificacion para la variante MLX 4-bit en M4 Max 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite autor) | Licencia | Formato |
|---|---|---|---|---|---|
| Zen7-35B-A3B MLX 3-bit (este) | 35B total / 3B activos | Hasta 1M (arquitectura) | No disponible para 3-bit | Apache 2.0 | MLX safetensors |
| Zen7-35B-A3B MLX 4-bit | 35B / 3B activos | Hasta 1M (arquitectura) | 87,4% total (1.214) | Apache 2.0 | MLX |
| Zen7-35B-A3B MLX 8-bit | 35B / 3B activos | Hasta 1M (arquitectura) | 89,5% total (1.214) | Apache 2.0 | MLX |
| Qwen4-35B-A3B-Unbound BF16 | 35B / 3B activos | No disponible | 84,8% total (1.214) | No disponible | BF16 |

La comparativa se limita a variantes de la misma familia y a la referencia Qwen4 citada por el autor; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados no incluyen esta cuantizacion de 3 bits; el rendimiento real sera inferior al de las variantes 4-bit y 8-bit.
- La cuantizacion de 3 bits puede degradar tareas sensibles a precision, como matematicas y generacion de codigo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la model card.
- El soporte de idiomas se limita a ingles, chino y multilingue generico; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de las dependencias de MLX.
- El tamano del repo (57,6 GB) es mayor que el peso de la cuantizacion (24,53 GB), probablemente por incluir artefactos adicionales; verificar antes de descargar.
- El contexto arquitectonico de 1M tokens no garantiza calidad equivalente en toda la ventana; no hay evaluaciones de contexto largo publicadas.
- Los datos de alineacion y gates de la model card son autoinformados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Pagina del modelo: https://hanzo.ai/zen7
- Perfil del autor en Hugging Face: https://huggingface.co/zenlm
