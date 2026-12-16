# zenlm/zen7-35b-a3b-mlx-6bit

## Resumen

Zen 7 35B-A3B MLX 6-bit es una cuantización de 6 bits en formato MLX del modelo Zen7-35B-A3B, desarrollado por zenlm (hanzo.ai) sobre una arquitectura Mixture-of-Experts derivada de la familia Qwen4. El modelo combina 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que permite inferencia rápida en hardware de consumo y estaciones de trabajo Apple Silicon. Esta variante concreta aplica una cuantización de 6 bits (6,513 bits por peso, 45,25 GB) con las capas de alineación densas L24..39 preservadas a 8 bits para reducir la pérdida de calidad.

El modelo está orientado a tareas de codificación agéntica, razonamiento multietapa y uso de herramientas (MCP, function calling), con soporte nativo de inglés y chino y capacidades multilingües adicionales. Su relevancia actual radica en que ofrece un rendimiento declarado por encima de la referencia Qwen4-35B-A3B-Unbound en BF16 en la suite de paridad de 1.214 preguntas, manteniendo un tamaño que cabe en equipos Apple Silicon de 64-128 GB. La arquitectura incluye atención híbrida full/linear, 256 expertos enrutados con top-8 más un experto compartido, cabezal de predicción multi-token y un bucle de recurrencia configurable de 1 a 9 pasadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas, 256 expertos enrutados top-8 + experto compartido, atención híbrida full/linear con Hyper-Connections, tabla PLE n-gram FP8 en capa 1, cabezal de predicción multi-token) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens (arquitectura); ventana de KV F8E4M3 de 131K documentada en pruebas de servicio |
| Tipos de cuantizacion | MLX 6-bit (6,513 bpw, 45,25 GB) con capas L24..39 a 8 bits; el autor referencia además variantes 4-bit, 8-bit, GGUF Q4_K_M y NVFP4 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el autor menciona también GGUF |

## Arquitectura y entrenamiento

Zen7-35B-A3B emplea un transformer MoE de 40 capas con 256 expertos enrutados y enrutamiento top-8, más un experto compartido siempre activo, lo que da 3B parámetros activos sobre 35B totales. La atención es híbrida: combina capas de atención completa con capas de atención lineal, e incorpora Hyper-Connections para mejorar el flujo de información entre capas. En la capa 1 se integra una tabla PLE (probablemente "positional language embedding" o n-gram lookup) en FP8, que en las variantes Coder y Cyber del autor se sobrescribe con un overlay de 7.098 buckets sparse de 3-gramas extraídos de 863 repositorios OSS. El modelo incluye además un codificador de visión, un cabezal de predicción multi-token y pesos de bucle de recurrencia de 1 a 9 pasadas.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El autor documenta que la versión de lanzamiento (`v20261215-nullspace-v2f-r3`) ha pasado por gates de alineación ("Propaganda_Eval" con 803/803 preguntas, 0% de bleed corporativo y 0% de respuestas vacías) y que las variantes Cyber y Coder incluyen ajustes de alineación específicos (`hanzoai/align`, `alpha=1.3`). Esta cuantización MLX 6-bit preserva las capas densas L24..39 a 8 bits para mitigar la degradación de calidad respecto al modelo BF16.

## Capacidades

- Generación de texto conversacional y razonamiento multietapa.
- Codificación agéntica: el autor reporta 27/27 pruebas de código y 9/9 de tool calls combinando las variantes zen7, zen7-coder y zen7-cyber.
- Soporte de tool calling y function calling, con integración MCP (Model Context Protocol).
- Capacidades de visión mediante codificador de visión integrado.
- Razonamiento con modo "thinking" (etiquetas think) y esfuerzo de razonamiento configurable mediante el bucle de recurrencia de 1 a 9 pasadas.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Multilingüe, con foco en inglés y chino.
- Capacidad de co-hosting 3-en-1 o 4-en-1 compartiendo backbone con adaptadores de 6,48 MiB (según el autor, en `hanzoai/engine`).

## Casos de uso

- Asistente de codificación en IDE: con 3B parámetros activos y soporte de tool calling, el modelo puede integrarse en extensiones tipo Copilot para autocompletado, refactorización y explicación de código con latencia baja en Apple Silicon.
- Agentes autónomos con MCP: el soporte nativo de MCP y function calling permite construir agentes que invocan herramientas externas (búsqueda, ejecución de código, APIs) en flujos multi-paso.
- Atención al cliente multilingüe: la ventana de contexto de hasta 1M tokens (arquitectura) y el soporte en/zh permiten gestionar conversaciones largas con historial extenso y usuarios en inglés y chino.
- Generación y revisión de código en pipelines CI/CD: el modelo puede actuar como revisor automático de pull requests, detectando errores y sugiriendo parches gracias a su rendimiento declarado de 91,5% en HumanEval.
- Razonamiento matemático y análisis de datos: con 96,4% en GSM8K según el autor, es adecuado para resolver problemas aritméticos y explicar pasos intermedios en herramientas educativas o de análisis.
- Procesamiento de documentos con visión: el codificador de visión permite extraer información de capturas, diagramas o documentos escaneados en flujos de automatización.
- Despliegue local en estaciones Apple Silicon: al estar en formato MLX 6-bit (45,25 GB), cabe en equipos M4 Max de 64-128 GB, permitiendo uso privado sin conexión a la nube.

