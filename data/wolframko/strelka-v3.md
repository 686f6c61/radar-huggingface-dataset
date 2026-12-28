# wolframko/Strelka-V3

## Resumen

Strelka-V3 es un adaptador LoRA INT8 de decisión y grounding desarrollado por wolframko sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Se presenta como un modelo "system-one" de prefill causal único: resuelve tareas estructuradas de decisión (`noul`, `choice`, `ranking`, `score`), grounding espacial 2D con puntero de 128 bins y abstención negativa, y turn-taking full-duplex bilingüe en una sola pasada de prefill con `output_tokens = 0`.

El adaptador se entrenó directamente sobre los pesos dequantizados exactos de la variante cuantizada IQ2_XS de Muse-Glimmer-1.5-30B, con invarianza frente a la dirección de rechazo (`cvec`) y soporte de visión mediante el proyector mmproj INT4. Sustituye a Strelka-V2 y Strelka-V2-Box-60M en un único slot de 286,3 MiB, lo que permite ejecutar decisión, grounding y visión sobre una sola RTX 3090 con el runtime `glimmer-v4`.

Su relevancia actual reside en que demuestra que un adaptador de bajo rango y bajo coste de memoria puede cubrir tareas de computer-use, seguridad A2UI y NLU multilingüe sin añadir latencia al chat normal cuando está desactivado, con paridad verificada entre la inferencia PyTorch exacta y la inferencia CUDA nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA INT8 por canal sobre transformer Muse-Glimmer-1.5-30B (52 capas, 8 sitios por capa, r=16, 416 sitios) |
| Parametros totales | No disponible (el adaptador ocupa 286,3 MiB en INT8; el modelo base es de 30B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 por canal (adaptador); modelo base en IQ2_XS (GSQ-RCO); proyector de visión INT4 |
| Idiomas soportados | Ingles y ruso (turn-taking full-duplex EN+RU); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.sv3` (binario INT8 alineado a 64 bytes para C++/CUDA), `.pt` (bundle PyTorch INT8), GGUF para el modelo base |

## Arquitectura y entrenamiento

El adaptador aplica LoRA causal INT8 sobre 52 capas y 8 sitios por capa (`q_proj`, `k_proj`, `v_proj`, `gate_proj`, `o_proj`, `mlp.gate_proj`, `mlp.up_proj`, `mlp.down_proj`) con rango 16, sumando 416 sitios. El entrenamiento se realizó sobre los pesos dequantizados bit-exactos de la variante GSQ-RCO-IQ2_XS, con `cvec` muestreado aleatoriamente entre 1.0 y 0.0 para que el modo de producción (`cvec=1.0`) y el modo estándar (`cvec=0.0`) se comporten de forma equivalente. La permutación de filas NORM-RoPE de GGUF queda incorporada en el fichero `.sv3` para las capas SWA, mientras que las capas globales conservan NoPE.

La fusión de taps multi-capa reutiliza los slots DFlash-2 existentes de `glimmer-v4` en las capas L26, L38 y L50 más `final_norm`, con puertas residuales por canal aprendidas. La cabeza de decisión lee el estado oculto fusionado completo de 6.656 dimensiones (`0.5 * (mean + last_token)`) junto a una JointSchemaHead de 6 capas, evitando el cuello de botella 6656 → 1024. Para el grounding espacial se inyecta un patch PE de Fourier 2D de 32 dimensiones con coordenadas `(x, y)` y se aplica atención de parches 2D diferenciable con puntero de borde gaussiano, refinamiento residual de 128 bins y una cabeza de abstención `present`. La calibración se hizo únicamente sobre splits de validación con cinco temperaturas por tipo (`noul`, `choice`, `score`, `box_edge`, `box_present`) y model soup.

## Capacidades

- Decisión estructurada en cuatro esquemas: `noul`, `choice`, `ranking` y `score`.
- Grounding espacial 2D con puntero de 128 bins y refinamiento de borde, más abstención negativa cuando el objetivo no está presente.
- Turn-taking full-duplex bilingüe inglés-ruso en una sola pasada de prefill.
- Computer-use y grounding de interfaz gráfica (navegador, VS Code, Thunderbird, VLC).
- Razonamiento tipo system-one con `output_tokens = 0`, sin generación autoregresiva.
- Soporte de visión a través del proyector mmproj INT4 del modelo base (gráficos, dashboards, facturas).
- Invarianza frente a la dirección de rechazo (`cvec`) y paridad entre modo estándar y modo de producción.
- Empaquetado multi-Q en un único prefill (4,0 Q por prefill) con aceleración de 2,06×.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Automatización de interfaces gráficas: el modelo devuelve coordenadas de clic con IoU@50 del 94,80% en COCO val + Enterprise UI y 35,00% en ScreenSpot v2, lo que permite integrarlo en agentes de computer-use que localizan controles en capturas de pantalla.
- Triage y navegación web: en `eval_cu_octopus` (navegador + triage) alcanza un 100,00% de precisión macro, adecuado para flujos de atención donde hay que decidir entre acciones sin generar texto.
- Moderación y seguridad de asistentes A2UI: con un 86,94% de precisión macro en `eval_a2ui_safety`, sirve como filtro de decisión previo a la respuesta del modelo generativo.
- Clasificación de intenciones en atención al cliente: BANKING77 con 95,00% de precisión y HellaSwag con 96,67% permiten enrutar consultas entrantes a departamentos o herramientas concretas.
- NLU empresarial en ruso: `eval_t1_ru` con 77,20% de precisión macro y `ru_enterprise` con 87,50% habilitan pipelines de comprensión en ruso dentro de sistemas de back-office.
- Turn-taking en voz full-duplex: `eval_duplex` con 100,00% de precisión macro y Brier de 0,0019 permite decidir cuándo ceder el turno en conversaciones EN+RU sin generación adicional.
- Verificación de documentos visuales: `eval_vision` con 100,00% en gráficos, dashboards y facturas sirve para extraer decisiones estructuradas sobre imágenes sin pasar por un pipeline OCR completo.
- Abstención en grounding: AUROC de 0,9600 y bloqueo de negativos del 90,00% a umbral 0,5 permiten descartar clics cuando el objetivo no existe en la pantalla.

## Benchmarks y rendimiento

Resultados publicados en `wolframko/Strelka-V3-Corpus` (evaluaciones held-out sin fuga):

| Benchmark | Metrica | Strelka-V2 (Qwen4-35B) | Strelka-V3 INT8 (IQ2_XS, cvec=1.0) | Strelka-V3 Live CUDA (`glimmer-v4`) |
|---|---|---:|---:|---:|
| `eval_600` (macro 5 tareas) | Acc / Brier / ECE | 92,00% / 0,0582 / 0,0313 | 87,17% / 0,1757 / 0,0153 | 87,17% / 0,1772 / 0,0230 |
| ↳ MMLU-Pro | Acc | 78,33% | 66,67% | 65,83% |
| ↳ BoolQ | Acc | 90,00% | 90,00% | 89,17% |
| ↳ BANKING77 | Acc | 98,33% | 95,00% | 96,67% |
| ↳ HellaSwag | Acc | 99,17% | 96,67% | 95,83% |
| ↳ `ru_enterprise` | Acc | 94,17% | 87,50% | 88,33% |
| `eval_t1_ru` (NLU ruso) | Macro Acc | 71,20% (live 73,00%) | 77,20% | 77,20% |
| `eval_a2ui_safety` | Macro Acc | 96,11% (live 95,56%) | 86,94% | 86,94% |
| `eval_atspi_unseen` (VS Code/TB/VLC) | Macro Acc | 64,58% | 65,42% | 65,42% |
| `eval_cu_octopus` (navegador + triage) | Macro Acc | 97,22% | 100,00% | 100,00% |
| `eval_jev_vis` (CV-Bench + BLINK) | Macro Acc | 91,88% | 85,00% | 86,25% |
| `eval_vision` (gráficos/dashboards/facturas) | Macro Acc | 100,00% | 100,00% | 100,00% |
| `eval_box` (COCO val + Enterprise UI) | Click / IoU@50 | — / 94,00% (Box-60M) | 97,60% / 94,80% | 97,60% / 94,00% |
| `eval_screenspot_v2` (GUI real) | Click / IoU@50 | 95,62% / — (Box-60M) | 95,00% / 35,00% | 96,88% / 35,00% |
| `eval_cu_neg_box` (abstención) | AUROC / Neg Block@0.5 | 0,9622 / — (Box-60M) | 0,9600 / 90,00% | 0,9644 / 80,00% |
| `eval_duplex` (turn-taking EN+RU) | Macro Acc / Brier | — (nuevo en V3) | 100,00% / 0,0019 | 100,00% / 0,0021 |
| Invarianza a permutación (`eval_600`) | Flip Rate ↓ | 5,50% | 6,67% | — |

Datos adicionales de paridad y rendimiento:

- Paridad PyTorch exacto-IQ2_XS frente a CUDA en vivo: `argmax_match=95,0%`, `mean_dlogit=0,0909`, `max_dlogit=0,81497`, `box_mean_dcoord=0,02365`.
- Determinismo: `max_diff=0,000000` entre llamadas repetidas en vivo y paridad exacta con `sv3_off`.
- Multi-Q empaquetado (`ru_enterprise`, 4,0 Q/prefill): 2,06× de aceleración (416,9 ms → 202,0 ms) manteniendo 88,33% de precisión.
- Modo estándar `cvec=0.0`: `eval_600=86,83%`, `eval_t1_ru=77,40%`, `eval_a2ui_safety=86,94%`.

## Requisitos de hardware

- El adaptador `.sv3` ocupa 286,28 MiB en INT8, lo que se suma a la memoria del modelo base Muse-Glimmer-1.5-30B en IQ2_XS y al proyector de visión INT4.
- El autor reporta ejecución en una única RTX 3090 (24 GB) con el runtime `glimmer-v4`; no se detalla la VRAM total del stack completo.
- No se especifican requisitos para GPUs de datacenter (A100, H100) ni para GPUs consumer distintas de la RTX 3090.
- Opciones de despliegue documentadas: runtime nativo C++/CUDA `glimmer-v4` (con integración `strelka_v3.hpp`, `strelka_v3.cu`, `strelka_v3_cli.cu` y servidor HTTP `systemone_v3_http.py`), y harness PyTorch (`strelka_v3_model.py`, `glimmer_iq2_loader.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 416,9 ms → 202,0 ms por prefill empaquetado de 4,0 Q en `ru_enterprise`, equivalente a 2,06× de aceleración. No se publican más cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strelka-V3 | Adaptador INT8 de 286,3 MiB sobre base 30B | No disponible | `eval_600` 87,17%; `eval_box` IoU@50 94,80%; `eval_duplex` 100,00% | Apache 2.0 | Hugging Face (wolframko/Strelka-V3) |
| Strelka-V2 | Adaptador de 210,8 MiB sobre Qwen4-35B-A3B | No disponible | `eval_600` 92,00%; `eval_box` IoU@50 94,00% (con Box-60M); `eval_duplex` no existía | No disponible | Referenciado en la model card |
| Strelka-V2-Box-60M | Adaptador de 65,0 MiB | No disponible | `eval_box` IoU@50 94,00%; `eval_screenspot_v2` Click 95,62% | No disponible | Referenciado en la model card |
| Clef-2 | No disponible | No disponible | Aparece en el título de la comparativa de benchmarks sin cifras propias | No disponible | No disponible |

Strelka-V3 reduce el footprint combinado de V2 + Box-60M (275,8 MiB) a 286,3 MiB en un único slot, añade turn-taking full-duplex y mejora `eval_cu_octopus` (100,00% frente a 97,22%) y `eval_t1_ru` (77,20% frente a 71,20%), a costa de bajar en `eval_600` (87,17% frente a 92,00%) y `eval_a2ui_safety` (86,94% frente a 96,11%).

## Limitaciones y advertencias

- El modelo es un adaptador de decisión con `output_tokens = 0`: no genera texto libre ni mantiene conversaciones multi-turno por sí mismo; requiere el modelo base Muse-Glimmer-1.5-30B.
- La precisión en `eval_600` cae respecto a Strelka-V2 (87,17% frente a 92,00%) y el Brier empeora (0,1757 frente a 0,0582), aunque el ECE mejora (0,0153 frente a 0,0313).
- En `eval_screenspot_v2` el IoU@50 es de solo 35,00%, muy inferior al 94,80% de `eval_box`, lo que indica que el grounding preciso en GUIs reales es frágil.
- La tasa de flip por permutación en `eval_600` es del 6,67%, superior al 5,50% de V2, por lo que la invarianza a permutación no es perfecta.
- El soporte multilingüe documentado se limita a inglés y ruso; no hay datos de otros idiomas.
- El modelo base se distribuye en IQ2_XS, una cuantización de muy baja precisión, y el adaptador está entrenado específicamente sobre esos pesos dequantizados; cambiar de cuantización del base puede degradar el comportamiento.
- No se documentan sesgos conocidos ni evaluación de alucinación en texto libre, ya que el modelo no genera texto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los artefactos auxiliares (proyector de visión, dirección de rechazo) tienen licencias propias no detalladas en la información disponible.
- El repositorio registra 0 descargas y 0 likes, y el pipeline no está declarado, por lo que el soporte de la comunidad y la integración estándar de Hugging Face son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Strelka-V3
- Dataset de entrenamiento y evaluaciones: https://huggingface.co/datasets/wolframko/Strelka-V3-Corpus
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card, sin URL directa en la información disponible)
- Variante cuantizada del base: ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS.gguf (referenciada, sin URL directa)
- Dirección de rechazo: alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction.gguf (referenciada, sin URL directa)
- Proyector de visión: mmproj-Muse-Glimmer-1.5-30B-INT4.gguf (referenciado, sin URL directa)
