# reezex00001/Muse-Glimmer-1.5-30B-DFlash2-KO-v2-GGUF

## Resumen

Muse-Glimmer-1.5-30B DFlash-2 KO-v2 (GGUF) es un modelo borrador (*draft model*) de decodificación especulativa en formato GGUF para llama.cpp, publicado por el usuario reezex00001 como derivado no oficial de la familia meta-models/Muse-Glimmer-1.5-30B. No es un modelo generativo completo: es un drafter DFlash-2 destilado de forma continuada con foco en coreano, que se acopla al modelo objetivo Muse-Glimmer-1.5-30B (en cuantizaciones GGUF como UD-Q4_K_XL) para acelerar la generación en cargas de prosa, escritura creativa, código y agentes.

El componente tiene 2.772.159.744 parámetros según los metadatos del Hub y ocupa 1,88 GB en el archivo Q4_K_M, con una arquitectura de 81 tensores (36 Q4_K, 13 BF16 y 32 F32) que replica byte a byte el esquema del drafter oficial DFlash-2 de Muse-Glimmer-1.5-30B, de modo que se puede sustituir directamente en llama.cpp. Su relevancia actual reside en que mejora la tasa de aceptación de la decodificación especulativa en coreano a temperatura 1.0 sin alterar la distribución final de salida del modelo objetivo.

La ficha se centra en el drafter y, cuando procede, en la familia base a la que acompaña; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa DFlash-2 (selector de 16 candidatos, conv_proj y conv_base) sobre el modelo objetivo Muse-Glimmer-1.5-30B; esquema de 81 tensores |
| Parametros totales | 2.772.159.744 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del drafter; los ejemplos de despliegue usan 131.072 tokens de contexto del modelo objetivo |
| Tipos de cuantizacion | Q4_K_M (36 tensores Q4_K, 13 BF16, 32 F32) |
| Idiomas soportados | Coreano (ko) y inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El drafter sigue la arquitectura DFlash-2 de decodificación especulativa por bloques: en cada paso propone un bloque de hasta `n_max=7` tokens más un ancla (`L=8`), que el modelo objetivo verifica en paralelo. El selector de 16 candidatos funciona como una retícula que se evalúa de forma conjunta para todo el bloque, razón por la cual el autor recomienda `--spec-draft-p-min 0.0` (un corte temprano degrada el rendimiento). La destilación se realizó sobre 1.600 secuencias on-policy generadas por Muse-Glimmer-1.5-30B-UD-Q4_K_XL, con mezcla de coreano (creativa, prosa, técnica, código y agentes) y anclas de código y matemáticas en inglés.

El procedimiento de entrenamiento combina destilación KL sobre las Top-32 probabilidades log suaves del objetivo (`T=1.0`), extracción de características ocultas BF16 de cinco capas (`[2, 14, 26, 38, 50]`), ponderación dinámica de posiciones D-PACE de SpecForge, currículo de selector `replace → strict`, minería de anclas de frontera dura y LoRA con rango 128 más códecs del selector, normas y conv_base en FP32. El entrenamiento se ejecutó en una RTX 5080. La verificación de pérdida nula se realizó con `temp=0.0` sobre 14 prompts held-out con coincidencia SHA-256 en 14 de 14 casos.

## Capacidades

- No genera texto de forma autónoma: actúa como drafter que propone tokens para que el modelo objetivo Muse-Glimmer-1.5-30B los verifique.
- Acelera la decodificación especulativa en llama.cpp mediante `--spec-type draft-dflash2`.
- Especializado en coreano: prosa, escritura creativa, texto técnico, código y flujos agénticos.
- Mantiene anclas de código y matemáticas en inglés.
- Compatible con muestreo probabilístico (`--spec-draft-sampling probabilistic`) y con decodificación determinista (`temp=0.0`).
- Interoperable con el servidor `llama-server` y con la API compatible con OpenAI de llama.cpp (`endpoints_compatible`).
- No incorpora capacidades de visión, audio ni tool calling propias; estas dependen del modelo objetivo.

## Casos de uso

- Servicio de chat en coreano con llama-server: cargando el objetivo UD-Q4_K_XL y este drafter con `--spec-type draft-dflash2`, se obtiene un aumento medido del 6,2 % en tokens por segundo a `temp=1.0` frente al drafter oficial, con 16,82 % de aceptación en coreano.
- Escritura creativa y prosa en coreano: el ajuste Soft-KL a `T=1.0` eleva la aceptación en `ko_creative` un 9,8 % (33,46 frente a 30,46 t/s en `temp=0.0`), lo que lo hace adecuado para generación literaria de longitud media.
- Asistentes de código en coreano e inglés: la tasa de aceptación en `ko_code` (58,99 t/s) y `en_code` (90,57 t/s, +5,4 % sobre stock) lo hace útil en pipelines de autocompletado y revisión de código.
- Agentes multi-paso en coreano: los flujos agénticos (`ko_agent`, 45,46 t/s) se benefician de la aceleración sin cambiar la distribución de salida del objetivo.
- Despliegue en GPU de consumo de 24 GB: con objetivo UD-Q4_K_XL (14,61 GiB), drafter Q4_K_M (1,88 GB), `mmproj-Q8_0` y KV en F16 de 128K, quedan unos 2,87 GiB libres en una RX 7900 XTX.
- Sustitución directa (*drop-in*) del drafter oficial: al compartir esquema de 81 tensores, se puede reemplazar el archivo `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` sin cambios de configuración en llama.cpp.
- Evaluación de decodificación especulativa en investigación: sirve como caso reproducible de destilación Soft-KL con D-PACE y currículo de selector para comparar recetas de destilación de drafters.

## Benchmarks y rendimiento

