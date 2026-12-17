# rezraf/Qwen4-REAP192-Cyber-MLX-4bit

## Resumen

Qwen4-REAP192-Cyber-MLX-4bit es una variante podada y cuantizada en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-Cyber, un modelo de lenguaje de arquitectura MoE especializado en ciberseguridad defensiva. Lo publica el usuario rezraf en Hugging Face y deriva del modelo base rezraf/Qwen4-35B-A3B-Cyber, a su vez construido sobre Qwen/Qwen4-35B-A3B (Apache 2.0) con un head MTP de Alibaba de diciembre ("1207").

La innovación principal es la poda REAP (Router-weighted Expert Activation Pruning): de los 256 expertos por capa del MoE original se eliminan 64 (los de menor saliencia), quedando 192 expertos por capa en las 40 capas MoE, con una retención del 92,25 % de masa de saliencia media. El modelo está cuantizado a 4 bits (grupo 32) para el runtime mlx-vlm y separa una parte de los embeddings PLE en un almacén en disco (`ple-q4.rows`) mapeado en memoria, lo que reduce la RAM residente a 23,53 GiB y el total en disco a 35,49 GiB.

Su relevancia práctica es que permite ejecutar un modelo MoE de ~35B parámetros totales con capacidades de ciberseguridad (reglas Sigma, YARA, triaje SOC, auditoría AppSec) en Macs de 24-32 GB de RAM unificada, un rango de hardware donde los modelos de este tamaño no caben en formato completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (capas Gated DeltaNet + atención + 40 capas MoE), podada con REAP de 256 a 192 expertos por capa |
| Parámetros totales | 35B (denominación del modelo base Qwen4-35B-A3B; recuento sin verificar) |
| Parámetros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit MLX (grupo 32) + almacén PLE en SSD `ple-q4.rows` (4-bit, g=32) |
| Idiomas soportados | inglés y ruso (según la model card; el campo de idiomas de Hugging Face solo lista inglés) |
| Licencia | MIT (scripts, deltas LoRA, harness y model cards); pesos base Apache 2.0 |
| Formato de pesos | safetensors (MLX) + `ple-q4.rows` (almacén mmap en disco) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 40 capas de mezcla de expertos y 30 capas Gated DeltaNet (GDN). Sobre esa base se aplica una poda REAP: se calcula la saliencia de cada experto como la norma de salida ponderada por el router sobre 600 conversaciones de calibración nativas de ciberseguridad y Fable-5 (631.804 tokens), y se eliminan los 64 expertos menos salientes por capa, reteniendo un 92,25 % de masa de saliencia media (mínimo 86,46 %, máximo 96,43 %).

Tras la poda se realiza una recuperación de 150 pasos con las 30 capas Gated DeltaNet congeladas (metodología "Frozen-GDN"), manteniendo las capas GDN en BF16 y sin bucles en los tests. El modelo base incorpora además un head MTP (multi-token prediction) de Alibaba ("1207") y se cuantiza a 4 bits para MLX con grupo 32, con los embeddings PLE descargados a un archivo `ple-q4.rows` de 11,92 GiB (160.003.584 filas) que se mapea en memoria en lugar de residir en RAM.

