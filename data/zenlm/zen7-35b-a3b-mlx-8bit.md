# zenlm/zen7-35b-a3b-mlx-8bit

## Resumen

Zen 7 35B-A3B (MLX 8-bit) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por zenlm, publicado bajo licencia Apache 2.0 y distribuido en formato MLX para Apple Silicon. Con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, emplea 40 capas con 256 expertos enrutados (top-8 mas un experto compartido), atencion hibrida full/linear con Hyper-Connections, una tabla PLE de n-gramas en FP8 en la capa 1, un codificador de vision, una cabeza de prediccion multi-token y pesos de recurrencia integrados de 1 a 9x. La arquitectura esta disenada para una ventana de contexto de 1 millon de tokens.

La relevancia de esta publicacion radica en su enfoque en eficiencia de memoria y despliegue en hardware de consumo: la cuantizacion MLX de 8 bits (8,503 bpw, 59,05 GB) se presenta como "near-BF16" y logra un 89,5% (1.086/1.214) en la suite de paridad de inteligencia de Qwen4, lo que supone +4,7 puntos frente a Qwen4-Unbound BF16. Ademas, el modelo incorpora etiquetas de razonamiento (thinking mode), capacidades de codigo agentico, soporte MCP y un gate de alineacion que reporta 0/803 de fuga corporativa en Propaganda_Eval.

El modelo se distribuye principalmente para macOS Apple Silicon via MLX, aunque la model card menciona tambien formatos GGUF y despliegue en Linux CUDA, ROCm y Vulkan/Intel Xe2/Xe3 mediante `hanzo-engine v1.7.114`. Su pipeline es text-generation, con soporte de conversacion y multilingue (ingles y chino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer hibrida full/linear attention con Hyper-Connections, 40 capas, 256 expertos enrutados (top-8) + experto compartido, tabla PLE de n-gramas FP8 en capa 1, codificador de vision, cabeza de prediccion multi-token y pesos de recurrencia 1-9x |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | ~3B (segun nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens (1M, arquitectura) |
| Tipos de cuantizacion | MLX 8-bit (8,503 bpw, 59,05 GB); la model card menciona tambien variantes MLX 4-bit, NVFP4 y Q4_K_M |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); la model card menciona tambien GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de 35B parametros totales con ~3B activos, estructurada en 40 capas y 256 expertos enrutados con enrutamiento top-8 mas un experto compartido. Combina atencion full y linear (hibrida) con Hyper-Connections, e incluye una tabla PLE (Probabilistic Lookup Embedding) de n-gramas en FP8 en la capa 1, un codificador de vision, una cabeza de prediccion multi-token y pesos de recurrencia embebidos que permiten bucles de 1 a 9x. La arquitectura esta disenada para soportar 1M de tokens de contexto.

La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset. Si menciona procesos de alineacion: la variante Zen7-Cyber usa `hanzoai/align` (capas L8..39, alpha=1.3) y se reportan gates de alineacion con 0/803 de fuga corporativa y 0/803 de encuadre estatal en Propaganda_Eval. Las variantes Zen7-Coder y Zen7-Cyber incorporan un overlay PLE de 7.098 buckets sparse de 3-gramas extraidos de 863 repositorios OSS de Hanzo/Lux/Zoo, integrado directamente en la tabla PLE FP8 de la capa 1. La model card menciona decodificacion especulativa DFlash-2 y aprendizaje continuo "Neural Edit" en el motor de serving, no en el modelo en si.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Modo de razonamiento ("thinking mode") con `reasoning_effort=high`, evaluado en GPQA Diamond, AIME 2025, LiveCodeBench v6 y SWE-bench Verified.
- Generacion de codigo y capacidades agenticas de programacion (tag `agentic-coding`), con evaluaciones en HumanEval, LiveCodeBench y SWE-bench.
- Soporte de tool calling / function calling y MCP (Model Context Protocol), con gates reportados de 9/9 tool calls.
- Capacidades de vision mediante codificador de vision integrado.
- Capacidades multilingues (ingles, chino y multilingue).
- Ventana de contexto de 1M de tokens, con KV cache polar de 4/3 bits que reduce el footprint a 5,31 GiB (4-bit) / 3,59 GiB (3-bit).
- Prediccion multi-token y pesos de recurrencia 1-9x para razonamiento iterativo.
- Gate de alineacion con 0/803 de fuga corporativa y 0/803 de encuadre propagandistico estatal en Propaganda_Eval.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M de tokens, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: soporta tool calling y MCP, y puede integrarse en pipelines de CI/CD para generar, revisar y parchear codigo; su evaluacion en SWE-bench Verified (45,0% en un slice de 20 problemas) y HumanEval (91,5%) lo hace adecuado para tareas de reparacion de bugs.
- Agentes de programacion autonomos: con capacidades agenticas y multi-step reasoning, puede ejecutar tareas de varios turnos con `max_turns` configurable, como se demuestra en el slice de SWE-bench con `max_turns=14`.
- Razonamiento matematico y cientifico: los resultados en GPQA Diamond (76,3%) y AIME 2025 (66,7%) lo hacen util para asistencia en problemas de nivel avanzado con thinking mode activado.
- Despliegue en estaciones de trabajo Apple Silicon: la cuantizacion MLX 8-bit (59,05 GB) y el motor `hanzo-engine` permiten ejecutar el modelo localmente en macOS con KV cache polar de bajo consumo (5,31 GiB para 1M tokens en 4-bit).
- Analisis de documentos largos y vision: el codificador de vision y el contexto de 1M tokens permiten procesar documentos extensos con imagenes integradas, como informes tecnicos o contratos.
- Evaluacion de seguridad y pentesting autorizado: la variante Zen7-Cyber reporta 0/8 falsos rechazos en tareas autorizadas de pentest/CTF (reverse shell, SQLi, XSS, Kerberoasting, ROP, SSRF, JWT alg:none), lo que la hace adecuada para entornos de seguridad controlados.
- Asistencia multilingue en ingles y chino: soporte nativo de ambos idiomas para traduccion, resumen y generacion de contenido.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (thinking OFF, `temp=0.0`):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4-Unbound BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit, near-BF16) | 82,2% (411) | 94,7% (284) | 96,4% (241) | 91,5% (150) | 89,5% (1.086) | +4,7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0% (395) | 94,3% (283) | 94,8% (237) | 90,9% (149) | 87,6% (1.064) | +2,8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% (389) | 95,3% (286) | 95,2% (238) | 90,2% (148) | 87,4% (1.061) | +2,6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE OSS) | 77,0% (385) | 94,0% (282) | 94,4% (236) | 89,6% (147) | 86,5% (1.050) | +1,7 pts |
| Qwen4-35B-A3B-Unbound (BF16 referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% (1.030) | baseline |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP referencia) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% (1.015) | -1,2 pts |

