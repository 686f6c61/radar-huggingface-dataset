# nyshone/Muse-Glimmer-1.5-30B-Uncensored-IQ4R-S-V4-DF2-Radiance

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-IQ4R-S-V4-DF2-Radiance es una cuantizacion en formato `.rad` (Radiance) del modelo multimodal de 30.000 millones de parametros `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, que a su vez es una ablation direccional del modelo base `meta-models/Muse-Glimmer-1.5-30B`. El recipiente llega a 16,61 GiB de pesos (1.261 tensores, vocabulario de 202.048 entradas) y esta disenado para caber integramente en los 16 GB de VRAM de las AMD Radeon RX 9070 / RX 9070 XT (arquitectura RDNA4, `gfx1201`).

La pieza clave es la combinacion de cuantizacion IQ4R-S-V4 con un drafter DFlash2 de decodificacion especulativa y una cache KV en `i8` que cubre los 262.144 tokens de contexto completos sin spill a RAM o disco. La calibracion GPTQ se hace con los Hessianos BF16 del dataset `hobeee/Muse-Glimmer-1.5-30B-Radiance-Calib` (2,33 millones de tokens) y el autor publica la receta exacta (`iq4r-s-v4-calib.recipe`).

Es relevante porque demuestra un caso real de inferencia multimodal de 30B en una GPU de consumo AMD con motor ROCm, algo historicamente dificil en el ecosistema open source, y porque documenta cifras medibles de throughput (125 t/s ponderados de decode, 1.000–1.784 t/s de prefill en frio) a 212 W de limite de potencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (trunk de texto + vision tower de 62 unidades) con drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 30B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (100% cubiertos por cache KV `i8`, 262.176 slots) |
| Tipos de cuantizacion | IQ4R-S-V4 sobre base GPTQ/TCQ-16: atencion (`q`, `k`, `v`, `gate`) en `u4` TCQ-16 (`fwht128`, `tcq_order=1`); atencion `output` en `u4` TCQ-16 (`group=128`, escala `bf16`, `dyn=1`); MLPs (`ffn_gate_up`, `ffn_down`) en `u3` TCQ-16; `lm_head` en `i8` RTN simetrico; `token_embd` en BF16; vision tower en `i8`; drafter en `u3` TCQ-16 con cabeza `u2` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (RAD2), 1.261 tensores, 16,61 GiB (16,60 GiB de pesos). No es GGUF ni safetensors ni compatible directamente con vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal con torre de vision de 62 unidades, mas un drafter DFlash2 empaquetado con `max_spec: 15`. La cuantizacion es multi-esquema: GPTQ con calibracion Hessiana sobre las cinco proyecciones de atencion (`q`, `k`, `v`, `gate`, `output`) combinado con trellis TCQ-16 en los MLPs, y `i8` en la cabeza de salida y la torre de vision. Esta mezcla baja el trunk residente en VRAM a 12,26 GiB mientras la `token_embd` (2,50 GiB en BF16) y la torre de vision (1,82 GiB en `i8`) se offloadean a RAM fijada en host, totalizando 4,33 GiB de pool de host.

La calibracion usa los 365 Hessianos BF16 `RADGRAM2` del dataset `hobeee/Muse-Glimmer-1.5-30B-Radiance-Calib`, que contiene 2,33 millones de tokens con mezcla de codigo agentico, razonamiento y matematicas, documentos legales, contexto largo de 16K a 188K y autogeneraciones del propio modelo en BF16. No hay datos publicados sobre cantidad de tokens de preentrenamiento, composicion del dataset original ni si el modelo base se entreno con RLHF o DPO. La ablation direccional (`uncensored`, `abliterated`) viene heredada del modelo base `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, no es un trabajo adicional de este recipiente.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con separacion de fases de pensamiento y respuesta.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de vision cuantizada en `i8`.
- Generacion de codigo, depuracion de algoritmos y reescritura de codigo (el autor publica resultados en tareas `cpp_lru`, `algo_debug`, `peak_rewrite`, `hex`).
- Razonamiento matematico y de contexto largo (hasta 262.144 tokens).
- Decodificacion especulativa integrada con DFlash2 (`max_spec: 15`) y aceptacion de borradores de 18,8% a 39,1% segun configuracion.
- Soporte de tool calling y function calling: no confirmado en la model card. No hay evidencia directa en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: mencionado solo como categoria de calibracion ("agentic coding"); no se detalla soporte conversacional de agentes.
- Modo thinking y decodificacion con traversal hibrido habilitado, que mejora el throughput de razonamiento un 19,7%.

## Casos de uso

