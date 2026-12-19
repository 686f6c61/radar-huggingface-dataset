# Synchopate/Qwen4-35B-A3B-Monza-RS-v3-GGUF

## Resumen

Qwen4-35B-A3B Monza RS v3 es un ajuste fino (post-entrenamiento) y una recopilación de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Synchopate. El modelo base es un transformer de mezcla de expertos (MoE) con 35B parámetros en el tronco de texto y 3B activos por token, al que se añaden 20,5B parámetros de tablas de embedding por capa (Engram/PLE) y componentes de visión y MTP, alcanzando 56,4B parámetros totales en los pesos del repositorio.

El objetivo declarado del ajuste es corregir la verbosidad excesiva del razonamiento por defecto de Qwen4, los bucles de truncamiento y las regresiones en italiano y en seguimiento de instrucciones, manteniendo el rendimiento en código en inglés. Se distribuye como tres GGUF de un solo archivo ("AllInOne") con cuantizaciones de 16 GB, 32 GB y 64 GB (Q8-Smart), compatibles con llama.cpp, Ollama y LM Studio sin flags adicionales.

Es relevante porque empaqueta un MoE de 35B con tablas PLE de 20,5B en archivos estándar GGUF de entre 16,23 y 45,74 GiB, lo que permite inferencia en CPU o en GPU de consumo con 12-24 GB de VRAM, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tablas de embedding por capa (Engram/PLE) y capa MTP NextN (`blk.40`) |
| Parametros totales | 56.376.690.560 (56,4B, incluyendo 20,5B de tablas Engram y vision/MTP) |
| Parametros activos | 3B por token (tronco de texto MoE de 35B) |
| Longitud de contexto | No disponible (la model card menciona escalado de KV RAM a partir de 32K) |
| Tipos de cuantizacion | GGUF: Q8-Smart (MXFP4 en PLE, tipo max 39), MaxQ-32GB (SignedQ2_0 en PLE, tipo max 42), MaxQ-16GB (SignedQ2_0 en PLE, tipo max 42) |
| Idiomas soportados | Ingles, italiano, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un solo archivo, 912 tensores, sin metadatos `split.*`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B parámetros en el tronco de texto y 3B activos por token. Sobre ese tronco se añaden 20,5B parámetros de tablas de embedding por capa (Per-Layer Embedding, PLE, también denominadas Engram), además de componentes de visión y una capa MTP (Multi-Token Prediction) NextN en `blk.40`, procedente de la revisión `e45bb9529f2e` del modelo base (fechada el 7 de diciembre). Los pesos completos del repositorio suman 56,4B parámetros.

El ajuste Monza RS v3 es un post-entrenamiento "quirúrgico no-MoE" orientado a la disciplina de razonamiento: reduce la verbosidad de las etiquetas think y los bucles de truncamiento, y corrige regresiones en italiano y en seguimiento de instrucciones con los ajustes por defecto del cliente (`effort=high`, sin trucos de prompt). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Como innovaciones destacables, los GGUF incrustan las tablas PLE y la capa MTP en un único archivo estándar (tipos `ggml` <= 42, sin flag `--ple`), y se ofrece aceleración opcional mediante `llama-modchip v4.2.0` (decodificación especulativa RouteCrack 2.0, aceleración SF1Bit del LM-head, SealKV nativo en CPU y caché MoE en RAM de CPU sin GPU).

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think) y disciplina de verbosidad ajustada.
- Generación de código: la model card reporta 92,14% en HumanEval+ a ciegas con 0 truncamientos.
- Seguimiento de instrucciones (evaluado con IFEval según las etiquetas del repositorio).
- Capacidades multilingües, con especial énfasis en inglés e italiano (suite `italian_enterprise_blind`).
- Capacidades de visión mediante proyectores compatibles (`mmproj-Qwen4-35B-A3B-{BF16,F16}.gguf`) publicados en el repositorio `Synchopate/Qwen4-35B-A3B-MaxQ-GGUF`.
- Decodificación especulativa mediante la capa MTP NextN embebida y, opcionalmente, RouteCrack 2.0 con llama-modchip.
- Inferencia en CPU, híbrida CPU/GPU y GPU (CUDA, Metal, Vulkan) con GGUF estándar.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en italiano: el ajuste corrige las regresiones del modelo base en italiano (82,93% frente a 72,56% en la suite `italian_enterprise_blind`), lo que lo hace adecuado para conversaciones empresariales multi-turno en ese idioma con menos truncamientos.
- Asistentes de razonamiento en producción con presupuesto de tokens ajustado: al reducir la verbosidad de las etiquetas think y los bucles de truncamiento, disminuye el coste por consulta y el tiempo de pared (la model card reporta -21,7% de tiempo de pared en la suite italiana).
- Generación de código en pipelines de CI/CD: con 92,14% en HumanEval+ a ciegas y 0 truncamientos, puede integrarse en tareas de autocompletado, revisión o generación de tests en entornos con presupuesto de memoria limitado.
- Despliegue en estaciones de trabajo sin GPU: la variante MaxQ-16GB (16,23 GiB) permite ejecutar un MoE de 35B en CPU con 24 GB de RAM total, o la variante NoEngram en máquinas de 16 GB estrictos.
- Procesamiento de documentos con imagen: mediante los proyectores de visión compatibles, el modelo puede realizar tareas de comprensión de documentos o capturas en flujos locales.
- Inferencia híbrida en GPU de consumo: la variante MaxQ-32GB (25,05 GiB) está pensada para equipos con 24 GB de VRAM, permitiendo servir el modelo en una RTX 4090 o similar con contexto de 32K.
- Evaluación y experimentación en investigación: al ser Apache 2.0 y GGUF estándar, sirve como base reproducible para estudios de cuantización, decodificación especulativa o ajuste de disciplina de razonamiento.

