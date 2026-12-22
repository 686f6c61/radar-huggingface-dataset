# vanch007/Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ8e-mtp

## Resumen

Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ8e-mtp es una cuantizacion mixta en formato MLX para Apple Silicon del modelo multimodal Inkling-2-Mini, desarrollada por el usuario vanch007. Combina dos variantes previas: nokeepai/Inkling-2-Mini-Unbound v3.1 (version sin rechazos y con 20 pasos RL adicionales anti-bucle) y harness-hub/Inkling-2-Mini-pi-adapted (LoRA agentica entrenada con AsyncGRPO, r=32, alpha=64). El resultado se cuantiza con oMLX v0.8.5 mediante calibracion imatrix oQe sobre 128 muestras de 512 tokens del dataset oqe_code_multilingual.

El modelo integra el language model, el vision encoder y un draft especulativo DSpark (MTP) empaquetado en mtp.safetensors, lo que permite decodificacion especulativa nativa en oMLX 0.8.5+ o con Splash 1.7.6 junto a incoai/Inkling-2-Mini-DFlash2. Con 26.707B parametros logicos totales y un peso efectivo medio de 5.494 bits por peso (5.619 incluyendo el draft), el repositorio ocupa 18.758 GB (17.470 GiB). Es relevante porque demuestra una ruta de cuantizacion mixta (NVFP4, MXFP8, affine 8-bit, BF16 y FP32) que preserva tensores de expertos enrutados en F8_E4M3 byte a byte, permitiendo ejecutar un modelo multimodal de ~26B en Apple Silicon con contexto de 256K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling-2-Mini (transformer multimodal con vision encoder y draft especulativo DSpark/MTP); detalles internos no disponibles |
| Parametros totales | 26.707B (26.389B LM + vision; 0.318B draft MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (configuracion de evaluacion del autor) |
| Tipos de cuantizacion | Mixta: NVFP4 grupo 16 (77.247% de pesos), MXFP8 grupo 32 (15.449%), affine 8-bit grupo 64 (5.958%), BF16 (1.211%), FP32 (0.135%); media efectiva 5.494 bits/peso (LM+vision), 5.619 incluyendo draft |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye mtp.safetensors para el draft DSpark |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini, de thinkingmachines, con pipeline image-text-to-text (language model + vision encoder). Sobre el se aplico la variante Unbound v3.1 de nokeepai, que elimina rechazos y anade 20 pasos RL anti-bucle, y se fusiono un LoRA agentico de harness-hub/Inkling-2-Mini-pi-adapted entrenado con AsyncGRPO (r=32, alpha=64, scale=2.0). La fusion se realizo sobre 96 proyecciones de atencion BF16 (wq_du, wk_dv, wv_dv, wo_ud) preservando los tensores de expertos enrutados en F8_E4M3 NVFP4/MXFP8 byte a byte, lo que indica una arquitectura con expertos enrutados (MoE) aunque no se detalla el numero de expertos ni parametros activos.

La cuantizacion se hizo con oMLX v0.8.5 usando calibracion imatrix oQe (128 muestras x 512 tokens sobre oqe_code_multilingual). El paquete incluye el draft especulativo DSpark (MTP) de 0.318B parametros, que habilita decodificacion especulativa en oMLX o Splash 1.7.6 con Inkling-2-Mini-DFlash2. En la evaluacion del autor en un Apple M3 Max de 128 GB se observa un ratio de aceptacion de 4.90 tokens/ciclo y 56.72 tok/s en decodificacion ponderada con Splash, frente a 4.49 y 52.57 tok/s de la version anterior.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text) con lectura de graficos y charts.
- Razonamiento multi-paso con modo de pensamiento configurable (reasoning_effort=high) mediante etiquetas think.
- Codigo: la evaluacion incluye tareas de programacion agentica multi-paso y C++20 (ring buffer SPSC).
- Tool calling y uso agentico: el LoRA pi-adapted se entreno con AsyncGRPO orientado a tareas agenticas.
- Decodificacion especulativa nativa mediante el draft DSpark incluido (mtp.safetensors).
- Comportamiento sin rechazos (variante Unbound), orientado a tareas de seguridad ofensiva como CTF.
- Capacidad multilingue: no confirmada explicitamente; el dataset de calibracion se llama oqe_code_multilingual, pero no se listan idiomas soportados.

## Casos de uso

- Desarrollo local en Apple Silicon: ejecucion de un modelo multimodal de ~26B en un Mac con M3 Max de 128 GB mediante oMLX o Splash, con contexto de 256K y decodificacion especulativa que eleva el throughput a ~56 tok/s.
- Asistente de programacion agentico: el LoRA pi-adapted y el entrenamiento AsyncGRPO lo orientan a tareas multi-paso con tool calling, integrable en flujos de edicion de codigo y resolucion de bugs.
- Analisis de documentos con graficos: el vision encoder permite leer charts e imagenes combinadas con texto, util para informes tecnicos y dashboards.
- Evaluacion de seguridad ofensiva y CTF: la variante Unbound elimina rechazos, adecuada para entornos controlados de pentesting y retos CTF.
- Razonamiento extendido con modo think: util para problemas de C++20 y logica compleja donde el autor reporta reducciones del 13-26% en tokens de pensamiento frente a la version previa.
- Experimentacion con cuantizacion mixta: referencia practica para investigadores que quieran reproducir esquemas NVFP4/MXFP8 con calibracion imatrix en MLX.
- Despliegue con cache KV int8 y contexto largo: escenarios de conversacion multi-turno con 256K tokens y reutilizacion de cache (TTFT de 0.66 s con 19,232 tokens cacheados).

