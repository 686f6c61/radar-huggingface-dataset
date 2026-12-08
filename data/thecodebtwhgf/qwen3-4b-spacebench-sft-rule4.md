# ThecodebtwHGF/qwen3-4b-spacebench-sft-rule4

## Resumen

El modelo `qwen3-4b-spacebench-sft-rule4` es un adaptador LoRA (PEFT) construido sobre `Qwen/Qwen3-4B-Instruct-2507` y entrenado por el usuario `ThecodebtwHGF` para la competición White Circle Halo (pista `ft-hf`, equipo liderado por `@NDilanka`). Su propósito es muy específico: ejecutar control en bucle cerrado de 6 grados de libertad para rendezvous y acoplamiento (docking) de naves espaciales dentro del simulador SpaceBench Dock, usando una gramática discreta de acciones `ladder16` (16 niveles de duración de impulso) y seis niveles de dificultad creciente que abarcan desde desplazamientos ideales de 6 ejes hasta dinámica orbital de Clohessy-Wiltshire con objetivo giratorio.

No es un modelo de propósito general: se trata de un student destilado de un profesor determinista `rule:4` (que resuelve el 99,44 % de los escenarios) mediante una campaña de post-entrenamiento en cuatro etapas (SFT offline, SFT denso multi-turno con recuperación, DAgger ronda 1 y DAgger ronda 2 anti-chatter con auto-destilación del modelo base). El checkpoint recomendado `dagger-r2-v1/checkpoint-1462` alcanza un 46,11 % de docking estricto en el conjunto `test-180` (249 de 540 vuelos), frente al 0,00 % del Qwen3-4B base, preservando además matemáticas (GSM8K 89,54 %, solo −0,30 pp) y paridad de chat en A/B ciego.

