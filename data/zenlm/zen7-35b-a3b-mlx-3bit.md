# zenlm/zen7-35b-a3b-mlx-3bit

## Resumen

Zen 7 35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por zenlm (Hanzo AI / Zoo Labs) que combina 35.000 millones de parametros totales con 3.000 millones activos por token. Esta ficha corresponde a la variante `zen7-35b-a3b-mlx-3bit`, una cuantizacion de 3 bits (3,529 bits por peso, 24,53 GB) empaquetada en formato MLX para Apple Silicon, con las capas densas L24..39 preservadas a 8 bits.

El modelo esta orientado a generacion de texto, razonamiento, codigo y uso agente (agentic coding, soporte MCP), con arquitectura de contexto de 1M de tokens, atencion hibrida full/linear, Hyper-Connections, tabla PLE de n-gramas en FP8, encoder de vision, cabeza de prediccion multi-token y pesos de bucle de recurrencia 1-9x. Se publica bajo licencia Apache 2.0 y soporta ingles, chino y multilingue.

Es relevante ahora porque la propia model card indica que esta build ha sido reemplazada por una version reparada (`zenlm/zen7-35b-a3b-mlx-3bit-r1`) que mantiene los expertos en 3 bits pero sube atencion, embeddings y cabeza a 4 bits, con mejor puntuacion en los paneles de ciencia del autor. Para nuevas integraciones, la r1 es la referencia recomendada por el propio desarrollador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas, 256 expertos enrutados con top-8 + experto compartido, atencion hibrida full/linear con Hyper-Connections, cabeza de prediccion multi-token, bucle de recurrencia 1-9x) |
| Parametros totales | 35B (segun nombre del modelo y model card) |
| Parametros activos | 3B (segun nombre del modelo y model card) |
| Longitud de contexto | 1M tokens (arquitectura; 1.048.576) |
| Tipos de cuantizacion | MLX 3-bit (3,529 bpw, 24,53 GB); capas densas L24..39 a 8 bits; existe variante 4-bit y GGUF (tag `gguf`) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); tag adicional `gguf` |

## Arquitectura y entrenamiento

La arquitectura es un Mixture-of-Experts de 40 capas con 256 expertos enrutados y enrutamiento top-8 mas un experto compartido, lo que da 35B totales y 3B activos. Incorpora atencion hibrida entre capas full y linear, Hyper-Connections, una tabla PLE (n-gram) en FP8 en la capa 1, un encoder de vision, una cabeza de prediccion multi-token y pesos de bucle de recurrencia de 1 a 9x. La model card declara una arquitectura de contexto de 1M tokens.

El build corresponde a la release `v20261215-nullspace-v2f-r3` sobre `hanzo-engine v1.7.114`. En esta cuantizacion MLX 3-bit se conservan las capas densas L24..39 a 8 bits para limitar la perdida de calidad. La model card menciona ademas variantes especializadas (`Zen7-Coder` y `Zen7-Cyber`) con un overlay PLE de 863 repositorios OSS (7.098 buckets 3-grama sin colision) integrado en la tabla PLE de la capa 1. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo "thinking" (etiquetas think) y `reasoning_effort` configurable.
- Generacion de codigo y resolucion de tareas de software (HumanEval, LiveCodeBench, SWE-bench en la model card).
- Matematicas y razonamiento cientifico (GSM8K, AIME 2025, GPQA Diamond reportados).
- Soporte de tool calling / function calling y de agentes multi-paso; tag `mcp` para integracion con Model Context Protocol.
- Capacidad de vision mediante encoder de vision integrado.
- Capacidades multilingues (ingles, chino y multilingue).
- Modo de cuantizacion MLX para Apple Silicon y despliegue multi-plataforma via `hanzo-engine` (macOS Apple Silicon, Linux CUDA, ROCm, Vulkan/Intel Xe2/Xe3).
- Decodificacion con cabeza de prediccion multi-token y bucle de recurrencia configurable (1-9x).

## Casos de uso

- Asistencia de programacion en local sobre Mac: el modelo cabe en Apple Silicon con cuantizacion MLX 3-bit (24,53 GB) y soporta tool calling, por lo que puede integrarse en editores y flujos de autocompletado y refactorizacion sin salida a la nube.
- Agentes de codigo multi-paso: con 1M de contexto arquitectonico y soporte MCP, puede mantener el estado de tareas largas (repositorios completos, trazas de herramientas) en una sola ventana.
- Atencion al cliente multilingue: conversaciones multi-turno en ingles y chino con contexto largo, usando el modo thinking para consultas complejas y desactivandolo para respuestas rapidas.
- Analisis de documentos extensos con vision: el encoder de vision permite procesar capturas, diagramas o paginas escaneadas junto a texto largo dentro del mismo contexto.
- Razonamiento cientifico y matematico asistido: util en entornos de investigacion que necesitan un modelo local con buen rendimiento en GPQA Diamond y AIME (76,3% y 66,7% reportados en variante 4-bit con thinking ON).
- Generacion de codigo en pipelines de CI/CD: la variante Coder con overlay PLE de repositorios OSS puede usarse para revisiones y parches automatizados en entornos controlados.
- Despliegue en estaciones de trabajo con GPU consumer o DGX Spark: `hanzo-engine` reporta 232,7 GB/s en GEMV uint4 sobre Blackwell sm_121a, lo que facilita inferencia local de baja latencia.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (suite de paridad de 1.214 preguntas, thinking OFF, temp=0,0). La fila de esta cuantizacion MLX 3-bit no aparece en la tabla; se muestran las variantes 8-bit y 4-bit como referencia:

