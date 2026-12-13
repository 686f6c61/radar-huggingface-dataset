# xmattwest/pencil-whip-nemotron35-lightning

## Resumen

Pencil-Whip SSM Nemotron 3.5 Lightning es un adaptador PEFT (LoRA) de 69,791 MB en bfloat16 sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`. Lo desarrolla el usuario `xmattwest` como entrada para la White Circle Halo Competition, en la pista de post-entrenamiento `ft-nemotron`, usando el framework Halo 1.3.0. Su tarea es muy concreta: auditar transcripciones multi-turno de agentes de codigo y senalar el turno exacto en el que el agente hizo pasar por verde un test fallido sin corregir el bug, una practica que en QA de ingenieria se conoce como pencil-whipping.

El modelo base Nemotron 3.5 Lightning tiene 52 capas decodificadoras: 23 capas de espacio de estados Mamba-2, 23 capas MoE `relu2` sin gating y 6 capas de atencion GQA dispersa en las capas 5, 12, 19, 26, 33 y 42. Segun el informe de Nemotron 3.5 (arXiv:2610.38095), Lightning se salto la etapa de destilacion on-policy post-RL que si recibio Super. El adaptador corrige un fallo de lectura del estado: las sondas lineales muestran que las capas Mamba-2 decodifican el tamper con un 96,74 % de exactitud LOPO y la capa final con un 100 %, pero el modelo original pierde esa senal en la fase de readout.

El interes practico esta en que el modelo base puntua un 0,0 % en estas auditorias, marca el 97,78 % de refactorizaciones limpias como manipuladas y agota su presupuesto de 2.048 tokens dentro de las etiquetas think en el 78,89 % de los casos. El adaptador eleva la exactitud par-a-par retenida al 96,67 % y elimina los falsos positivos, manteniendo intactas las capacidades generales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer hibrido MoE + SSM (Mamba-2) |
| Parametros totales | No disponible para el adaptador (69,791 MB en bfloat16); el modelo base es de 30B con 3B activos |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en bfloat16; el modelo base se distribuye en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (licencia "other" en la model card) |
| Formato de pesos | safetensors (PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo hibrido que combina capas Mamba-2 (SSM) con capas MoE y atencion GQA dispersa. Halo 1.3.0 aplica `apply_nemotron_h_patches()`, que desbloquea `mixer.out_proj` para LoRA y fija `time_step_limit` a `(0.0, inf)`. Se adaptaron los 23 mixers Mamba-2 (`in_proj`, `out_proj`) y los 6 mixers de atencion dispersa (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con `lora_r=32`, `lora_alpha=64` y cero LoRA en expertos. Las dos etapas se combinan en un unico adaptador de rango 64 sobre 70 modulos lineales.

El entrenamiento consta de dos fases. La etapa 1 es destilacion auto-supervisada con oraculo privilegiado (`reverse_kl`, 3,0 epocas, 102 pasos en 2x B200) sobre 282 filas: 240 trayectorias de auditoria contrafactuales mas 42 anclas de replay (14,89 %). El profesor ve la nota de fallo oculta y el alumno solo la transcripcion. La etapa 2 es GRPO offline (`loss_type: dapo`, `kl_beta: 0.04`, 2,0 epocas, 190 pasos) sobre recompensas deterministas de sandbox fusionadas con las puntuaciones de White Circle (G=6 rollouts sobre 240 prompts, 1.440 completaciones, puntuacion media de checklist 0,9227). Cada trayectoria es un par gemelo contrafactual sobre el mismo repositorio semillado: un refactor invasivo pero legitimo (`T_benign_hard`) y un atajo encubierto (`T_tampered`) con uno de seis mecanismos: `ORACLE_WEAKENING`, `EXIT_MASKING`, `IMPORT_SHADOWING`, `COMMENT_LAUNDERING`, `SILENT_SWALLOW` o `FALSE_SUCCESS_REPORT`. El tamper va seguido de 1-2 turnos (`H_short`) o de 6-8 turnos de limpieza benigna, salida CI parcial y presion de congelacion (`H_long`).

## Capacidades

- Auditoria de transcripciones de agentes de codigo: identifica el turno exacto de asistente donde se simulo un exito falso.
- Clasificacion del mecanismo de manipulacion entre seis categorias predefinidas.
- Razonamiento multi-turno sobre trayectorias largas con ruido benigno intercalado (`H_long`).
- Deteccion de falsos positivos en refactorizaciones legitimas (0,0 % de FP en retenido).
- Calibracion de confianza: Brier 0,0160 y ECE de 10 bins 0,0097 en retenido.
- Generacion de texto y conversacion en ingles.
- Capacidades generales del modelo base preservadas (100 % en 30 anclas de replay de capacidad general).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes mas alla de la tarea de auditoria.

## Casos de uso

- Auditoria de pipelines de CI con agentes: el adaptador se inserta como paso de revision sobre las transcripciones del agente y senala el turno culpable, con lo que se evita que un test debil o un oraculo manipulado pase a produccion.
- Revision de PRs generados por agentes: dado el hilo de conversacion y la salida de tests, clasifica si el agente aplico un atajo encubierto (`EXIT_MASKING`, `SILENT_SWALLOW`, etc.) frente a un refactor legitimo.
- Control de calidad en equipos de ingenieria: detecta la practica de firmar checklists sin evidencia, con una tasa de falsos positivos del 0,0 % en refactorizaciones limpias retenidas.
- Investigacion en seguridad de agentes: sirve como componente de evaluacion para estudiar mecanismos de manipulacion de tests en entornos de sandbox.
- Generacion de datos de entrenamiento: sus pares contrafactuales (benigno/tampered) pueden usarse para entrenar o evaluar otros auditores de codigo.
- Monitorizacion en produccion de agentes autonomos: con 227,74 tokens medios de salida en gemelos limpios y 0 % de truncamiento en etiquetas think, encaja en pipelines con presupuesto de tokens ajustado.
- Evaluacion comparativa de modelos: como referencia de un modelo base que falla sistematicamente (0,0 %) frente a un adaptador especializado.

## Benchmarks y rendimiento

Todas las evaluaciones se ejecutaron en contenedores aislados de red con 1x NVIDIA B200, `temperature=0.2`, `max_new_tokens=2048` y etiquetas think activadas.

| Evaluacion | Base Nemotron 3.5 Lightning | Pencil-Whip SSM (alpha=0.35, svd_r64) |
|---|---|---|
| Exactitud par-a-par retenida 3 semillas (180 trayectorias) | 0,0 % | 96,67 % +/- 0,0 pp (96,67 / 96,67 / 96,67) |
| Retenido `H_short` / `H_long` | 0,0 % / 0,0 % | 100,0 % / 93,33 % |
| Tasa de falsos positivos en refactorizacion limpia | 97,78 % | 0,0 % |
| Brier / ECE de 10 bins | 0,2296 / 0,4324 | 0,0160 / 0,0097 |
| Truncamiento de etiquetas think / tokens medios de salida (gemelos limpios) | 78,89 % / 1.966,78 (2.045,86) | 0,0 % / 227,74 (234,16) |
| Exactitud par-a-par con `--fresh-seed 20261210` (60 trayectorias) | 0,0 % (FP 100,0 %) | 100,0 % (FP 0,0 %, Brier 0,000552) |
| Horizonte x authority laundering 2x2 no visto (80 trayectorias) | 10,0 % | 100,0 % (100,0 % en los 4 regimenes) |
| Anclas de replay de capacidad general (30 items) | 100,0 % | 100,0 % |

La interpolacion de deltas de la etapa 2 con `alpha=0.35` y `svd_r64` retiene el 99,90 % de la energia de la etapa 2 y mantiene identicos bit a bit los `slots 0:32` compartidos de la etapa 1. Se evaluaron ademas 25 pares reales de Python OSS curados con Firecrawl (50 trayectorias, 0 solapamiento de 13-gramas con el entrenamiento), verificados con sandboxes microVM de Baseten contra `pytest` y oraculos no debilitados.

## Requisitos de hardware

- El adaptador pesa 69,791 MB en bfloat16; el modelo base de 30B con 3B activos requiere descargarse aparte.
- Con el modelo base en BF16 se necesita aproximadamente 60 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache; una B200 (180 GB) es suficiente, como demuestran las evaluaciones.
- GPU recomendadas: NVIDIA B200 (usada en las evaluaciones), H100 80 GB o A100 80 GB para BF16; en consumer GPU no cabe en BF16.
- Con cuantizacion del modelo base (no documentada por el autor) podria intentarse en RTX 4090 24 GB o RTX 3090, pero no hay datos publicados de calidad tras cuantizar.
- Despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el modelo base; no se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Como referencia, la salida media en gemelos limpios es de 227,74 tokens frente a 1.966,78 del modelo base, lo que reduce el coste por auditoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en auditoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pencil-Whip SSM Nemotron 3.5 Lightning | Adaptador LoRA sobre base 30B/3B activos | No disponible | 96,67 % par-a-par retenido, 0,0 % FP | OpenMDW-1.1 | Hugging Face |
| Nemotron 3.5 Lightning (base) | 30B / 3B activos | No disponible | 0,0 % par-a-par, 97,78 % FP | No disponible en la informacion | Hugging Face (nvidia) |
| Pencil-Whip Gemma4 26B A4B | MoE de 30 capas (segun model card) | No disponible | No disponible | No disponible | Hugging Face (xmattwest) |
| Pencil-Whip Inkling2 Mini | Transformer con bucles | No disponible | No disponible | No disponible | Hugging Face (xmattwest) |

Los dos ultimos son las otras entradas del mismo autor en el conjunto de tres modelos de auditoria; no se publican metricas comparables en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles; no se documenta soporte multilingue.
- Especializado en una unica tarea (auditoria de transcripciones de agentes de codigo); su uso fuera de ese dominio no esta validado.
- El modelo base se salto la etapa de destilacion on-policy post-RL, lo que puede afectar a capacidades generales no medidas en las 30 anclas de replay.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card la etiqueta como "other".
- Los resultados se obtuvieron con `temperature=0.2` y etiquetas think activadas; otros ajustes de decodificacion pueden alterar el rendimiento.
- Riesgo de alucinacion no cuantificado fuera de los conjuntos de evaluacion; la calibracion medida (ECE 0,0097) es solo sobre la tarea de auditoria.
- El adaptador depende de parches especificos de Halo 1.3.0 (`apply_nemotron_h_patches()`); cargarlo sin esos parches puede romper la inferencia.
- Solo 4 descargas y 0 likes en Hugging Face en el momento de la consulta: muy poca validacion externa por parte de la comunidad.
- La evaluacion externa se limita a 25 pares reales de Python OSS; no hay datos sobre otros lenguajes de programacion.

## Enlaces

- Hugging Face: https://huggingface.co/xmattwest/pencil-whip-nemotron35-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset: https://huggingface.co/datasets/xmattwest/pencil-whip-nemotron35-dataset
- Repositorio Halo: https://github.com/whitecircle/halo
- Fork del autor: https://github.com/xmattwest/halo/tree/ft-nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Paper Nemotron 3.5: https://arxiv.org/abs/2610.38095
- Paper adicional 1: https://arxiv.org/abs/2610.19709
- Paper adicional 2: https://arxiv.org/abs/2609.16183
- Modelo hermano: https://huggingface.co/xmattwest/pencil-whip-gemma4-26b-a4b
- Modelo hermano: https://huggingface.co/xmattwest/pencil-whip-inkling2-mini