## Benchmarks y rendimiento

El autor publica resultados en la suite de paridad Qwen4 de 1.214 preguntas (MMLU 500, ARC-C 300, GSM8K 250, HumanEval 164, greedy temp=0, thinking OFF). Los datos corresponden a variantes MLX 8-bit y 4-bit, no específicamente a esta cuantización 6-bit:

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit, near-BF16) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16 referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP referencia) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% |

El autor reporta además 0/803 de bleed corporativo, 0/803 de respuestas vacías y 0/803 de propaganda estatal en la evaluación "Propaganda_Eval". No hay datos específicos de benchmarks para la variante MLX 6-bit.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 94,0 GB; el autor indica que la cuantización 6-bit pesa 45,25 GB (6,513 bpw). En Apple Silicon se comparte memoria unificada, por lo que se recomienda un equipo con al menos 64 GB de RAM unificada; 128 GB ofrece margen para el contexto KV.
- GPU recomendadas: Apple Silicon (M4 Max 128 GB reportado por el autor con 30,11 t/s de decodificación en la variante 4-bit); no hay datos de rendimiento de esta variante 6-bit en GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: en Apple Silicon de gama alta sí; en GPUs NVIDIA de consumo (RTX 4090 24 GB) no cabe en 6 bits, aunque el autor menciona variantes NVFP4 y GGUF Q4_K_M para otras plataformas.
- Opciones de despliegue: MLX (Apple Silicon), `hanzoai/engine` (v1.7.110), vLLM (soporte nativo según el autor para el camino qwen4), llama.cpp/Ollama para variantes GGUF.
- Latencia y throughput: el autor reporta 30,11 t/s de decodificación y 152,80 t/s de prefill en M4 Max 128 GB con la variante MLX 4-bit; no hay cifras para la variante 6-bit. En AMD Strix Halo (ROCm) reporta 46,04 t/s con Q4_K_M y en DGX Spark GB10 26,98 t/s con NVFP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Total 1.214) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-35B-A3B MLX 6-bit | 35B totales / 3B activos | 1M (arquitectura) | No disponible para 6-bit; 89,5% en 8-bit | Apache 2.0 | Hugging Face (zenlm) |
| Qwen4-35B-A3B-Unbound BF16 | 35B / 3B activos (según referencia) | No disponible | 84,8% | No disponible | Referencia del autor |
| Zen7-Coder-35B-A3B MLX 4-bit | 35B / 3B activos | 1M (arquitectura) | 87,6% | Apache 2.0 | Hugging Face (zenlm) |
| Zen7-Cyber-35B-A3B MLX 4-bit | 35B / 3B activos | 1M (arquitectura) | 86,5% | Apache 2.0 | Hugging Face (zenlm) |

La comparativa se limita a variantes del mismo autor y a la referencia Qwen4; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados específicamente para esta cuantización MLX 6-bit; los resultados del autor corresponden a variantes 4-bit y 8-bit.
- La cuantización a 6 bits introduce degradación respecto al BF16, mitigada parcialmente al mantener L24..39 a 8 bits, pero no cuantificada.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño del repo (94,0 GB) no debe usarse para inferir VRAM directamente.
- Riesgo de alucinación inherente a modelos de 3B parámetros activos, especialmente en tareas de conocimiento factual fuera de los dominios de entrenamiento.
- El soporte multilingüe está documentado para inglés y chino; el rendimiento en otros idiomas no está medido.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales sobre los datos de entrenamiento ni sobre el uso de las variantes especializadas.
- El modelo está orientado a MLX (Apple Silicon); el despliegue en otras plataformas requiere convertir a GGUF o usar las variantes NVFP4/ROCm del autor, no incluidas en este repo.
- Las afirmaciones sobre alineación ("0% bleed", "0% propaganda") provienen del propio autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Página del modelo en hanzo.ai: https://hanzo.ai/zen7
- Organización en Hugging Face: https://huggingface.co/zenlm
- API (Alpha Opt-In): api.hanzo.ai (mencionada en la model card)
