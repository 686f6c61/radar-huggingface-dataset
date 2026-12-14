# rezraf/Qwen4-35B-A3B-Cyber-FP8

## Resumen

Qwen4-35B-A3B-Cyber-FP8 es una cuantización dinámica en FP8 del modelo Qwen4-35B-A3B-Cyber, un modelo de lenguaje multimodal (image-text-to-text) de arquitectura MoE especializado en ciberseguridad defensiva y desarrollado por el usuario rezraf. Parte de los pesos base de Qwen/Qwen4-35B-A3B (Apache 2.0) con un ajuste posterior orientado a tareas de seguridad, análisis de vulnerabilidades y operaciones de Blue Team, y añade la cabeza MTP 1207 de Alibaba para decodificación especulativa.

La versión FP8 se ha generado con la receta oficial `FP8_DYNAMIC` de `vllm-project/llm-compressor` 0.15.0, manteniendo en BF16 exacto las capas críticas (30 capas Gated DeltaNet `linear_attn`, el módulo `ple` de 20B Engram, la torre visual, routers, hyper-connections y `lm_head`). El resultado son 74,77 GiB en 3 shards safetensors con 31.655 tensores de escala FP8, pensado para despliegue directo en vLLM y SGLang sobre GPUs de centro de datos (H100, B200, L40S, RTX PRO 6000 96 GB).

