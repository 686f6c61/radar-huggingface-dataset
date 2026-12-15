# zerolith-semantics/ALL-Qwen4-35B-A3B-FP8

## Resumen

`ALL-Qwen4-35B-A3B-FP8` es un ajuste fino del modelo `Qwen/Qwen4-35B-A3B-FP8` desarrollado por `zerolith-semantics`. Su aportación principal es la incorporación de recurrencia latente adaptativa por token: en lugar de razonar únicamente emitiendo cadenas largas de etiquetas think, el modelo reutiliza sus 16 capas intermedias (`L12` a `L27`) hasta cuatro pasadas latentes sobre tokens inciertos, reduciendo la generación de tokens think en un 63,94%.

El modelo base es un transformer híbrido de tipo Sparse MoE con 40 capas, 4 flujos HyperConnections (`hidden_size = 2048`), 30 capas de Gated DeltaNet (atención lineal) y 10 capas de Sparse Attention (atención completa). El repositorio distribuye tanto el checkpoint FP8 fusionado (33 shards safetensors, 60,4 GB) como los adaptadores ligeros (`mdd_lora.safetensors` de 121,2 MB y `sclr_hdh.safetensors` de 48,7 MB).

Es relevante porque propone una alternativa al escalado del razonamiento basado en tokens de cadena de pensamiento: mediante halting adaptativo y recurrencia latente, obtiene mejor precisión macro (41,60% frente a 39,04% en modo `xhigh` del modelo base) con menos de la mitad de tokens think y un tiempo de tarea 1,787 veces menor en la suite de evaluación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Sparse MoE con 40 capas, 4-stream HyperConnections (`hidden_size = 2048`), 30 capas Gated DeltaNet (linear attention) y 10 capas Sparse Attention (full attention); partición en Stem (`L0`-`L11`), Adaptive Core (`L12`-`L27`) y Coda (`L28`-`L39`) |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (denominación A3B sugiere aproximadamente 3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 nativo (checkpoint fusionado en FP8); adaptadores en BF16; expertos MoE en FP8 nativo |
| Idiomas soportados | Inglés (`en`), japonés (`ja`), chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model-00001-of-00033.safetensors` a `model-00033-of-00033.safetensors`), más `mdd_lora.safetensors` y `sclr_hdh.safetensors`; librería `vllm` |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B-FP8` es un transformer híbrido que combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente `conv_state` y `ssm_state`) con 10 capas de Sparse Attention y 4 flujos HyperConnections. Sobre esa base, `ALL-Qwen4` particiona las 40 capas en tres bloques: un Stem (`L0`-`L11`) que se ejecuta una vez por token dentro de un grafo CUDA por piezas, un Adaptive Core (`L12`-`L27`, con 12 capas Gated DeltaNet y 4 Sparse Attention) que ejecuta entre 1 y 4 pasadas por token de decodificación (`K_max = 4`), y una Coda (`L28`-`L39`) que se ejecuta una vez tras el halting del Core.

La innovación técnica principal es la recurrencia latente con commit dividido (SCLR) y halting por hiperdivergencia (HDH). Antes de la primera pasada en tokens de decodificación, el runtime toma una instantánea de los buffers `conv_state` y `ssm_state` de las 12 capas lineales del Core (`L12, L13, L14, L16, L17, L18, L20, L21, L22, L24, L25, L26`). Tras la pasada `k`, la puerta `HyperDivergenceHaltingGate` puntúa la divergencia del flujo latente entre `m_k` y el ancla del Stem en el espacio de 4 flujos HyperConnection: los tokens con probabilidad de halting `lambda_k >= tau` confirman tras la primera pasada sin pasadas extra. Para los tokens con `lambda_1 < tau`, las pasadas 2 a `K_max` restauran los estados previos de Gated DeltaNet y calculan refinamientos contrafactuales sin duplicar escrituras en la caché KV de Sparse Attention; solo la pasada final aceptada confirma su actualización de estado. Cuatro módulos `SCLRCrossPassMixer` (en `L15, L19, L23, L27`, rango 256) mezclan estados latentes refinados entre pasadas, preservando identidad exacta `T = 1` cuando el halting ocurre tras la primera pasada.

