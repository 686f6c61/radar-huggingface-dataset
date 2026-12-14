# rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit

## Resumen

Qwen4-35B-A3B-Cyber-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-Cyber, un ajuste fino orientado a ciberseguridad defensiva desarrollado por el usuario rezraf sobre una base Qwen4-35B-A3B de arquitectura MoE (35.000 millones de parámetros totales, 3.000 millones activos). El modelo resuelve tareas de auditoría de seguridad de aplicaciones, remediación de vulnerabilidades, detección Blue Team (reglas YARA/Sigma, triaje SOC) y desarrollo de software seguro, e incluye capacidad de entrada imagen-texto.

Esta variante concreta está optimizada para Mac con chip de Apple: usa cuantización afín de 4 bits con group size 32 (5,089 bits por peso de media) y un almacén PLE (Product Lookup Embedding) externo mapeado en memoria desde SSD (`ple-q4.rows`, 11,92 GiB), lo que reduce la RAM unificada residente a 28,21 GiB. Está pensada para equipos con 36 GB, 48 GB o 64 GB o más de memoria unificada, y se apoya en una versión fijada de `mlx-vlm` que corrige la conversión del cabezal MTP de Qwen4.

Su relevancia radica en ofrecer un modelo especializado en ciberseguridad con licencia MIT en los scripts y deltas, ejecutable localmente en hardware de consumo Apple sin depender de GPU dedicada, algo poco común en modelos de este tamaño y dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabezal MTP y PLE (Product Lookup Embedding) intercalado |
| Parametros totales | 35B (35.000 millones), según nombre del modelo; recuento sin verificar |
| Parametros activos | 3B (3.000 millones), según nombre del modelo (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, group size 32 (5,089 bpw); PLE en formato `ple-q4.rows` mapeado desde SSD |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | MIT (scripts, deltas LoRA, harness y model cards); pesos base Apache 2.0 |
| Formato de pesos | safetensors (MLX), más almacén PLE externo `ple-q4.rows` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de 35B parámetros totales con 3B activos por token, según la nomenclatura del repositorio. Incorpora un cabezal MTP (Multi-Token Prediction) parcheado desde la versión de Alibaba del 7 de diciembre ("1207") y una capa PLE (Product Lookup Embedding) que en esta exportación MLX se separa en un almacén externo de 160.003.584 filas × 128 de ancho, mapeado en memoria desde SSD mediante `QuantizedMMapNGramEmbedding`. La cuantización se realizó con `mlx-vlm` fijado en el commit `502f350f` (que corrige la conversión MTP de Qwen4) a 4 bits afín con group size 32.

El ajuste fino se apoya en la metodología "Frozen-GDN zero-loop training" del autor y en un conjunto de datos compuesto por `DSFFGFG456/fable-5-coding-and-debugging-traces` (CC BY 4.0), `nuhmanpk/rook-secops-decisions` (Apache 2.0), `nvidia/OpenCodeReasoning`, `open-r1/OpenR1-Math-220k`, `Archangel-system/glaive-function-calling-v2-openai-native`, `HuggingFaceTB/smoltalk`, `secbench-hf/SecBench` y `SecLog-Bench-216` (CC BY 4.0). Los pesos base derivan de `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` y `Qwen/Qwen4-35B-A3B`. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento técnico orientado a ciberseguridad.
- Auditoría de código y detección de vulnerabilidades (por ejemplo, SSRF en rutas Flask).
- Remediación de vulnerabilidades y generación de parches endurecidos.
- Detección Blue Team: creación de reglas YARA y Sigma, triaje SOC.
- Razonamiento sobre trazas de registro de seguridad (SecLog) y decisiones SecOps (Rook).
- Soporte de entrada imagen-texto (pipeline `image-text-to-text`, `mlx-vlm`).
- Tool calling / function calling (dataset `glaive-function-calling-v2-openai-native` en el entrenamiento).
- Capacidades multilingües limitadas a inglés y ruso.
- Modo de razonamiento con etiquetas think (según la model card del modelo base, no detallado en esta variante).

## Casos de uso

- Auditoría de seguridad de aplicaciones web: el modelo analiza rutas y controladores (por ejemplo, una ruta Flask) para detectar SSRF, inyección o fallos de autorización y propone una corrección endurecida, gracias a su ajuste específico sobre trazas de depuración y decisiones SecOps.
- Generación de reglas de detección: a partir de descripciones de amenazas o muestras de tráfico, el modelo redacta reglas YARA y Sigma listas para revisión humana en un flujo de Blue Team.
- Triaje de alertas SOC: clasifica y prioriza eventos de registro de seguridad (SecLog) con contexto de decisiones previas (Rook), reduciendo el trabajo manual de nivel 1.
- Asistente de desarrollo seguro en IDE: integrado vía `mlx-vlm` en un Mac de desarrollo, sugiere parches y revisiones de código con foco en seguridad sin salir del entorno local.
- Análisis de capturas o diagramas de infraestructura: al aceptar entrada imagen-texto, puede interpretar diagramas de red o capturas de paneles para señalar configuraciones inseguras.
- Automatización de pipelines CI/CD con tool calling: el modelo puede invocar funciones para consultar escáneres, abrir incidencias o aplicar parches en un flujo multi-paso.
- Formación y documentación interna: genera explicaciones de vulnerabilidades y guías de remediación en inglés o ruso para equipos de seguridad.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la familia completa; para esta variante MLX 4-bit no se detallan resultados propios. Los valores de referencia de la familia son:

| Modelo / variante | SecBench EN | Rook | SecLog | Bucles |
|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber (BF16) | 78,0% | 96,1% | 36,1% (6,5× base) | no disponible |
| Qwen4-35B-A3B-Cyber (Q4, Blackwell) | 83,0% | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B-Cyber-GGUF Q4_K_M | 83,0% | no disponible | no disponible | 0/12 |
| Qwen4-35B-A3B-Cyber-GGUF IQ3_XXS | no disponible | no disponible | no disponible | 0/12 (gate 12/12) |
| Qwen4-REAP192-Cyber-MLX-4bit | 81,0% (Q4_K_M) | no disponible | no disponible | 0/12 |
| Cyber-Mini-9B (Q5_K_M) | 80,5% | 94,8% | no disponible | 0/12 |

No se han publicado resultados de benchmarks específicos para la variante `Qwen4-35B-A3B-Cyber-MLX-4bit` en la información disponible.

## Requisitos de hardware

- RAM unificada residente: 28,21 GiB (shards no PLE; se eliminaron los safetensors PLE duplicados en memoria).
- Almacén PLE en SSD: 11,92 GiB (`ple-q4.rows`), transmitido bajo demanda desde NVMe.
- Disco total: 40,17 GiB.
- Equipos recomendados: Mac con 36 GB, 48 GB o 64 GB o más de memoria unificada (Apple Silicon).
- Alternativas para equipos más pequeños: `Qwen4-REAP192-Cyber-MLX-4bit` (23,5 GiB de RAM) para Mac de 24–32 GB, y `Cyber-Mini-9B-MLX-4bit` (5,57 GiB) para MacBook Air de 8–16 GB.
- Despliegue: `mlx-vlm` (commit `502f350f`), `python -m mlx_vlm.generate`; aceleración nativa Apple Metal.
- Otras opciones de despliegue para el mismo modelo base: GGUF con `llama.cpp`/LM Studio, FP8 con vLLM/SGLang en GPU de datacenter, BF16/NVFP4 en Blackwell.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SecBench EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-MLX-4bit | 35B MoE (3B activos) | no disponible | no disponible (familia: 78–83%) | MIT (deltas) / Apache 2.0 (base) | Hugging Face, MLX Apple Silicon |
| Qwen4-35B-A3B-Cyber-GGUF | 35B MoE (3B activos) | no disponible | 83,0% (Q4_K_M) | MIT (deltas) / Apache 2.0 (base) | Hugging Face, llama.cpp/LM Studio |
| Qwen4-REAP192-Cyber-MLX-4bit | MoE podado (256→192 expertos) | no disponible | 81,0% (Q4_K_M) | MIT (deltas) / Apache 2.0 (base) | Hugging Face, MLX |
| Cyber-Mini-9B | 9,4B dense | no disponible | 80,5% | MIT | Hugging Face, MLX/GGUF |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Solo se declaran inglés y ruso como idiomas soportados; el rendimiento en castellano no está garantizado.
- La longitud de contexto no está documentada en la información disponible.
- Riesgo de alucinación inherente a modelos de lenguaje; en ciberseguridad, las salidas deben revisarse por personal cualificado antes de aplicar parches o reglas en producción.
- El uso previsto es estrictamente defensivo (auditoría, remediación, Blue Team, software seguro); no se contempla uso ofensivo.
- La licencia MIT cubre scripts, deltas LoRA, harness y model cards; los pesos base están bajo Apache 2.0, por lo que conviene verificar el cumplimiento de ambas.
- Requiere una versión fijada de `mlx-vlm` (commit `502f350f`) para la conversión MTP; otras versiones pueden fallar.
- El almacén PLE depende de SSD NVMe; el rendimiento puede degradarse si el almacenamiento es lento.
- El modelo está orientado a Apple Silicon; no es directamente ejecutable en GPU NVIDIA sin usar las variantes GGUF o FP8.
- Solo 8 descargas y 0 likes en el momento de la consulta: validación comunitaria muy limitada.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Modelo base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Variante FP8: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Variante GGUF: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-GGUF
- Variante REAP192 MLX: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-MLX-4bit
- Variante REAP192 GGUF: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-GGUF
- Cyber-Mini-9B: https://huggingface.co/rezraf/Cyber-Mini-9B
- Cyber-Mini-9B MLX-4bit: https://huggingface.co/rezraf/Cyber-Mini-9B-MLX-4bit
- Cyber-Mini-9B GGUF: https://huggingface.co/rezraf/Cyber-Mini-9B-GGUF
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo intermedio: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
