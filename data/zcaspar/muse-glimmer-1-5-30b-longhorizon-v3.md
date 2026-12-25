# zcaspar/Muse-Glimmer-1.5-30B-LongHorizon-v3

## Resumen

Muse-Glimmer-1.5-30B-LongHorizon-v3 es un ajuste fino (fine-tune) bajo licencia Apache-2.0 del modelo `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario `zcaspar` en Hugging Face. Su objetivo principal es resolver la "paralisis de planificacion" que provoca timeouts en el modo `xhigh` del modelo original cuando se enfrenta a tareas agénticas de codigo y terminal de horizonte largo. El modelo mantiene intactas la vision multimodal (`mmproj`) y la decodificacion especulativa DFlash-2 del modelo base.

El ajuste se realizo con LoRA BF16 de rango 32 (209,58 M de parametros entrenables, el 0,70 % del backbone de texto) y se apoya en un pipeline de tres etapas: destilacion de eficiencia de razonamiento (SFT) sobre trayectorias propias y de `nvidia/SWE-Hero-openhands-trajectories`, DPO+RPO iterativo multi-turno con pares contrastivos de `nebius/SWE-rebench-openhands-trajectories`, y una cuantizacion calibrada Q4_K_M con `llama-imatrix`. El repositorio publica GGUF de 16 GB (recomendado), un adaptador LoRA en GGUF de 400 MB y el adaptador original en PEFT.

La relevancia practica viene de sus propios numeros: en Terminal-Bench 2.1 obtiene 62/89 (69,66 %) en un GB10 local con Q4_K_M y coste cero de API, y en un benchmark cerrado de 30 tareas de largo horizonte pasa de 22/30 (73,33 %) con el base a 27/30 (90,00 %), con un tiempo mediano de resolucion 2,29 veces menor. El contexto exacto, los idiomas de produccion y los parametros activos (si los hubiera) no estan documentados en el material proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del base `meta-models/Muse-Glimmer-1.5-30B` (detalles de capas y atencion no disponibles) |
| Parametros totales | No disponible (el ID indica 30B; el recuento de parametros de HF no esta verificado y no se debe inferir tamano de pesos por el) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (imatrix, 4,86 BPW, 16,94 GB); el base se usa en INT4-Q4_K y BF16 para entrenamiento |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M empaquetado y LoRA GGUF), safetensors/PEFT (adaptador BF16) |
| Parametros entrenables (LoRA) | 209,58 M (r=32, alpha=64; 0,70 % del backbone, `vision_trainable=0`) |

| Fichero del repositorio | Tamano | Uso |
|---|---|---|
| `Muse-Glimmer-1.5-30B-LongHorizon-v3-Q4_K_M.gguf` | 16 GB | GGUF fusionado con imatrix Q4_K_M, recomendado |
| `lora-gguf/Muse-Glimmer-1.5-30B-LongHorizon-v3-lora.gguf` | 400 MB | Adaptador LoRA aplicable con `--lora` sobre `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` |
| `lora-peft/` | 800 MB | Adaptador PEFT BF16 original |

Tamano total del repositorio: 18,2 GB.

## Arquitectura y entrenamiento

No se documenta la arquitectura interna del base `meta-models/Muse-Glimmer-1.5-30B`, por lo que no se puede confirmar si es un transformer denso o MoE, ni su ventana de contexto, ni su configuracion de capas. Si se confirma que el modelo soporta una "torre" multimodal `mmproj`, que el ajuste deja intacta (`vision_trainable=0`) y que se valido en QA de imagen independiente y en la tarea `code-from-image` de Terminal-Bench 2.1. Tambien se mantiene operativa la decodificacion especulativa DFlash-2, con tasas de aceptacion en el rango 0,46-0,49 y velocidad de generacion (`tg`) en torno a 66-77 tokens/s en un GB10.

El entrenamiento consta de tres etapas. Primero, SFT de destilacion de eficiencia de razonamiento: 50 % de trayectorias propias correctas de Muse Glimmer en Python, Go y Rust destiladas a `xhigh`, y 50 % de trayectorias de `nvidia/SWE-Hero-openhands-trajectories` traducidas al esquema de 4 tools de `pi` (`read`, `edit`, `write`, `bash`), con mascara de perdida solo en el asistente, `lr=3e-5` y 30 pasos de optimizador. Despues, dos rondas de DPO+RPO multi-turno contrastando ejecuciones resueltas y concisas frente a ejecuciones atascadas, con monologo desbocado o sin resolver, combinando RFT on-policy con pares de `nebius/SWE-rebench-openhands-trajectories` de la misma instancia; se aplica el logit softcapping exacto de Muse Glimmer (`T * tanh(logits * mult / T)`), `beta=2.5`, `rpo=0.30 -> 0.35` y `lr=6e-6 -> 4e-6`. Finalmente, se fusiono el LoRA `iter3_dpo` en BF16, se calibro `llama-imatrix` sobre texto de codigo y agentico y se cuantizo a Q4_K_M (4,86 BPW). Todo se ejecuto end-to-end en un unico NVIDIA GB10 / DGX Spark.

## Capacidades

- Generacion de texto conversacional orientada a codigo y tareas de terminal.
- Razonamiento de horizonte largo: planificacion, edicion multiarchivo, ejecucion de comandos y depuracion iterativa.
- Soporte de tool calling con el esquema de 4 herramientas de `pi` (`read`, `edit`, `write`, `bash`) empleado en el entrenamiento.
- Uso en entornos agénticos con evaluador externo tipo Harbor (`--agent pi`, `reasoning_effort=xhigh`, `timeout_multiplier=1.0`).
- Vision multimodal heredada del base mediante `mmproj` sin reentrenar la torre de vision (validado en `code-from-image` y en QA de imagen independiente).
- Poliglota para codigo en Python, Go, Rust, OCaml y C.
- Modo de razonamiento `xhigh` con timeouts recurrentes mitigados por el ajuste (principal objetivo del fine-tune).
- No hay soporte documentado de audio ni de otras modalidades, ni datos de capacidades multilingues distintas del ingles.

## Casos de uso

- Agentes de codigo en terminal: el modelo ejecuta bucles multi-paso con `read`/`edit`/`write`/`bash` sobre repositorios varios. Su combinacion de 90 % de 30 tareas cerradas y 2,29x de tiempo mediano menor frente al base lo hace adecuado para pipelines de tareas largas donde el timeout es el cuello de botella.
- Automatizacion de resolucion de bugs en CI/CD: al integrarse como agente de Harbor o de un entorno equivalente, el modelo puede intentar refactorizaciones o fixes concretos verificados por tests (`HIDE_TESTS=1` en los evals propios), reduciendo la tasa de fallo por bloqueo.
- Mantenimiento de codigo poliglota: cubre Python, Go, Rust, OCaml y C, con casos probados como `compile-compcert`, `fix-ocaml-gc` o `polyglot-rust-c`, por lo que sirve para servicios donde convergen varios lenguajes.
- Analisis diferencial y criptografico: pasa `feal-differential-cryptanalysis` y `prove-plus-comm` en Terminal-Bench 2.1, lo que lo hace util en tareas de verificacion formal y analisis de seguridad en entornos aislados.
- Analisis de imagenes de codigo: al conservar `mmproj`, puede extraer codigo de capturas (`code-from-image`) y responder QA sobre imagenes pequenas sin perder rendimiento en texto.
- Orquestacion multi-turno con pocas herramientas: el entrenamiento con exact assistant-only masking y DPO sobre esquemas de 4 tools permite desplegarlo como agente interno con herramientas acotadas, por ejemplo `read`/`edit`/`write`/`bash` en un sandbox de desarrollo.
- Inferencia local sin coste de API: los evals se ejecutaron sobre un GB10 con Q4_K_M y `$0` de coste, por lo que es viable como asistente local de larga duracion en maquinas con VRAM suficiente.

## Benchmarks y rendimiento

### Terminal-Bench 2.1 (Harbor 0.31.0, 89 tareas, dataset `sha256:7d7bdc1c…`, k=1, `pi`, `xhigh`, NVIDIA GB10, Q4_K_M)

| Metrica | Valor |
|---|---:|
| Estricto conservador (89/89, tres errores upstream como 0) | 62/89 (69,66 %) |
| Solo tareas ejecutables (86/86) | 62/86 (72,09 %) |
| Media Harbor (85 con veredor) | 62/85 (72,94 %) |
| Tiempo mediano por tarea (incluye build de contenedor) | 451,0 s |
| Tokens totales (entrada / cacheados / salida) | 55,29 M / 53,69 M (97,1 %) / 1,14 M |

Aviso de transparencia del autor: cada tarea es `k=1`, mientras que las filas oficiales del ranking usan `k=5`; tres tareas (`fix-git`, `qemu-alpine-ssh`, `qemu-startup`) fallan en el build del Dockerfile upstream y se cuentan como 0; el run uso compilacion Docker nativa ARM64 con `--force-build`. No hay solapamiento de entrenamiento con Terminal-Bench 2.1.

### Benchmark privado de 30 tareas agénticas (`pi`, `xhigh`, tope de 600 s)

| Checkpoint | Suite A (/18) | Suite B (/12) | Total (/30) | % | Tiempo mediano | Aceptacion DFlash-2 / `tg` |
|---|---:|---:|---:|---:|---:|---:|
| Base stock `Muse-Glimmer-1.5-30B-INT4-Q4_K` | 10/18 | 12/12 | 22/30 | 73,33 % | 370,1 s | 0,473 / 77,0 t/s |
| Iter 2A (SFT de eficiencia, LoRA) | 12/18 | 11/12 | 23/30 | 76,67 % | 249,2 s | 0,480 / 66,6 t/s |
| Iter 2B (DPO+RPO #1, LoRA) | 14/18 | 12/12 | 26/30 | 86,67 % | 161,0 s | 0,461 / 65,8 t/s |
| Iter 3 (DPO+RPO #2, LoRA) | 15/18 | 12/12 | 27/30 | 90,00 % | 237,1 s | 0,489 / 68,7 t/s |
| LongHorizon-v3 (imatrix Q4_K_M, publicado) | 15/18 | 12/12 | 27/30 | 90,00 % | 161,8 s | 0,475 / 71,4 t/s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de conocimiento en la informacion disponible.

## Requisitos de hardware

- El peso publicado en Q4_K_M ocupa 16,94 GB (4,86 BPW), por lo que ninguna GPU consumer de 16 GB o menos lo puede cargar completo con contexto usable; es necesario un minimo de 24 GB en una RTX 4090 o similar (el modelo + KV cache cabe con margen limitado).
- Las pruebas del autor se hicieron sobre un NVIDIA GB10 / DGX Spark de memoria unificada, alcanzando 97,1 % de aciertos en cache KV en el run de Terminal-Bench 2.1.
- El adaptador LoRA GGUF de 400 MB se aplica sobre `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, opcion mas ligera que el GGUF fusionado; no se han dado requisitos de memoria del adaptador por separado.
- Opciones de despliegue: `llama.cpp` es el runtime de referencia (soporta `--lora` sobre GGUF, DFlash-2 speculative decoding e imatrix Q4_K_M). No se documentan configuraciones para vLLM, TGI ni Ollama.
- Latencia y throughput medidos: 66-77 t/s de generacion (`tg`) y tiempo mediano de 161,8 s por tarea en el benchmark privado de 30 tareas; 451,0 s de mediana incluyendo build de contenedor en Terminal-Bench 2.1.
- Vision: el `mmproj` del base debe servirse junto al modelo para usar capacidades visuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fuente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zcaspar/Muse-Glimmer-1.5-30B-LongHorizon-v3` | 30B (ID; no verificado) | No disponible | TB 2.1: 62/89 (estricto); suite privada 27/30 | Apache 2.0 | GGUF + LoRA GGUF + PEFT |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 30B (ID) | No disponible | Suite privada 22/30 (73,33 %) en INT4-Q4_K | No disponible en el material | BF16 base + `mmproj` |
| `Muse-Glimmer-1.5-30B` + DPO+RPO iterativo (Iter 3) | 30B (ID) | No disponible | Suite privada 27/30 con tiempo mediano 237,1 s | Apache 2.0 | LoRA (no publicado como GGUF fusionado) |
| Otros modelos de codigo agéntico de tamano ~30B | No disponible | No disponible | No hay comparativa publicada por el autor | No disponible | No disponible |

No se ofrecen comparativas contra otros modelos de terceros en el material proporcionado.

## Limitaciones y advertencias

- Solo se ha documentado soporte de ingles; el comportamiento en castellano u otros idiomas no esta evaluado.
- El recuento de parametros en Hugging Face no esta verificado; no se debe asumir tamano de pesos, VRAM ni contexto a partir del ID `30B`.
- Los benchmarks del autor usan `k=1` por tarea en Terminal-Bench 2.1, frente a `k=5` oficial; los resultados pueden ser optimistas y no son directamente comparables con el ranking.
- En el run de Terminal-Bench, 3 de las 89 tareas tienen errores upstream de build y se cuentan como 0; el 62/89 (69,66 %) asume esa convencion conservadora.
- Las cifras de la suite de 30 tareas provienen de un benchmark privado del autor, no auditado publicamente.
- El modelo hereda sesgos y riesgos de alucinacion del base; no hay estudios de seguridad, alineacion ni red-teaming publicados.
- Aunque la licencia es Apache 2.0, la disponibilidad y los terminos del modelo base `meta-models/Muse-Glimmer-1.5-30B` no se detallan, por lo que conviene verificarlos antes de un uso comercial.
- El ajuste se ejecuto en un unico GB10; no se han reportado pruebas en GPU NVIDIA con CUDA x86_64 ni en otros backends diferentes de `llama.cpp`.
- La cuantizacion Q4_K_M introduce perdida respecto al BF16; las cifras del benchmark privado base se midieron en INT4-Q4_K, no en BF16.
- No se documentan politicas de prompt, formatos de chat ni longitud de contexto; el despliegue debe validar la plantilla de prompt esperada por el base.

## Enlaces

- Hugging Face: https://huggingface.co/zcaspar/Muse-Glimmer-1.5-30B-LongHorizon-v3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Resumen de evals de Terminal-Bench 2.1: `evals/tb21_pi_longhorizon_v3_summary.json` (dentro del repositorio)
- Dataset de trayectorias: `nvidia/SWE-Hero-openhands-trajectories`
- Dataset de pares para DPO/RPO: `nebius/SWE-rebench-openhands-trajectories`
- Evaluador mencionado: Harbor 0.31.0 y Terminal-Bench 2.1 (`terminal-bench/terminal-bench-2-1`)