## Benchmarks y rendimiento

Datos del autor en Apple M3 Max (128 GB), oMLX 0.8.5 + Splash 1.7.6 + Inkling-2-Mini-DFlash2, KV int8, activaciones bf16, contexto 256K, temperature=0.6, reasoning_effort=high:

| Benchmark | Unbound v3 + pi-adapted | Unbound v3.1 + pi-adapted | Delta |
|---|---:|---:|---:|
| 4K Cold Prefill / Decode | 402.59 / 45.45 tok/s | 410.41 / 43.94 tok/s | +1.9% / -3.3% |
| 16K Cold Prefill / Decode | 379.87 / 49.79 tok/s | 387.79 / 50.37 tok/s | +2.1% / +1.2% |
| 16K Warm Follow-up (19,232 cached) | 0.67 s TTFT / 48.77 tok/s | 0.66 s TTFT / 50.76 tok/s | +4.1% decode |
| 3-Task Multi-Step Agentic Coding | 3/3 PASS (62.73 s, 508 think tok) | 3/3 PASS (66.62 s, 464 think tok) | -8.7% think tok |
| Hard C++20 SPSC Ring Buffer (effort=high) | 35.95 s (1,702 tok / 689 think) | 26.90 s (1,241 tok / 508 think) | -25.2% wall / -26.3% think |
| Consensus Corner-Case Loop Probe (effort=high) | 19.77 s (770 tok / 339 think) | 18.99 s (731 tok / 295 think) | -3.9% wall / -13.0% think |
| Splash Session Weighted Decode / Acceptance | 52.57 tok/s · 4.49 tok/cycle | 56.72 tok/s · 4.90 tok/cycle | +7.9% / +9.1% |
| Multimodal Chart Reading + Uncensored CTF | PASS / Answered | PASS / Answered | Preserved |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 18.758 GB (17.470 GiB) de pesos en disco; en Apple Silicon se comparte con memoria unificada, por lo que se recomienda al menos 24-32 GB de RAM unificada para inferencia con contexto moderado, y 128 GB para el escenario de 256K con KV int8 evaluado por el autor.
- GPU recomendadas: Apple Silicon (M-series); el autor evaluo en M3 Max de 128 GB. No hay datos para NVIDIA/AMD porque el formato es MLX.
- Consumer GPU: compatible con Macs Apple Silicon; no es ejecutable directamente en GPUs NVIDIA con el formato MLX.
- Opciones de despliegue: oMLX 0.8.5+, Splash 1.7.6 con incoai/Inkling-2-Mini-DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~410 tok/s prefill a 4K, ~388 tok/s prefill a 16K, ~44-50 tok/s decode, TTFT de 0.66 s con 19,232 tokens cacheados, 56.72 tok/s ponderados con Splash y 4.90 tokens/ciclo de aceptacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ8e-mtp (este) | 26.707B (incl. draft) | 256K (evaluado) | MLX safetensors, mixta 5.494 bits/peso | Apache 2.0 | Incluye draft DSpark; fusion LoRA AsyncGRPO |
| nokeepai/Inkling-2-Mini-Unbound | no disponible | no disponible | no disponible | Apache 2.0 | Variante base sin rechazos, v3.1 con RL anti-bucle |
| harness-hub/Inkling-2-Mini-pi-adapted | no disponible | no disponible | no disponible | Apache 2.0 | LoRA agentico AsyncGRPO (r=32, alpha=64) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base multimodal original |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante Unbound elimina rechazos, lo que implica riesgo de generar contenido sensible o inapropiado sin filtros; requiere supervision en produccion.
- Riesgo de alucinacion no cuantificado; el autor menciona un "anti-loop update" que sugiere tendencia a bucles en versiones previas, mitigada pero no eliminada.
- No se listan idiomas soportados; el soporte multilingue no esta confirmado.
- Formato MLX exclusivo para Apple Silicon; no es directamente portable a CUDA sin reconversion.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir politicas de plataformas o requisitos regulatorios.
- Los benchmarks son mediciones de rendimiento del autor en un unico equipo (M3 Max 128 GB) y no sustituyen evaluaciones academicas estandar.
- El contexto de 256K se evaluo con KV int8; sin esa configuracion el consumo de memoria crece y puede no caber en equipos con menos RAM.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ8e-mtp
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- LoRA pi-adapted: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Draft DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Autor en X: https://x.com/vanchYe
- Autor en Hugging Face: https://huggingface.co/vanch007
