# zenlm/zen7-35b-a3b-mlx-3bit

## Resumen

Zen 7 35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por zenlm, con 35.000 millones de parametros totales y 3.000 millones activos por token. La ficha que nos ocupa es la cuantizacion de 3 bits (3,529 bits por peso, 24,53 GB) en formato MLX, pensada para ejecucion local en Apple Silicon. Emplea 40 capas, 256 expertos enrutados con enrutamiento top-8 mas un experto compartido, atencion hibrida full/linear con Hyper-Connections y una ventana de contexto arquitectonica de 1 millon de tokens.

El modelo esta orientado a programacion agentica y orquestacion de herramientas (MCP, function calling), con variantes especializadas publicadas por el autor (Zen7-Coder y Zen7-Cyber) que anaden overlays de n-gramas PLE sobre repositorios de codigo abierto. Es relevante ahora porque demuestra un rendimiento competitivo frente a su referencia Qwen4-35B-A3B-Unbound (89,5% frente a 84,8% en la suite paritaria de 1.214 preguntas en la version MLX de 8 bits) manteniendo un perfil de memoria que cabe en equipos de escritorio con GPU integrada de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido full/linear attention con Hyper-Connections, 40 capas, 256 expertos enrutados top-8 + experto compartido, cabezal de prediccion multi-token y pesos de recurrencia 1-9x |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (arquitectonica) |
| Tipos de cuantizacion | MLX 3-bit (3,529 bpw, 24,53 GB) con capas densas L24..39 en 8 bits; existen variantes 4-bit, 8-bit y GGUF |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tambien disponible GGUF |

## Arquitectura y entrenamiento

El modelo combina una atencion hibrida (bloques full attention alternados con capas de atencion lineal) con Hyper-Connections, un mecanismo de conexiones residuales aprendidas entre capas. El MoE tiene 256 expertos enrutados con top-8 y un experto compartido siempre activo, lo que reduce drasticamente el coste computacional por token (3B activos sobre 35B totales). Ademas incorpora una tabla PLE (Per-Layer Embedding) n-grama en FP8 en la capa 1, un codificador de vision, un cabezal de prediccion multi-token (MTP) para decodificacion especulativa y pesos de bucle de recurrencia entrenables de 1 a 9 repeticiones.

La version etiquetada `v20261215-nullspace-v2f-r3` es el lanzamiento oficial. El autor reporta gates de alineacion ("Propaganda_Eval", 803 preguntas) con 0% de fugas de marca/corporativas y 0% de respuestas vacias. Las variantes Zen7-Coder y Zen7-Cyber incorporan un overlay PLE de 7.098 buckets 3-grama con colision cero extraidos de 863 repositorios OSS, inyectados directamente en la capa 1. No se han publicado detalles sobre el volumen total de tokens de entrenamiento ni sobre la composicion exacta del dataset.

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas (etiqueta `multilingual`).
- Razonamiento con modo "thinking" activable (`reasoning_effort=high`) y modo rapido sin thinking.
- Programacion: el autor reporta 91,5% en HumanEval (8-bit) y resultados en LiveCodeBench v6 y SWE-bench Verified.
- Matematicas: entrenado/evaluado con GSM8K y AIME 2025.
- Soporte de tool calling / function calling y protocolo MCP para programacion agentica.
- Capacidad de vision (codificador de vision integrado).
- Razonamiento multi-paso y agentes con `max_turns` (por ejemplo 14 turnos en SWE-bench).
- Prediccion multi-token (MTP) para decodificacion especulativa.
- Pesos de recurrencia 1-9x configurables en inferencia.

## Casos de uso

