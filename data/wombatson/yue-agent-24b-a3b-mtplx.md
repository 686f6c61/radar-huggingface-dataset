# Wombatson/yue-agent-24b-a3b-MTPLX

## Resumen

yue-agent-24b-a3b-MTPLX es un modelo derivado de Qwen/Qwen4-35B-A3B, desarrollado por Wombatson, especializado en tareas de agente en cantonés, chino y inglés. Se ha obtenido mediante poda REAP (de 160 expertos) y destilación LoRA sobre el modelo base, y se distribuye empaquetado para Apple Silicon con el motor de inferencia MTPLX. El objetivo es ofrecer un agente conversacional y de tool calling con buen rendimiento en cantonés (yue) y chino tradicional, algo poco común en modelos abiertos de este tamaño.

La arquitectura subyacente es un transformer MoE híbrido (`Qwen4MoeForConditionalGeneration`) con 40 capas, atención lineal/QSA y una tabla PLE de n-gramas. El empaquetado incluye decodificación especulativa mediante dos mecanismos: una cabeza MTP integrada (`blk.40`) y un borrador paralelo DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`). El modelo está cuantizado en 4 y 8 bits con kernels Hadamard `lut4_lm`, y se presenta como un pack de ~26 GiB de descarga con ~13,7 GiB de pesos residentes en memoria, pensado para Macs de 24 GB o más.

Su relevancia actual radica en cubrir el nicho de agentes multilingües con cantonés nativo en hardware de consumo Apple, combinando cuantización agresiva, decodificación especulativa y un conjunto de datos de ajuste orientado a function calling y razonamiento agéntico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE híbrido con atención lineal/QSA y tabla PLE de n-gramas), 40 capas |
| Parametros totales | 24B (según nombre del repo; recuento de parámetros sin verificar por el autor) |
| Parametros activos | 3B (según nombre del repo; sin verificar) |
| Longitud de contexto | No disponible en la model card; los ejemplos de uso emplean `--context-window 4096` |
| Tipos de cuantizacion | 4-bit/group 32 Hadamard Lloyd-Max (`lut4_lm` H32_in) para expertos MoE enrutados; 8-bit/group 64 affine para proyecciones sensibles; BF16 para hyper-connection/PLE y normas; tabla PLE en 4-bit/group 32 |
| Idiomas soportados | yue (cantonés), zh (chino), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `mtplx`); incluye `mtp.safetensors` y `ngram-table.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 160 expertos y 8 expertos activos por token, 40 capas y atención híbrida lineal/QSA, más una tabla PLE de n-gramas. Sobre esa base se aplica poda REAP para reducir el número de expertos y una destilación LoRA orientada a cantonés e inglés agéntico. La cuantización se realiza con el perfil `qwen4-optimized-speed` de MTPLX 3.1.0, con kernels Hadamard `lut4_lm` para los expertos enrutados y cuantización affine de 8 bits para las proyecciones sensibles (atención QSA, expertos compartidos, embeddings, LM head). La tabla PLE de n-gramas (11,9 GiB) se almacena en 4 bits y se transmite desde SSD con 0 GiB de RAM fijada.

El ajuste se realizó sobre una mezcla amplia de datasets: function calling (hermes-function-calling-v1), razonamiento agéntico y web search (Edge-Agent-Reasoning-WebSearch-260K, WebWorldData, Nemotron-Agentic-v1), matemáticas (Nemotron-Math-Proofs-v3-SFT), trayectorias agénticas de Qwen4-Max, corpus de terminal (Nemotron-Terminal-Corpus), y datos específicos de cantonés y chino tradicional (yue-alpaca-chat, TaiwanChat, tw-instruct-500k). No se detallan el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación técnica principal es el empaquetado para Apple Silicon con decodificación especulativa dual: una cabeza MTP integrada (`blk.40`, sidecar de 373 MiB en 4/8 bits mixto) y un borrador paralelo DFlash2 (`block_drafter/`, 754 MiB en BF16). El pack omite la torre de visión para mantenerse por debajo del límite de 24 GB de memoria Metal de MTPLX, quedando en ~13,7 GiB de pesos residentes.

## Capacidades

- Generación de texto en cantonés, chino tradicional y inglés, con especial atención al code-switching cantonés-inglés.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) heredado de los datasets de destilación de razonamiento.
- Tool calling y function calling, entrenado explícitamente con hermes-function-calling-v1 y trayectorias agénticas.
- Agentes con búsqueda web y uso de terminal, gracias a los corpus Nemotron-Agentic y Nemotron-Terminal.
- Generación de código y JSON estructurado, con buen rendimiento medido en prompts de Python y JSON agéntico.
- Matemáticas y demostraciones, a partir de Nemotron-Math-Proofs-v3-SFT.
- Decodificación especulativa integrada (MTP y DFlash2) para acelerar la inferencia en Apple Silicon.
- Sin capacidades de visión (la torre de visión se omite en este empaquetado).

## Casos de uso