## Benchmarks y rendimiento

Resultados de la verificación `LOCKED_BLIND` (n = 2.245 ítems, `max_tokens = 4096`, `temperature = 0.0`, `effort = high` por defecto; comparador con McNemar exacto bilateral y corrección Holm-Bonferroni):

| Suite ciega (n) | Base Q8-Smart (`effort=high`) | Base BF16 (`effort=low`) | Monza RS v3 (`effort=high`) | Δ vs Q8 por defecto | p (McNemar exacto) |
|---|---:|---:|---:|---:|---:|
| `italian_enterprise_blind` (164) | 119/164 (72,56%), 43 trunc, 1051 tokens think | 139/164 (84,76%), 15 trunc, 404 tokens think | 136/164 (82,93%), 21 trunc, 617 tokens think, -21,7% tiempo de pared | +10,37 pp (IC [+4,76, +15,97]) | 0,00049 (+20 / -3) |
| HumanEval+ a ciegas | No disponible | No disponible | 92,14%, 0 truncamientos | No disponible | No disponible |

La model card solo detalla la suite italiana en el extracto disponible; el resto de suites (805 prompts generativos en total) no se muestran con cifras completas en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada según variante: Q8-Smart 45,74 GiB (objetivo 64 GB de RAM o VRAM alta); MaxQ-32GB 25,05 GiB (objetivo 32 GB de RAM o 24 GB de VRAM); MaxQ-16GB 16,23 GiB (objetivo 16 GB de RAM, 12 GB+ de VRAM o Mac de 16 GB).
- RAM real en CPU: entre ~18,5 GiB (host de 24 GB) y ~48 GiB (host de 64 GB) con contexto de 32K; contextos más largos escalan el uso de KV en RAM.
- La variante AllInOne-16GB requiere 24 GB de RAM total en el host; para máquinas de 16 GB estrictos se recomienda la variante NoEngram.
- GPU recomendadas: no se especifican modelos concretos; la variante de 32 GB apunta a 24 GB de VRAM (RTX 4090 o similar) y la de 16 GB a 12 GB+ de VRAM.
- Opciones de despliegue: llama.cpp (b12981+), Ollama, LM Studio, CUDA, Metal, Vulkan; aceleración opcional con llama-modchip v4.2.0 (mínimo v3.4.0).
- Latencia y throughput: no disponibles; la model card solo reporta una reducción del -21,7% de tiempo de pared en la suite italiana frente al Q8 por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Monza RS v3 (este) | 56,4B totales (35B MoE, 3B activos) | No disponible | 82,93% en `italian_enterprise_blind`; 92,14% en HumanEval+ a ciegas | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (35B MoE, 3B activos) | No disponible | 72,56% en `italian_enterprise_blind` (Q8-Smart, `effort=high`); 84,76% en BF16 con `effort=low` | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Monza-RS-v3-NoEngram | No disponible | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-MaxQ | No disponible | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada; el ajuste se centra en disciplina de razonamiento, no en factualidad.
- Limitaciones de contexto o idioma: el contexto máximo no se especifica; el ajuste está orientado a inglés e italiano, y el soporte multilingüe general no está cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial; deben respetarse las condiciones de la licencia del modelo base.
- Requisitos de memoria: la variante AllInOne-16GB necesita 24 GB de RAM total en el host; en máquinas de 16 GB estrictos debe usarse la variante NoEngram.
- Los benchmarks reportados son mediciones del autor con protocolo propio (McNemar exacto, Holm-Bonferroni); no hay validación independiente en la información disponible.
- El modelo depende de la capa MTP y de las tablas PLE embebidas; el uso de proyectores de visión requiere archivos adicionales de otro repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-Monza-RS-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NoEngram: https://huggingface.co/Synchopate/Qwen4-35B-A3B-Monza-RS-v3-NoEngram-GGUF
- Proyectores de visión: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- llama-modchip: https://github.com/synchopate/llama-modchip
- Release llama-modchip v4.2.0: https://github.com/synchopate/llama-modchip/releases/tag/v4.2.0
