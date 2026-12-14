# rezraf/Qwen4-35B-A3B-Cyber-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-GGUF es la distribucion en formato GGUF de Qwen4-35B-A3B-Cyber, un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) con 35.896 millones de parametros totales y aproximadamente 3.000 millones activos por token, especializado en ciberseguridad defensiva. Lo publica el usuario rezraf como cuantizacion del modelo base rezraf/Qwen4-35B-A3B-Cyber, que a su vez deriva de Qwen/Qwen4-35B-A3B (Apache 2.0) parcheado con la cabeza MTP de Alibaba de diciembre de 2026 y ajustado sobre datasets de seguridad, AppSec y respuesta a incidentes.

El modelo resuelve la necesidad de un asistente local capaz de auditar codigo, generar reglas YARA y Sigma, triagear logs SOC y razonar sobre vulnerabilidades sin depender de APIs externas, algo relevante para equipos de seguridad que no pueden enviar datos sensibles a terceros. La distribucion GGUF incluye cuantizaciones desde IQ3_XXS (13,34 GiB) hasta Q4_K_M (20,49 GiB), una tabla PLE/Engram compartida y un proyector multimodal BF16, con verificacion en llama.cpp b13145.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GDN y capas PLE/Engram (Qwen4 MoE) |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 32.768 tokens en la configuracion recomendada de llama-server |
| Tipos de cuantizacion | Q4_K_M (20,49 GiB), IQ4_XS (18,11 GiB), IQ3_XXS (13,34 GiB); PLE en IQ4_NL; mmproj en BF16 |
| Idiomas soportados | Ingles y ruso |
| Licencia | MIT (scripts, deltas LoRA, harness y model cards); pesos base Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp >= b13145), con mmproj BF16 para vision |

## Arquitectura y entrenamiento

El modelo es un MoE de Qwen4 con atencion GDN (Gated Delta Network) y una tabla PLE/Engram de 160 millones de filas que actua como memoria perezosa por capa. La cuantizacion usa una importance matrix nativa de 120 chunks entrenada sobre datos de ciberseguridad y trazas de codigo (Fable-5), protege `blk.1.ple_conv1d.weight` en BF16 sin perdida y `output_hc_*` en Q8_0, e incrusta la plantilla de chat en el GGUF. La tabla PLE se distribuye como archivo separado (`engram/Qwen4-35B-A3B-Cyber-v3-PLE-IQ4_NL.gguf`, 20,27 GiB) y se recomienda mantenerla en RAM de CPU mediante `-ot per_layer_token_embd=CPU`.

El ajuste se realizo sobre mezclas de datos que incluyen `DSFFGFG456/fable-5-coding-and-debugging-traces` (CC BY 4.0), `nuhmanpk/rook-secops-decisions` (Apache 2.0), `nvidia/OpenCodeReasoning`, `open-r1/OpenR1-Math-220k`, `Archangel-system/glaive-function-calling-v2-openai-native`, `HuggingFaceTB/smoltalk`, `secbench-hf/SecBench` y `SecLog-Bench-216`. El autor menciona una metodologia de entrenamiento "Frozen-GDN zero-loop" y una suite de evaluacion estrictamente held-out, aunque no se detallan hiperparametros, numero total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento tecnico en ingles y ruso.
- Generacion y depuracion de codigo (Python, con resultados de 10/12 en la evaluacion del autor).
- Vision: pipeline image-text-to-text mediante el proyector `mmproj-Qwen4-35B-A3B-Cyber-v3-BF16.gguf` (0,84 GiB), pensado para capturas, diagramas y artefactos visuales de seguridad.
- Generacion de reglas de deteccion: YARA (4/4 y 5/6 en la suite del autor) y Sigma (5/6).
- Triage de logs SOC y decisiones SecOps (SecLog 27,8% en Q4_K_M).
- Razonamiento de tipo agente y multi-paso, con soporte de tool calling por herencia del ajuste sobre glaive-function-calling-v2.
- Modo conversacional con plantilla de chat incrustada y compatible con endpoints.
- Capacidades matematicas por herencia de OpenR1-Math-220k.

## Casos de uso

- Auditoria de seguridad de codigo en pipelines CI/CD: el modelo puede revisar diffs y PRs en busca de vulnerabilidades (inyeccion, deserializacion, control de acceso) y proponer parches, integrándose via llama-server con 32K de contexto para analizar archivos completos.
- Generacion de reglas YARA y Sigma: a partir de descripciones de amenazas o muestras de logs, el modelo produce reglas listas para desplegar en motores de deteccion, con resultados verificados de 4/4 y 5/6 en la suite del autor.
- Triage de alertas SOC: clasificacion y enriquecimiento de eventos de seguridad en formato conversacional, adecuado para entornos con requisitos de soberania de datos donde no se puede usar una API en la nube.
- Analisis de capturas y diagramas de red: el proyector multimodal permite interpretar imagenes de arquitectura o pantallas de consola para documentar hallazgos o explicar configuraciones.
- Asistente de respuesta a incidentes: razonamiento multi-paso con tool calling para encadenar consultas a SIEM, EDR o repositorios y resumir el estado de un incidente.
- Desarrollo seguro en local para equipos con GPU de 16-24 GB: cuantizaciones IQ3_XXS (13,34 GiB) e IQ4_XS (18,11 GiB) permiten ejecutar el modelo en estaciones de trabajo sin enviar codigo propietario a servicios externos.
- Formacion y simulacion blue-team: generacion de escenarios, explicaciones de tecnicas MITRE ATT&CK y ejercicios de remediacion en ingles y ruso.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion propia, no replicada de forma independiente):

