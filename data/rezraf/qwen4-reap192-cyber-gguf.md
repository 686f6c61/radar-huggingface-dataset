# rezraf/Qwen4-REAP192-Cyber-GGUF

## Resumen

Qwen4-REAP192-Cyber-GGUF es una cuantización GGUF de un modelo derivado de la familia Qwen4, podada mediante la técnica REAP (que reduce el número de expertos de 256 a 192, un 25 % menos) y especializada en ciberseguridad defensiva. Lo publica el usuario rezraf en Hugging Face y se basa en rezraf/Qwen4-35B-A3B-Cyber, que a su vez deriva de Qwen/Qwen4-35B-A3B con parches de cabeza MTP de Alibaba. El objetivo es ofrecer un MoE de ~27.000 millones de parámetros totales que quepa en GPUs de 16 GB y Macs de 24–32 GB, manteniendo un rendimiento alto en tareas de seguridad.

La relevancia actual radica en que permite ejecutar localmente un modelo de razonamiento y análisis de seguridad (SecBench, Sigma, YARA, SecLog) con llama.cpp, sin depender de APIs externas ni de hardware de datacenter. El repo pesa 31,5 GB e incluye cuantizaciones Q4_K_M (15,41 GiB) e IQ4_XS (13,68 GiB), además de una tabla PLE compartida con el repo base.