El ajuste incorpora además MDD-LoRA (`mdd_lora.safetensors`, 121,2 MB): actualizaciones de rango 16 (`alpha = 32.0`) fusionadas en tensores BF16 `q_proj`, `v_proj`, `o_proj`, `in_proj_qkv` y `out_proj` de `L12` a `L39`, manteniendo los 256 expertos MoE enrutados por capa en FP8 nativo. El fichero `sclr_hdh.safetensors` (48,7 MB) contiene 34 tensores BF16 que parametrizan la entrada del workspace, los mixers entre pasadas y la puerta de halting. Se definen tres niveles de enrutamiento y presupuestos intrínsecos de convergencia de etiquetas think: razonamiento de un turno sin herramientas (`tau = 0.640`, presupuesto suave/duro de 6500/7200 tokens); harnesses de CLI y ejecución de código con 1-2 herramientas (`tau = 0.640`, bucle restringido a tramos think para mantener deterministas los argumentos JSON de llamadas a herramientas); y flujos agénticos con 3 o más herramientas (`ag_tau = 0.652` en turnos tempranos hasta 8192 tokens de prompt y `tau = 0.640` después, con presupuestos de 1250/1650 tokens en turnos tempranos con herramientas y 460/650 tras 5 turnos). No se han publicado datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con presupuestos de convergencia de etiquetas think adaptativos por escenario.
- Recurrencia latente adaptativa por token: hasta 4 pasadas latentes en las capas `L12`-`L27` sobre tokens inciertos, con halting temprano cuando la divergencia del flujo latente supera el umbral `tau`.
- Razonamiento matemático y de ciencia de frontera (evaluado en AIME 2026, ArXivMath-1126, GPQA Diamond y HLE Diamond).
- Generación y edición de código (evaluado en LiveCodeBench v6 y SWE-bench Pro).
- Soporte de tool calling y function calling, con enrutamiento restringido a tramos think en harnesses de CLI y ejecución de código para preservar la determinismo de los argumentos JSON.
- Soporte de agentes multi-turno y flujos con múltiples herramientas (evaluado en tau2-Bench y Terminal-Bench 4.1).
- Capacidades multilingües en inglés, japonés y chino.
- Ejecución optimizada en vLLM con grafos CUDA por piezas para Stem y Coda.

## Casos de uso

- Razonamiento matemático de alta dificultad: el modelo puede abordar problemas de competición tipo AIME 2026 (86,67% en la evaluación del autor) con presupuesto de 6500/7200 tokens think, usando la recurrencia latente para refinar tokens inciertos sin emitir cadenas de pensamiento tan largas como el modelo base.
- Agentes de edición de código en producción: con soporte de tool calling y SWE-bench Pro al 60,00%, puede integrarse en pipelines que resuelven issues de repositorio mediante llamadas estructuradas a herramientas, manteniendo deterministas los argumentos JSON gracias al bucle restringido a tramos think.
- Automatización de terminal y CLI: el modo de 1-2 herramientas con `tools_loop_only_in_think = true` es adecuado para harnesses de ejecución de comandos donde la salida estructurada debe ser reproducible.
- Flujos agénticos multi-herramienta: los presupuestos escalonados (1250/1650 tokens en turnos tempranos y 460/650 tras 5 turnos) permiten gestionar conversaciones largas con 3 o más herramientas sin agotar el presupuesto de razonamiento.
- Asistente de investigación científica: con GPQA Diamond al 85,56% y HLE Diamond al 11,11%, puede usarse como apoyo en preguntas de ciencia de frontera con razonamiento acotado.
- Despliegue de bajo coste en GPU Blackwell: el checkpoint FP8 nativo está pensado para servirse en una única NVIDIA RTX PRO 6000 Blackwell (96 GB VRAM) con vLLM, reduciendo el tiempo de tarea 1,787 veces frente al modo `xhigh` del modelo base en la suite del autor.
- Atención multilingüe en inglés, japonés y chino: puede atender consultas en los tres idiomas declarados, aunque no hay evaluación publicada por idioma.

## Benchmarks y rendimiento

Evaluaciones del autor en FP8 nativo sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB VRAM), con vLLM 0.35.0rc1, `max_tokens = 16384`, `temperature = 1.0`, `top_p = 0.95`, `top_k = 20` y 3 semillas por ítem.

### Suite de desarrollo de 5 pilares (8 benchmarks, 591 rollouts puntuados por modelo)

| Métrica | Qwen4-35B-A3B-FP8 (`xhigh`) | Qwen4-35B-A3B-FP8 (`low`) | Swift-Qwen4-35B-A3B-FP8 (`xhigh`) | ALL-Qwen4 (`T=1`, bucle off) | ALL-Qwen4 (`adaptive`) |
|---|---:|---:|---:|---:|---:|
| Precisión macro 5 pilares | 39,04% | 41,18% | 40,10% | 40,31% | **41,60%** |
| Media de tokens think | 12.202,5 | 8.443,2 | 10.098,5 | 4.457,0 | **4.399,7** (-63,94%) |
| Mediana de tokens think | 10.769,0 | 3.073,0 | 6.238,0 | 4.636,0 | **4.724,0** (-56,13%) |
| Capped dentro de think | 33,84% | 25,55% | 28,26% | 0,00% | **0,00%** |
| Tiempo medio de tarea (wall-clock) | 302,29 s | 238,66 s | 271,83 s | 166,91 s | **169,16 s** (1,787x) |
| Media de pasadas por token `E[T_t]` | 1,0000 | 1,0000 | 1,0000 | 1,0000 | **1,0003** |

