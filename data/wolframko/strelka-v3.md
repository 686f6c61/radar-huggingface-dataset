# wolframko/Strelka-V3

## Resumen

Strelka-V3 es un adaptador unificado de tipo system-one desarrollado por wolframko sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Su proposito es resolver en un unico prefill causal (sin generar tokens de salida) tareas estructuradas de decision: clasificacion (`noul`, `choice`), rankings, puntuaciones, grounding espacial 2D con puntero de caja en rejilla de 128 bins con opcion de abstencion negativa, y gestion de turnos full-duplex bilingue (ingles y ruso). El adaptador se presenta como sustituto de los anteriores Strelka-V2 y Strelka-V2-Box-60M en una sola ranura.

Tecnicamente se compone de LoRA INT8 por canal en las 52 capas del backbone (416 sitios, con rangos `r_attn=48` y `r_mlp=32`), 209 deltas FP32 de RMSNorm 1D, y una cabeza unificada que incluye un puntero espacial 2D con atencion sobre parches y un cabezal `present` para abstencion. Todo ello entrenado sobre pesos cuantizados GGUF IQ2_XS exactos de Muse-Glimmer-1.5-30B, con destilacion desde Cloudflare/clef-2. El peso total del adaptador en formato `.sv3` es de 378,15 MiB y el repositorio ocupa 27,1 GB.

Su relevancia para desarrolladores radica en que demuestra un patron de decision de baja latencia (un solo prefill, 0 tokens generados) acoplado a un LLM cuantizado de 30B, con coste nulo en modo desactivado, lo que habilita agentes de computer-use y control de interfaces con latencias compatibles con aplicaciones interactivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA INT8 sobre transformer Muse-Glimmer-1.5-30B (52 capas, atencion con ventana deslizante en capas locales y NoPE en globales) mas cabeza unificada de decision y puntero espacial 2D |
| Parametros totales | Modelo base: 30B (denominacion Muse-Glimmer-1.5-30B). Adaptador: 378,15 MiB en INT8 (416 sitios LoRA + cabeza + puntero 2D) mas 209 deltas RMSNorm FP32 (5,31 MiB) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Backbone en GGUF GSQ-RCO-IQ2_XS (2,35 bits); adaptador en INT8 por canal (`.sv3`, `.pt`) y GGUF; vision en `mmproj-...-INT4.gguf` |
| Idiomas soportados | Ingles y ruso (full-duplex bilingue); no se enumeran otros |
| Licencia | Apache-2.0 |
| Formato de pesos | `.sv3` (binario plano INT8 alineado a 64 bytes para C++/CUDA `glimmer-v4`), `.pt` (bundle PyTorch INT8 por canal), GGUF (backbone base y proyector de vision) |

## Arquitectura y entrenamiento

Strelka-V3 es un adaptador superpuesto a un backbone cuantizado: se entrena sobre los pesos de `ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS.gguf` de forma bit-exacta tras de-cuantizacion, con el vector de cuantizacion (`cvec`) muestreado aleatoriamente entre 1,0 y 0,0 para robustecer frente a la variabilidad de la cuantizacion. Se anaden 209 deltas entrenables de RMSNorm 1D en FP32 (5,31 MiB) para corregir la deriva de escala de activacion de 2,35 bits en las 52 capas, y la permutacion de filas NORM-RoPE del GGUF queda absorbida en el `.sv3` para capas SWA, preservando NoPE en las capas globales.

La parte LoRA cubre los 8 sitios por capa (`q_proj`, `k_proj`, `v_proj`, `gate_proj`, `o_proj`, `mlp.gate_proj`, `mlp.up_proj`, `mlp.down_proj`) con rangos 48 y 32, sumando 416 sitios en INT8. La fusion de taps multi-capa usa las capas `[L26, L38, L50]` mas `final_norm`, reutilizando las ranuras DFlash-2 de `glimmer-v4` con puertas residuales por canal aprendidas, por lo que el adaptador consume 0,000 ms cuando esta desactivado. La cabeza de decision integra un `JointSchemaHead` de 6 capas, un puntero bilineal directo de 6656 a 512 dimensiones y un puntero espacial con PE de parches 2D (32 dimensiones, multifrecuencia) y atencion sobre rejilla 2D con refinamiento residual de 128 bins y cabezal `present` de abstencion.

