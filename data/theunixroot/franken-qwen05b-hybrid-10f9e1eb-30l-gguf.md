# Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L-GGUF

## Resumen

`franken-qwen05b-hybrid-10f9e1eb-30L-GGUF` es un modelo derivado por fusión evolutiva sin gradientes (*zero-gradient evolutionary frankenmerge*) creado por el usuario Theunixroot a partir de dos modelos base de Qwen: `Qwen/Qwen2.5-0.5B-Instruct` y `Qwen/Qwen2.5-Coder-0.5B-Instruct`. No se entrena desde cero: se parte de un backbone `Coder` de 24 capas al que se le insertan bucles recurrentes, se fusionan capas lineales con pesos mezclados de `Instruct` y `Coder`, se eliminan capas y se refinan parámetros de escala (`alpha_attn`, `alpha_mlp`) mediante un proceso evolutivo autónomo ejecutado en una única NVIDIA GeForce GTX 1050 de 2 GB (Pascal `sm_61`), con coste cero en API.

El resultado es un transformer de arquitectura Qwen2 con 30 capas y 583.507.072 parámetros totales según metadatos del Hub (el autor indica ~575M en la model card). Su interés radica en que combina dos comportamientos que ninguno de los modelos base tiene simultáneamente: el techo de generación de JSON estricto de `Instruct` (9/12 = 75,0%) y la capacidad nativa de autocompletado FIM de `Coder` (7/18 = 38,9%). En la evaluación ciega G3 (44 casos) obtiene 21/44 = 47,7%, frente a 17/44 (38,6%) de `Qwen2.5-0.5B-Instruct` y 16/44 (36,4%) de `Qwen2.5-Coder-0.5B-Instruct`.

Se publica en formato GGUF con tres cuantizaciones (BF16, Q8_0 y Q4_K_M) y también existe un repositorio en safetensors BF16 con paridad de exportación verificada (`max_abs_diff = 0.0`, `tokens_match = true` sin `trust_remote_code`). Es relevante como ejemplo reproducible de evolución de arquitecturas con recursos mínimos y como modelo pequeño para tareas de FIM y salida JSON estructurada en entornos con poca VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (`Qwen2ForCausalLM`) con 30 capas; backbone `Coder` con bucles recurrentes, fusiones lineales `Instruct`/`Coder` y dos subcapas podadas a cero |
| Parámetros totales | 583.507.072 (metadatos del Hub); ~575M según la model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `-c 4096` |
| Tipos de cuantización | BF16, Q8_0 y Q4_K_M en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors BF16 en `Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L` |

## Arquitectura y entrenamiento

No hay entrenamiento con gradientes. El modelo se obtiene por evolución de genomas de arquitectura mediante la herramienta `franken-evo` (`genome_id: 10f9e1eb174d3038`). La anatomía final consta de 30 pasos: 27 capas puras de `Coder`, 0 capas puras de `Instruct`, 3 fusiones `LINEAR(Instruct, Coder)` en el microcircuito recurrente `L4-L5` y 7 pasos en bucle (`loop_1`, `loop_2`, `loop_4`, `loop_6`). Además, `Coder:L18` se elimina por completo (`step[24]=Coder:L17` pasa a `step[25]=Coder:L19`) y dos subcapas quedan podadas a cero exacto: `step[7].alpha_mlp=0.0` (`down_proj`) y `step[8].alpha_attn=0.0` (`o_proj`).

La fusión lineal del microcircuito mezcla aproximadamente un 66-70% de pesos de `Instruct` y un 30-34% de `Coder` (`t=0.3024` y `t=0.3444`). La lineage documentada es: `base_coder` (24L) → `insert_loop` (25L) → `continuous_refine` (25L) → `insert_loop` (27L) → `prune_layer` (26L) → `insert_loop` (28L) → `blend_linear` (28L) → `continuous_refine` (28L) → `insert_loop` (31L) → `prune_layer` (30L) → `continuous_refine` (30L). Se indican como `SINK` las capas 0, 1 y la 29 (`Coder:L23`). Los parámetros evolucionados son los factores de escala de atención y MLP, no los pesos completos de las capas originales.

No hay datos de tokens de entrenamiento, composición de dataset ni fases de RLHF o DPO porque el modelo no se entrena. El autor advierte que `Qwen2ForCausalLM` y `llama.cpp` siguen ejecutando las matrices `o_proj`/`down_proj` puestas a cero con el coste completo de 30 capas (lo que explica el menor throughput frente a un modelo de 24 capas).

