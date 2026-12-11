# PRISSETIK/SecCascade-30B-A3B

## Resumen

SecCascade-30B-A3B es un ajuste fino (fine-tune) de tipo dual-expert desarrollado por PRISSETIK sobre el modelo `trohrbaugh/Nemotron-Cascade-2-30B-A3B-heretic-ara-uncensored`. Se trata de un modelo de lenguaje de arquitectura híbrida Mamba-2 + Attention con una mezcla de expertos (MoE) de 128 expertos enrutados, 30B parámetros totales y 3B activos, con una ventana de contexto de 128K tokens. Su especialización son la ingeniería de software y la auditoría de seguridad defensiva de aplicaciones y superficies de ataque, en inglés y ruso.

El modelo parte de la familia Nemotron Cascade de NVIDIA y se entrena sobre una mezcla deliberada que combina un ancla del 46% en código y razonamiento SWE con un 54% de corpus de auditoría de seguridad y triaje de superficie de ataque externa. Posteriormente se aplica DPO sobre pares de código vulnerable frente a parcheado verificados por ejecución. El objetivo declarado es ofrecer un modelo local rápido (3B activos) capaz de escribir código de producción limpio, inspeccionar repositorios en busca de CWEs de causa raíz y triar superficies de ataque externas sin rechazos de seguridad espurios en tareas autorizadas.

La relevancia actual radica en su perfil de despliegue: con cuantizaciones GGUF imatrix puede ejecutarse en 8 GB de VRAM con offload híbrido a RAM, manteniendo velocidades superiores a 50 tok/s, lo que lo hace apto para entornos de desarrollo y auditoría con hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + Attention con MoE de 128 expertos enrutados (nemotron_h) |
| Parametros totales | 31.577.937.344 (31,58B) |
| Parametros activos | 3B |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | BF16, GGUF Q4_K_M (imatrix, 6.21 BPW), GGUF IQ4_XS (imatrix), LoRA f16 GGUF, PEFT safetensors |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | NVIDIA Open Model License (other) |
| Formato de pesos | safetensors (BF16, 16 shards), GGUF, PEFT LoRA |
| Tamano del repositorio | 105.8 GB |
| Parametros entrenables (LoRA) | 22.718.464 (1,02% de los parámetros densos/activos) |
| Rango LoRA | r = 32, alpha = 64, dropout = 0.05 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron Cascade: un transformer híbrido que intercala capas de atención con capas Mamba-2 (SSM) y una mezcla de expertos de 128 expertos enrutados. Los pesos base se mantuvieron congelados durante el ajuste; las capas MoE enrutadas se cuantizaron por experto en `float8_e4m3fn` con kernels personalizados `torch._grouped_mm`, mientras que las 93 capas densas objetivo del mixer (atención `q/k/v/o_proj`, Mamba-2 `in_proj` y `up/down_proj` del experto compartido) se mantuvieron en `bfloat16` completo. El ajuste se realizó con LoRA de rango 32 sobre una única GPU NVIDIA RTX PRO 6000 Blackwell (96 GB VRAM) en aproximadamente 2 horas y 17 minutos.

El entrenamiento consta de dos etapas. La etapa 1 (SFT) usó 5.370 conversaciones (5.102 de entrenamiento y 268 de validación, split 95/5) durante 2 épocas, con 638 pasos de optimizador, batch efectivo de 16, `max_seq_len` de 4096, schedule coseno con pico `lr = 1.0e-4` y `paged_adamw_8bit`, totalizando 18,54M de tokens. La mezcla combina trayectorias SWE (14,0%), agentes de terminal y herramientas (13,5%), razonamiento de código de OpenCodeReasoning (18,6%), trazas CoT de ciberseguridad (27,9%), parches CVE reales (6,0%), pares vulnerables/seguros verificados (3,2%) y triaje de superficie de ataque externa con mapeo MITRE ATT&CK Enterprise v19.1 (16,8%). La etapa 2 (DPO) se ejecutó durante 1,5 épocas (33 pasos, batch efectivo 8, `beta = 0.1`, `lr = 2.0e-5`, `max_length` 3072) sobre `CyberNative/Code_Vulnerability_Security_DPO_v2`, con alternancia de adaptador PEFT sin referencia.

## Capacidades

- Generación de texto y razonamiento multi-paso en inglés y ruso.
- Generación y razonamiento de código: trayectorias SWE, depuración de repositorios y parcheo multi-paso.
- Auditoría de seguridad defensiva: análisis de causa raíz de CWEs a nivel de código fuente y propuesta de parches.
- Triaje de superficie de ataque externa: análisis de comportamiento HTTP/API, exposición del lado cliente y mapeo a MITRE ATT&CK Enterprise v19.1.
- Retención de tool calling y function calling, reforzada con el subconjunto de agentes de terminal.
- Capacidades de agente: flujos de trabajo CLI y razonamiento multi-paso orientado a herramientas.
- Razonamiento estructurado de ciberseguridad mediante trazas de cadena de pensamiento (etiquetas think en la model card).
- Alineamiento DPO específico para distinguir código vulnerable de código parcheado verificado por ejecución.
- Diseñado para reducir rechazos espurios en tareas de seguridad autorizadas.

## Casos de uso

