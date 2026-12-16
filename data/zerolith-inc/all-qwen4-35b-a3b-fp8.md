# zerolith-inc/ALL-Qwen4-35B-A3B-FP8

## Resumen

ALL-Qwen4-35B-A3B-FP8 es un fine-tune del modelo Qwen/Qwen4-35B-A3B-FP8 publicado por zerolith-inc que introduce recurrencia latente adaptativa por token sobre un transformer híbrido de tipo Sparse MoE. El modelo base tiene 40 capas con 30 capas de Gated DeltaNet (atención lineal) y 10 capas de Sparse Attention (atención completa), con 4 flujos HyperConnections (`hc_count = 4`, `hidden_size = 2048`). La modificación de zerolith-inc particiona las capas en tres bloques (Stem L0-L11, Core adaptativo L12-L27 y Coda L28-L39) y permite ejecutar el Core entre 1 y 4 pasadas por token según la incertidumbre, en lugar de depender exclusivamente de cadenas largas de tokens de razonamiento.

La innovación principal es el mecanismo SCLR (Split-Commit Latent Recurrence) combinado con una puerta de halting HDH (Hyper-Divergence Halting) que decide en qué pasada se compromete el estado recurrente del token. Según la model card, esto reduce la generación media de tokens think en un 63,94% respecto al modelo base en modo `xhigh` (de 12.202,5 a 4.399,7 tokens) manteniendo e incluso mejorando la precisión macro de 5 pilares (41,60% frente a 39,04% del base en `xhigh` y 41,18% en `low`).

