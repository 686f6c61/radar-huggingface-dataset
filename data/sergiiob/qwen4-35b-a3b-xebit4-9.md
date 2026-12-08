# SergiioB/Qwen4-35B-A3B-XeBit4.9

## Resumen

Qwen4-35B-A3B-XeBit4.9 es una cuantizacion de un modelo MoE multimodal (texto e imagen) de la familia Qwen4, publicada por el usuario SergiioB para su uso con el runtime `xe-serve v0.5.0` sobre GPUs Intel Arc Xe2 (Battlemage). El modelo base es Qwen/Qwen4-35B-A3B, un Mixture of Experts con 35.0376B parametros de decodificador, del que el checkpoint cuantizado conserva 7.582.327.971 parametros en safetensors (el resto se sirve desde una tabla PLE en host/NVMe). El objetivo es claro: hacer viable un modelo de esta categoria en tarjetas consumer de Intel (B50, B60, B65, B70, B580) sin renunciar a contexto largo.

La receta de cuantizacion es mixta: capas densas y shared expert en W8A16 INT8, expertos enrutados del MoE en XeBit4 (4.91 bits por peso efectivos) sobre `gate_up` y `down_proj`, y componentes sensibles (Hyper-Connections y `lm_head` por fila) en W8A16 VNNI sin perdida. El resultado ocupa 20.0 GiB en disco (mas 851.8 MiB del modulo de vision empaquetado) y 18.74 GiB de VRAM de pesos, con contextos verificados que van desde 112K tokens en una sola B60 hasta 1M en dos B65/B70.

Su relevancia ahora es doble: por un lado demuestra que es posible servir un MoE multimodal con contexto de cientos de miles de tokens en hardware Intel Arc, un nicho poco cubierto; por otro, la publicacion incluye metricas de calidad frente a referencia BF16 y velocidades medidas con `n=3`, algo poco habitual en cuantizaciones comunitarias. La licencia Apache 2.0 del modelo base facilita su adopcion comercial, aunque el runtime y el ecosistema de addons merecen revision aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal texto-imagen; el checkpoint aplica cuantizacion XeBit4 sobre expertos enrutados y W8A16 INT8 en capas densas |
| Parametros totales | 35.0376B en el decodificador (excluyendo tabla PLE en host/NVMe); 7.582.327.971 parametros almacenados en los safetensors del repo |
| Parametros activos | no disponible (el modelo base es A3B, pero no se detalla el numero exacto de parametros activos por token) |
| Longitud de contexto | Verificados: 112K en 1x B60 (128K headless, 144K con `--no-mtp`); 384K en 1x B65/B70 (336K con vision); 256K en 2x B50; 960K en 2x B60; 1M en 2x B65/B70 |
| Tipos de cuantizacion | XeBit4.9 (4.91 bits por peso efectivos) en expertos enrutados; W8A16 INT8 en densas y shared expert; W8A16 VNNI en Hyper-Connections y `lm_head` por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards de decodificador) + `qwen4_vision.safetensors` (851.8 MiB) + `tensor_sha256_manifest.json` con verificacion fail-closed |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts de tipo A3B con capacidades multimodales (pipeline `image-text-to-text`). El checkpoint de SergiioB no reentrena el modelo: aplica una receta de cuantizacion por componentes. Las capas densas y el shared expert se mantienen en W8A16 INT8, mientras que los expertos enrutados (`gate_up` y `down_proj`) se comprimen a XeBit4, logrando 4.91 bits por peso efectivos. Los modulos Hyper-Connections y el `lm_head` por fila se conservan en W8A16 VNNI sin perdida, lo que segun el autor preserva la fidelidad de las representaciones residuales y de la proyeccion de salida.