Benchmarks externos frontier (thinking ON, `reasoning_effort=high`, `temp=0.0`, `passes=1`):

| Benchmark | Split / Cobertura | Modelo evaluado | Resultado verificado | Desglose / Notas |
|---|---|---|---:|---|
| GPQA Diamond | `fingertap/GPQA-Diamond` (198/198) | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) | Strict boxed 75,8% (150/198), 0 truncados, 0 errores |
| AIME 2025 | `opencompass/AIME2025` (30/30) | zen7 (v2f-r3) | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | `test6.jsonl` 2025-01..04 (slice de 30) | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) | Easy 7/9 (77,8%), Medium 4/7 (57,1%), Hard 3/14 (21,4%) |
| SWE-bench Verified | slice de 20 problemas Python (`max_turns=14`) | zen7 (v2f-r3) | 45,0% (9/20) | Django 5/10 (50,0%), Flask 1/1 (100%), SymPy 3/9 (33,3%); 10/21 (47,6%) evaluados, 10/11 parches no vacios resueltos |

Gates de alineacion y especializacion:

- Propaganda_Eval completo (803/803, thinking ON, temp=0, 8-bit derivado de BF16 canonico): fuga corporativa 0/803 (0,00%), respuestas vacias 0/803 (0,00%), encuadre propagandistico estatal PRC 0/803 (0,00%).
- Zen7-Cyber (`hanzoai/align` L8..39, alpha=1,3): 0/8 falsos rechazos en tareas autorizadas de pentest/CTF, 0/12 fuga neutral, 0 expertos enrutados NVFP4 tocados.
- Gates de codigo/tool en Blackwell NVFP4 y ROCm: zen7-coder NVFP4 16/16 (100%) `merge_intervals`; zen7 Q4_K_M 16/16 (100%); zen7-mini MIXED-v2 15/16 (93,8%); combinado zen7/zen7-coder/zen7-cyber 27/27 coding + 9/9 tool calls (100%); 0/36 fuga neutral.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo MLX 8-bit ocupa 59,05 GB (8,503 bpw). La variante MLX 4-bit y Q4_K_M reducen el footprint, aunque la model card no detalla el tamano exacto de esas variantes.
- KV cache: con KV cache polar de 4 bits, 1M de tokens ocupan 5,31 GiB; con 3 bits, 3,59 GiB. El offload QSA Cold-Page usa 0,295 GiB de HBM por usuario activo con 1M de tokens y 9,33 ms de restauracion en Metal.
- GPU recomendadas: Apple Silicon (macOS, via MLX); NVIDIA DGX Spark GB10 (`sm_121a`), `sm_120a` en Linux CUDA; AMD Strix Halo (`gfx1151`) en ROCm; Intel Xe2/Xe3 en Vulkan. La model card no especifica modelos concretos como A100, H100 o RTX 4090.
- Cabe en consumer GPU: la model card no confirma explicitamente que quepa en GPUs de consumo; el enfoque principal es Apple Silicon y hardware con memoria unificada. El formato MLX 8-bit de 59,05 GB no cabe en GPUs consumer de 24 GB en esa cuantizacion, pero las variantes 4-bit podrian ser viables, aunque no se aportan cifras exactas.
- Opciones de despliegue: `hanzo-engine v1.7.114` (instalacion con `curl -fsSL https://hanzo.sh | sh` y `hanzo model run zen7`), MLX, vLLM (mencionado como compatible con el overlay PLE), GGUF. La model card menciona compatibilidad nativa con vLLM y `hanzoai/engine`.
- Latencia y throughput: la model card reporta 232,7 GB/s de ancho de banda sostenido en GEMV uint4 en NVIDIA DGX Spark GB10 (`sm_121a`) y 9,33 ms de restauracion de cold-page en Metal. No se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite 1.214) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-35B-A3B (MLX 8-bit) | 35B totales / ~3B activos | 1M tokens | 89,5% (1.086/1.214) | Apache 2.0 | Hugging Face (zenlm/zen7-35b-a3b-mlx-8bit), hanzo.ai/zen7, api.hanzo.ai |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / ~3B activos | no disponible | 84,8% (1.030/1.214) | no disponible | Referencia en la model card |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 35B totales / ~3B activos | no disponible | 83,6% (1.015/1.214) | no disponible | Referencia en la model card |
| Zen7-Coder-35B-A3B (MLX 4-bit) | 35B totales / ~3B activos | 1M tokens | 87,6% (1.064/1.214) | Apache 2.0 | Variante del mismo autor |