- Atención al cliente en cantonés: el modelo puede gestionar conversaciones multi-turno en cantonés y chino tradicional con contexto de hasta 4096 tokens en los ejemplos de despliegue, usando el modo autoregresivo puro para prosa cantonesa donde la decodificación especulativa pierde aceptación.
- Agentes de tool calling en inglés: con DFlash2 `M=4` alcanza ~69,7 tok/s en prompts de JSON agéntico, lo que lo hace adecuado para pipelines de function calling en producción sobre Macs de 24 GB.
- Asistentes de código en macOS: la combinación de cuantización 4-bit y decodificación especulativa permite generar código Python a ~67 tok/s en un Mac mini M6 de 24 GB, suficiente para autocompletado y refactorización local.
- Soporte técnico bilingüe cantonés-inglés: el code-switching es un caso explícito de entrenamiento; el modelo mantiene ~49 tok/s en prompts mixtos, útil para soporte de HK con terminología técnica en inglés.
- Automatización de terminal y tareas agénticas: entrenado con Nemotron-Terminal-Corpus y Nemotron-Agentic-v1, puede ejecutar trayectorias de varios pasos con llamadas a herramientas en entornos de línea de comandos.
- Razonamiento matemático con trazas: los datasets de proof y reasoning distill permiten usarlo para explicar demostraciones paso a paso en inglés o chino, con modo de pensamiento activado.
- Despliegue local privado en Apple Silicon: al caber en 24 GB de memoria unificada y transmitir la tabla PLE desde SSD, es viable para entornos con requisitos de privacidad que no pueden usar API en la nube.

## Benchmarks y rendimiento

Los únicos benchmarks publicados en la model card son de velocidad de decodificación en un Apple M6 Mac mini con 24 GB de memoria unificada, en modo lossless y con `--ngram-table ssd`:

| Prompt | Baseline (AR) | MTP integrado (`blk.40`) | DFlash2 (auto `[4,8]`) | DFlash2 (static `M=4`) |
|---|---:|---:|---:|---:|
| Cantonés / chino tradicional de HK | 38,98 tok/s | 32,03 tok/s (AL 1,29) | 30,02 tok/s (AL 1,24) | 32,03 tok/s (AL 1,26) |
| JSON agéntico en inglés | 38,61 tok/s | 60,06 tok/s (AL 2,52) | 69,72 tok/s (AL 2,75) | 69,74 tok/s (1,81x) |
| Programación en Python | 38,35 tok/s | 54,12 tok/s (AL 2,21) | 65,91 tok/s (AL 2,56) | 67,04 tok/s (1,75x) |
| Code-switching cantonés + inglés | 38,33 tok/s | 42,24 tok/s (AL 1,71) | 48,88 tok/s (AL 1,89) | 49,03 tok/s (1,28x) |
| Media de decodificación | 38,57 tok/s | 47,11 tok/s (1,22x) | 53,63 tok/s (1,39x) | 54,46 tok/s (1,41x) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 24 GB o más en Apple Silicon; los pesos residentes ocupan ~13,7 GiB y la tabla PLE se transmite desde SSD con 0 GiB de RAM fijada.
- Descarga total: ~26 GiB (tamaño del repo: 28,3 GB).
- GPU recomendadas: Apple Silicon con 24 GB o más de memoria unificada (el benchmark usa un Apple M6 Mac mini). No hay datos para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Macs de 24 GB; no está pensado para GPUs NVIDIA de consumo porque depende de kernels MTPLX/Hadamard para Metal.
- Opciones de despliegue: exclusivamente `mtplx serve` (no es compatible con `mlx-lm` standalone ni con Unsloth Desktop; para esos entornos existe el repo hermano `yue-agent-22b-a3b-MLX-4bit`). Modos: `--speculation block-drafter`, `--speculation mtp` o `--speculation off --no-mtp`.
- Latencia y throughput: media de decodificación de 38,57 tok/s en autoregresivo y hasta 54,46 tok/s con DFlash2 `M=4` en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yue-agent-24b-a3b-MTPLX | 24B (3B activos, sin verificar) | No disponible (ejemplos a 4096) | ~54 tok/s medio en M6 24 GB (solo velocidad) | Apache-2.0 | Hugging Face, requiere MTPLX |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | No disponible en esta ficha | Apache-2.0 (según repo derivado) | Hugging Face |
| yue-agent-22b-a3b-MLX-4bit (hermano) | 22B (3B activos, sin verificar) | No disponible | No disponible | Apache-2.0 | Hugging Face, compatible con mlx-lm/Unsloth |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador especulativo | No aplica | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- El recuento de parámetros (24B totales, 3B activos) no está verificado por el autor; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La decodificación especulativa con DFlash2 reduce el rendimiento en cantonés puro (30-32 tok/s frente a 38,98 tok/s en autoregresivo); para prosa cantonesa conviene desactivarla.
- En Macs de 24 GB, `--speculation auto` no activa DFlash2 (se reserva para 36 GB o más); hay que pasar `--speculation block-drafter` explícitamente.
- El pack no es compatible con `mlx-lm` standalone ni con Unsloth Desktop; requiere MTPLX.
- No incluye torre de visión; es un modelo solo de texto.
- El contexto de despliegue recomendado en los ejemplos es de 4096 tokens; no se documenta una longitud de contexto nativa mayor.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad publicados.
- Sesgos conocidos no documentados en la model card.
- La licencia Apache-2.0 permite uso comercial, pero los datasets de ajuste tienen sus propias licencias que conviene revisar antes de producción.
- El modelo está orientado a cantonés, chino y inglés; el rendimiento en otros idiomas no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Wombatson/yue-agent-24b-a3b-MTPLX
- Motor de inferencia MTPLX: https://github.com/youssofal/mtplx
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo hermano para mlx-lm/Unsloth: `yue-agent-22b-a3b-MLX-4bit` (referenciado en la model card, sin URL directa disponible)