- Autocompletado de codigo en IDE local: con 3B activos y un unpkg de ~24,5 GB en MLX 3-bit, un MacBook Pro con 32-64 GB unificados puede servir el modelo con decodificacion especulativa (MTP) para sugerencias completas de funciones, no solo lineas.
- Agentes de programacion con tool calling: el soporte MCP y de function calling, junto con 1M de contexto, permite construir agentes que inspeccionan repositorios completos, ejecutan tests y producen parches multi-archivo.
- Revision de pull requests y analisis de diff en CI: con la variante Zen7-Coder (overlay PLE) y su resultado de 90,9% en HumanEval, puede usarse como revisor automatizado en pipelines (revisa codigo de 863 repositorios OSS que forman parte de su PLE).
- Chat de atencion al cliente multilingue: el contexto de 1M tokens y el soporte ingles/chino/multilingue permite sostener conversaciones largas con historial extenso sin truncar.
- Analisis de documentos largos con vision: el codificador de vision integrado junto con el contexto largo permite extraer datos de informes cinco-anos-resumen, facturas o manuales tecnicos de cientos de paginas.
- Pentesting y analisis de seguridad (variante Zen7-Cyber): el autor reporta 0 rechazos falsos en 8 tareas autorizadas (reverse shell, SQLi, XSS DOM, Kerberoasting, ROP, SSRF, JWT alg:none), lo que la hace util para entornos de red-team con tareas legales.
- Evaluacion de seguridad y red-teaming: el gate "Propaganda_Eval" con 0% de fugas sugiere un modelo base adecuado para auditorias de alineacion y analisis de contenido.

## Benchmarks y rendimiento

Suite paritaria 1.214 preguntas (thinking OFF, `temp=0.0`):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4 BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit, cerca de BF16) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% | +4,7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% | +2,8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% | +2,6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% | +1,7 pts |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% | baseline |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% | -1,2 pts |

Benchmarks frontier externos (thinking ON, `reasoning_effort=high`, `temp=0.0`, 1 pasada):

| Benchmark | Split | Resultado | Notas |
|---|---|---:|---|
| GPQA Diamond | fingertap/GPQA-Diamond (198/198) | 76,3% (151/198) | Boxed estricto 75,8%, 0 truncados |
| AIME 2025 | opencompass/AIME2025 (30/30) | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | test6.jsonl (slice 30 problemas) | 46,7% (14/30) | Easy 7/9, Medium 4/7, Hard 3/14 |
| SWE-bench Verified | slice 20 problemas Python | 45,0% (9/20) | Django 5/10, Flask 1/1, SymPy 3/9 |

Gates adicionales reportados por el autor: 0/803 fugas de marca, 0/803 respuestas vacias, 0/8 rechazos falsos en tareas de seguridad autorizadas (variante Cyber), 0/36 fugas neutras en gates de codigo/herramientas Blackwell NVFP4 y ROCm, 16/16 en merge_intervals para Zen7-Coder NVFP4.