Mediciones del autor en AMD RX 7900 XTX 24 GB con ROCm 7.2.1, KV en F16 de 128K y `mmproj-Q8_0` en GPU, sobre objetivo `unsloth/Muse-Glimmer-1.5-30B-GGUF` UD-Q4_K_XL (14,61 GiB) y 14 prompts held-out en coreano e inglés.

A `temp=1.0` (`top_p=0.95`, `top_k=64`, 3 semillas × 6 prompts = 18 ejecuciones):

| Drafter | Coreano ponderado 15 ejec. (tok/s) | Aceptación coreano (`n_max=7`) | Código inglés 3 ejec. (tok/s) | Frente a stock |
|---|---:|---:|---:|---:|
| Stock DFlash-2 (Q4_K_M) | 39,27 | 14,77 % | 67,66 | referencia |
| KO-v1 (Hard-CE) | 38,55 | 14,31 % | 69,65 | -1,8 % |
| KO-v2 (Soft-KL@T=1.0 + D-PACE) | 41,72 | 16,82 % | 67,73 | +6,2 % (+8,2 % frente a KO-v1) |

A `temp=0.0` (14 prompts held-out, verificación sin pérdida):

| Configuración | Coreano ponderado | Aceptación | ko_prose | ko_tech | ko_creative | ko_code | ko_agent | en_code |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sin drafter | 38,22 t/s | — | 38,26 | 38,26 | 38,22 | 38,25 | 38,04 | 38,31 |
| Stock DFlash-2 (Q4_K_M) | 39,08 t/s | 14,85 % | 37,50 | 42,24 | 30,46 | 57,13 | 46,12 | 85,96 |
| KO-v1 DFlash-2 (build optimizado) | 40,52 t/s | 15,63 % | 38,92 | 43,02 | 31,70 | 58,12 | 47,22 | 87,85 |
| KO-v2 DFlash-2 (build optimizado) | 40,91 t/s | 15,75 % | 38,75 | 42,71 | 33,46 (+9,8 %) | 58,99 | 45,46 | 90,57 (+5,4 %) |

Nota del autor: el denominador de aceptación es `n_max=7` por paso; un 16,8 % equivale a unos 2,18 tokens por paso (1,18 de drafter más 1 del objetivo), aproximadamente un 59 % de aceptación en términos de `n=2` MTP. El build optimizado añade omisión de `lm_head` en pos-0 y batching H2D (unos +1,4 % sin pérdida). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM del drafter: 1,88 GB en Q4_K_M; el conjunto completo (objetivo UD-Q4_K_XL 14,61 GiB + drafter + `mmproj-Q8_0` + KV F16 de 128K) deja unos 2,87 GiB libres en 24 GB.
- GPU recomendadas: AMD RX 7900 XTX 24 GB (medido con ROCm 7.2.1); el autor menciona RDNA3 como objetivo de optimización de kernels para `T=8`.
- Cabe en GPU de consumo de 24 GB; no hay datos para GPU de 16 GB o menos con contexto de 128K.
- Despliegue: llama.cpp con soporte de `--spec-type draft-dflash2` (PR #35191 o `master` reciente) mediante `llama-server`; requiere `--flash-attn on`, `--jinja`, `--spec-draft-n-max 7`, `--spec-draft-p-min 0.0` y `--spec-draft-sampling probabilistic`.
- Throughput medido: 41,72 tok/s en coreano a `temp=1.0` y hasta 90,57 tok/s en código inglés a `temp=0.0` sobre RX 7900 XTX.
- Entrenamiento del drafter realizado en una RTX 5080.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento coreano (tok/s, temp=1.0) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| KO-v2 (este) | 2,77 B | No disponible | 41,72 | Apache 2.0 | GGUF en Hub |
| Stock DFlash-2 Muse-Glimmer-1.5-30B | No disponible | No disponible | 39,27 | Apache 2.0 (según el repo) | GGUF oficial |
| KO-v1 (Hard-CE) | No disponible | No disponible | 38,55 | Apache 2.0 | GGUF en Hub |
| Sin drafter (objetivo UD-Q4_K_XL) | 30 B (objetivo) | 131.072 en ejemplo | 38,22 (temp=0.0) | Apache 2.0 | GGUF en Hub |

La comparativa se limita a los drafters de la misma familia porque no se dispone de datos de drafters DFlash-2 de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un drafter, no un modelo completo: no puede usarse sin el modelo objetivo Muse-Glimmer-1.5-30B.
- Publicación no oficial: el autor es un usuario independiente y el modelo es una destilación continuada no avalada por meta-models.
- Requiere una build de llama.cpp con soporte de `draft-dflash2` (PR #35191 o `master` reciente); versiones anteriores no lo cargarán.
- Los benchmarks proceden de un único entorno (RX 7900 XTX, ROCm 7.2.1) y de 14 prompts held-out; no hay validación independiente ni en otras GPU.
- El foco es coreano e inglés; no hay datos de rendimiento en otros idiomas.
- La ganancia en código inglés a `temp=1.0` es prácticamente nula (67,73 frente a 67,66 tok/s) y en `ko_agent` a `temp=0.0` es inferior a stock (45,46 frente a 46,12 t/s).
- La decodificación especulativa no altera la distribución final del objetivo, pero sí el coste de memoria y la complejidad operativa.
- Licencia Apache 2.0 declarada en el repo; conviene verificar las condiciones del modelo base antes de uso comercial.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo, no evaluados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reezex00001/Muse-Glimmer-1.5-30B-DFlash2-KO-v2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente (origen del drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- GGUF derivado de referencia: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- PR de llama.cpp para DFlash-2: PR #35191 (referenciado en la model card, sin URL directa en la información disponible)
