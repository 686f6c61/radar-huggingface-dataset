# ThecodebtwHGF/qwen3-4b-spacebench-sft-rule4

## Resumen

`ThecodebtwHGF/qwen3-4b-spacebench-sft-rule4` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, desarrollado por el usuario `ThecodebtwHGF` para la competición White Circle Halo (`ft-hf`, equipo liderado por `@NDilanka`). Su propósito es resolver una tarea de control de bucle cerrado muy específica: el acoplamiento (rendezvous and docking) 6-DOF de una nave espacial en el simulador SpaceBench Dock, con una gramática de acciones discreta de 16 niveles (`ladder16`) y seis niveles de dificultad creciente (desplazamientos ideales de 6 ejes, navegación con lidar/actitud ruidosos, jets atascados persistentes, fallos de jets a mitad de aproximación y dinámica orbital CW con objetivo en rotación).

El adaptador se entrenó en cuatro etapas progresivas (SFT offline, SFT multi-turno denso con recuperación, DAgger ronda 1 y DAgger ronda 2 con anti-chatter y autodestilación del base) sobre una única GPU NVIDIA H200. El resultado destacable es que un estudiante de 4B parámetros pasa de un 0,00% de acoplamiento estricto con el base sin modificar a un 46,11% (+46,11 pp) en el conjunto `test-180` (249/540 vuelos), manteniendo las capacidades generales del base en matemáticas (GSM8K) y MMLU sin regresiones significativas.