El entrenamiento usa destilacion de conocimiento de un profesor de arquitectura distinta (`Cloudflare/clef-2`) con temperatura 2,0 y normalizacion de gradientes por modalidad con presupuesto `55/25/20` para texto, multimodal y espacial, sobre el corpus `wolframko/Strelka-V3-Corpus v3.3` sin fugas, con mas de 130.000 filas de texto y multimodal. Se aplica model soup y cinco temperaturas de calibracion (`noul`, `choice`, `score`, `box_edge`, `box_present`) ajustadas solo en validacion. Se menciona una direccion de rechazo (`refusal-direction` GGUF) como vector de invarianza `cvec`.

## Capacidades

- Decision estructurada en un solo prefill causal (`output_tokens = 0`): clasificacion de etiqueta unica (`noul`), eleccion entre opciones (`choice`), ranking y puntuacion (`score`).
- Grounding espacial 2D: puntero de caja con rejilla de 128 bins, refinamiento residual y atencion sobre parches 2D mediante gaussianas diferenciables.
- Abstencion negativa: cabezal `present` que decide si el objetivo localizado existe, con AUROC de 0,9867 a 0,9889 y bloqueo de negativos del 76,67% a 83,33% al umbral 0,5.
- Control de turnos full-duplex bilingue ingles-ruso incluido en el mismo prefill.
- Capacidades de razonamiento y conocimiento evaluadas en MMLU-Pro, BoolQ, HellaSwag, BANKING77 y un conjunto `ru_enterprise` de ruso empresarial.
- Computer use y agentes de interfaz: clasificacion de acciones sobre VS Code, Thunderbird y VLC, y tareas de navegador y triaje.
- Vision multimodal heredada del proyector INT4 de Muse-Glimmer (graficos, paneles, facturas).
- Multi-q empaquetado en un solo prefill: 4,0 consultas por prefill con 2,19x de aceleracion (442,4 ms a 202,2 ms).
- Modo estandar con `cvec=0.0` como alternativa de paridad.

## Casos de uso

- Agentes de computer-use sobre escritorio: el modelo puede emitir en un solo prefill la accion y las coordenadas de caja sobre la interfaz, con latencia de prefill unico, lo que lo hace apto para controlar VS Code, navegador o reproductores en tiempo real sin generar texto libre.
- Automatizacion de navegador con grounding: combinando la rejilla 128 bins y el cabezal `present`, un pipeline puede localizar elementos clicables y abstenerse cuando el objetivo no esta en pantalla (100% macro en `eval_cu_octopus`), reduciendo clics erroneos.
- Clasificacion de intenciones en atencion al cliente: con 98,33% en BANKING77 y abstencion calibrada (ECE 0,0257 en vivo), es util para enrutar tickets de banca y soporte en un solo paso.
- Filtrado de seguridad y moderacion en asistentes de interfaz: `eval_a2ui_safety` alcanza 88,43% de macro accuracy, adecuado como capa de decision previa a la ejecucion de acciones sobre la UI.
- Control de turnos en asistentes de voz full-duplex: la evaluacion `eval_duplex` da 100% de macro accuracy y Brier 0,0224-0,0230 en ingles y ruso, por lo que puede decidir si el usuario ha terminado de hablar antes de responder.
- Triaje de documentos empresariales con vision: el pipeline con `mmproj` INT4 obtiene 100% en facturas y paneles en `eval_vision`, util para extraer y clasificar campos en procesos contables.
- Razonamiento en ruso empresarial: `eval_t1_ru` mejora respecto a Strelka-V2 (76,4% frente a 71,2%), lo que lo hace candidato para clasificacion en ruso sin cambiar de modelo base.
- Despliegue en GPU unica de consumo: con 378,15 MiB de adaptador INT8 y backbone IQ2_XS, toda la pila cabe en una RTX 3090 junto con `glimmer-v4`, lo que permite cargar un 30B cuantizado mas el adaptador en 24 GB.