| Modelo (v20261215-nullspace-v2f-r3) | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE OSS) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16 referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% |

Benchmarks externos (thinking ON, `reasoning_effort=high`, temp=0,0, passes=1), medidos sobre variante MLX 4-bit o `zen7` v2f-r3:

| Benchmark | Cobertura | Resultado | Notas |
|---|---|---:|---|
| GPQA Diamond | 198/198 | 76,3% (151/198) | Estricto boxed 75,8% |
| AIME 2025 | 30/30 | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | 30 problemas (2025-01..04) | 46,7% (14/30) | Easy 77,8%, Medium 57,1%, Hard 21,4% |
| SWE-bench Verified | 20 tareas Python, max_turns=14 | 45,0% (9/20) | Django 5/10, Flask 1/1, SymPy 3/9 |

No se han publicado resultados de benchmarks especificos para la cuantizacion MLX 3-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 24,53 GB para los pesos en MLX 3-bit; la model card menciona 5,31 GiB de KV cache (4-bit) y 3,59 GiB (3-bit) para 1M de tokens con Polar KV Cache, y 0,295 GiB de HBM por usuario activo con QSA Cold-Page Offload.
- GPU recomendadas: Apple Silicon (formato MLX nativo); Linux CUDA sm_121a (DGX Spark GB10) y sm_120a; ROCm gfx1151 (Strix Halo); Vulkan/Intel Xe2 y Xe3. No se detallan modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en Apple Silicon con memoria unificada de 32 GB o superior; en GPU dedicadas no se especifica en la informacion disponible.
- Opciones de despliegue: MLX (libreria nativa), `hanzo-engine v1.7.114` (instalacion via `curl -fsSL https://hanzo.sh | sh` y `hanzo model run zen7`), vLLM (mencionado como compatible con el overlay PLE), y tag `gguf` para llama.cpp/Ollama (no se detalla).
- Latencia y throughput: la model card reporta 232,7 GB/s de ancho de banda sostenido en GEMV uint4 sobre DGX Spark GB10 y 9,33 ms de restauracion de cold-page en Metal; no se reportan tokens/s de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite 1.214) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Zen7-35B-A3B MLX 3-bit (esta ficha) | 35B total / 3B activos | 1M | no disponible para 3-bit | Apache 2.0 | Hugging Face (zenlm) |
| Zen7-35B-A3B MLX 4-bit | 35B total / 3B activos | 1M | 87,4% | Apache 2.0 | Hugging Face (zenlm) |
| Zen7-35B-A3B MLX 8-bit | 35B total / 3B activos | 1M | 89,5% | Apache 2.0 | Hugging Face (zenlm) |
| Qwen4-35B-A3B-Unbound BF16 | 35B total / 3B activos | no disponible | 84,8% | no disponible | referencia del autor |

La comparativa con otros modelos MoE de 35B no se ha detallado en la informacion disponible; los datos se limitan a las variantes del propio Zen7 y a la referencia Qwen4-Unbound que usa el autor en su suite.

## Limitaciones y advertencias

- Esta build MLX 3-bit ha sido reemplazada por `zenlm/zen7-35b-a3b-mlx-3bit-r1`, que el propio autor recomienda por mejor rendimiento en sus paneles de ciencia; usar la 3-bit original para nuevas integraciones entraña riesgo de menor calidad.
- La cuantizacion 3-bit implica perdida de precision frente a 4-bit y 8-bit; no hay benchmarks publicados para esta variante concreta.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks del autor son autoinformados y no se han verificado de forma independiente.
- Sesgos conocidos no documentados en la informacion disponible; la model card menciona pruebas de "zero-bleed" y de propaganda, pero no analisis de sesgo general.
- El soporte de idiomas se limita a ingles, chino y multilingue generico; el rendimiento en castellano no esta documentado.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar los terminos de `hanzo-engine` y de los modelos base referenciados (Qwen4) antes de produccion.
- La model card incluye afirmaciones de rendimiento y de gates de alineamiento del propio autor; no se dispone de evaluacion externa que las confirme.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Version reparada recomendada: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit-r1
- Pagina del modelo: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Perfil del autor en Hugging Face: https://huggingface.co/zenlm
- Instalador del motor: https://hanzo.sh