### Desglose por benchmark (591 rollouts, media de 3 semillas)

| Benchmark | Pilar | Rollouts | Stock Qwen4 (`xhigh`) | Stock Qwen4 (`low`) | Swift-Qwen4 (`xhigh`) | ALL-Qwen4 (`T=1`) | ALL-Qwen4 (`adaptive`) |
|---|---|---:|---:|---:|---:|---:|---:|
| AIME 2026 | Math 2026 | 45 | 80,00% | 82,22% | 82,22% | 73,33% | **86,67%** |
| ArXivMath-1126 | Math 2026 | 75 | 0,00% | 0,00% | 0,00% | **4,00%** | 1,33% |
| GPQA Diamond | Frontier Science | 90 | 82,22% | 83,33% | 80,00% | 80,00% | **85,56%** |
| HLE Diamond | Frontier Science | 90 | 7,78% | 8,89% | 7,78% | 7,78% | **11,11%** |
| LiveCodeBench v6 | SWE & Code | 75 | 46,67% | 50,67% | **56,00%** | 54,67% | 54,67% |
| SWE-bench Pro | SWE & Code | 60 | 45,00% | **60,00%** | 58,33% | **60,00%** | **60,00%** |
| tau2-Bench | Multi-turn Tool | 60 | **63,33%** | **63,33%** | 58,33% | 61,67% | 58,33% (61,67% con enrutamiento por niveles) |
| Terminal-Bench 4.1 | Ter... (dato truncado en la información disponible) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: el autor ejecuta las evaluaciones en FP8 nativo sobre una única NVIDIA RTX PRO 6000 Blackwell Server Edition con 96 GB VRAM. El repositorio ocupa 60,4 GB en disco (33 shards safetensors), pero no se publica una estimación formal de VRAM de inferencia; no se infiere a partir del recuento de parámetros no verificado.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), confirmada por el autor. No se han publicado pruebas en A100, H100 u otras GPU.
- GPU de consumo: no disponible; no hay datos publicados sobre si cabe en GPUs de consumo (RTX 4090, etc.) ni en qué cuantizaciones.
- Opciones de despliegue: vLLM (librería declarada en el Hub y usada en las evaluaciones con la versión 0.35.0rc1). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo medio de tarea de 169,16 s en modo adaptive frente a 302,29 s del modelo base en modo `xhigh` sobre la suite de 591 rollouts; no se publican cifras de tokens por segundo ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión macro 5 pilares | Tokens think medios | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ALL-Qwen4-35B-A3B-FP8 (adaptive) | No disponible (denominación 35B-A3B) | No disponible | 41,60% | 4.399,7 | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-FP8 (`xhigh`) | No disponible (denominación 35B-A3B) | No disponible | 39,04% | 12.202,5 | Apache 2.0 (modelo base) | Hugging Face |
| Qwen4-35B-A3B-FP8 (`low`) | No disponible (denominación 35B-A3B) | No disponible | 41,18% | 8.443,2 | Apache 2.0 (modelo base) | Hugging Face |
| Swift-Qwen4-35B-A3B-FP8 (`xhigh`) | No disponible (denominación 35B-A3B) | No disponible | 40,10% | 10.098,5 | No disponible | Hugging Face |

## Limitaciones y advertencias

- El recuento de parámetros del Hub no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- El modelo solo declara soporte para inglés, japonés y chino; no hay evaluación publicada por idioma ni datos sobre otros idiomas.
- La evaluación se realizó únicamente en FP8 nativo sobre una RTX PRO 6000 Blackwell con vLLM 0.35.0rc1; el rendimiento en otras GPU, cuantizaciones o backends no está verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.
- Los benchmarks son autoinformados por el autor y no se han replicado externamente; en tau2-Bench el modo adaptive obtiene 58,33% frente al 63,33% del modelo base, por debajo del stock.
- La recurrencia latente introduce estado recurrente (`conv_state`, `ssm_state`) y lógica de commit dividido; el despliegue requiere el runtime compatible (vLLM con los módulos SCLR/HDH) y no es un checkpoint estándar intercambiable sin más.
- No se han publicado datos sobre sesgos, tasas de alucinación, número de tokens de entrenamiento ni composición del dataset.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base `Qwen/Qwen4-35B-A3B-FP8`.
- El benchmark Terminal-Bench 4.1 aparece truncado en la información disponible; no hay resultados completos para ese pilar.

## Enlaces

- [Hugging Face: zerolith-semantics/ALL-Qwen4-35B-A3B-FP8](https://huggingface.co/zerolith-semantics/ALL-Qwen4-35B-A3B-FP8)
- [Modelo base: Qwen/Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