Un detalle arquitectonico relevante es la separacion de la tabla PLE (ngram table) fuera de los pesos del decodificador: se descarga aparte (`ngram_int8_row128.bin` o la version reducida `ngram_lm4_row128.bin` de 9.54 GiB) y se sirve desde host o NVMe, lo que reduce la VRAM necesaria. El runtime `xe-serve v0.5.0` aporta kernels AOT especificos para Arc Xe2, decodificacion especulativa opcional mediante DFlash-K7 (drafter de terceros con SHA-256 fijado) y un modo experimental Looped que permite reutilizar capas con profundidad 2 o 3. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el modulo `qwen4_vision.safetensors`, activable con `--vision`.
- Razonamiento multi-paso y contextos muy largos (hasta 1M tokens en configuraciones de doble GPU).
- Decodificacion especulativa con DFlash-K7 para acelerar la generacion (hasta 199 tok/s en 0K con una B70).
- Modo Looped experimental (profundidad 2 o 3) compatible con el adaptador `sliderforthewin/Looped-Qwen4-35B-A3B`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo en estacion de trabajo Intel Arc: con 384K tokens verificados en una B65/B70, se puede cargar documentacion tecnica extensa, historiales de incidencias y transcripciones completas en una sola sesion sin truncar.
- Analisis de documentos con imagenes: el modulo de vision permite procesar capturas, diagramas y documentos escaneados junto al texto, util para extraccion de datos en flujos de back office.
- Generacion de codigo en local sobre hardware consumer Intel: con 116.93 tok/s seriales en 0K y 106.08 tok/s en 8K en una B70, es viable como copiloto local para autocompletado y refactorizacion en equipos sin GPU NVIDIA.
- Procesamiento por lotes de corpus largos: el prefill de 7,728.6 tok/s en 2K y 6,419.8 tok/s en 8K permite indexar o resumir grandes volumenes de texto en pipelines offline.
- Despliegue en clústeres pequenos de Arc B50/B60: con 2x B50 se alcanzan 256K de contexto y con 2x B60 hasta 960K, adecuado para servicios internos de analisis documental con presupuesto de hardware ajustado.
- Experimentacion en investigacion de cuantizacion: la publicacion incluye metricas de KL y Top-1/5/10 frente a BF16, lo que la convierte en una referencia util para estudiar el impacto de esquemas mixtos INT8/4 bits en MoE.
- Aceleracion de inferencia con decodificacion especulativa: DFlash-K7 eleva el throughput a 199.23 tok/s en 0K y 165.76 tok/s en 8K en una B70, interesante para aplicaciones interactivas con latencia exigente.

## Benchmarks y rendimiento

Calidad medida por el autor con `xe-serve v0.5.0 --eval-seq-logits`, `n = 2,048` (4 ventanas de 512), 4,096 tokens en total, comparado contra referencia BF16 sin cuantizar:

| Dominio | Mean KL | Top-1 | Top-5 | Top-10 |
|---|---:|---:|---:|---:|
| WikiText-2 | 0.06581 | 89.16% | 99.66% | 99.95% |
| Codigo | 0.11622 | 92.58% | 99.46% | 99.76% |

Velocidad medida en silicio B70 (32 GB, 230 W), `--max-seq 12288`, `chunk=2048`, `--no-vision`, `--no-prefix-cache`, mediana de `n=3`:

| Configuracion | Prefill 2K | Prefill 8K | Serial 0K / 8K | DFlash-K7 0K / 8K |
|---|---:|---:|---:|---:|
| 1x Arc Pro B70 (TP=1, 19.48 GiB @ 12K) | 7,728.6 tok/s | 6,419.8 tok/s | 116.93 / 106.08 tok/s | 199.23 / 165.76 tok/s |
| 2x Arc Pro B70 (TP=2, 10.44 GiB/GPU @ 12K) | 8,642.6 tok/s | 7,775.0 tok/s | 140.64 / 124.84 tok/s | 221.87 / 205.26 tok/s |
| Looped T=3 (1x B70, TP=1) | 695.7 tok/s | no disponible | 60.19 tok/s | 123.90 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La carga en frio por CLI es de aproximadamente 6.86 s con `mmap-fast` PLE y 32 grafos de replay pre-grabados en unos 37 ms.

## Requisitos de hardware