## Capacidades

- Generación de texto conversacional con plantilla de chat nativa Qwen2.5 (`<|im_start|>`/`<|im_end|>`).
- Generación de JSON estricto: alcanza 9/12 (75,0%) en G3 JSON, igualando a `Qwen2.5-0.5B-Instruct` y muy por encima del 0% de `Qwen2.5-Coder-0.5B-Instruct`.
- Autocompletado FIM nativo con las etiquetas `fim_prefix`, `fim_suffix` y `fim_middle`: 7/18 (38,9%) en G3 FIM.
- Completado de código y tareas de middleware/FIM, heredando el backbone `Coder`.
- Sin soporte confirmado de tool calling ni function calling en la model card.
- Capacidad de agentes y razonamiento multi-paso no evaluada ni documentada.
- Soporte multilingüe no documentado.
- No dispone de visión, audio ni modo de razonamiento extendido.
- En la línea de evaluación "Evo Formal" (22 casos) rinde peor que los base: 6/22 (27,3%) frente a 11/22 de `Instruct` y 10/22 de `Coder`.

## Casos de uso

- Autocompletado FIM en editores: usar las etiquetas `fim_prefix`/`fim_suffix`/`fim_middle` en un plugin de IDE o servidor `llama-server` para sugerir finalizaciones de código corto sobre una ventana de 4096 tokens.
- Generación de salida JSON estructurada: invocar el chat template con el system prompt de generador JSON del autor (`"raw JSON generator API… ONLY valid JSON"`) para parsear extracciones y respuestas de API sin postprocesado membranoso.
- Servicio local en GPU de 2 GB: desplegar la cuantización Q4_K_M (437,22 MiB) con `llama-server -ngl 99` en máquinas sin VRAM suficiente para modelos de 1B o 3B, por ejemplo en portátiles o estaciones de trabajo antiguas con Pascal.
- Clasificación y extracción de campos como tarea de soporte: combinar FIM y modo JSON para transformar fragmentos de código o logs en registros estructurados en una pipeline de bajo coste.
- Evaluación de arquitecturas de fusión: usar el genoma y la lineage publicados como caso de referencia reproducible para estudios de pruning, bucles y mezclas lineales de pesos.
- Prototipado rápido de middleware de ayuda a la programación en CI: ejecutar smoke tests FIM y JSON automáticamente con las métricas documentadas para regresión de cuantizaciones.

## Benchmarks y rendimiento

Evaluaciones locales y deterministas (temperatura 0) con la suite `holdout_suite.json` aislada por AST. N=44 → 1 caso = 2,27 puntos.