## Benchmarks y rendimiento

Resultados evaluados en los conjuntos held-out publicados en `wolframko/Strelka-V3-Corpus`:

| Benchmark | Metrica | Strelka-V2 (Qwen4-35B) | Strelka-V3 INT8 (IQ2_XS, cvec=1.0) | Strelka-V3 Live CUDA (`glimmer-v4`) |
|---|---|---:|---:|---:|
| `eval_600` (5 tareas) | Macro acc / Brier / ECE | 92,00% / 0,0582 / 0,0313 | 87,50% / 0,1808 / 0,0368 | 88,00% / 0,1801 / 0,0257 |
| ↳ MMLU-Pro | Acc | 78,33% | 66,67% | 68,33% |
| ↳ BoolQ | Acc | 90,00% | 89,17% | 90,83% |
| ↳ BANKING77 | Acc | 98,33% | 98,33% | 97,50% |
| ↳ HellaSwag | Acc | 99,17% | 96,67% | 96,67% |
| ↳ `ru_enterprise` | Acc | 94,17% | 86,67% | 86,67% |
| `eval_t1_ru` | Macro acc | 71,20% (vivo 73,00%) | 76,40% | 76,20% |
| `eval_a2ui_safety` | Macro acc | 96,11% (vivo 95,56%) | 88,43% | 88,43% |
| `eval_atspi_unseen` | Macro acc | 64,58% | 65,42% | 64,17% |
| `eval_cu_octopus` | Macro acc | 97,22% | 100,00% | 100,00% |
| `eval_jev_vis` | Macro acc | 91,88% | 89,38% | 88,75% |
| `eval_vision` | Macro acc | 100,00% | 100,00% | 100,00% |
| `eval_box` | Click / IoU@50 | — / 94,00% (Box-60M) | 97,20% / 92,80% | 96,40% / 92,80% |
| `eval_screenspot_v2` | Click / IoU@50 | 95,62% / — (Box-60M) | 93,12% / 53,12% | 95,62% / 53,75% |
| `eval_cu_neg_box` | AUROC / Neg Block@0,5 | 0,9622 / — (Box-60M) | 0,9867 / 76,67% | 0,9889 / 83,33% |
| `eval_duplex` (EN+RU) | Macro acc / Brier | — | 100,00% / 0,0224 | 100,00% / 0,0230 |
| Invarianza a permutaciones (`eval_600`) | Flip rate | 5,50% | 5,67% | — |

Datos adicionales de paridad y rendimiento:

| Metrica | Valor |
|---|---|
| Determinismo (`max_diff` en llamadas repetidas) | 0,000000 (modo `sv3_off` con paridad de coste cero) |
| Paridad PyTorch IQ2_XS exacto vs CUDA | `argmax_match` 100,0%, `mean_dlogit` 0,0599, `max_dlogit` 0,38494, `box_mean_dcoord` 0,01834 |
| Prefill multi-q empaquetado (`ru_enterprise`, 4,0 Q/prefill) | 442,4 ms a 202,2 ms (2,19x), accuracy 86,67% a 90,83% |
| Paridad modo estandar (`cvec=0.0`) | `eval_600` 88,67%, `eval_t1_ru` 76,00%, `eval_a2ui_safety` 88,43% |

## Requisitos de hardware

