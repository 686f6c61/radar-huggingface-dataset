# zenlm/zen7-35b-a3b

## Resumen
Zen 7 35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por zenlm (con la colaboración de hanzo-ai y zoo-labs), publicado bajo licencia Apache 2.0. Su nombre indica una arquitectura de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que permite una inferencia mucho más económica que un modelo denso equivalente. La arquitectura declarada por el autor combina atención híbrida completa/lineal, Hyper-Connections, una tabla PLE de n-gramas en FP8 en la capa 1, un codificador de visión y una cabeza de predicción multi-token, con una ventana de contexto arquitectónica de 1 millón de tokens.

El checkpoint publicado es la versión canónica en BF16 (113,71 GB, 33 shards) de la que derivan las variantes NVFP4, GGUF y MLX de la familia. El modelo está orientado a generación de texto, razonamiento, código y tareas agénticas (tool calling, MCP), y se distribuye con soporte multilingüe (inglés, chino y otros idiomas). Su relevancia actual radica en que ofrece un checkpoint abierto con licencia permisiva y una arquitectura MoE de activación dispersa que se puede servir en hardware de consumo y en plataformas de memoria unificada (Apple M4 Max, AMD Strix Halo, DGX Spark).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida completa/lineal, Hyper-Connections, tabla PLE de n-gramas en FP8 y codificador de visión; 40 capas, 256 expertos enrutados con top-8 más experto compartido |
| Parametros totales | 35.000 millones (declarado por el autor); los metadatos del Hub indican 56.823.261.843 parámetros de pesos completos |
| Parametros activos | ~3.000 millones (según el nombre 35B-A3B) |
| Longitud de contexto | Arquitectura de 1M tokens (el autor indica 1M-token context architecture); no se detalla la longitud efectiva de entrenamiento |
| Tipos de cuantizacion | BF16 canónico, NVFP4, GGUF (incluye Q4_K_M y MIXED-v2), MLX 8-bit y 4-bit |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards), GGUF, MLX |
| Tamaño del repo | 129,9 GB |
| Pipeline | text-generation (tags incluyen image-text-to-text) |

## Arquitectura y entrenamiento
El modelo es un transformer MoE de 40 capas con 256 expertos enrutados y enrutamiento top-8 más un experto compartido, lo que da lugar a una activación dispersa de aproximadamente 3.000 millones de parámetros. El autor describe atención híbrida (combinación de atención completa y lineal), Hyper-Connections, una tabla PLE de n-gramas en FP8 en la capa 1, un codificador de visión, una cabeza de predicción multi-token y pesos de bucle de recurrencia de 1 a 9 pasadas. La arquitectura está diseñada para una ventana de contexto de 1 millón de tokens.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO en el entrenamiento base. El autor sí documenta variantes especializadas derivadas del checkpoint canónico: Zen7-Coder (con un overlay PLE de 863 repositorios OSS, 7.098 buckets de 3-gramas sin colisiones) y Zen7-Cyber (con un adaptador `hanzoai/align` en capas L8..39 y alpha=1.3). También menciona gates de alineación y "zero-bleed" evaluados con un conjunto `Propaganda_Eval` de 803 preguntas.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno.
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K y ARC-Challenge).
- Generación de código y tareas de programación (evaluado en HumanEval; variante Zen7-Coder orientada a coding agéntico).
- Soporte de tool calling / function calling y de agentes con razonamiento multi-paso (tags `agentic-coding` y `mcp`).
- Capacidades multimodales de entrada imagen-texto (tag `image-text-to-text` y codificador de visión declarado).
- Capacidades multilingües: inglés, chino y otros idiomas.
- Modo de razonamiento configurable mediante `reasoning_effort` y bucles de recurrencia de 1 a 9 pasadas en `hanzoai/engine`.
- Cabeza de predicción multi-token (MTP) para decodificación acelerada.
- Variantes especializadas: Zen7-Coder (código) y Zen7-Cyber (tareas de seguridad autorizadas).

## Casos de uso
- Asistente de programación en producción: el modelo soporta tool calling y MCP, y la variante Zen7-Coder incorpora un overlay PLE con 863 repositorios OSS, lo que lo hace adecuado para integrarse en pipelines de CI/CD y agentes de edición de código.
- Atención al cliente automatizada: con una arquitectura de contexto de hasta 1M tokens, puede gestionar conversaciones multi-turno largas y mantener el hilo de incidencias complejas.
- Análisis de documentos e imágenes: el codificador de visión y el pipeline image-text-to-text permiten extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Automatización de tareas de seguridad ofensiva autorizada: la variante Zen7-Cyber está ajustada para tareas de pentest y CTF (SQLi, XSS, SSRF, Kerberoasting, ROP), con gate de falsos rechazos documentado.
- Despliegue en hardware de consumo o memoria unificada: con cuantización GGUF Q4_K_M o MLX 4-bit puede ejecutarse en Apple M4 Max 128 GB (30,11 t/s) o AMD Strix Halo (46,04 t/s), lo que lo hace viable para prototipos locales y entornos sin GPU de datacenter.
- Razonamiento matemático y educativo: los resultados en GSM8K (96,4%) y ARC-C (94,7%) lo hacen apto para tutores automáticos y resolución de problemas paso a paso.
- Servicio multi-modelo con backbone compartido: `hanzoai/engine` permite co-hosting 3-in-1 o 4-in-1 de zen7, coder y cyber con adaptadores de 6,48 MiB, útil para plataformas que sirven varias especializaciones con un solo backbone.