| Modelo | Capas | Evo (84) | Evo FIM (36) | Evo JSON (26) | Evo Formal (22) | G3 (44) | G3 FIM (18) | G3 JSON (12) | G3 Formal (14) | Gap Evo→G3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Qwen2.5-0.5B-Instruct` | 24 | 30/84 (35,7%) | 0/36 (0,0%) | 19/26 (73,1%) | 11/22 (50,0%) | 17/44 (38,6%) | 2/18 (11,1%) | **9/12 (75,0%)** | 6/14 (42,9%) | +2,9 pts |
| `Qwen2.5-Coder-0.5B-Instruct` | 24 | 33/84 (39,3%) | **23/36 (63,9%)** | 0/26 (0,0%) | 10/22 (45,5%) | 16/44 (36,4%) | 8/18 (44,4%) | 0/12 (0,0%) | 8/14 (57,1%) | -2,9 pts |
| `franken-qwen05b-hybrid-10f9e1eb-30L` | 30 | **42/84 (50,0%)** | 18/36 (50,0%) | 18/26 (69,2%) | 6/22 (27,3%) | **21/44 (47,7%)** | 7/18 (38,9%) | **9/12 (75,0%)** | 5/14 (35,7%) | -2,3 pts |

Rendimiento de inferencia en GTX 1050 (CUDA 12.4, `-ngl 99`, `llama.cpp b13723`):

| Fichero | Cuantización | Tamaño (MiB) | pp512 (tok/s) | tg128 (tok/s) | Smoke FIM (`fibonacci`) | Smoke JSON |
|---|---|---:|---:|---:|---|---|
| `…-bf16.gguf` | BF16 | 1118,80 | — | — | No ejecutado en Pascal `sm_61` | No ejecutado en Pascal `sm_61` |
| `…-q8_0.gguf` | Q8_0 | 597,19 | 2395,72 ± 2,32 | 71,48 ± 0,33 | FAIL (`AssertionError`, off-by-one en `range(2, n)`) | PASS |
| `…-q4_k_m.gguf` | Q4_K_M | 437,22 | 2170,45 ± 13,61 | 90,34 ± 0,24 | FAIL (`AssertionError`, off-by-one en `range(2, n)`) | PASS |

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 437,22 MiB y Q8_0 597,19 MiB; BF16 requiere 1118,80 MiB. Con overhead de KV cache para 4096 tokens, la GTX 1050 de 2 GB ejecuta Q8_0 y Q4_K_M con `-ngl 99`.
- GPU recomendadas: cualquier GPU con Pascal `sm_61` o superior para Q8_0/Q4_K_M; BF16 queda marcado como "archival / Ampere+" en la model card, no probado en Pascal.
- Cabe en GPU consumer: sí; probado en NVIDIA GeForce GTX 1050 (2 GB). También cabría en GPU integradas discretas equivalentes con 2 GB o más en cuantizaciones Q4_K_M.
- Opciones de despliegue: `llama.cpp`/`llama-server` (ejemplo `llama-server -m …-q4_k_m.gguf --host 127.0.0.1 --port 8081 -c 4096 -ngl 99`), Ollama y otros runners GGUF; el repositorio en safetensors BF16 permite cargar con `Qwen2ForCausalLM` sin `trust_remote_code`.
- Latencia y throughput: 2170,45 tok/s en prefill (`pp512`) y 90,34 tok/s en generación (`tg128`) con Q4_K_M; 2395,72 tok/s y 71,48 tok/s respectivamente con Q8_0, medidos en GTX 1050.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | G3 (44) | G3 FIM | G3 JSON | Licencia |
|---|---:|---:|---|---:|---:|---:|---|
| `franken-qwen05b-hybrid-10f9e1eb-30L` | 583,5M | 30 | No disponible (ejemplo con `-c 4096`) | 47,7% | 38,9% | 75,0% | Apache 2.0 |
| `Qwen2.5-0.5B-Instruct` | No disponible en la información | 24 | No disponible | 38,6% | 11,1% | 75,0% | Apache 2.0 |
| `Qwen2.5-Coder-0.5B-Instruct` | No disponible en la información | 24 | No disponible | 36,4% | 44,4% | 0,0% | Apache 2.0 |

No se dispone de datos para comparar con otros modelos de 0,5B fuera de los dos base citados.

## Limitaciones y advertencias

- El modelo es una fusión evolutiva: procede de dos modelos base bajo Apache 2.0, pero no se documenta validación de sesgos ni de robustez fuera de la suite `holdout_suite.json` de 44 casos.
- Riesgo de alucinación no medido; el tamaño de 0,5B limita la fiabilidad en tareas abiertas.
- En la línea "Evo Formal" cae al 27,3% (6/22), notablemente por debajo de los base (50,0% y 45,5%): no es adecuado para tareas formales o matemáticas.
- El smoke test de FIM falla en ambos artículos cuantizados (`AssertionError`, off-by-one en `range(2, n)` de `fibonacci`), aunque la suite G3 FIM sí obtenga 7/18; el comportamiento de FIM fuera de esa distribución no está garantizado.
- Las matrices `o_proj`/`down_proj` podadas a cero se siguen computando con el coste de 30 capas en `Qwen2ForCausalLM` y `llama.cpp`, reduciendo throughput frente a un 24L.
- No se documentan idiomas soportados; el contexto no se confirma más allá del ejemplo de 4096 tokens.
- Los niveles de cuantización BF16 no se probaron en Pascal `sm_61`; requeriría Ampere o superior.
- La model card no incluye smoke test FIM JSON exhaustivo por cuantización; el JSON estricto sí pasa el smoke test.
- El uso comercial está permitido por Apache 2.0, pero al no documentarse las condiciones de entrenamiento heredadas de los base debe asumirse las obligaciones de las licencias originales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L-GGUF
- Repositorio safetensors BF16: https://huggingface.co/Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L
- Herramienta `franken-evo`: https://github.com/TheUnixRoot/franken-evo
- Modelo base `Qwen2.5-0.5B-Instruct`: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base `Qwen2.5-Coder-0.5B-Instruct`: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