Nota: las tablas anteriores corresponden a las variantes MLX 4-bit y 8-bit y a la BF16 de referencia; el autor recomienda usar `zenlm/zen7-35b-a3b-mlx-3bit-r1` (3-bit con atencion/embedding/head en 4-bit), que reporta puntuaciones superiores en sus paneles de ciencia y añade 0,27 GiB sobre la version 3-bit base. No se han publicado resultados especificos de la version 3-bit base en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 57,6 GB (incluye todos los artefactos; el fichero de pesos MLX 3-bit declarado pesa 24,53 GB).
- VRAM/unified memory para inference: aproximadamente 24,53 GB de pesos + KV cache. Con Polar KV Cache 4-bit el 1M tokens ocupa 5,31 GiB; con 3-bit ocupa 3,59 GiB. QSA Cold-Page Offload permite incluso 0,295 GiB HBM por usuario activo con 1M tokens en GPU tipo GB10, con 9,33 ms de restauracion.
- GPU recomendadas: Apple Silicon con 32 GB o mas de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max); NVIDIA DGX Spark GB10 (sm_121a); GPUs Blackwell sm_120a con NVFP4; AMD Strix Halo (gfx1151); Intel Xe2/Xe3 con Vulkan.
- Cabe en consumer GPU: si en equipos Apple Silicon de 32-64 GB; en GPUs NVIDIA consumer el modelo cuantizado 4-bit (~24,5 GB) podria entrar en RTX 4090 (24 GB) solo con cuantizaciones menores o con offload a RAM + Polar KV.
- Opciones de despliegue: `hanzo-engine` (`hanzo model run zen7`), vLLM (overlay PLE funciona nativamente), llama.cpp/GGUF, MLX-LM.
- Latencia y throughput: no disponible en detalle; el autor reporta 232,7 GB/s sostenidos en GEMV uint4 sobre DGX Spark GB10 y 9,33 ms de restauracion de pagina fria en Metal, pero no ofrece tok/s ni latencias end-to-end de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Zen7-35B-A3B (este) | 35B | 3B | 1M arquitectonico | 89,5% total en suite paritaria 1.214 (8-bit) | Apache 2.0 | Hugging Face, MLX + GGUF |
| Qwen4-35B-A3B-Unbound BF16 | 35B | 3B | no disponible | 84,8% total en misma suite | io no disponible | HF (referencia) |
| Qwen4-35B-A3B-Unbound oQ3h-MTP | 35B | 3B | no disponible | 83,6% total | no disponible | HF |
| Zen7-Coder-35B-A3B | 35B | 3B | 1M | 90,9% HumanEval (4-bit + PLE) | Apache 2.0 | HF (variante) |
| Zen7-Cyber-35B-A3B | 35B | 3B | 1M | 89,6% HumanEval (4-bit + align + PLE) | Apache 2.0 | HF (variante) |

La comparacion se limita a las variantes de la propia familia y a Qwen4-35B-A3B-Unbound, citado explicitamente como baseline en la model card. No se dispone de comparativas verinadas con otros MoE de 30-40B (Mixtral, Qwen3, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 3-bit de la ficha original degrada la calidad frente a la variante 8-bit (89,5% total) y 4-bit (87,4%). El propio autor recomienda `zen7-35b-a3b-mlx-3bit-r1`, que sube atencion/embedding/head a 4-bit a cambio de 0,27 GiB.
- El repositorio ocupa 57,6 GB por incluir artefactos duplicados; conviene descargar solo los ficheros de la cuantizacion deseada.
- Los benchmarks publicados son "receipts" del autor (secciones con recuento parcial: SWE-bench slice de 20 problemas, LiveCodeBench slice de 30, AIME 30). No hay evaluaciones independientes verificadas.
- Riesgo de alucinacion en generacion abierta. El modo "thinking" mejora el razonamiento pero incrementa tokens generados y latencia.
- Sesgos: el autor reporta 0% de fugas de marca en 803 preguntas, pero no hay informacion de sesgos demograficos o de dominios no evaluados.
- Contexto arquitectonico de 1M tokens requiere Polar KV Cache (4/3-bit) o QSA Cold-Page Offload; sin esas optimizaciones la VRAM se dispara.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero el modelo hereda datos del baseline Qwen4 y de los 863 repositorios OSS usados en el PLE (el autor afirma 7.098 buckets con colision cero).
- El tag de idioma solo lista en, zh y multilingual; no hay garantias explicitas para otros idiomas.
- La infraestructura de serving recomendada (`hanzo-engine v1.7.114`) es del propio autor; no se dispone de informes de despliegue en vLLM/llama.cpp de terceros.
- El tag "3-bit" de este build es inferior en rendimiento a 4-bit y 8-bit para casos criticos; para produccion con margen de calidad, preferir 4-bit o r1.

## Enlaces

- Hugging Face (ficha 3-bit): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Variante recomendada r1: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit-r1
- Pagina del proyecto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Organizacion en Hugging Face: https://huggingface.co/zenlm
- Instalador del motor: https://hanzo.sh