- Inferencia local multimodal en una GPU de consumo AMD: el recipiente cabe completo en 16 GB de VRAM con 262K de contexto, lo que permite desplegar un modelo de 30B con vision en una RX 9070 XT sin depender de GPU de datacenter.
- Generacion y reescritura de codigo en local: los benchmarks del autor muestran 189,9 t/s de decode y 1.784 t/s de prefill en `peak_rewrite`, con 305,0 t/s en fase de respuesta; es adecuado para tareas interactivas de edicion de codigo donde la latencia percibida importa.
- Depuracion de algoritmos con razonamiento largo: la tarea `algo_debug` genera 2.655 tokens (1.500 de thinking + 1.155 de respuesta) con 92,0 t/s de throughput total, suficiente para mantener un ciclo de pensar-y-responder de varios segundos en un entorno de desarrollo.
- Analisis de documentos de contexto largo: los 262.176 slots de KV cache en `i8` y el conjunto de calibracion que incluye contexto de 16K a 188K apuntan a un uso en resumen y QA sobre documentos extensos sin truncar.
- Investigacion sobre cuantizacion de bajo bit: la receta `iq4r-s-v4-calib.recipe` publicada actua como referencia reproducible para estudiar IQ4R-S-V4 con GPTQ trellis y calibracion completa de atencion.
- Estudio de decodificacion especulativa en hardware ROCm: las tablas de `draft accept` (18,8% a 39,1%) y de throughput por configuracion son un banco de pruebas para investigar trade-offs entre `spec`, traversal y modo hibrido.
- Evaluacion de modelos sin refusals en entornos de investigacion controlados: el modelo hereda la ablation direccional, por lo que es util para estudios de seguridad comparativos sobre jailbreaks y alineacion, siempre con moderacion propia.

## Benchmarks y rendimiento

Mediciones del autor en RX 9070 XT 16 GB (`gfx1201`, limite de potencia 212 W, `-50 mV`, PCIe 5.0 x16), Ryzen 7 7800X3D, 62 GiB DDR5, Fedora 45 KDE, ROCm 7.2, Radiance `v2.14.0`, 262K de contexto, KV en `i8`, `max-num-batched-tokens: 2048`, `temp: 1.0`, `top-p: 0.95`, `top-k: 64`, `min-p: 0.0`.

| Configuracion (`max_tokens: 8192`) | Decode ponderado | Thinking | Respuesta | Peak rewrite | Draft accept |
|---|---:|---:|---:|---:|---:|
| Baseline (`spec=15, rep=1.05, hybrid off`) | 113,8 t/s | 84,7 t/s | 161,5 t/s | 153,0 t/s | 18,8% |
| `spec=15, traversal, hybrid off` | 113,9 t/s | 88,6 t/s | 175,1 t/s | 159,7 t/s | 19,0% |
| `spec=7, traversal, hybrid off` | 117,5 t/s | 99,5 t/s | 148,9 t/s | 144,9 t/s | 39,1% |
| Recomendada (`spec=15, traversal, hybrid on`) | 125,0 t/s (+9,8%) | 101,4 t/s (+19,7%) | 167,5 t/s | 189,9 t/s (+24,1%) | 21,5% |

| Tarea (config recomendada) | Prompt / Output | Decode total | Thinking | Respuesta | Prefill en frio |
|---|---:|---:|---:|---:|---:|
| `cpp_lru` (media) | 183 / 1.742 (r=803, a=939) | 146,0 t/s | 93,0 t/s | 285,5 t/s | 1.045 t/s |
| `algo_debug` (media) | 191 / 2.655 (r=1.500, a=1.155) | 92,0 t/s | 77,1 t/s | 123,0 t/s | 1.070 t/s |
| `peak_rewrite` (media) | 479 / 1.723 (r=1.078, a=645) | 189,9 t/s | 155,0 t/s | 305,0 t/s | 1.784 t/s |
| `hex` (baja) | 178 / 1.495 (r=676, a=819) | 147,2 t/s | 136,1 t/s | 157,9 t/s | 1.001 t/s |