Los datos de entrenamiento y evaluación citados en la model card incluyen `DSFFGFG456/fable-5-coding-and-debugging-traces` (CC BY 4.0), `nuhmanpk/rook-secops-decisions` (Apache 2.0), `nvidia/OpenCodeReasoning`, `open-r1/OpenR1-Math-220k`, `Archangel-system/glaive-function-calling-v2-openai-native`, `HuggingFaceTB/smoltalk`, `secbench-hf/SecBench` y `SecLog-Bench-216` (CC BY 4.0). No se detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el dominio de ciberseguridad defensiva.
- Generación de reglas Sigma YAML (6/6 en el conjunto de evaluación según la model card).
- Generación y refinamiento de reglas YARA (4/4 y 5/6 en los conjuntos citados).
- Triaje SOC y toma de decisiones SecOps (Rook-SecOps 94,8 % en BF16).
- Análisis de logs de seguridad (SecLog-Bench 34,7 % en BF16, 6,2× respecto al base).
- Generación y depuración de código Python (Python Held-Out v3 11/12 en BF16).
- Capacidades multimodales de imagen a texto: el pipeline declarado es `image-text-to-text` y la librería es `mlx-vlm`, aunque la model card no detalla tareas de visión concretas.
- Soporte multilingüe limitado a inglés y ruso según la model card.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Generación de reglas Sigma para detección en SIEM: el modelo produce YAML de reglas Sigma a partir de una descripción de comportamiento sospechoso (por ejemplo, nginx lanzando curl hacia `/bin/sh`), con una tasa de acierto del 100 % (6/6) en el conjunto de evaluación de la model card. Es adecuado porque el ajuste se hizo sobre trazas de detección y el modelo cabe en un Mac de 24-32 GB.
- Creación de firmas YARA para malware: el modelo redacta reglas YARA a partir de indicadores o descripciones de familias, con 4/4 y 5/6 en los conjuntos citados. Útil en flujos de análisis de muestras donde se necesita una primera firma rápidamente.
- Triaje de alertas SOC: con un 94,8 % en Rook-SecOps (BF16) y 93,5 % en GGUF Q4_K_M, el modelo puede clasificar y priorizar alertas en un pipeline de Blue Team, integrándose en herramientas de ticketing o SOAR mediante scripts locales.
- Análisis de logs de seguridad: el modelo alcanza un 34,7 % en SecLog-Bench (6,2× el base), lo que lo hace apto para resumir y correlacionar eventos en lotes, siempre con revisión humana dada la tasa de error.
- Auditoría AppSec y remediación de vulnerabilidades: con 11/12 en Python Held-Out v3, puede revisar fragmentos de código, señalar patrones inseguros y proponer parches en un flujo de revisión de pull requests ejecutado localmente en Apple Silicon.
- Asistente local de ingeniería segura en estaciones de trabajo aisladas: al ejecutarse con mlx-vlm en un Mac sin GPU dedicada y con pesos MIT/Apache 2.0, es viable en entornos air-gapped donde no se permite enviar código a servicios en la nube.
- Evaluación comparativa de variantes: el mismo autor publica versiones GGUF, FP8, BF16 y un modelo denso de 9,4B, lo que permite usar esta variante como referencia de bajo consumo en pruebas de regresión de calidad frente a las versiones mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card para la variante REAP-192 (BF16 y GGUF Q4_K_M). No se publican resultados específicos de la variante MLX 4-bit.

| Benchmark | REAP-192 BF16 | REAP-192 GGUF Q4_K_M |
|---|---|---|
| Anti-Loop Gate | 10/12 (0/12 bucles) | 0/12 bucles |
| Python Held-Out v3 | 11/12 | 11/12 (Python Legacy) |
| Sigma YAML | 6/6 (100 %) | 6/6 |
| YARA | 4/4 y 5/6 | no disponible |
| Rook-SecOps | 94,8 % | 93,5 % |
| SecLog-Bench | 34,7 % (6,2× base) | 30,6 % |
| SecBench EN | 73,0 % (74,1 % single) | 81,0 % (82,2 % single) |

## Requisitos de hardware

