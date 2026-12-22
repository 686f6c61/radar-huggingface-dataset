# pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF

## Resumen

`pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF` es una distribución en formato GGUF de un adaptador LoRA fusionado (super-adapter) para el modelo base `Qwen/Qwen4-35B-A3B`. El autor, `pragmaticcs`, combina en un único adaptador los cinco LoRA especializados por harness de la colección `harness-hub`: Pi, Hermes, Codex, OpenCode y OMP. El objetivo declarado es disponer de un solo checkpoint que funcione de forma consistente en los cinco entornos de agente sin tener que intercambiar adaptadores según la herramienta.

El adaptador actúa exclusivamente sobre las 40 matrices de proyección de atención completa (QSA) repartidas en 10 capas (`layers.{3, 7, 11, 15, 19, 23, 27, 31, 35, 39}.self_attn.{q_proj, k_proj, v_proj, o_proj}`), dejando intactos los expertos MoE, las capas de atención lineal Gated DeltaNet (GDN) y la torre de visión del modelo base. Se recomienda su uso con esfuerzo de razonamiento `xhigh`. El repositorio ocupa 0,8 GB y acumula 1405 descargas y 1 like en el momento de la consulta.

La relevancia de esta ficha radica en que documenta una técnica concreta de fusión de adaptadores LoRA multi-harness (proyección en espacio núcleo sin pérdida más denoising `SWUDI-A`) aplicada a un modelo Qwen4 MoE con atención híbrida, un patrón cada vez más habitual para especializar modelos de código en flujos agénticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA fusionado sobre `Qwen/Qwen4-35B-A3B` (transformer MoE con atención híbrida: capas QSA de atención completa y capas GDN de atención lineal) |
| Parámetros totales | No disponible para el adaptador (el modelo base se denomina 35B-A3B; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | No disponible (el nombre del base sugiere ~3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (variantes de cuantización concretas no especificadas en la información disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio con `library_name: gguf`); los adaptadores fuente se exportan en `float32` con `lora_alpha = r` |

Variantes de rango disponibles en el adaptador (subcarpetas `r32/` a `r160/`):

| Subcarpeta | Rango (`r`) | `lora_alpha` | Tamaño aprox. (`float32`) | Ruta de fusión | Uso recomendado |
|---|---|---|---|---|---|
| `r32/` | 32 | 32 | ~26,3 MiB | CtM (`32 × 32`) + `SWUDI-A` | Coincide con `--max-lora-rank 32` por defecto |
| `r64/` | 64 | 64 | ~52,5 MiB | CtM (`64 × 64`) + `SWUDI-A` | Equilibrio entre huella y capacidad |
| `r96/` | 96 | 96 | ~78,8 MiB | CtM (`96 × 96`) + `SWUDI-A` | Alta capacidad |
| `r128/` | 128 | 128 | ~105,0 MiB | CtM (`128 × 128`) + `SWUDI-A` | Retención de subespacio casi sin pérdida |
| `r160/` | 160 | 160 | ~131,3 MiB | Espacio núcleo completo + `SWUDI-A` | Fusión a rango completo sin compresión de cuello de botella |

## Arquitectura y entrenamiento

El adaptador se construye fusionando cinco LoRA de rango 32 (`alpha = 64`, escalado `α/r = 2.0`, peso de fusión `w = 1.0` cada uno) procedentes de la colección `harness-hub` para `Qwen/Qwen4-35B-A3B`. Todos ellos apuntan a las mismas 40 matrices de proyección de atención completa, con formas objetivo `q_proj` `[8192, 2048]` (Q más puerta de salida), `k_proj` `[512, 2048]` y `v_proj` `[512, 2048]` (cuello de botella GQA 8:1), y `o_proj` `[2048, 4096]`, con 16 cabezas de consulta, 2 cabezas KV y `head_dim = 256`.

El algoritmo de fusión opera en `float64` y consta de dos fases principales: primero, un escalado simétrico de factores que pliega `s_t = α_t / r_t` en las matrices `B_t` y `A_t` para reconstruir directamente `ΔW_t = B̂_t Â_t`; después, una proyección en espacio núcleo sin pérdida (siguiendo a Panariello et al., NeurIPS 2025) que concatena los factores escalados y calcula SVD delgadas reteniendo valores singulares estrictamente por encima de `1e-12 × σ_max`, obteniendo bases ortonormales compartidas `Q_B` y `Q_A`. Como cada adaptador fuente tiene rango 32, el subespacio combinado sin pérdida tiene rango máximo `5 × 32 = 160`, lo que motiva las variantes `r32` a `r160`. La variante `r160` emplea el espacio núcleo completo sin compresión; el resto usa compresión CtM (`r × r`) más denoising `SWUDI-A`. Cuando `SWUDI-A` reduce el rango efectivo por debajo de `r`, los factores exportados se rellenan con ceros hasta las formas exactas `[d_out, r]` y `[r, d_in]` para compatibilidad en tiempo de ejecución. Todos los checkpoints se exportan con `lora_alpha = r` (escalado 1.0), `use_rslora = false`, `use_dora = false`, `fan_in_fan_out = false` y `lora_dropout = 0.0`.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en los adaptadores fuente.

## Capacidades

- Generación de texto orientada a tareas de código y flujos agénticos, heredada del modelo base `Qwen/Qwen4-35B-A3B`.
- Especialización multi-harness: un único adaptador cubre los entornos Pi, Hermes Agent, Codex CLI, OpenCode y omp.
- Compatibilidad con razonamiento de esfuerzo `xhigh`, según la recomendación del autor.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque es esperable en un adaptador orientado a harness de agentes.
- Soporte de agentes y razonamiento multi-paso: implícito en el propósito del adaptador (harnesses de código agénticos), no documentado con detalle.
- Capacidades multilingües: no disponible.
- Capacidades de visión: la torre de visión del modelo base queda intacta por el adaptador, pero no se documenta si el checkpoint GGUF resultante conserva la modalidad visual.
- Capacidades de audio: no disponible.

## Casos de uso

- Automatización de tareas de código en Codex CLI: el adaptador está entrenado específicamente para el harness de Codex, por lo que puede usarse como modelo por defecto en flujos de edición de repositorio y ejecución de comandos con un solo checkpoint.
- Agentes de terminal con OpenCode: al incluir el LoRA de OpenCode fusionado, el modelo mantiene el formato de interacción esperado por ese harness sin necesidad de recargar adaptadores.
- Asistentes de programación en el ecosistema Hermes Agent: el adaptador de Hermes permite integrar el modelo en pipelines de agente con llamadas a herramientas y razonamiento multi-paso.
- Orquestación con omp: útil en entornos que requieren un modelo único para varios harness simultáneos, reduciendo la complejidad de gestión de checkpoints.
- Despliegue local con llama.cpp: al distribuirse en GGUF, el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo mediante llama.cpp u Ollama, siempre que el tamaño real del modelo base lo permita.
- Evaluación comparativa de fusión de LoRA: el repositorio sirve como referencia reproducible para estudiar el efecto de CtM y `SWUDI-A` sobre el rendimiento en tareas de código frente a los adaptadores individuales.
- Servido en producción con vLLM o TGI: si se dispone de los pesos del modelo base en formato safetensors y del adaptador en `float32`, puede integrarse en servidores de inferencia con soporte LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio GGUF ocupa 0,8 GB, pero el tamaño real del modelo base `Qwen/Qwen4-35B-A3B` no está verificado y no debe inferirse del recuento de parámetros del repo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño real del modelo base y de la cuantización GGUF elegida.
- Opciones de despliegue: llama.cpp (etiqueta `llamacpp` en el repo), Ollama y otros runners compatibles con GGUF; para servido con adaptadores LoRA en `float32`, vLLM o TGI si el modelo base está disponible en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF` | No disponible (base 35B-A3B) | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| `harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview` | Adaptador LoRA r32 sobre el mismo base | No disponible | No disponible | No disponible | Hugging Face |
| `harness-hub/Qwen4-35B-A3B-codex-adapted-xhigh-preview` | Adaptador LoRA r32 sobre el mismo base | No disponible | No disponible | No disponible | Hugging Face |
| `harness-hub/Qwen3.8-27B-super-adapter` | Adaptador super-adapter para Qwen3.8 27B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa directa con los adaptadores individuales de `harness-hub` es la más relevante: el super-adapter sustituye cinco checkpoints por uno solo, a costa de una fusión que puede introducir interferencias entre especializaciones. No hay datos públicos de rendimiento que permitan cuantificar esa diferencia.

## Limitaciones y advertencias

- El adaptador solo modifica las 40 matrices de proyección de atención completa; no altera los expertos MoE, las capas GDN ni la torre de visión, por lo que su efecto se limita al comportamiento de atención en las capas indicadas.
- La fusión de cinco LoRA con pesos iguales (`w = 1.0`) puede producir interferencias entre especializaciones de harness; no se han publicado evaluaciones que confirmen que el rendimiento en cada harness iguale al del adaptador individual.
- El autor recomienda explícitamente usar esfuerzo de razonamiento `xhigh`; con otros niveles de esfuerzo el comportamiento puede degradarse.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinación específico del adaptador.
- La licencia Apache 2.0 del repositorio no necesariamente cubre los adaptadores fuente de `harness-hub`, cuya licencia no está disponible en la información proporcionada; conviene verificarla antes de uso comercial.
- El recuento de parámetros del repo no está verificado y no debe usarse para estimar VRAM ni tamaño de pesos.
- No se especifican las cuantizaciones GGUF concretas incluidas en el repositorio (Q4_K_M, Q8_0, etc.), lo que dificulta planificar el despliegue.
- El repositorio tiene muy poca tracción (1 like, 1405 descargas) y fue creado y actualizado en diciembre de 2026; no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF
- Repositorio del adaptador fuente (no GGUF): https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección `harness-hub` de adaptadores Qwen4-35B-A3B: https://huggingface.co/collections/harness-hub/qwen4-35b-a3b-harness-adapters-6b16b6b92b3f8d00f457135a
- Adaptador Pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Adaptador Codex: https://huggingface.co/harness-hub/Qwen4-35B-A3B-codex-adapted-xhigh-preview
- Adaptador OpenCode: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Adaptador OMP: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-xhigh-preview
- Inspiración del super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Referencias arXiv citadas en los tags: arXiv:2106.09685, arXiv:2509.17786, arXiv:2503.08099, arXiv:2606.07289, arXiv:2606.03723, arXiv:2412.00081, arXiv:2502.04959