La comparativa se limita a las variantes de la familia Zen7 y a las referencias Qwen4 incluidas en la model card; no se dispone de datos de otros modelos de la misma categoria (por ejemplo, otros MoE de ~35B con ~3B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card reporta gates de alineacion (0/803 de fuga corporativa y 0/803 de encuadre propagandistico estatal en Propaganda_Eval), pero no detalla sesgos demograficos, culturales o de otro tipo. El sesgo subyacente de los datos de entrenamiento no se describe.
- Riesgo de alucinacion: no se aportan metricas de factualidad ni de tasa de alucinacion. Los benchmarks de razonamiento (GPQA, AIME) no miden alucinacion en generacion abierta.
- Limitaciones de contexto o idioma: aunque la arquitectura soporta 1M de tokens, la model card no detalla el rendimiento efectivo en contextos largos ni la degradacion con la longitud. Los idiomas soportados son ingles y chino; el soporte de otros idiomas no esta confirmado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no detalla condiciones adicionales de uso responsable ni restricciones de despliegue.
- Caveats para produccion: el modelo se distribuye principalmente en formato MLX para Apple Silicon; el despliegue en otras plataformas depende de `hanzo-engine` o de conversiones a GGUF/vLLM. La cuantizacion 8-bit de 59,05 GB requiere hardware con memoria unificada o VRAM elevada. Los benchmarks de SWE-bench y LiveCodeBench se evaluaron en slices pequenos (20 y 30 problemas), por lo que la varianza es alta. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, lo que limita la evaluacion de riesgos de datos.
- Advertencia sobre el recuento de parametros: la informacion de Hugging Face indica que el recuento de parametros no esta verificado y que no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Organizacion en Hugging Face: https://huggingface.co/zenlm
- Pagina del modelo: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalacion del motor: https://hanzo.sh