- VRAM del adaptador: 378,15 MiB en INT8 (`.sv3`) mas 5,31 MiB de deltas RMSNorm FP32.
- Backbone: Muse-Glimmer-1.5-30B cuantizado a IQ2_XS (2,35 bits), con proyector de vision INT4 para uso multimodal; el repo completo ocupa 27,1 GB.
- GPU de referencia declarada: una RTX 3090 (24 GB) ejecutando `glimmer-v4` con el adaptador cargado.
- Otros aceleradores: no se aportan mediciones para A100, H100 o RTX 4090.
- Encaje en GPU de consumo: si, segun el autor, en una unica RTX 3090; no hay datos para otras consumer.
- Despliegue: runtime nativo C++/CUDA `glimmer-v4` mediante `.sv3`; alternativa PyTorch con `strelka_v3_model.py` y `strelka_v3_int8.pt`; backbone en GGUF.
- Latencia: prefill empaquetado de 4,0 consultas en 202,2 ms; coste nulo (0,000 ms) del adaptador en modo desactivado.
- Throughput: no disponible salvo la aceleracion relativa de 2,19x en el modo empaquetado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento comparado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strelka-V3 (INT8, IQ2_XS) | Backbone 30B; adaptador 378,15 MiB | No disponible | `eval_600` 87,50-88,00%; `eval_cu_octopus` 100%; `eval_duplex` 100% | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Strelka-V2 (Qwen4-35B) | Backbone 35B; adaptador 210,8 MiB | No disponible | `eval_600` 92,00%; MMLU-Pro 78,33%; `eval_t1_ru` 71,20% | No disponible | Desplazado por V3 segun el autor |
| Strelka-V2-Box-60M | 60M | No disponible | `eval_box` IoU@50 94,00%; `eval_screenspot_v2` click 95,62% | No disponible | Desplazado por V3 segun el autor |
| Cloudflare/clef-2 | No disponible | No disponible | No disponible (se usa como profesor en la destilacion) | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo sacrifica rendimiento general frente a Strelka-V2 en `eval_600` (88,00% frente a 92,00%) y especialmente en MMLU-Pro (68,33% frente a 78,33%): es un adaptador orientado a decision estructurada, no a razonamiento libre.
- El Brier en `eval_600` empeora (0,1801 frente a 0,0582), lo que indica menor calidad de probabilidades en tareas de cinco tipos aunque la exactitud sea cercana.
- El IoU@50 en `eval_screenspot_v2` es de 53,12-53,75%, sensiblemente inferior al click accuracy del 93,12-95,62%: las cajas localizan el centro pero no delimitan con precision.
- El bloqueo de negativos al umbral 0,5 es del 76,67-83,33%, por lo que parte de las llamadas sin objetivo pasarian el filtro.
- La cuantizacion de 2,35 bits del backbone introduce deriva de activacion que los 209 deltas RMSNorm solo mitigan parcialmente.
- La evaluacion se apoya en conjuntos propios del autor y en a lo sumo 600 muestras por suite, lo que limita el intervalo de confianza de las cifras.
- Soporte de idiomas documentado unicamente para ingles y ruso; no hay indicacion de castellano ni de otros idiomas.
- No se especifica la longitud de contexto del backbone, lo que impide planificar escenarios de contexto largo.
- Repositorio sin descargas ni likes y con dependencia de un runtime propietario (`glimmer-v4`): la portabilidad fuera de ese stack es limitada.
- Licencia Apache-2.0 permite uso comercial, pero la licencia del backbone no se detalla en la informacion aportada y debe verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Strelka-V3
- Dataset del entrenamiento: https://huggingface.co/datasets/wolframko/Strelka-V3-Corpus
- Modelo base: meta-models/Muse-Glimmer-1.5-30B
- Backbone cuantizado de referencia: ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS.gguf
- Vector de rechazo: alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction.gguf
- Proyector de vision: mmproj-Muse-Glimmer-1.5-30B-INT4.gguf
- Profesor de destilacion: Cloudflare/clef-2
