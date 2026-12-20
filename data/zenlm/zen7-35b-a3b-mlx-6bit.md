# zenlm/zen7-35b-a3b-mlx-6bit

## Resumen

Zen 7 35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado por zenlm (Hanzo AI / Zoo Labs) y publicado bajo licencia Apache 2.0. La ficha corresponde a la variante `zenlm/zen7-35b-a3b-mlx-6bit`, una cuantización MLX de 6 bits (`6.513 bpw`, 45,25 GB) pensada específicamente para Apple Silicon, en la que las capas densas L24..39 se mantienen en 8 bits para preservar la fidelidad.

El modelo está orientado a programación agéntica y flujos con herramientas (tool calling, MCP), con una arquitectura híbrida de atención full/linear, 40 capas, 256 expertos enrutados con top-8 más un experto compartido, cabezal de predicción multi-token, codificador de visión y pesos de recurrencia interna de 1 a 9 pasos. La arquitectura declara soporte para 1M de tokens de contexto y está entrenado principalmente en inglés y chino, con capacidades multilingües.

Su relevancia radica en combinar un coste de inferencia bajo (3B activos) con resultados competitivos frente a referencias BF16 del mismo tamaño en suites de razonamiento y código, además de un ecosistema de despliegue multiplataforma (`hanzo-engine`) que cubre macOS, CUDA, ROCm y Vulkan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts híbrida (atención full/linear con Hyper-Connections, 40 capas, 256 expertos enrutados top-8 + experto compartido) |
| Parámetros totales | 35B |
| Parámetros activos | 3B |
| Longitud de contexto | 1M tokens (arquitectura) |
| Tipos de cuantización | MLX 6-bit (6,513 bpw, 45,25 GB; capas L24..39 en 8-bit); se mencionan además variantes MLX 8-bit, MLX 4-bit, GGUF (Q4_K_M, oQ3h-MTP) y NVFP4 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); se mencionan variantes GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de 40 capas con 256 expertos enrutados y enrutamiento top-8 más un experto compartido, lo que reduce el cómputo por token a 3B parámetros activos sobre un total de 35B. Incorpora atención híbrida (full attention combinada con atención linear) con Hyper-Connections, una tabla PLE de n-gramas en FP8 en la capa 1, un codificador de visión, un cabezal de predicción multi-token y pesos de bucle de recurrencia de 1 a 9 pasos. La arquitectura está diseñada para un contexto de 1M de tokens.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí describe innovaciones de despliegue y especialización: overlays PLE de código abierto (7.098 buckets 3-gram sparse sin colisiones sobre 863 repositorios Hanzo/Lux/Zoo) e inyección de alineación (`hanzoai/align`) en las variantes Coder y Cyber. A nivel de inferencia, `hanzo-engine v1.7.114` incluye Polar KV Cache de 4/3 bits (5,31 GiB / 3,59 GiB para 1M tokens), offload de páginas frías QSA y decodificación especulativa DFlash-2.

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking (etiquetas think) con `reasoning_effort` configurable.
- Programación agéntica: resolución de tareas de código, parches sobre repositorios y flujos multi-paso.
- Soporte de tool calling y function calling, con integración MCP mencionada en las etiquetas.
- Capacidades multimodales parciales: la arquitectura incluye codificador de visión.
- Multilingüe con foco en inglés y chino.
- Predicción multi-token y recurrencia interna configurable (1 a 9 pasos).
- Variantes especializadas: Zen7-Coder y Zen7-Cyber (esta última orientada a tareas de seguridad autorizadas).

## Casos de uso