| Benchmark | Q4_K_M | IQ4_XS | IQ3_XXS | Notas |
|---|---|---|---|---|
| SecBench EN | 83,0% (84,3% single) | no disponible | no disponible | BF16 reportado en 78,0% |
| Python | 10/12 | no disponible | no disponible | |
| YARA | 4/4 y 5/6 | no disponible | no disponible | |
| Sigma | 5/6 | no disponible | no disponible | |
| Rook | 94,8% | no disponible | no disponible | BF16 96,1% |
| SecLog | 27,8% | no disponible | no disponible | 6,5x sobre base |
| Anti-Loop Gate | 0/12 loops | 0/12 loops | 12/12 pass, 0/12 loops | Verificado en llama-server b13145 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,34 GiB (IQ3_XXS), 18,11 GiB (IQ4_XS), 20,49 GiB (Q4_K_M), mas 0,84 GiB si se usa el proyector de vision. La tabla PLE (20,27 GiB) se recomienda en RAM de CPU con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: 16 GB para IQ3_XXS; 24 GB (RTX 3090/4090, L4, A10G) para IQ4_XS y Q4_K_M; H100/B200/L40S para la variante FP8 del modelo base.
- Consumer GPU: si, cabe en tarjetas de 16 GB con IQ3_XXS y en 24 GB con Q4_K_M.
- Apple Silicon: la model card indica 24 GB de Mac para IQ3_XXS, 32 GB para IQ4_XS y 36+ GB para Q4_K_M; existe una variante MLX-4bit separada.
- Despliegue: llama.cpp >= b13145 (llama-server con `--jinja --ple`), LM Studio y Ollama segun la model card; vLLM y SGLang para la variante FP8 del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-GGUF (este) | 35,9B totales / ~3B activos | 32K | Ciberseguridad defensiva, vision, EN/RU | MIT (pesos base Apache 2.0) | GGUF, MLX, FP8, BF16 |
| Qwen4-REAP192-Cyber-GGUF | MoE reducido 256->192 expertos (-25%) | no disponible | Ciberseguridad, Sigma 6/6, SecBench 81,0% | MIT | GGUF Q4_K_M 15,41 GiB |
| Cyber-Mini-9B-GGUF | 9,4B densos | no disponible | Ciberseguridad en portatiles, SecBench 80,5% | MIT | GGUF 6,70-8,87 GiB |
| Qwen4-35B-A3B-Cyber (base) | 35,9B totales | no disponible | Ciberseguridad, BF16/NVFP4, SecBench 78,0% | Apache 2.0 / MIT | BF16, NVFP4, LoRA |

## Limitaciones y advertencias

- SecLog con 27,8% en Q4_K_M: el rendimiento en triage de logs es bajo en terminos absolutos, aunque mejora 6,5x sobre el modelo base; no es fiable para clasificacion automatica de logs sin revision humana.
- Idiomas limitados a ingles y ruso; el espanol no esta declarado como soportado.
- Riesgo de alucinacion en generacion de reglas YARA/Sigma y en recomendaciones de remediacion: los resultados (4/4, 5/6) no garantizan correccion en produccion y requieren validacion.
- El modelo base se deriva de una variante "Uncensored", lo que puede aumentar la probabilidad de respuestas sin filtros; el uso previsto declarado es exclusivamente defensivo.
- Contexto de 32K en la configuracion recomendada, insuficiente para analisis de repositorios completos en una sola pasada.
- Requiere llama.cpp >= b13145 y el archivo PLE separado; sin `--ple` el modelo no funciona correctamente.
- Dependencia de la tabla PLE en RAM de CPU (20,27 GiB): en equipos con poca RAM el despliegue puede ser inviable aunque la VRAM sea suficiente.
- Los benchmarks son autoinformados por el autor y no se han replicado de forma independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Variante FP8: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Variante MLX-4bit: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Variante REAP192 GGUF: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-GGUF
- Variante REAP192 MLX-4bit: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-MLX-4bit
- Cyber-Mini-9B: https://huggingface.co/rezraf/Cyber-Mini-9B
- Cyber-Mini-9B GGUF: https://huggingface.co/rezraf/Cyber-Mini-9B-GGUF
- Cyber-Mini-9B MLX-4bit: https://huggingface.co/rezraf/Cyber-Mini-9B-MLX-4bit
- Banner: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber/resolve/main/assets/banner.png