Nota adicional del autor: en un barrido independiente de dos semillas, la configuracion recomendada obtuvo 113,0 t/s de decode ponderado (+23,6%), 100,1 t/s en thinking (+25,3%) y 162,4 t/s en rewrite (+48,2%) frente al baseline. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 12,26 GiB para pesos estaticos residentes (trunk + DFlash2), 1,77 GiB de cache KV en `i8` para los 262K completos, 786,39 MiB de arena de activacion con `max-num-batched-tokens: 2048`. Total en VRAM por debajo de 16 GiB con 448,11 MiB de holgura no utilizable (785 MiB libres asentados frente a un objetivo de 132 MiB).
- RAM de host: 4,33 GiB de pool fijado con 2,50 GiB de `token_embd` en BF16 y 1,82 GiB de torre de vision en `i8`.
- GPU recomendadas: AMD Radeon RX 9070 XT 16 GiB (`gfx1201`) como objetivo principal; RX 9070 16 GiB (misma arquitectura) como alternativa. El autor no ha validado otras GPU.
- Cabe en consumer GPU: si, en las RX 9070 / RX 9070 XT de 16 GiB bajo ROCm 7.2 y Radiance `v2.14.0`. No hay datos de compatibilidad con NVIDIA ni con APUs.
- Opciones de despliegue: exclusivamente Radiance `v2.14.0+` (proyecto en Codeberg). El autor indicia explicitamente que el recipiente `.rad` no es GGUF, safetensors ni compatible con vLLM, por lo que llama.cpp, Ollama y TGI no lo cargan.
- Latencia y throughput: carga en 4,4 s (0 warnings, 0 errores). Prefill en frio entre 1.001 y 1.784 t/s. Decode entre 92 y 190 t/s segun tarea, a 212 W de limite (TBP por defecto de la tarjeta es 304 W, por lo que una tarjeta sin cap deberia ir algo mas rapido).
- Convivencia con escritorio: con 448 MiB de holgura por encima del headroom de 96 MiB, una sesion grafica ligera puede caber manteniendo 262K; si el compositor o el navegador consumen mas de 450–600 MiB extra, hay que bajar `max-model-len` a 196.608 (192K) o 131.072 (128K). El autor conduce el display por la iGPU con 321 MiB de sobrecoste de driver/contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-IQ4R-S-V4-DF2-Radiance (este) | 30B | 262K | `.rad` / Radiance v2.14.0+ | Apache 2.0 | 16,61 GiB de recipiente, optimizado para RX 9070 XT |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | no disponible | no disponible | Modelo base cuantizado; incluye la ablation direccional |
| meta-models/Muse-Glimmer-1.5-30B-assistant | 30B | no disponible | no disponible | no disponible | Modelo de referencia del que deriva la ablation |

No hay datos publicados en la informacion proporcionada para otros modelos de la misma categoria (30B multimodal cuantizado a 4 bits para GPU de consumo); la comparativa queda limitada a la cadena de modelos base y derivados. Números comparativos de rendimiento con alternativas como Qwen2.5-VL o Llama 3.2 Vision no estan disponibles.

## Limitaciones y advertencias

- Ausencia de refusals: el modelo base ha sido sometido a ablation direccional que elimina sus mecanismos de rechazo. Debe aplicarse moderacion externa si se expone a usuarios finales. El autor lo advierte explicitamente en la model card.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad ni de calibracion publicadas; ademas, al tratarse de una cuantizacion agresiva a `u3`/`u4` con trellis, la degradacion respecto al BF16 puede ser no uniforme entre tareas.
- Idiomas soportados no documentados: no hay confirmacion de cobertura multilingue ni de calidad por idioma.
- Formato propietario de motor: el recipiente `.rad` solo lo carga Radiance `v2.14.0+`, un proyecto en Codeberg con soporte centrado en ROCm/RDNA4. No es portable a llama.cpp, Ollama, vLLM ni TGI.
- Dependencia de hardware AMD: las cifras de rendimiento y la memoria calibrada son especificas de la RX 9070 XT (`gfx1201`) bajo ROCm 7.2. La tarjeta admite un modo de comparticion de VRAM con escritorio, pero el margen real (448 MiB de holgura) obliga a reducir contexto si el entorno grafico es pesado.
- Repo sin adopcion: 0 descargas y 0 likes en el momento de la consulta, publicado hoy; no hay validacion independiente de los numeros del autor.
- Licencia Apache 2.0 declarada en la model card, pero el modelo base tiene su propia licencia no detallada en esta informacion; conviene verificar la cadena de licencias antes de uso comercial.
- Parametros tecnicos de entrenamiento (tokens, dataset, RLHF/DPO) no documentados: imposible evaluar el origen de los datos ni posibles sesgos de entrenamiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/nyshone/Muse-Glimmer-1.5-30B-Uncensored-IQ4R-S-V4-DF2-Radiance
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base referencia del asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Dataset de calibracion: https://huggingface.co/datasets/hobeee/Muse-Glimmer-1.5-30B-Radiance-Calib
- Repositorio del motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Receta de cuantizacion incluida en el repo: `iq4r-s-v4-calib.recipe`