- VRAM de pesos: 18.74 GiB en una sola GPU; 19.48 GiB totales a 12K con `TP=1`; 10.44 GiB por GPU a 12K con `TP=2` y `--no-vision`.
- Disco: 20.0 GiB de shards del decodificador mas 851.8 MiB de vision; la tabla PLE anade espacio aparte (9.54 GiB en la version reducida).
- GPUs soportadas: Intel Arc Xe2 Battlemage, en concreto B50, B60, B65, B70 y B580. No se menciona soporte para GPUs NVIDIA, AMD ni consumer de otras familias.
- Cabe en consumer GPU Intel: si, en B60 (24 GB), B65/B70 (32 GB) y en configuraciones dobles de B50 y B580.
- Contextos maximos por configuracion: 1x B60 112K (128K headless, 144K con `--no-mtp`); 1x B65/B70 384K (336K con vision); 2x B50 256K; 2x B60 960K; 2x B65/B70 1M.
- Despliegue: exclusivamente mediante `xe-serve v0.5.0` o superior. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Ajustes de VRAM: `--no-mtp` recupera aproximadamente 0.72 GiB en B60 y 2x B580; `--no-vision` maximiza el contexto de texto; el modo Looped T=3 anade 0.2 GiB de pesos y 16.5 KiB por token de KV (2.27 GiB a 128K).
- Throughput y latencia: ver tabla de benchmarks; la mediana serial en una B70 es de 116.93 tok/s en 0K y 106.08 tok/s en 8K, con DFlash-K7 hasta 199.23 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto verificado | Calidad WT2 (KL / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XeBit4.9 | 35.04B decodificador, 4.91 bpw | 112K (1x B60) a 1M (2x B65/B70) | 0.06581 / 89.16% | Apache 2.0 | Hugging Face, runtime xe-serve |
| Qwen4-35B-A3B-XeBit4.3 | 35.04B decodificador, 4.29 bpw | 224K (1x B60) a 448K (1x B65/B70) | 0.11106 / 85.99% | Apache 2.0 | Hugging Face, runtime xe-serve |
| Qwen4-35B-A3B (BF16 base) | 35.04B decodificador | no disponible | referencia (KL 0 por definicion) | Apache 2.0 | Hugging Face |

La comparativa interna de la escalera XeBit es la mas informativa: XeBit4.3 ocupa menos disco (17.5 GiB frente a 20.0 GiB) y permite mas contexto en una sola B60 (224K frente a 112K), pero pierde calidad (KL 0.11106 frente a 0.06581 en WikiText-2). No se dispone de datos de benchmarks frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint solo funciona con `xe-serve v0.5.0` o superior y kernels AOT especificos para Arc Xe2; no es portable a otros runtimes ni a GPUs de otras marcas.
- Requiere descargar por separado la tabla PLE (`ngram_int8_row128.bin` o `ngram_lm4_row128.bin`); sin ella el modelo no arranca correctamente.
- La cuantizacion introduce degradacion medible: KL de 0.06581 en WikiText-2 y 0.11622 en codigo frente a BF16, con Top-1 del 89.16% y 92.58% respectivamente.
- El modulo de vision consume aproximadamente 1.0 GiB adicionales de VRAM y reduce el contexto en unas 44K en configuracion de una GPU.
- El drafter DFlash-2 es de terceros (repositorio RadixArk sin archivo de licencia) y no se empaqueta; su uso queda bajo responsabilidad del operador.
- El modo Looped es experimental y su adaptador asociado tiene licencia MIT independiente.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue del modelo base en la documentacion proporcionada.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- La licencia Apache 2.0 cubre el modelo, pero conviene revisar las condiciones de los componentes de terceros (DFlash, Looped) antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.9
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion xe-serve Qwen4-35B-A3B: https://huggingface.co/collections/SergiioB/xe-serve-qwen4-35b-a3b-intel-arc-battlemage-6b13db5dbb20ee56eb44363f
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
- Guia de actualizacion v0.5.0: https://github.com/SergiioB/xe-serve/blob/main/docs/AGENT-UPGRADE-v0.5.0.md
- Tiers de cuantizacion: https://github.com/SergiioB/xe-serve/blob/main/docs/QUANTIZATION-TIERS.md
- Benchmarks: https://github.com/SergiioB/xe-serve/blob/main/docs/BENCHMARKS.md
- Tabla PLE: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Tier XeBit4.3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.3
- Adaptador Looped: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