Es relevante ahora porque demuestra que un LoRA de bajo rango sobre un modelo de 4B puede aprender políticas de control cerrado deterministas y verificables por replay (paridad FFI en Rust sobre 5.400 hashes uint64 canónicos), un caso poco habitual frente al uso típico de LLM como asistentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA PEFT sobre el modelo base |
| Parametros totales | No disponible (modelo base Qwen3-4B; adaptador LoRA con `r=64`, `lora_alpha=128`, `lora_dropout=0.05`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana deslizante de evaluación: `history_turns = 4`, `max_tokens = 128`, `max_turns = 600`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (repo de 3,4 GB) |

Modulos objetivo del LoRA: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`. Versión de PEFT: 0.22.0.

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Instruct-2507` (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`) mediante LoRA de rango 64. El entrenamiento se realizó con White Circle Halo 1.3.0 en una sola GPU NVIDIA H200, en cuatro etapas encadenadas:

| Etapa | Checkpoint | Pasos | Dataset | Filas |
|---|---|---:|---|---:|
| 1: SFT offline v1 | `sft-rule4-v1/checkpoint-6078` | 6.078 | `stride8_replay5` | 97.246 |
| 2: SFT multi-turno denso + recuperación | `sft-rule4-v2/checkpoint-3770` | 3.770 | `sft_v2_dense_recovery` | 60.312 |
| 3: DAgger ronda 1 | `dagger-r1-v2/checkpoint-1566` | 1.566 | `dagger_r1_v2` | 25.056 |
| 4: DAgger ronda 2 anti-chatter + autodestilación | `dagger-r2-v1/checkpoint-1462` | 1.462 | `dagger_r2_v1` | 23.390 |

El checkpoint recomendado es `dagger-r2-v1/checkpoint-1462` (revisión `e8f6826e6e2a81507709bc50306bbead13182735`). El profesor determinista `rule:4` alcanza un 99,44% (179/180) en `test-180`. La evaluación se realiza con temperatura 0,0 y decodificación determinista, y se verificó paridad de replay mediante FFI en Rust (`libspacebench_dock_ffi.so`, SHA-256 `5537cda507f5003ab6449654174c75d1056862bdb7974a4057f0c94c5f097acd`) sobre 1.080/1.080 vuelos y 5.400/5.400 hashes uint64 canónicos.

## Capacidades

- Control de bucle cerrado 6-DOF para acoplamiento de naves espaciales en SpaceBench Dock.
- Generación de acciones discretas bajo la gramática `ladder16` (escalera de 16 niveles de duración de impulso).
- Operación en seis niveles de dificultad: desplazamientos ideales de 6 ejes, navegación con lidar y actitud ruidosos, jets atascados persistentes, fallos de jets a mitad de aproximación y dinámica orbital CW con objetivo en rotación.
- Capacidades generales del modelo base preservadas: matemáticas (GSM8K), uso de herramientas con verificador personalizado (BFCL) y MMLU.
- Evaluación de instrucciones (IFEval) con una ligera pérdida de concisión (-2,96 pp prompt strict, -4,07 pp prompt loose).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Control autónomo de acoplamiento en simulación: el modelo actúa como política de control en bucle cerrado dentro de SpaceBench Dock, generando acciones `ladder16` turno a turno con ventana deslizante de 4 turnos y hasta 600 turnos por vuelo. Es adecuado porque fue entrenado específicamente con DAgger sobre las trayectorias del profesor `rule:4`.
- Investigación en aprendizaje por imitación y DAgger: el repositorio incluye todos los checkpoints intermedios y configuraciones de entrenamiento, lo que permite reproducir la progresión de etapas y analizar el efecto de cada fase (SFT vs DAgger, anti-chatter, autodestilación).
- Validación de políticas deterministas verificables: la evaluación con temperatura 0,0 y la paridad de replay FFI en Rust hacen que el adaptador sea apto para pipelines de verificación donde cada acción debe reproducirse bit a bit.
- Benchmarking de modelos pequeños en control: sirve como referencia para comparar cómo un LoRA de 4B se comporta frente a modelos frontera en la misma tarea, con logs crudos publicados en `spacebench-evals` (leaderboard de 8 modelos, 12 vuelos emparejados, 48/48 replay verificados).
- Estudio de regresiones de capacidades generales: los datos de GSM8K, MMLU, BFCL e IFEval permiten medir el coste de especializar un modelo base en una tarea de control.
- Base para experimentos de currículo y dificultad escalonada: los seis niveles de dificultad y los conjuntos `dev-60`, `dev-180` y `test-180` permiten diseñar experimentos de generalización entre niveles.
- Evaluación de alineación de preferencias: se documenta un juicio ciego dual-order con UltraChat (47,25% half-tie; 57,5% win+tie frente a 63,0% del base, p=0,239), útil para estudiar si el ajuste específico degrada la preferencia general.

## Benchmarks y rendimiento

| Metrica | Base Qwen3-4B | Adaptador `dagger_r2_100` |
|---|---:|---:|
| `test-180` estricto (×3, 540 vuelos) | 0/540 (0,00%) | 249/540 (46,11%) |
| `test-180` por sorteo | 0/180 en los 3 | 78, 88, 83 / 180 |
| `dev-60` estricto | 0/60 (0,00%) | 20/60 (33,33%) |
| `dev-60` combustible agotado | — | 11/60 (18,33%) |
| `dev-180` estricto | — | 74/180 (41,11%) |
| Serie histórica 3 sorteos | — | 246/540 (45,56%) |
| Estabilidad 6 sorteos | — | 495/1.080 (45,83%) |
| GSM8K (n=1.319) | 89,84% | 89,54% (-0,30 pp) |
| MMLU | — | 0/1.541 fugas de dock |
| BFCL (tool-use) | — | 0/400 fugas de dock |
| IFEval prompt strict | — | -2,96 pp (p=0,064) |
| IFEval prompt loose | — | -4,07 pp (p=0,0092) |
| UltraChat juicio ciego | 63,0% win+tie | 57,5% win+tie (p=0,239) |

Intervalos de confianza del resultado principal: IC 95% agrupado por escenario (180 escenarios) [40,38%, 51,84%]; IC 95% con 30 semillas [42,79%, 49,43%]. McNemar exacto por sorteo: p ≤ 6,62e-24. Profesor `rule:4`: 99,44% (179/180).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es Qwen3-4B y el adaptador LoRA añade una sobrecarga pequeña (repo de 3,4 GB en safetensors).
- GPU recomendadas: el entrenamiento se realizó en una única NVIDIA H200. Para inferencia no se especifican GPU recomendadas.
- ¿Cabe en GPU de consumo? No se indica explícitamente; por el tamaño del base (4B) cabría en GPUs de consumo con cuantización, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI). La librería declarada es PEFT, y la evaluación usa decodificación determinista con temperatura 0,0.
- Latencia y throughput: no disponibles. La evaluación ejecutó 1.080 vuelos en un único job H200, pero no se reportan tiempos por vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ThecodebtwHGF/qwen3-4b-spacebench-sft-rule4` (este) | 4B + LoRA r=64 | No disponible | 46,11% estricto en `test-180` | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-4B-Instruct-2507` (base) | 4B | No disponible | 0,00% estricto en `test-180` | Apache 2.0 | Hugging Face |
| Profesor `rule:4` (determinista, no LLM) | No aplica | No disponible | 99,44% (179/180) | No disponible | Simulador SpaceBench |
| Modelos frontera del leaderboard (8 modelos, 12 vuelos) | No disponible | No disponible | Comparativa publicada en `spacebench-evals` | No disponible | Hugging Face (datasets) |

No hay datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría (control de bucle cerrado con LLM) más allá del base y el profesor determinista.

## Limitaciones y advertencias

- El adaptador está especializado en una única tarea (acoplamiento en SpaceBench Dock) y un único idioma (inglés); su uso fuera de ese dominio no está evaluado.
- Riesgo de alucinación: no se documenta específicamente, pero el modelo es un LLM y el modo de evaluación determinista (temperatura 0,0) mitiga la variabilidad, no la corrección.
- Sesgos conocidos: no se reportan sesgos específicos en la información disponible.
- Restricción de licencia: Apache 2.0, que permite uso comercial con atribución y sin garantías; el modelo base Qwen3-4B-Instruct-2507 también es Apache 2.0.
- Caveat de producción: el adaptador depende de un contrato de evaluación concreto (gramática `ladder16`, prompt de sistema `concise`, ventana de 4 turnos, `max_tokens=128`, `max_turns=600`); cambios en ese contrato pueden degradar el rendimiento.
- Regresión moderada en IFEval (concisión) y ligera caída en preferencia general (UltraChat, no significativa).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de competición, no un modelo ampliamente validado por la comunidad.
- No se proporcionan datos de cuantización ni de despliegue en producción; el uso en entornos reales requeriría validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThecodebtwHGF/qwen3-4b-spacebench-sft-rule4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/ThecodebtwHGF/spacebench-sft-rule4
- Logs y completions de evaluación: https://huggingface.co/datasets/ThecodebtwHGF/spacebench-evals
- Simulador SpaceBench (GitHub): https://github.com/NDilanka/spacebench/tree/3a64b68eb08573f443677389789ae2c883820f89