- Auditoría de código en CI/CD: el modelo puede integrarse en pipelines para revisar diffs y repositorios en busca de CWEs de causa raíz, apoyándose en su ancla de razonamiento SWE y en el corpus de parches CVE reales.
- Revisión de seguridad de pull requests: con 128K de contexto puede ingerir archivos y módulos completos y proponer correcciones concretas, no solo alertas genéricas.
- Triaje de superficie de ataque externa: analizar respuestas HTTP/API y comportamiento del lado cliente para clasificar exposición y mapear hallazgos a tácticas de MITRE ATT&CK.
- Asistente de desarrollo en local: con la cuantización IQ4_XS (16,7 GiB) puede ejecutarse en 8 GB de VRAM con offload a RAM a más de 50 tok/s, sirviendo como copiloto de código en estaciones de trabajo modestas.
- Generación de parches de seguridad: a partir de un fragmento vulnerable, producir la versión corregida y justificar la causa raíz, útil en equipos de AppSec con revisión humana posterior.
- Formación y concienciación en seguridad: generar explicaciones estructuradas de vulnerabilidades y técnicas de ataque en inglés y ruso para materiales de entrenamiento.
- Automatización de agentes de terminal: ejecutar flujos CLI multi-paso y encadenar herramientas en tareas de reconocimiento o mantenimiento de repositorios.
- Análisis de código en entornos bilingües: equipos que operan en inglés y ruso pueden usar el mismo modelo sin cambiar de pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento:

| Etapa | Métrica | Valor final |
|---|---|---|
| SFT | `eval_loss` (paso 638, época 2.0) | 0,6488 |
| SFT | `eval_token_accuracy` | 82,61% |
| SFT | `train_loss` medio | 0,6552 |
| DPO | `loss` medio (paso 33, época 1.52) | 0,2416 |
| DPO | `rewards/accuracies` | 100,0% |
| DPO | `rewards/margins` | +4,863 |

No se dispone de resultados en MMLU, HumanEval, GSM8K ni en benchmarks específicos de seguridad (por ejemplo, CWE-Bench o CyberSecEval).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB (pesos de 59 GiB), por lo que requiere GPUs de 80 GB o múltiples GPUs.
- GGUF Q4_K_M (22,8 GiB): apto para 24–32 GB de VRAM o configuración de offload híbrido.
- GGUF IQ4_XS (16,7 GiB): ejecutable en 8 GB de VRAM con 16–32 GB de RAM mediante offload híbrido, a más de 50 tok/s según la model card.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) usada en el entrenamiento; A100 80 GB o H100 para BF16; RTX 4090 (24 GB) para Q4_K_M; GPUs de 8 GB para IQ4_XS con offload.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF (RTX 4090 para Q4_K_M; GPUs de 8 GB para IQ4_XS con offload a RAM).
- Opciones de despliegue: vLLM, SGLang, transformers (BF16); llama.cpp y Ollama para GGUF; el adaptador LoRA puede aplicarse sobre GGUFs existentes del modelo base.
- Latencia y throughput: más de 50 tok/s reportados para IQ4_XS en configuración híbrida; no se dispone de datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Especialización |
|---|---|---|---|---|---|
| SecCascade-30B-A3B | 31,58B | 3B | 128K | NVIDIA Open Model License | Código + seguridad defensiva (EN/RU) |
| Nemotron-Cascade-2-30B-A3B-heretic-ara-uncensored | ~30B | 3B | 128K | no disponible | Base sin especialización de seguridad |
| Qwen2.5-Coder-32B | 32B | 32B (denso) | 128K | Apache 2.0 | Código general |
| DeepSeek-Coder-V2-Lite | 15,7B | 2,4B | 128K | DeepSeek License | Código general |

La comparativa de rendimiento no está disponible: no se han publicado benchmarks del modelo que permitan contrastarlo con las alternativas. La ventaja estructural de SecCascade frente a modelos densos de tamaño similar es su ratio de parámetros activos (3B), que reduce el coste de inferencia, y su especialización explícita en seguridad defensiva, ausente en los modelos de código generalistas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de un modelo base "uncensored" y "heretic", el alineamiento de seguridad puede ser más laxo de lo habitual.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en tareas de auditoría de seguridad, un falso negativo o una CWE mal identificada puede tener consecuencias graves, por lo que se recomienda revisión humana.
- Cobertura de idiomas limitada a inglés y ruso; el rendimiento en castellano u otros idiomas no está evaluado.
- La licencia NVIDIA Open Model License impone condiciones específicas para uso comercial; debe revisarse antes de desplegar en producción.
- El modelo está entrenado para tareas de seguridad autorizadas; su uso en actividades ofensivas no autorizadas queda fuera del propósito declarado y puede vulnerar la licencia.
- El corpus de entrenamiento es relativamente pequeño (5.370 conversaciones SFT y 171 pares DPO), lo que puede limitar la generalización frente a modelos entrenados con volúmenes mucho mayores.
- El DPO alcanza 100% de accuracy en el conjunto de preferencias, lo que puede indicar sobreajuste a ese conjunto concreto y no garantiza la calidad de los parches generados en dominios no vistos.
- No se han publicado resultados de benchmarks independientes; las métricas de validación reportadas son de pérdida y precisión de tokens, no de capacidad real en tareas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validación comunitaria de su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PRISSETIK/SecCascade-30B-A3B
- Modelo base: https://huggingface.co/trohrbaugh/Nemotron-Cascade-2-30B-A3B-heretic-ara-uncensored
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset SFT base: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-SFT-Data
- Dataset de razonamiento de código: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset de razonamiento de ciberseguridad: https://huggingface.co/datasets/saidutta69/CyberSec-Reasoning-Premium
- Dataset de parches CVE: https://huggingface.co/datasets/CIRCL/vulnerability-cwe-patch
- Dataset DPO de vulnerabilidades: https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO_v2
- Dataset de técnicas de ataque: https://huggingface.co/datasets/CIRCL/vulnerability-attack-techniques