Su relevancia radica en ofrecer una variante de precisión reducida lista para producción de un modelo MoE de ~56,8B parámetros totales con solo ~3B activos, con soporte de tool calling, razonamiento y visión, y licencia MIT sobre el trabajo derivado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (Qwen4 MoE con capas Gated DeltaNet `linear_attn` + atención, MTP 1207) |
| Parámetros totales | 56.823.261.843 (~56,8B) |
| Parámetros activos | ~3B (etiqueta "A3B"; 256 expertos enrutados por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 dinámico (`FP8_DYNAMIC` de llm-compressor); capas críticas en BF16 |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | MIT (trabajo derivado); pesos base Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 74,77 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE: 40 capas con 256 expertos enrutados por capa, combinadas con 30 capas Gated DeltaNet (`linear_attn`) de atención lineal y un módulo `ple` (Engram) de 20B parámetros. Incluye una torre visual para entrada image-text-to-text. La cuantización FP8 afecta a todos los expertos enrutados (256 × 40 capas), `self_attn`, `shared_expert` y la cabeza MTP 1207, generando 31.655 tensores de escala; los routers, hyper-connections, `ple`, `visual`, `lm_head` y las capas Gated DeltaNet permanecen en BF16 para preservar precisión.

El modelo base `rezraf/Qwen4-35B-A3B-Cyber` deriva de `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` (bf16) y de `Qwen/Qwen4-35B-A3B`, parcheado con la cabeza MTP "1207" de Alibaba (7 de diciembre). El ajuste de ciberseguridad se realizó con la metodología "Frozen-GDN zero-loop" del autor, usando datasets como `DSFFGFG456/fable-5-coding-and-debugging-traces`, `nuhmanpk/rook-secops-decisions`, `nvidia/OpenCodeReasoning`, `open-r1/OpenR1-Math-220k`, `Archangel-system/glaive-function-calling-v2-openai-native`, `HuggingFaceTB/smoltalk`, `secbench-hf/SecBench` y `SecLog-Bench-216`. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento (parser `qwen3` en vLLM).
- Comprensión de imágenes y texto (pipeline image-text-to-text, torre visual).
- Generación y depuración de código, con foco en seguridad y AppSec.
- Tool calling y function calling (`--enable-auto-tool-choice`, parser `qwen4`).
- Decodificación especulativa mediante MTP 1207 (`qwen4_mtp`, 1 token especulativo).
- Capacidades de ciberseguridad defensiva: auditoría de vulnerabilidades, detección Blue Team, generación de reglas YARA/Sigma, triaje SOC.
- Multilingüe limitado a inglés y ruso.
- Compatible con endpoints y despliegue en vLLM y SGLang.

## Casos de uso

- Auditoría de seguridad de código en CI/CD: el modelo analiza diffs y ficheros en busca de vulnerabilidades (inyección, deserialización insegura, secretos expuestos) y sugiere parches, integrándose en pipelines mediante tool calling y su ventana de contexto para revisar múltiples ficheros.
- Generación de reglas de detección: a partir de descripciones de incidentes o indicadores, produce reglas YARA y Sigma listas para desplegar en un SIEM, aprovechando su ajuste específico en SecOps.
- Triaje de alertas SOC: clasifica y prioriza eventos de seguridad (SecLog) con razonamiento multi-paso, reduciendo falsos positivos y generando resúmenes accionables.
- Asistente de remediación de vulnerabilidades: dado un CVE o un hallazgo de escáner, propone mitigaciones, versiones parcheadas y fragmentos de código seguros.
- Análisis de capturas y diagramas de arquitectura: gracias a la torre visual, interpreta diagramas de red o capturas de paneles para identificar configuraciones inseguras.
- Revisión de contratos de API y configuraciones cloud: detecta permisos excesivos, endpoints sin autenticación o políticas IAM inseguras en ficheros de infraestructura.
- Soporte bilingüe inglés/ruso en equipos de seguridad internacionales: redacta informes y respuestas técnicas en ambos idiomas.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base BF16 y a otras cuantizaciones de la familia, no específicamente a esta variante FP8:

| Benchmark | Resultado reportado | Modelo/variante |
|---|---|---|
| SecBench EN | 78,0% | BF16 base |
| SecBench EN | 83,0% | Q4 (NVFP4) |
| Rook | 96,1% | BF16 base |
| SecLog | 36,1% (6,5× base) | BF16 base |

No se han publicado resultados de benchmarks específicos para la variante FP8 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~75 GiB en FP8 (74,77 GiB de pesos más overhead de KV cache y activaciones); se recomienda GPU de 80 GB o superior.
- GPUs recomendadas: H100 80 GB, B200, L40S (48 GB no suficiente para pesos completos sin offload), RTX PRO 6000 96 GB.
- No cabe en GPU de consumo (RTX 4090 24 GB); para esos casos el autor ofrece variantes GGUF (Q4_K_M 20,49 GiB, IQ4_XS 18,11 GiB, IQ3_XXS 13,34 GiB) y MLX 4-bit para Apple Silicon.
- Opciones de despliegue: vLLM y SGLang (soportados oficialmente con `--trust-remote-code`); no se indica soporte directo en llama.cpp u Ollama para esta variante FP8.
- Latencia y throughput: no disponibles; se recomienda activar decodificación especulativa MTP (`num_speculative_tokens: 1`) para mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-FP8 | 56,8B totales / ~3B activos | No disponible | FP8 safetensors (74,77 GiB) | MIT (derivado) | Hugging Face |
| Qwen4-35B-A3B-Cyber (BF16) | 56,8B totales / ~3B activos | No disponible | BF16 + NVFP4 (32,02 GiB) | MIT (derivado) | Hugging Face |
| Qwen4-35B-A3B-Cyber-GGUF | 56,8B totales / ~3B activos | No disponible | GGUF Q4_K_M (20,49 GiB) | MIT (derivado) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 56,8B totales / ~3B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |

La variante FP8 ocupa más espacio que la NVFP4 (74,77 GiB frente a 32,02 GiB) pero ofrece mayor fidelidad numérica y despliegue nativo en vLLM/SGLang de centro de datos. Frente a GGUF, FP8 prioriza throughput en servidor sobre portabilidad en hardware de consumo.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en referencias a CVEs, APIs o configuraciones; se recomienda validación humana en contextos de seguridad.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo ni de robustez frente a prompts adversarios.
- Idiomas limitados a inglés y ruso; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia MIT sobre el trabajo derivado, pero los pesos base son Apache 2.0 y el modelo parte de una variante "Uncensored", lo que puede implicar menor alineación de seguridad en respuestas generales.
- Uso previsto estrictamente defensivo; el autor no respalda usos ofensivos.
- Requiere `--trust-remote-code` en vLLM/SGLang, lo que implica ejecutar código del repositorio.
- No hay datos publicados de benchmarks para esta cuantización FP8 concreta; el rendimiento puede diferir del BF16.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con ventanas muy largas.
- El repositorio tiene muy pocas descargas (3) y ningún like, por lo que carece de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Modelo base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Variante BF16/NVFP4: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Variante MLX 4-bit: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Variante GGUF: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-GGUF
- Variante compacta REAP192: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-GGUF
- Modelo Mini 9B: https://huggingface.co/rezraf/Cyber-Mini-9B
- Pesos upstream: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