- RAM unificada residente: 23,53 GiB en Apple Silicon según la model card (4,7 GiB menos que la variante MLX de 256 expertos).
- Almacenamiento: 35,49 GiB en disco en total, de los cuales 11,92 GiB corresponden al almacén `ple-q4.rows` mapeado en memoria.
- GPU recomendadas: Apple Silicon (series M con Metal); la model card apunta a Macs de 36-64 GB para la variante MLX completa y a Macs de 24-32 GB para esta variante REAP-192. No se mencionan GPU NVIDIA para este formato.
- Cabe en GPU de consumo: no en el sentido habitual de VRAM dedicada, ya que el formato es MLX para memoria unificada; en Mac con 24-32 GB de RAM unificada sí es ejecutable.
- Opciones de despliegue: `mlx-vlm` (con una versión concreta de git indicada en la model card) y `tiktoken` como dependencia; para otras plataformas el autor publica variantes GGUF (llama.cpp / LM Studio) y FP8 (vLLM / SGLang) en repositorios separados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-REAP192-Cyber-MLX-4bit (este) | 35B totales / ~3B activos (podado a 192 expertos) | no disponible | Sigma 6/6, SecBench EN 81,0 % (GGUF Q4_K_M), 0/12 bucles | MIT (pesos base Apache 2.0) | MLX 4-bit, 23,53 GiB RAM + 11,92 GiB SSD |
| Qwen4-35B-A3B-Cyber-MLX-4bit | 35B totales / ~3B activos (256 expertos) | no disponible | 28,2 GiB RAM + 11,9 GiB SSD; sin poda | MIT | MLX 4-bit, requiere 36-64 GB RAM |
| Qwen4-35B-A3B-Cyber-GGUF | 35B totales / ~3B activos | no disponible | SecBench EN 83,0 % (Q4_K_M), 0/12 bucles en 3 cuantizaciones | MIT | GGUF Q4_K_M 20,49 GiB, IQ4_XS 18,11 GiB, IQ3_XXS 13,34 GiB |
| Cyber-Mini-9B | 9,4B denso (sin PLE) | no disponible | SecBench EN 80,5 %, Rook 94,8 % (Q5_K_M) | MIT | MLX 5,57 GiB, GGUF 6,70-8,87 GiB |

Frente a la variante MLX de 256 expertos, esta reduce 4,7 GiB de RAM a cambio de una ligera pérdida de calidad (SecBench EN 73,0 % frente a 78,0 % en BF16). Frente a Cyber-Mini-9B, ocupa más memoria pero conserva la arquitectura MoE de mayor capacidad y el ajuste específico en ciberseguridad.

## Limitaciones y advertencias

- Uso previsto estrictamente defensivo según el autor: auditoría AppSec, remediación, detección Blue Team y desarrollo seguro. No se autoriza explícitamente el uso ofensivo.
- Riesgo de alucinación en la generación de reglas YARA/Sigma y en el análisis de logs: los porcentajes de acierto (por ejemplo, SecLog-Bench 34,7 %) indican que una fracción significativa de las salidas requiere revisión humana.
- Idiomas limitados a inglés y ruso; no hay soporte declarado de español.
- Longitud de contexto no documentada; no se puede asumir una ventana concreta para conversaciones largas.
- La cuantización a 4 bits y la poda REAP introducen degradación de calidad frente al BF16 (SecBench EN 73,0 % BF16 frente a 81,0 % en GGUF Q4_K_M, con variaciones no monótonas según el benchmark).
- El formato MLX limita el despliegue a Apple Silicon; para GPU NVIDIA o CPU hay que usar los repositorios GGUF o FP8 del mismo autor.
- La licencia MIT cubre scripts, deltas LoRA y harness, pero los pesos base derivan de Qwen/Qwen4-35B-A3B (Apache 2.0) y de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF; conviene revisar las condiciones de ambos orígenes antes de uso comercial.
- El recuento de parámetros de Hugging Face está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- El modelo es una variante de un modelo base "uncensored", lo que puede afectar a la moderación de salidas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-MLX-4bit
- Modelo base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Variante MLX completa: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Variante GGUF: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-GGUF
- Variante GGUF REAP-192: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-GGUF
- Variante FP8: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Cyber-Mini-9B: https://huggingface.co/rezraf/Cyber-Mini-9B
- Cyber-Mini-9B MLX-4bit: https://huggingface.co/rezraf/Cyber-Mini-9B-MLX-4bit
- Cyber-Mini-9B GGUF: https://huggingface.co/rezraf/Cyber-Mini-9B-GGUF
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