La licencia declarada es MIT, los idiomas soportados son inglés y ruso, y el pipeline es image-text-to-text, lo que indica capacidades multimodales (visión) además de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B, podada con REAP (256 → 192 expertos) |
| Parametros totales | 26.979.300.480 (~27B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (15,41 GiB), IQ4_XS (13,68 GiB); PLE compartida IQ4_NL (20,27 GiB) |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de Qwen4-35B-A3B (base Apache 2.0 de Qwen) y del build rezraf/Qwen4-35B-A3B-Cyber, que incorpora la cabeza MTP ("1207") de Alibaba. La variante REAP192 aplica una poda de expertos que reduce el número de 256 a 192 (un 25 %), con una retención de saliencia declarada del 92,25 %. Según la model card, el entrenamiento sigue una metodología "Frozen-GDN zero-loop" y se evalúa con un conjunto estrictamente held-out.

Los datos de entrenamiento y evaluación citados incluyen DSFFGFG456/fable-5-coding-and-debugging-traces (CC BY 4.0), nuhmanpk/rook-secops-decisions (Apache 2.0), nvidia/OpenCodeReasoning, open-r1/OpenR1-Math-220k, Archangel-system/glaive-function-calling-v2-openai-native, HuggingFaceTB/smoltalk, secbench-hf/SecBench y SecLog-Bench-216 (CC BY 4.0). No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO. La arquitectura utiliza una tabla PLE (per-layer token embedding) compartida entre el modelo completo y la versión REAP-192, lo que permite reutilizar el mismo fichero PLE IQ4_NL.

## Capacidades

- Generación de texto y razonamiento en inglés y ruso.
- Capacidades multimodales (pipeline image-text-to-text), lo que implica soporte de visión.
- Especialización en ciberseguridad defensiva: análisis de vulnerabilidades, auditoría AppSec, remediación, detección Blue Team (reglas YARA y Sigma, triaje SOC).
- Soporte de function calling / tool calling (el dataset de entrenamiento incluye glaive-function-calling-v2).
- Razonamiento multi-paso orientado a agentes.
- Generación de código y depuración (datasets de coding y debugging traces, OpenCodeReasoning).
- Razonamiento matemático (OpenR1-Math-220k).
- Cuantizaciones verificadas con 0/12 bucles en llama-server b13145.

## Casos de uso

- Auditoría de seguridad de código en pipelines CI/CD: el modelo puede analizar diffs y ficheros de código para detectar patrones de vulnerabilidad (inyección, deserialización insegura, etc.) e integrarse como paso de revisión automatizada gracias a su soporte de tool calling y contexto de 32.768 tokens.
- Generación y validación de reglas Sigma y YARA: el modelo está entrenado con datasets de SecOps y obtiene 6/6 en Sigma y 4/4–5/6 en YARA según la model card, lo que lo hace adecuado para crear y revisar reglas de detección en un SOC.
- Triaje de alertas y logs de seguridad: con SecLog-Bench-216 como referencia de entrenamiento, puede clasificar eventos y priorizar incidentes en flujos de triaje automatizado.
- Asistente de remediación de vulnerabilidades: dado un CVE o un informe de escaneo, el modelo puede proponer parches y explicar el impacto, aprovechando su razonamiento multi-paso y su contexto largo.
- Análisis de capturas o diagramas de infraestructura: al soportar image-text-to-text, puede interpretar diagramas de red o capturas de paneles de seguridad para responder preguntas sobre ellos.
- Despliegue local en estaciones de trabajo de seguridad: con Q4_K_M (15,41 GiB) cabe en GPUs de 16 GB y Macs de 24–32 GB, lo que permite usar el modelo en entornos aislados sin enviar datos sensibles a la nube.
- Generación de código seguro y revisión de pull requests: su entrenamiento en coding y debugging traces lo hace útil para sugerir correcciones y explicar fallos en revisiones de código.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se refieren a evaluaciones internas del autor (held-out), no a benchmarks estándar publicados de forma independiente.

| Benchmark | Q4_K_M | IQ4_XS | Notas |
|---|---|---|---|
| SecBench EN | 81,0 % (82,2 % single) | no disponible | 0/12 bucles |
| Python Legacy | 11/12 | no disponible | 0/12 bucles |
| Sigma | 6/6 (100 %) | no disponible | — |
| YARA | 4/4 y 5/6 | no disponible | — |
| Rook | 93,5 % | no disponible | — |
| SecLog | 30,6 % | no disponible | — |
| Loops | 0/12 | 0/12 | Verificación en llama-server b13145 |

Para comparar, el modelo base completo (Qwen4-35B-A3B-Cyber) declara 78,0 % en BF16 y 83,0 % en Q4 SecBench EN, 96,1 % en Rook y 36,1 % en SecLog. La versión REAP-192 Q4_K_M obtiene 81,0 % en SecBench EN, ligeramente por debajo del build completo en Q4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,41 GiB para Q4_K_M y ~13,68 GiB para IQ4_XS, más la tabla PLE compartida (20,27 GiB en el repo, aunque se carga con `-ot per_layer_token_embd=CPU` en el ejemplo, por lo que puede residir en CPU).
- GPU recomendadas: GPUs con 16 GB o más (el autor indica "Fits 16 GB GPUs"); para el modelo completo se mencionan Blackwell 16 GB+, H100/B200/L40S para FP8.
- Cabe en GPU consumer: sí, en GPUs de 16 GB con Q4_K_M o IQ4_XS; también en Macs de 24–32 GB de RAM unificada.
- Opciones de despliegue: llama.cpp (>= b13145) con llama-server, LM Studio, Ollama (la familia incluye builds para Ollama); el modelo completo tiene variantes FP8 para vLLM/SGLang y MLX para Apple Silicon.
- Latencia y throughput: no disponible; la model card solo verifica 0/12 bucles en llama-server b13145 sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-REAP192-Cyber-GGUF (este) | ~27B totales (MoE, 192 expertos) | 32.768 | SecBench EN 81,0 % (Q4_K_M) | MIT | GGUF en HF |
| Qwen4-35B-A3B-Cyber (base completo) | ~35B (MoE, 256 expertos) | no disponible | SecBench EN 78,0 % BF16 / 83,0 % Q4 | MIT (según repo) | BF16, NVFP4, FP8, MLX, GGUF |
| Cyber-Mini-9B | 9,4B dense | no disponible | SecBench EN 80,5 % | MIT | MLX, GGUF |
| Qwen/Qwen4-35B-A3B (upstream) | ~35B (MoE) | no disponible | no disponible | Apache 2.0 | HF |

La ventaja de REAP-192 frente al modelo completo es el menor tamaño (15,41 GiB frente a 20,49 GiB en Q4_K_M), lo que permite ejecutarlo en GPUs de 16 GB, a cambio de una ligera pérdida de rendimiento en algunos benchmarks. Frente a Cyber-Mini-9B, REAP-192 es más grande pero mantiene arquitectura MoE y capacidades multimodales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de un modelo "Uncensored" (AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF), puede presentar menor filtrado de contenido sensible.
- Riesgo de alucinación: como cualquier LLM, puede generar reglas YARA/Sigma o explicaciones de vulnerabilidades incorrectas; se recomienda validación humana en producción.
- Limitaciones de contexto o idioma: contexto de 32.768 tokens; solo inglés y ruso, sin soporte declarado de castellano.
- Restricciones de licencia: la licencia MIT cubre scripts, deltas LoRA, harness de evaluación y model cards; los pesos base derivan de Qwen (Apache 2.0) y de un modelo "Uncensored", por lo que conviene revisar las condiciones de los pesos upstream antes de uso comercial.
- Uso previsto: estrictamente ciberseguridad defensiva, auditoría AppSec, remediación, detección Blue Team y desarrollo seguro; el autor no contempla usos ofensivos.
- Caveats de producción: requiere llama.cpp >= b13145 y la tabla PLE compartida del repo rezraf/Qwen4-35B-A3B-Cyber-GGUF; el ejemplo de despliegue carga la PLE en CPU (`-ot per_layer_token_embd=CPU`), lo que afecta a la latencia. Las evaluaciones son internas del autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-GGUF
- Modelo base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- GGUF del modelo completo (PLE compartida): https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-GGUF
- Variante FP8: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Variante MLX 4-bit: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Variante REAP192 MLX 4-bit: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-MLX-4bit
- Cyber-Mini-9B: https://huggingface.co/rezraf/Cyber-Mini-9B
- Cyber-Mini-9B GGUF: https://huggingface.co/rezraf/Cyber-Mini-9B-GGUF
- Upstream Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset SecBench: https://huggingface.co/datasets/secbench-hf/SecBench
- Dataset Rook SecOps: https://huggingface.co/datasets/nuhmanpk/rook-secops-decisions