- Asistente de programación en IDE: con 3B parámetros activos y tool calling, el modelo puede sugerir código, ejecutar herramientas de análisis estático y aplicar parches dentro de un bucle agéntico sin saturar la GPU del desarrollador.
- Resolución de incidencias sobre repositorios: la variante Coder, con el overlay PLE sobre 863 repositorios OSS, está pensada para localizar y modificar código en proyectos reales; en SWE-bench Verified (slice de 20 tareas Python) obtiene 45,0%.
- Atención al cliente multi-turno: el contexto de 1M tokens permite mantener historiales largos y documentación de producto en la misma ventana sin truncar conversaciones.
- Automatización de pipelines CI/CD: el soporte de function calling permite invocar comandos, interpretar logs y proponer correcciones dentro de un flujo automatizado.
- Análisis de documentos extensos en inglés y chino: la ventana de 1M tokens y el soporte bilingüe lo hacen adecuado para resúmenes y extracción sobre contratos o informes largos.
- Evaluación de seguridad autorizada: la variante Zen7-Cyber está orientada a tareas de pentest y CTF, con 0/8 falsos rechazos en tareas autorizadas según la model card.
- Despliegue local en Apple Silicon: la cuantización MLX 6-bit (45,25 GB) permite ejecutar el modelo en Macs con memoria unificada amplia mediante la librería MLX.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (thinking OFF, temp=0,0):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Benchmarks externos (thinking ON, `reasoning_effort=high`, temp=0,0):

| Benchmark | Cobertura | Modelo | Resultado |
|---|---|---|---:|
| GPQA Diamond | 198/198 | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) |
| AIME 2025 | 30/30 | zen7 (v2f-r3) | 66,7% (20/30) |
| LiveCodeBench v6 | slice de 30 problemas | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) |
| SWE-bench Verified | slice de 20 tareas Python | zen7 (v2f-r3) | 45,0% (9/20) |

No se han publicado resultados específicos de la cuantización MLX 6-bit en la información disponible; los datos anteriores corresponden a otras variantes del mismo modelo base.

## Requisitos de hardware

- La cuantización MLX 6-bit ocupa 45,25 GB en disco y requiere al menos esa cantidad de memoria unificada en Apple Silicon; el tamaño del repo es de 94,0 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia para la variante MLX; para otras variantes se mencionan NVIDIA DGX Spark GB10 (Blackwell `sm_121a`), ROCm `gfx1151` (Strix Halo) e Intel Xe2/Xe3 vía Vulkan.
- No cabe en GPU de consumo de 24 GB en esta cuantización; las variantes 4-bit o GGUF Q4_K_M son las opciones viables para ese rango.
- Opciones de despliegue: MLX (librería nativa), `hanzo-engine v1.7.114` (`hanzo model run zen7`), vLLM para variantes compatibles y GGUF para llama.cpp/Ollama.
- Rendimiento de memoria declarado: Polar KV Cache de 4 bits reduce el footprint de 1M tokens a 5,31 GiB (3,59 GiB en 3 bits); offload QSA de 0,295 GiB HBM por usuario activo con restauración de 9,33 ms en Metal; 232,7 GB/s sostenidos en GEMV uint4 sobre DGX Spark GB10. No se publican cifras de latencia o throughput de generación para la variante MLX 6-bit.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite 1.214) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Zen7-35B-A3B (MLX 6-bit) | 35B / 3B activos | 1M | No disponible para esta cuantización | Apache 2.0 | Hugging Face (zenlm) |
| Zen7-35B-A3B (MLX 8-bit) | 35B / 3B activos | 1M | 89,5% | Apache 2.0 | Hugging Face (zenlm) |
| Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B activos | No disponible | 84,8% | No disponible | Referencia citada en la model card |

## Limitaciones y advertencias

- Los benchmarks publicados corresponden a variantes 4-bit, 8-bit y BF16; no hay mediciones específicas de la cuantización MLX 6-bit.
- El recuento de parámetros de la ficha de Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- El soporte multilingüe declarado se centra en inglés y chino; el rendimiento en castellano no está documentado.
- Los resultados de SWE-bench Verified y LiveCodeBench v6 provienen de slices reducidos (20 y 30 tareas), por lo que su generalización es limitada.
- Riesgo de alucinación no cuantificado en la información disponible; como en cualquier modelo generativo, requiere validación en producción.
- La licencia Apache 2.0 permite uso comercial, pero las variantes Coder y Cyber incorporan overlays y pesos de alineación propios cuyo detalle de licencia no se especifica.
- La cuantización MLX está atada al ecosistema Apple Silicon; para otros backends es necesario usar las variantes GGUF o safetensors estándar.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Página del modelo: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalación del motor: https://hanzo.sh