## Benchmarks y rendimiento
Evaluación sobre la suite de paridad Qwen4 de 1.214 preguntas (MMLU 500 + ARC-Challenge 300 + GSM8K 250 + HumanEval 164), greedy temp=0.0, thinking OFF, según el autor:

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Rendimiento de servicio declarado por el autor (hanzoai/engine v1.7.110):

| Plataforma | Cuantización | Concurrencia | Decode por stream | Decode agregado |
|---|---|---|---|---|
| NVIDIA DGX Spark GB10 | NVFP4, 1 pasada | c=1/4/8 | 26,98 / 13,57 / 9,39 t/s | 26,98 / 54,29 / 75,16 t/s |
| AMD Strix Halo (ROCm) | Q4_K_M + PLE | c=1/4 | 46,04 / 11,54 t/s | 46,04 / 46,16 t/s |
| Apple M4 Max 128 GB | MLX 4-bit | live | 30,11 t/s | 152,80 t/s prefill |

Gates adicionales declarados: 0/803 de bleed corporativo y 0/803 de respuestas vacías en `Propaganda_Eval`; 0/8 falsos rechazos en tareas de pentest autorizadas para Zen7-Cyber; 27/27 en coding y 9/9 en tool calls combinando las tres variantes.

## Requisitos de hardware
- BF16 canónico: 113,71 GB en 33 shards; requiere múltiples GPU de datacenter (A100/H100 80 GB) o memoria unificada de gran capacidad.
- NVFP4: 28,33 GiB de GPU en NVIDIA DGX Spark GB10 con max_passes=3 y KV F8E4M3 de 131K; 33,25 GiB con max_passes=9; suelo de ~26,5 GiB con 32K. El PLE de 20,5 GiB se mapea en host (0 VRAM).
- GGUF Q4_K_M: 44,64 GiB GTT + 0,92 GiB VRAM en AMD Strix Halo, co-hospedando zen7 y zen7-mini.
- MLX 4-bit: 0,85–7,67 GiB RSS en Apple M4 Max 128 GB.
- GPU recomendadas: NVIDIA DGX Spark GB10 (sm_121a), RTX PRO 6000 (sm_120a) para NVFP4; AMD Strix Halo (gfx1151) para GGUF ROCm; Apple M4 Max para MLX.
- Cabe en GPU de consumo con cuantización 4-bit (MLX o GGUF Q4_K_M) en equipos con 32 GB o más de memoria unificada; en GPU dedicada de consumo no se documenta un caso de despliegue.
- Opciones de despliegue: vLLM (ruta qwen4, soporte nativo de NVFP4 y PLE), `hanzoai/engine` (soporte de bucles de recurrencia y co-hosting), llama.cpp/GGUF, MLX.
- Latencia y throughput: ver tabla de benchmarks (26,98 t/s en DGX Spark con 1 pasada; 46,04 t/s en Strix Halo con Q4_K_M; 30,11 t/s en M4 Max con MLX 4-bit).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite 1.214) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-35B-A3B | 35B totales / 3B activos (MoE) | 1M (arquitectura) | 89,5% (MLX 8-bit) | Apache 2.0 | Hugging Face, hanzo.ai, api.hanzo.ai |
| Qwen4-35B-A3B-Unbound | 35B totales / 3B activos (MoE) | no disponible | 84,8% (BF16) | no disponible en la información | referencia del autor |
| Zen7-Coder-35B-A3B | 35B totales / 3B activos (MoE) | 1M (arquitectura) | 87,6% (MLX 4-bit) | Apache 2.0 | Hugging Face |
| Zen7-Cyber-35B-A3B | 35B totales / 3B activos (MoE) | 1M (arquitectura) | 86,5% (MLX 4-bit) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Los benchmarks publicados son autoinformados por el autor sobre una suite propia de paridad Qwen4; no hay verificación independiente en la información disponible.
- El autor documenta gates de "zero-bleed" y alineación, pero no se detallan sesgos conocidos ni evaluaciones de seguridad estándar (p. ej. TruthfulQA, BBQ).
- Riesgo de alucinación no cuantificado en la información proporcionada.
- El contexto arquitectónico es de 1M tokens, pero no se especifica la longitud efectiva de entrenamiento; el rendimiento más allá de la ventana entrenada puede degradarse.
- Los idiomas declarados son inglés, chino y multilingüe, sin lista completa ni evaluación por idioma.
- La licencia Apache 2.0 permite uso comercial, pero las variantes Zen7-Cyber están orientadas a tareas de seguridad ofensiva autorizada; su uso fuera de ese marco puede tener implicaciones legales.
- El despliegue en BF16 requiere ~114 GB de memoria; en producción conviene usar cuantizaciones NVFP4, GGUF o MLX.
- El soporte de bucles de recurrencia (1–9 pasadas) y co-hosting 3-in-1 solo está disponible en `hanzoai/engine`; vLLM estándar solo soporta una pasada.
- Los metadatos del Hub (56,8B parámetros de pesos) no coinciden con el nombre comercial (35B); conviene verificar el tamaño real antes de planificar hardware.

## Enlaces
- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b
- Página del modelo: https://hanzo.ai/zen7
- API: https://api.hanzo.ai (Alpha Opt-In)
- Organización en Hugging Face: https://huggingface.co/zenlm
