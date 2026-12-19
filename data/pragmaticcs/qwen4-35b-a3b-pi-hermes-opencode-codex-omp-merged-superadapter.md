# pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter

## Resumen

`pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter` es un adaptador LoRA fusionado (super-adapter) para el modelo base `Qwen/Qwen4-35B-A3B`. Lo publica el usuario de Hugging Face `pragmaticcs` y combina en un unico checkpoint los cinco adaptadores especializados en harness de codigo del proyecto `harness-hub`: Pi, Hermes, Codex, OpenCode y OMP. El objetivo declarado es disponer de un solo adaptador que rinda de forma consistente en los cinco entornos de agente sin intercambiar checkpoints entre herramientas.

El adaptador no modifica el modelo completo: actua exclusivamente sobre las 40 matrices de proyeccion de atencion completa (QSA) de las 10 capas de atencion completa de Qwen4-35B-A3B (`layers.{3,7,11,15,19,23,27,31,35,39}.self_attn.{q_proj,k_proj,v_proj,o_proj}`), dejando intactos los expertos MoE, las capas de atencion lineal Gated DeltaNet (GDN) y la torre de vision. El repositorio ocupa 0,4 GB e incluye variantes exportadas en rango 32, 64, 96, 128 y 160, todas en `float32` con `lora_alpha = r`.

Su relevancia es practica: permite desplegar un unico adaptador compatible con vLLM y PEFT sobre un modelo MoE de 35B parametros totales y 3B activos, orientado a cargas de trabajo agenticas y de programacion, con licencia Apache 2.0 y sin necesidad de reentrenar por cada harness.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) fusionado sobre Qwen4-35B-A3B: transformer hibrido con atencion completa (QSA) + atencion lineal Gated DeltaNet (GDN) y capa MoE |
| Parametros totales | 35B en el modelo base; el adaptador exportado oscila entre ~26,3 MiB (r32) y ~131,3 MiB (r160) en float32 |
| Parametros activos | 3B (modelo base MoE, segun el identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card del adaptador (depende del modelo base Qwen4-35B-A3B) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; subcarpetas `r32/`, `r64/`, `r96/`, `r128/`, `r160/`) |

## Arquitectura y entrenamiento

El adaptador se construye fusionando cinco LoRA de rango 32 (`alpha = 64`, escalado 2,0) entrenados por `harness-hub` sobre el mismo conjunto de 40 matrices de proyeccion de atencion completa de Qwen4-35B-A3B. Las formas objetivo son `q_proj` `[8192, 2048]` (16 cabezas de query mas compuerta de salida, `attn_output_gate = true`), `k_proj` y `v_proj` `[512, 2048]` (cuello GQA 8:1, 2 cabezas KV, `head_dim = 256`) y `o_proj` `[2048, 4096]`.

La fusion sigue un procedimiento de proyeccion en espacio nucleo sin perdida (Panariello et al., NeurIPS 2025): primero se escala simetricamente cada factor LoRA con `sqrt(alpha/r)` para reconstruir el delta completo, despues se concatenan los factores B y A de los cinco adaptadores y se calculan SVD finas en `float64` (reteniendo valores singulares por encima de `1e-12 * sigma_max`) para obtener bases ortonormales compartidas `Q_B` y `Q_A`. El resultado son matrices nucleo `M_t` de hasta `160 x 160` que reconstruyen exactamente cada delta `Delta W_t = Q_B M_t Q_A^T`. La combinacion de los cinco adaptadores tiene rango maximo `5 x 32 = 160`, de ahi las variantes exportadas de r32 a r160. Las variantes r32 a r128 aplican compresion via CtM (`r x r`) mas el metodo `SWUDI-A`; la r160 usa el espacio nucleo completo sin compresion de cuello de botella. Cuando `SWUDI-A` reduce el rango efectivo por debajo de `r`, los factores se rellenan con ceros hasta las formas exactas `[d_out, r]` y `[r, d_in]` para mantener compatibilidad en tiempo de ejecucion. Todos los checkpoints usan `lora_alpha = r` (escalado 1,0), `use_rslora = false`, `use_dora = false`, `fan_in_fan_out = false` y `lora_dropout = 0.0`.

## Capacidades

