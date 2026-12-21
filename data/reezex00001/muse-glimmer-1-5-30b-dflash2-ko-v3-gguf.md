# reezex00001/Muse-Glimmer-1.5-30B-DFlash2-KO-v3-GGUF

## Resumen

Muse-Glimmer-1.5-30B DFlash-2 KO-v3 (GGUF) es un modelo borrador (*draft model*) para decodificación especulativa de tipo DFlash-2, publicado por el usuario reezex00001 y derivado del asistente oficial `meta-models/Muse-Glimmer-1.5-30B-assistant`. No es un modelo generativo completo: es un borrador destilado que propone bloques de tokens candidatos (`L=8`, `n_max=7`) que el modelo objetivo `Muse-Glimmer-1.5-30B` valida, acelerando la generación sin alterar la distribución de salida del modelo grande.

La variante KO-v3 se centra en coreano e inglés y en cargas de trabajo de prosa, escritura creativa, código y agentes. El autor informa de una destilación continuada con 4.369 secuencias on-policy disjuntas (2,76 veces la versión KO-v2), características ocultas de cinco capas (`[2, 14, 26, 38, 50]`) y log-probabilidades Top-32 del objetivo a `T=1.0`. El resultado se distribuye en dos GGUF de ~1,7-1,9 GB, con el repositorio completo ocupando 3,7 GB y 2.772.159.744 parámetros según los metadatos del Hub.