El repositorio distribuye el checkpoint FP8 fusionado completo (33 shards safetensors, 60,4 GB) junto con los adaptadores ligeros MDD-LoRA (121,2 MB) y SCLR+HDH (48,7 MB). Está pensado para inferencia con vLLM y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Sparse MoE con 40 capas: 30 Gated DeltaNet (atención lineal) + 10 Sparse Attention (atención completa); 4-stream HyperConnections (`hc_count = 4`, `hidden_size = 2048`) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado en la información proporcionada) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 nativo (checkpoint publicado en FP8); expertos MoE en FP8 nativo; adaptadores MDD-LoRA y SCLR+HDH en BF16 |
| Idiomas soportados | en, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards `model-00001-of-00033.safetensors` a `model-00033-of-00033.safetensors`), más `mdd_lora.safetensors` y `sclr_hdh.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un transformer híbrido Sparse MoE de 40 capas que combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente `conv_state` y `ssm_state`) y 10 capas de Sparse Attention (atención completa con KV cache), más 4 flujos HyperConnections con `hidden_size = 2048`. El fine-tune de zerolith-inc reorganiza el flujo de ejecución en tres bloques: Stem (L0-L11, una pasada por token), Core adaptativo (L12-L27, de 1 a 4 pasadas por token con `K_max = 4`, compuesto por 12 capas Gated DeltaNet y 4 capas Sparse Attention) y Coda (L28-L39, una pasada por token).

La pieza técnica clave es el mecanismo SCLR (Split-Commit Latent Recurrence): antes de la primera pasada en tokens de decode, el runtime hace snapshot de los estados `conv_state` y `ssm_state` de las 12 capas Core de atención lineal; tras cada pasada `k`, la puerta HDH (Hyper-Divergence Halting) puntúa la divergencia del flujo latente entre `m_k` y el ancla del Stem en el espacio HyperConnection de 4 flujos. Si la probabilidad de halting `lambda_k >= tau`, el token se compromete tras la pasada 1 sin pasadas extra; en caso contrario, se restauran los estados pre-token y se calculan refinamientos contrafactuales sin duplicar escrituras en la KV cache de Sparse Attention, comprometiendo solo el estado de la última pasada aceptada. Cuatro módulos `SCLRCrossPassMixer` (L15, L19, L23, L27, rango 256) mezclan estados latentes refinados entre pasadas preservando identidad exacta `T = 1` cuando el halting ocurre tras la pasada 1. El fine-tune incluye MDD-LoRA (rango 16, `alpha = 32.0`) fusionado en tensores BF16 `q_proj`, `v_proj`, `o_proj`, `in_proj_qkv` y `out_proj` de L12 a L39, manteniendo los 256 expertos MoE enrutados por capa en FP8 nativo. El enrutado de tres niveles configura `tau = 0.640` en razonamiento de un turno sin herramientas (presupuesto think suave/duro 6500/7200 tokens), `tau = 0.640` con bucle restringido a spans think en arneses CLI con 1-2 herramientas, y `ag_tau = 0.652` en flujos agénticos con 3 o más herramientas (con presupuestos think de 1250/1650 tokens en turnos tempranos y 460/650 tras 5 turnos de herramientas). No se detallan en la información proporcionada los datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto con razonamiento interno (modo think con presupuestos configurables por nivel de enrutado).
- Razonamiento matemático (AIME 2026, ArXivMath-1126 en la evaluación del autor).
- Razonamiento científico de frontera (GPQA Diamond, HLE Diamond).
- Generación y resolución de código (LiveCodeBench v6, SWE-bench Pro, Terminal-Bench 4.1).
- Soporte de tool calling y function calling, con restricción opcional de bucles de razonamiento a spans think para mantener deterministas los argumentos JSON de llamadas a herramientas.
- Flujos agénticos multi-turno y multi-herramienta (evaluado en tau2-Bench), con presupuestos think decrecientes según el número de turnos de herramienta.
- Capacidad multilingüe en inglés, japonés y chino.
- Recurrencia latente adaptativa por token (1 a 4 pasadas sobre las capas L12-L27) con halting basado en divergencia de flujo latente.
- Integración con vLLM (librería declarada `vllm`, `pipeline_tag: text-generation`).

## Casos de uso

- Razonamiento matemático de alta dificultad: el modelo puede resolver problemas de competición (AIME 2026 con 86,67% en modo adaptativo) reutilizando pasadas latentes sobre tokens inciertos en lugar de emitir cadenas largas de tokens think, lo que reduce el coste por consulta en un 63,94% de tokens think medios.
- Agentes de código en pipelines CI/CD: con soporte de tool calling y bucle restringido a spans think (`tools_loop_only_in_think = true`), los argumentos JSON de las llamadas a herramientas permanecen deterministas, lo que permite integrar el modelo en arneses CLI y de ejecución de código de 1 a 2 herramientas.
- Flujos agénticos multi-herramienta: el enrutado de tres niveles con `ag_tau = 0.652` en turnos tempranos y presupuestos think decrecientes (1250/1650 tokens y luego 460/650 tras 5 turnos) está diseñado para workflows con 3 o más herramientas, como asistentes de operaciones o automatización de tareas con múltiples APIs.
- Resolución de incidencias en repositorios (SWE-bench Pro con 60,00% en modo adaptativo): el modelo puede analizar código, localizar el fallo y proponer parches dentro de un bucle de razonamiento acotado.
- Razonamiento científico asistido: para preguntas de física, química o biología de nivel GPQA Diamond (85,56%) y HLE Diamond (11,11%), el modo adaptativo mejora la precisión respecto al base en `xhigh` (82,22% y 7,78% respectivamente) manteniendo menor coste de tokens think.
- Atención al cliente multilingüe en inglés, japonés y chino: el modelo cubre los tres idiomas declarados y puede gestionar conversaciones multi-turno con tool calling, aunque la longitud de contexto no está disponible en la información proporcionada.
- Evaluación comparativa de técnicas de recurrencia latente: investigadores pueden usar el checkpoint `T=1` (bucle desactivado) frente al modo adaptativo para aislar el efecto del mecanismo SCLR+HDH, ya que el repositorio incluye ambos modos y los adaptadores separados (`mdd_lora.safetensors`, `sclr_hdh.safetensors`).

## Benchmarks y rendimiento

Evaluación del autor en FP8 nativo sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB VRAM), con vLLM 0.35.0rc1, `max_tokens = 16384`, `temperature = 1.0`, `top_p = 0.95`, `top_k = 20` y 3 semillas (0, 1, 2) por ítem. Suite de 5 pilares con 8 benchmarks y 591 rollouts puntuados por modelo.

| Métrica | Qwen4-35B-A3B-FP8 (`xhigh`) | Qwen4-35B-A3B-FP8 (`low`) | Swift-Qwen4-35B-A3B-FP8 (`xhigh`) | ALL-Qwen4 (`T=1`, bucle off) | ALL-Qwen4 (`adaptive`) |
|---|---:|---:|---:|---:|---:|
| Precisión macro 5 pilares | 39,04% | 41,18% | 40,10% | 40,31% | **41,60%** |
| Tokens think medios | 12.202,5 | 8.443,2 | 10.098,5 | 4.457,0 | **4.399,7** (-63,94%) |
| Tokens think mediana | 10.769,0 | 3.073,0 | 6.238,0 | 4.636,0 | **4.724,0** (-56,13%) |
| Capped dentro de think | 33,84% | 25,55% | 28,26% | 0,00% | **0,00%** |
| Wall-clock medio por tarea | 302,29 s | 238,66 s | 271,83 s | 166,91 s | **169,16 s** (1,787x) |
| Pasadas medias por token `E[T_t]` | 1,0000 | 1,0000 | 1,0000 | 1,0000 | **1,0003** |

| Benchmark | Pilar | Rollouts | Stock Qwen4 (`xhigh`) | Stock Qwen4 (`low`) | Swift-Qwen4 (`xhigh`) | ALL-Qwen4 (`T=1`) | ALL-Qwen4 (`adaptive`) |
|---|---|---:|---:|---:|---:|---:|---:|
| AIME 2026 | Math 2026 | 45 | 80,00% | 82,22% | 82,22% | 73,33% | **86,67%** |
| ArXivMath-1126 | Math 2026 | 75 | 0,00% | 0,00% | 0,00% | **4,00%** | 1,33% |
| GPQA Diamond | Frontier Science | 90 | 82,22% | 83,33% | 80,00% | 80,00% | **85,56%** |
| HLE Diamond | Frontier Science | 90 | 7,78% | 8,89% | 7,78% | 7,78% | **11,11%** |
| LiveCodeBench v6 | SWE & Code | 75 | 46,67% | 50,67% | **56,00%** | 54,67% | 54,67% |
| SWE-bench Pro | SWE & Code | 60 | 45,00% | **60,00%** | 58,33% | **60,00%** | **60,00%** |
| tau2-Bench | Multi-turn Tool | 60 | **63,33%** | **63,33%** | 58,33% | 61,67% | 58,33% (61,67% tiered) |
| Terminal-Bench 4.1 | Ter… (truncado en la información disponible) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la fila de Terminal-Bench 4.1 aparece truncada en la información proporcionada, por lo que no se dispone de sus valores.

## Requisitos de hardware

- El autor ejecutó las evaluaciones en una NVIDIA RTX PRO 6000 Blackwell Server Edition con 96 GB de VRAM en FP8 nativo con vLLM 0.35.0rc1. Es el único dato de hardware confirmado en la información proporcionada.
- El repositorio ocupa 60,4 GB (33 shards safetensors en FP8 más adaptadores BF16). El tamaño de pesos concreto no se detalla en la información proporcionada, por lo que no se puede estimar con precisión la VRAM mínima para cargar el checkpoint completo.
- Opciones de despliegue: vLLM (librería declarada `vllm`). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- El mecanismo SCLR requiere snapshots de `conv_state` y `ssm_state` y ejecución en grafo CUDA por bloques (Stem y Coda en piecewise CUDA graph), lo que implica dependencias específicas de runtime no detalladas.
- Latencia y throughput: el autor reporta wall-clock medio por tarea de 169,16 s en modo adaptativo frente a 302,29 s del base en `xhigh` (factor 1,787x). No se reportan tokens por segundo ni latencia por token.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión macro 5 pilares | Tokens think medios | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ALL-Qwen4-35B-A3B-FP8 (adaptive) | 35B totales / 3B activos (según nombre) | no disponible | 41,60% | 4.399,7 | Apache 2.0 | Hugging Face (repo zerolith-inc) |
| Qwen4-35B-A3B-FP8 (`xhigh`) | 35B totales / 3B activos (según nombre) | no disponible | 39,04% | 12.202,5 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-FP8 (`low`) | 35B totales / 3B activos (según nombre) | no disponible | 41,18% | 8.443,2 | Apache 2.0 | Hugging Face (Qwen) |
| Swift-Qwen4-35B-A3B-FP8 (`xhigh`) | no disponible | no disponible | 40,10% | 10.098,5 | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del modelo y está marcado como no verificado en la información proporcionada; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La longitud de contexto no está disponible, lo que impide planificar despliegues con ventanas largas sin verificar el modelo base.
- Solo se declaran tres idiomas (inglés, japonés y chino); no hay soporte declarado para castellano ni otros idiomas.
- El modelo depende de un runtime específico (vLLM con soporte para SCLR, HDH y grafo CUDA por bloques); no se garantiza compatibilidad con otros motores de inferencia.
- El mecanismo de recurrencia latente introduce estado mutable (`conv_state`, `ssm_state`) y snapshots por token, con riesgo de corrupción de estado si se implementa fuera del runtime previsto.
- En tau2-Bench el modo adaptativo rinde peor que el base en `xhigh` (58,33% frente a 63,33%) salvo con enrutado por niveles (61,67%), lo que indica que el halting adaptativo puede penalizar tareas de tool calling multi-turno si no se configura el nivel adecuado.
- En LiveCodeBench v6 el modo adaptativo (54,67%) queda por debajo de Swift-Qwen4 (`xhigh`, 56,00%) y de Qwen4 `low` (50,67% es inferior, pero el base `xhigh` queda en 46,67%).
- En ArXivMath-1126 todos los modelos puntúan muy bajo (0-4%), lo que sugiere una limitación clara en matemáticas de nivel de investigación.
- Riesgo de alucinación en tareas de razonamiento científico de frontera: HLE Diamond se queda en 11,11% incluso en el mejor modo.
- Uso comercial permitido por licencia Apache 2.0, pero el modelo base es un fine-tune de Qwen/Qwen4-35B-A3B-FP8 y conviene verificar las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- No se detallan datos de entrenamiento (tokens, composición, RLHF/DPO), lo que limita la evaluación de sesgos y de la procedencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerolith-inc/ALL-Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