- Generacion de texto orientada a tareas de programacion y flujos agenticos, heredada del modelo base y reforzada por los cinco adaptadores de harness.
- Soporte de multiples harness de agentes de codigo en un unico adaptador: Pi, Hermes Agent, Codex CLI, OpenCode y omp.
- Compatibilidad con vLLM y PEFT, lo que permite cargar el adaptador sobre el modelo base sin reempaquetar pesos.
- Capacidades del modelo base Qwen4-35B-A3B (razonamiento, codigo, matematicas, tool calling, vision): no detalladas en la model card del adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de programacion en CLI: el adaptador esta entrenado especificamente sobre los formatos de prompt y herramientas de Codex CLI, OpenCode, Pi, Hermes y omp, por lo que puede usarse como cerebro de un agente de edicion de codigo en terminal sin cambiar de checkpoint segun la herramienta.
- Pipelines de CI/CD con agentes autonomos: al soportar los cinco harness en un solo adaptador, un mismo despliegue en vLLM puede atender tareas de revision de codigo, generacion de parches y ejecucion de tests lanzadas desde distintos entornos de integracion.
- Asistentes de codigo multi-herramienta en equipos: un unico endpoint sirve a desarrolladores que usan Codex, OpenCode u omp de forma indistinta, simplificando el mantenimiento y la version del modelo.
- Evaluacion comparativa de harness: al fusionar los cinco adaptadores en un mismo checkpoint, permite medir el rendimiento de un modelo comun frente a distintos formatos de agente sin sesgo por diferencias de pesos.
- Despliegue con huella reducida: las variantes r32 (~26,3 MiB) y r64 (~52,5 MiB) permiten servir el adaptador con `--max-lora-rank 32` o 64 en vLLM con un coste de memoria adicional minimo sobre el modelo base.
- Investigacion sobre fusion de LoRA: las variantes r32 a r160 documentan el compromiso entre compresion de rango y retencion de informacion, utiles para estudiar tecnicas de merge como CtM y SWUDI-A.
- Prototipado de agentes con vision: el adaptador no toca la torre de vision del modelo base, por lo que puede combinarse con las capacidades visuales de Qwen4-35B-A3B en tareas de agente que requieran interpretar capturas o diagramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base Qwen4-35B-A3B (35B parametros totales, 3B activos) y de la cuantizacion elegida. El adaptador anade entre ~26,3 MiB (r32) y ~131,3 MiB (r160) en float32 sobre el modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada; al ser un modelo MoE de 35B totales y 3B activos, el requisito dependera del despliegue del base.
- Compatibilidad con GPU de consumo: no disponible; debe evaluarse segun el modelo base y la cuantizacion.
- Opciones de despliegue: vLLM (etiqueta `vllm` en el repo) y PEFT (libreria declarada `peft`), con subcarpetas de rango seleccionables y compatibilidad con `--max-lora-rank` de vLLM para r32.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter | Adaptador LoRA sobre 35B totales / 3B activos | no disponible | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| harness-hub/Qwen3.8-27B-super-adapter | Adaptador LoRA sobre Qwen3.8 27B | no disponible | no disponible | no disponible | Hugging Face (inspiracion declarada del proyecto) |
| harness-hub/Qwen4-35B-A3B-{pi,hermes,codex,opencode,omp}-adapted-xhigh-preview | Adaptadores LoRA individuales, rango 32, alpha 64 | no disponible | no disponible | no disponible | Hugging Face (adaptadores fuente) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El adaptador solo modifica 40 matrices de atencion completa en 10 capas; no altera los expertos MoE, las capas GDN ni la torre de vision, por lo que su efecto se limita a esas proyecciones.
- El repo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia publica de validacion independiente.
- La model card no documenta benchmarks, idiomas soportados, contexto ni cuantizaciones; cualquier afirmacion de rendimiento debe validarse con evaluaciones propias.
- La fusion asume pesos de merge uniformes (1,0 para cada uno de los cinco adaptadores); no se documenta el efecto de desequilibrios entre harness.
- Las variantes r32 a r128 aplican compresion de rango (CtM + SWUDI-A), lo que puede descartar informacion de los adaptadores fuente; solo r160 retiene el espacio nucleo completo.
- La licencia Apache 2.0 cubre el adaptador, pero las condiciones del modelo base Qwen4-35B-A3B y de los adaptadores fuente deben verificarse por separado antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; heredados del modelo base y de los datos de entrenamiento de los adaptadores fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de adaptadores fuente: https://huggingface.co/collections/harness-hub/qwen4-35b-a3b-harness-adapters-6b16b6b92b3f8d00f457135a
- Adaptador Pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Adaptador Codex: https://huggingface.co/harness-hub/Qwen4-35B-A3B-codex-adapted-xhigh-preview
- Adaptador OpenCode: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Adaptador OMP: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-xhigh-preview
- Super-adapter de inspiracion (Qwen3.8 27B): https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Referencias arXiv citadas en los tags: arXiv:2106.09685 (LoRA), arXiv:2509.17786, arXiv:2503.08099, arXiv:2606.07289, arXiv:2606.03723, arXiv:2412.00081, arXiv:2502.04959