Su relevancia práctica es acotada pero clara: permite acelerar inferencia de un modelo de 30B en GPUs de consumo (el autor mide en una AMD RX 7900 XTX de 24 GB) con una ganancia de aproximadamente 18 % frente a la línea base sin borrador (51,76 t/s frente a 43,86 t/s en `t=0.0`, coreano), manteniendo paridad exacta de salida en modo determinista (14/14 coincidencias SHA-256).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash-2 con selector de 16 candidatos y proyecciones convolucionales dinámicas (`conv_proj`); arquitectura interna del transformer no detallada |
| Parametros totales | 2.772.159.744 (metadatos del Hub); LoRA de entrenamiento: 206,46 M (`r=160`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como propiedad del borrador; la configuración de ejemplo usa `--ctx-size 131072` sobre el modelo objetivo |
| Tipos de cuantizacion | `Q4_K_M` (36 tensores `Q4_K` + 13 `BF16` + 32 `F32`) y variante `Q4_K_M-convQ8` (36 `Q4_K` + 10 `Q8_0` en `conv_proj` + 3 `BF16` de selector + 32 `F32`); se probaron `IQ4_XS` e `IQ3_S` y se descartaron |
| Idiomas soportados | Coreano (`ko`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`), 81 tensores por archivo |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa, no un transformer generativo autónomo. Genera bloques de `L=8` tokens (`n_max=7`) de forma paralela y un selector de 16 candidatos decide qué tokens proponer, que después valida el modelo objetivo. El autor indica que el borrador se apoya en características ocultas BF16 de cinco capas del objetivo (`[2, 14, 26, 38, 50]`) y en log-probabilidades Top-32 exactas del objetivo con `kl_temp=1.0`. La variante `convQ8` cuantiza a `Q8_0` diez tensores `*.conv_proj.weight` que en el esquema estándar van en `BF16` (211 MiB a 112 MiB), con un ahorro de 99 MiB de VRAM.

El entrenamiento consistió en una destilación continuada sobre 4.369 secuencias on-policy estrictamente disjuntas del conjunto de evaluación (16 secuencias, 0 % de solapamiento), recolectadas del objetivo `Muse-Glimmer-1.5-30B-UD-Q4_K_XL`. La composición de muestreo se ajustó a la temperatura de servicio (`temp=1.0`, `top_p=0.95`): 35 % a `temp=0.9`, 15 % a `temp=0.5`, 15 % sin modo de razonamiento y el resto a `temp=0.0`. Se usó LoRA `r=160` con 206,46 M de parámetros, ponderación dinámica de posición D-PACE de SpecForge, pérdida de selector `strict` en el 100 % del entrenamiento y minería de anclas de frontera dura. El entrenamiento se realizó en una RTX 5080. El autor reporta mejoras de selección: `bb16` (aciertos Top-16 del backbone) del 60,1 % y `sel16` del 67,0 %, y un mantenimiento de código en inglés ligeramente superior al stock (`en_code` walk offline 4,63 a 4,65).

## Capacidades

- Aceleración de decodificación especulativa para `Muse-Glimmer-1.5-30B` en `llama.cpp` mediante `--spec-type draft-dflash2`.
- Generación de bloques de hasta 8 tokens con selector de 16 candidatos en paralelo.
- Soporte de muestreo probabilístico (`--spec-draft-sampling probabilistic`) y determinista (`t=0.0`).
- Enfoque en coreano para prosa, conversación, escritura creativa, contenido técnico, código y flujos agénticos; inglés como idioma secundario, con anclas de código y matemáticas en inglés.
- Compatibilidad con decodificación sin modo de razonamiento (`reasoning_effort=none`), presente en el 15 % de los datos de entrenamiento.
- No es un modelo de chat ni de razonamiento por sí mismo: no genera respuestas finales, solo propuestas que el objetivo valida.
- No incluye visión, audio ni tool calling propios; esas capacidades, si existen, residen en el modelo objetivo.

## Casos de uso

- Servicio de chat en coreano con modelo de 30B en GPU de consumo: el borrador eleva el rendimiento de 43,86 t/s a 51,76 t/s en `t=0.0` sobre una RX 7900 XTX de 24 GB, lo que permite servir conversaciones multi-turno con 128K de contexto en hardware no empresarial.
- Escritura creativa y prosa coreana en producción: con `temp=1.0` y muestreo probabilístico el autor mide hasta ~61 t/s en puerta de enlace en vivo, adecuado para generación de artículos, guiones o resúmenes largos donde el coste por token importa.
- Generación de código en inglés dentro de pipelines: el borrador mantiene la capacidad de código en inglés (`en_code` 128,52 t/s en `t=0.0`) y se integra en `llama-server` con `--jinja` para plantillas de chat.
- Flujos agénticos de varios pasos en coreano: el autor reporta 62,28 t/s en la categoría `ko_agent`, útil para bucles de razonamiento con muchas llamadas cortas donde la latencia por paso domina.
- Despliegue en estaciones de trabajo con GPU AMD RDNA3: la configuración recomendada (`--spec-draft-n-max 7`, `T=8`) está ajustada al punto dulce de `mmq_few_wmma` y reutilización de HIP Graph en ROCm 7.2.1.
- Evaluación comparativa de técnicas de decodificación especulativa: al ofrecer dos esquemas GGUF (estándar y `convQ8`) con hashes SHA-256 publicados, sirve como referencia reproducible para medir el impacto de cuantizar `conv_proj`.
- Reducción de VRAM en servidores con memoria ajustada: la variante `convQ8` libera 99 MiB de VRAM sin pérdida de paridad en `t=0.0`, relevante cuando el modelo objetivo de 14,61 GiB y la KV cache de 128K compiten por la misma GPU.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD RX 7900 XTX 24 GB, ROCm 7.2.1, `128K F16 KV` y `mmproj-Q8_0`, con objetivo `unsloth/Muse-Glimmer-1.5-30B-GGUF` `UD-Q4_K_XL` (14,61 GiB) y `llama.cpp` con `mmq_few_wmma`. Conjunto de 14 prompts privados (coreano/inglés) y 3 semillas × 6 prompts en modo sin contención.

| Borrador | Tamano | `t=0.0` 14p KO (t/s, acc %, ms/st, EN t/s) | `t=1.0` 14p KO (t/s, acc %, EN t/s) | 3x6 multilla `t=1.0` KO (t/s, acc %, ms/st, EN t/s) | Paridad sin perdida (`t=0.0`) |
|---|---:|---|---|---|---|
| KO-v2 Q4_K_M | 1.796,7 MiB | 51,39 / 15,50 % / 40,89 / 130,99 | 46,53 / 12,77 % / 105,80 | 45,48 / 12,14 % / 41,02 / 92,51 | referencia |
| KO-v3 Q4_K_M | 1.796,7 MiB | 51,46 / 15,66 % / 41,05 / 127,55 | 49,37 / 14,55 % / 107,77 | 45,82 / 12,44 % / 41,16 / 96,84 | 14/14 |
| KO-v3 Q4_K_M-convQ8 | 1.697,7 MiB | 51,76 / 15,78 % / 40,98 / 128,52 | 47,12 / 13,02 % / 110,26 | 46,28 (+1,8 %) / 12,48 % / 40,77 / 93,66 | 14/14 |

Línea base sin borrador (`NoDraft`) en el mismo hardware: 43,86 t/s. Desglose de `KO-v3 Q4_K_M-convQ8` en `t=0.0`: `ko_code` 78,88 t/s, `ko_agent` 62,28 t/s, `en_code` 128,52 t/s. Las variantes `IQ4_XS` e `IQ3_S` se descartaron por caer a 45,13 y 43,94 t/s en `t=1.0` multilla. No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) porque el modelo no es evaluable de forma independiente.

## Requisitos de hardware

- VRAM del borrador: 1,66 GiB (`convQ8`, recomendado) o 1,75 GiB (`Q4_K_M` estándar), más la memoria del modelo objetivo (`UD-Q4_K_XL`, 14,61 GiB) y de la KV cache (128K en F16 en la configuración medida).
- GPU recomendada por el autor: AMD RX 7900 XTX de 24 GB con ROCm 7.2.1; el entrenamiento se hizo en una RTX 5080.
- Cabe en GPU de consumo de 24 GB con el objetivo cuantizado a Q4 y contexto largo; no se documentan pruebas en GPUs de 8-16 GB.
- Despliegue: `llama-server` con `--spec-type draft-dflash2`, `--spec-draft-n-max 7`, `--spec-draft-p-min 0.0`, `--spec-draft-sampling probabilistic`, `--ctx-size 131072`, `--flash-attn on`, `--jinja`, `--temp 1.0 --top-p 0.95 --top-k 64`. Requiere un build de `llama.cpp` con el PR #35191 o `master` actual.
- Ajuste específico para RDNA3: `T = n_max + 1 = 8` es el punto dulce de `mmq_few_wmma` y reutilización de HIP Graph.
- Rendimiento observado: 51,76 t/s (coreano, `t=0.0`), 47,12 t/s (coreano, `t=1.0` en 14 prompts), 46,28 t/s (coreano, `t=1.0` multilla), hasta ~61 t/s en puerta de enlace en vivo.
- No se han publicado cifras de latencia o throughput en NVIDIA (A100, H100, RTX 4090).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento (t/s, KO `t=0.0`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B DFlash-2 KO-v3 `convQ8` (este) | Borrador DFlash-2 | 1,66 GiB GGUF | No aplica (hereda del objetivo) | 51,76 | Apache 2.0 | Hugging Face, 0 descargas |
| Muse-Glimmer-1.5-30B DFlash-2 KO-v3 `Q4_K_M` | Borrador DFlash-2 | 1,75 GiB GGUF | No aplica | 51,46 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B DFlash-2 KO-v2 | Borrador DFlash-2 | 1,75 GiB GGUF | No aplica | 51,39 | No disponible | Versión anterior del autor |
| `meta-models/Muse-Glimmer-1.5-30B-assistant` | Borrador oficial DFlash-2 | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `unsloth/Muse-Glimmer-1.5-30B-GGUF` | Modelo objetivo cuantizado | 14,61 GiB (`UD-Q4_K_XL`) | 131.072 en la configuración medida | 43,86 (sin borrador) | No disponible | Hugging Face |

La comparación directa con borradores de otros fabricantes (EAGLE, Medusa, borradores de DeepSeek o Qwen) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un borrador no oficial: no proviene del equipo que publica `Muse-Glimmer-1.5-30B` y no tiene validación externa más allá de las mediciones del autor.
- Solo funciona con el modelo objetivo `Muse-Glimmer-1.5-30B` y requiere un build de `llama.cpp` con soporte DFlash-2 (`--spec-type draft-dflash2`, PR #35191); en versiones sin ese soporte no carga.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin adopción ni revisión comunitaria.
- El entrenamiento se hizo exclusivamente sobre datos generados por el propio objetivo (`UD-Q4_K_XL`); el comportamiento con otros cuantizados del objetivo no está documentado.
- La aceleración es sensible a la configuración: `p_min > 0` degrada el rendimiento porque el selector de 16 candidatos genera el bloque en paralelo, y `n_max` distinto de 7 puede empeorar la latencia en RDNA3.
- Las cuantizaciones de baja precisión (`IQ4_XS`, `IQ3_S`) reducen la tasa de aceptación en `t=1.0` y se desaconsejan.
- La licencia Apache 2.0 se aplica al artefacto GGUF; las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` no están detalladas en la información disponible y deben verificarse antes de uso comercial.
- Cobertura lingüística limitada a coreano e inglés; el rendimiento en otros idiomas no se ha medido.
- La paridad sin pérdida (14/14 en SHA-256) solo está verificada en modo determinista `t=0.0`; en `t=1.0` el muestreo probabilístico puede cambiar la salida respecto a la línea base sin borrador.
- El autor no publica métricas de sesgo, alucinación ni robustez; al ser un borrador validado por el objetivo, los sesgos del modelo final son los del objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/reezex00001/Muse-Glimmer-1.5-30B-DFlash2-KO-v3-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente oficial (borrador de referencia): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- GGUF del objetivo: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- PR de `llama.cpp` para DFlash-2: #35191 (repositorio `llama.cpp`)