El interés del modelo es doble: por un lado demuestra que un LLM de 4B parámetros puede aprender control físico de precisión con datos de demostración y DAgger; por otro, sirve como referencia metodológica para quien quiera aplicar post-entrenamiento con LoRA a dominios de control continuo discretizado. La licencia Apache 2.0 y el tamaño manejable del adaptador (3,4 GB en el repo) facilitan su reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador PEFT LoRA |
| Parametros totales | 4B (modelo base); adaptador LoRA con `r=64`, `lora_alpha=128`, `lora_dropout=0.05` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; ventana deslizante de `history_turns=4` en evaluación, `max_tokens=128` por turno |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base soporta las cuantizaciones estándar de Qwen3) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA); requiere cargar el base `Qwen/Qwen3-4B-Instruct-2507` |
| Modulos objetivo LoRA | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Libreria | PEFT 0.22.0 |
| Modelo base | `Qwen/Qwen3-4B-Instruct-2507` (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`) |
| Revisión recomendada del adaptador | `e8f6826e6e2a81507709bc50306bbead13182735` |
| Tamaño del repo | 3,4 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros con atención estándar (no se documentan innovaciones tipo attention lineal o SSM en la información disponible). El LoRA de rango 64 con alpha 128 se inserta en las siete proyecciones lineales del bloque (atención y MLP), lo que supone un ajuste sustancial de capacidad sin tocar los pesos base. El entrenamiento se realizó con la herramienta White Circle Halo 1.3.0 en una única GPU NVIDIA H200.

La campaña de post-entrenamiento consta de cuatro etapas encadenadas con warm-start: (1) SFT offline sobre `stride8_replay5` con 97.246 filas y 6.078 pasos; (2) SFT denso multi-turno con recuperación sobre `sft_v2_dense_recovery` con 60.312 filas y 3.770 pasos; (3) DAgger ronda 1 sobre `dagger_r1_v2` con 25.056 filas y 1.566 pasos; y (4) DAgger ronda 2 anti-chatter con auto-destilación del base sobre `dagger_r2_v1` con 23.390 filas y 1.462 pasos. El dataset de entrenamiento se generó con un profesor determinista `rule:4` que resuelve el 99,44 % de los escenarios, y los rollouts de DAgger se recogieron con semillas del rango `40000..40039`. La etapa 4 incorpora además auto-destilación del modelo base para mitigar el olvido catastrófico en capacidades generales (matemáticas, tool use, conocimiento).

## Capacidades

- Control en bucle cerrado de naves espaciales: genera acciones discretas `ladder16` (16 niveles de duración de impulso) para rendezvous y docking de 6 grados de libertad.
- Razonamiento multi-turno con ventana deslizante de 4 turnos previos `(display, action)` más el display actual.
- Manejo de seis niveles de dificultad: desplazamientos ideales de 6 ejes, navegación con lidar y actitud ruidosos, jets persistentemente atascados, jets fallidos a mitad de aproximación, y dinámica orbital CW con objetivo giratorio.
- Recuperación de fallos: la etapa SFT-v2 introduce ejemplos de recuperación tras acciones erróneas.
- Preservación de capacidades generales del base: matemáticas (GSM8K 89,54 %), tool use, conocimiento e IFEval (con una pérdida modesta de −4,07 pp en la métrica loose).
- Paridad de chat en A/B ciego dual-order: 0 fugas de docking en 1.541 + 400 comparaciones.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en control aprendido para rendezvous espacial: el adaptador sirve como student de referencia para comparar contra profesores deterministas y para estudiar la brecha entre imitación offline y DAgger en tareas de control físico.
- Reproducción de experimentos de post-entrenamiento con LoRA: el linaje completo de cuatro checkpoints (SFT-v1, SFT-v2, DAgger R1, DAgger R2) permite ablaciones controladas sobre el mismo split `dev-60` y `test-180`.
- Generación de datos sintéticos para simulación: el modelo puede generar trayectorias de aproximación plausibles en SpaceBench Dock que luego se filtran con el profesor `rule:4`, útil para aumentar datasets de control.
- Benchmarking de LLMs en tareas físicas: el contrato de evaluación congelado (acción `ladder16`, prompt `concise`, temperatura 0,0, `max_turns=600`) permite comparar de forma reproducible distintos modelos base como controladores.
- Estudio de olvido catastrófico: la comparación GSM8K entre etapas (89,84 % base → 79,45 % en DAgger R1 → 89,54 % en DAgger R2) documenta cómo la auto-destilización del base recupera capacidades generales.
- Educación y divulgación: el modelo y sus logs (51 archivos de evaluación, 18 de checkpoint final, 13 de gencap) constituyen un caso de estudio didáctico sobre DAgger, anti-chatter y evaluación estricta en dominios de control.
- Integración en pipelines de simulación aeroespacial: mediante la FFI de Rust de SpaceBench (`libspacebench_dock_ffi.so`, SHA-256 verificado) se puede ejecutar el modelo como política en bucle cerrado con paridad determinista (1.080/1.080 vuelos y 5.400/5.400 hashes uint64 canónicos).

## Benchmarks y rendimiento

| Modelo / checkpoint | `test-180` ×3 (estricto) | `dev-180` estricto | Combustible agotado (`dev-60`) | GSM8K (n=1.319) |
|---|---:|---:|---:|---:|
| Base `Qwen3-4B` | 0/540 (0,00 %) | 0/180 (0,00 %) | — | 89,84 % |
| `sft-rule4-v1/ckpt-6078` | — | — | — | −2,00 pp (n=200) |
| `sft-rule4-v2/ckpt-3770` | — | — | — | −5,50 pp (n=200) |
| `dagger-r1-v2/ckpt-1566` | — | — | 34/60 (56,67 %) | 79,45 % (−10,39 pp) |
| **`dagger-r2-v1/ckpt-1462`** | **246/540 (45,56 %)** histórica; **249/540 (46,11 %)** medida | 74/180 (41,11 %) | 11/60 (18,33 %) | 89,54 % (−0,30 pp) |

Métricas adicionales del checkpoint recomendado: IC agrupado por escenario al 95 % [40,38 %, 51,84 %], IC de 30 semillas [42,79 %, 49,43 %], `p=2,21e-75`, paridad de replay FFI 1.080/1.080 y 5.400/5.400 hashes canónicos. El profesor `rule:4` alcanza 99,44 % (179/180). En IFEval se reporta una pérdida de −4,07 pp en la métrica loose. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade ~3,4 GB sobre el base Qwen3-4B; en fp16 el conjunto completo requiere aproximadamente 8-9 GB de VRAM, y en cuantización 4-bit (GGUF/AWQ del base) puede bajar a ~3-4 GB.
- GPU recomendadas: el entrenamiento se realizó en una única NVIDIA H200, pero para inferencia basta una RTX 4090 (24 GB) o incluso una RTX 3060 de 12 GB en 4-bit.
- Cabe en GPU consumer: sí, en RTX 3060/4060 Ti (12-16 GB) en 4-bit y en RTX 4090 en fp16.
- Opciones de despliegue: PEFT + transformers (carga del base más adaptador con `revision=` fijada), vLLM con soporte LoRA, TGI y llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponible; el contrato de evaluación fija `max_tokens=128`, `max_turns=600`, `max_workers=64` y `temperature=0.0`, lo que sugiere decodificación determinista por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen3-4b-spacebench-sft-rule4` (este) | 4B + LoRA r=64 | ventana de 4 turnos | Docking 6-DOF en SpaceBench | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-4B-Instruct-2507` (base) | 4B | contexto nativo del base | Propósito general | Apache 2.0 | Hugging Face |
| Profesor `rule:4` (determinista) | no es un LLM | no aplica | Docking 6-DOF en SpaceBench | definida en el repo `NDilanka/spacebench` | GitHub |
| `dagger-r1-v2/ckpt-1566` (etapa previa) | 4B + LoRA | ventana de 4 turnos | Docking 6-DOF en SpaceBench | Apache 2.0 | mismo repo |

No se dispone de comparaciones con otros LLM ajustados para control espacial en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en SpaceBench Dock; fuera de ese dominio su comportamiento es el del Qwen3-4B base con un LoRA que puede degradar ligeramente respuestas generales (IFEval −4,07 pp).
- La tasa de éxito estricta es del 46,11 %, muy lejos del profesor `rule:4` (99,44 %); no es apto para operaciones reales de vuelo.
- Riesgo de alucinación en displays fuera de distribución o cuando el historial de 4 turnos no contiene información suficiente; el contrato de evaluación asume `max_length_cutoff_recoveries=8` para truncamientos.
- Sesgos conocidos: no documentados explícitamente; al estar entrenado solo en inglés y sobre un simulador concreto, puede tener sesgos hacia las condiciones de entrenamiento (semillas `10000..10499`).
- Limitaciones de idioma: solo inglés según la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el simulador SpaceBench y el profesor `rule:4` tienen su propia licencia definida en el repositorio `NDilanka/spacebench`, que debe revisarse por separado.
- Caveat para producción: la paridad de replay depende de fijar la revisión del adaptador (`e8f6826e...`) y del binario `libspacebench_dock_ffi.so` (SHA-256 `5537cda5...`); cualquier cambio en el simulador o en la versión de PEFT puede alterar los resultados.
- El checkpoint recomendado es `dagger-r2-v1/checkpoint-1462`; usar otros checkpoints del repo (etapas 1-3) degrada el rendimiento estricto y, en el caso de DAgger R1, provoca olvido catastrófico en GSM8K (−10,39 pp).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThecodebtwHGF/qwen3-4b-spacebench-sft-rule4
- Dataset de entrenamiento: https://huggingface.co/datasets/ThecodebtwHGF/spacebench-sft-rule4
- Logs de evaluación y completions crudas: https://huggingface.co/datasets/ThecodebtwHGF/spacebench-evals
- Simulador SpaceBench (commit fijado): https://github.com/NDilanka/spacebench/tree/3a64b68eb08573f443677389789ae2c883820f89
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
