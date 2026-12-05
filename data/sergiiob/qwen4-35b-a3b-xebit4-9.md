# SergiioB/Qwen4-35B-A3B-XeBit4.9

## Resumen

Qwen4-35B-A3B-XeBit4.9 es una cuantización del modelo Qwen4-35B-A3B (arquitectura MoE con capacidades de visión) realizada por el usuario SergiioB, orientada específicamente a la inferencia nativa sobre GPUs Intel Arc de arquitectura Xe2 (Battlemage). El checkpoint está empaquetado para el runtime `xe-serve v0.5.0+`, un servidor de inferencia desarrollado por el mismo autor, y emplea un formato de cuantización propietario denominado XeBit con un promedio de 4,91 bits por peso.

El modelo base es un Mixture-of-Experts de Qwen con 35.0376B de parámetros en el decoder (excluyendo la tabla PLE alojada en host/NVMe) y 3B de parámetros activos por token, según la nomenclatura A3B. Esta variante concreta ocupa 20,0 GiB en disco para los shards del decoder más 851,8 MiB del módulo de visión, y requiere 18,74 GiB de VRAM en GPU (9,39 GiB por GPU con tensor parallelism de 2). Es la variante "Standard" de una escalera de cuatro niveles de cuantización (XeBit4.3, 4.9, 6.1 y 8.6) publicada por el mismo autor.

Su relevancia es doble: por un lado, demuestra la viabilidad de ejecutar un MoE multimodal de 35B en hardware Intel Arc consumer y profesional con contextos verificados de hasta 1M de tokens en configuraciones multi-GPU; por otro, introduce técnicas de decodificación especulativa (MTP y DFlash-2) y gestión de tablas de embeddings en host que permiten alcanzar 151,1 tok/s en una sola Arc Pro B70. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con módulo de visión; pesos cuantizados en formato XeBit |
| Parámetros totales | 35.0376B en decoder (dato de la model card); 7.582.327.971 según safetensors del repo (excluye tabla PLE y visión) |
| Parámetros activos | 3B (nomenclatura A3B) |
| Longitud de contexto | 112K en 1× B60; 384K en 1× B65/B70; 256K en 2× B50; 960K en 2× B60; 1M en 2× B65/B70 (contextos verificados con KV en BF16) |
| Tipos de cuantización | XeBit4.9: W8A16 INT8 en densas y shared expert, XeBit4 en routed MoE (gate_up + down_proj), W8A16 por fila en lm_head; 4,91 bpw efectivos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards del decoder + `qwen4_vision.safetensors` + `tensor_sha256_manifest.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35B de parámetros totales y 3B activos por token, al que se añade un módulo de visión para entrada image-text-to-text. La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base original de Qwen y no se reproduce en esta ficha.

La innovación técnica de esta variante reside en la receta de cuantización y el runtime. El esquema XeBit4.9 combina INT8 (W8A16) para capas densas y el shared expert con cuantización de 4 bits para los expertos enrutados del MoE, manteniendo el lm_head en W8A16 por fila. El checkpoint incluye un manifiesto SHA-256 con verificación fail-closed de tensores. El runtime `xe-serve` incorpora decodificación especulativa mediante MTP (multi-token prediction) y DFlash-2 (drafter sin pérdida de 0,74 GiB), además de una tabla PLE (probablemente "positional lookup embeddings" o similar) almacenada en host/NVMe que se descarga aparte y se comparte entre los cuatro niveles de cuantización. También soporta un adaptador Looped experimental compatible con `sliderforthewin/Looped-Qwen4-35B-A3B`.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto de hasta 1M de tokens en configuraciones 2× B65/B70.
- Razonamiento y generación de código: la model card reporta métricas específicas sobre un corpus de código (PPL 2.164, Top-1 91.9% frente a referencia BF16).
- Visión image-text-to-text mediante el módulo `qwen4_vision.safetensors` (851,8 MiB), activable con `--vision`.
- Decodificación especulativa con MTP y DFlash-2 para acelerar la generación.
- Soporte de adaptadores Looped (experimental) para profundidad recurrente 2 o 3.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local sobre Intel Arc: el checkpoint está diseñado específicamente para GPUs Arc Xe2 (B50, B60, B65, B70, B570, B580), lo que permite desplegar un MoE de 35B en hardware Intel sin depender de CUDA. En una sola Arc Pro B70 se obtienen 111,8 tok/s en modo serial y 151,1 tok/s con DFlash-2.
- Procesamiento de documentos largos: con 384K de contexto verificado en una B65/B70 y 1M en 2× B65/B70, el modelo puede ingerir manuales técnicos, expedientes o repositorios completos en una sola pasada sin trocear.
- Análisis de imágenes con texto asociado: el pipeline image-text-to-text permite tareas de descripción, extracción de información de capturas o diagramas, con un coste de 1,0 GiB adicional de VRAM y una reducción de aproximadamente 44K tokens de KV en una sola GPU.
- Servicio de chat conversacional autoalojado: el runtime `xe-serve` expone un endpoint HTTP en el puerto 8000, adecuado para desplegar asistentes internos con contexto largo en infraestructura Intel existente.
- Asistencia de código en pipelines internos: las métricas de código (Top-1 91,9% frente a BF16) y la ventana de contexto permiten integrar el modelo en flujos de revisión o generación de código donde se requiera coherencia con un repositorio extenso.
- Evaluación e investigación de cuantización: la escalera de cuatro niveles (4.3, 4.9, 6.1, 8.6 bpw) con métricas KL, Top-1/5/10 y PPL frente a referencia BF16, publicadas con intervalos de confianza bootstrap, sirve como banco de pruebas para estudiar el impacto de la cuantización en MoE multimodales.
- Despliegue con tensor parallelism en estaciones de trabajo: con `--tp 2` sobre dos Arc Pro B70 se alcanzan 221,5 tok/s con MTP-2 y 214,8 tok/s con DFlash-2, apto para servir a varios usuarios concurrentes.

## Benchmarks y rendimiento

| Métrica | Valor (XeBit4.9) | Referencia |
|---|---|---|
| WikiText-2 KL (2.048 tok vs BF16) | 0,0749 [0,067; 0,084] | Menor es mejor |
| WikiText-2 Top-1 / Top-5 / Top-10 | 88,1% / 99,5% / 99,8% | Frente a BF16 |
| WikiText-2 PPL | 7,423 | — |
| Code KL (2.048 tok vs BF16) | 0,1351 [0,118; 0,154] | Menor es mejor |
| Code Top-1 / Top-5 / Top-10 | 91,9% / 99,4% / 99,8% | Frente a BF16 |
| Code PPL | 2,164 | — |
| Throughput 1× Arc Pro B70, serial | 111,8 tok/s | `--ngram-residency ram`, ndiff = 0 |
| Throughput 1× Arc Pro B70, MTP-2 | 114,8 tok/s | — |
| Throughput 1× Arc Pro B70, DFlash-2 | 151,1 tok/s | — |
| Throughput 2× Arc Pro B70, serial | 146,1 tok/s | `--tp 2` |
| Throughput 2× Arc Pro B70, MTP-2 | 221,5 tok/s | — |
| Throughput 2× Arc Pro B70, DFlash-2 | 214,8 tok/s | — |

Las métricas KL y Top-K son mediciones runtime con 4.096 tokens (4×512 de WikiText-2 y 4×512 de código) obtenidas con `xe-serve v0.5.0 --eval-seq-logits` frente a referencia BF16 sin cuantizar, con intervalos de confianza bootstrap del 95% con 1.000 remuestreos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM del decoder: 18,74 GiB en total; 9,39 GiB por GPU con `--tp 2`.
- VRAM adicional para visión: +1,0 GiB, con una reducción de aproximadamente 44K tokens de KV en una sola GPU.
- Disco: 20,0 GiB para shards del decoder más 851,8 MiB del módulo de visión; la tabla PLE se descarga aparte (versión completa o variante de 9,54 GiB para hosts con poca RAM o NVMe pequeño).
- GPUs soportadas: Intel Arc B50, B60, B65, B70, B570 y B580 (arquitectura Xe2 Battlemage). La B570 (10 GB) y la B580 (12 GB) en modo MoE con host-RAM están planificadas para `xe-serve v0.6.0`.
- Configuraciones verificadas: 1× B60 (112K de contexto, 128K headless, 144K con `--no-mtp`), 1× B65/B70 (384K, 336K con visión), 2× B50 (256K), 2× B60 (960K), 2× B65/B70 (1M).
- En 1× Arc Pro B50 (16 GB) se recomienda la variante experimental XeBit3 con `--no-mtp` (aproximadamente 24K de KV en BF16).
- Opciones de despliegue: exclusivamente `xe-serve v0.5.0+`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Flag `--no-mtp` para recuperar aproximadamente 0,72 GiB de VRAM en configuraciones de 24 GB (B60) o 2× B580 sin drafting MTP.
- Throughput medido: entre 111,8 y 221,5 tok/s según configuración y método de decodificación especulativa (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | bpw / VRAM | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XeBit4.9 (esta ficha) | 35B totales / 3B activos | Hasta 1M (2× B65/B70) | 4,91 bpw / 18,74 GiB | Apache 2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit4.3 | 35B totales / 3B activos | Hasta 448K (1× B65/B70) | 4,29 bpw / 16,24 GiB | Apache 2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit6.1 | 35B totales / 3B activos | Hasta 1M + visión (2× B65/B70) | 6,11 bpw / 23,66 GiB | Apache 2.0 | Intel Arc Xe2 |
| Qwen4-35B-A3B-XeBit8.6 | 35B totales / 3B activos | Hasta 896K (2× B65/B70) | 8,56 bpw / 33,58 GiB | Apache 2.0 | Intel Arc Xe2 |

Las tres alternativas son variantes del mismo autor sobre el mismo modelo base, por lo que la comparación relevante es de compromiso calidad/VRAM/contexto. XeBit4.9 ofrece mejor calidad que 4.3 (KL 0,0749 frente a 0,1165 en WikiText-2) a cambio de 2,5 GiB más de VRAM y menor contexto máximo en una sola tarjeta. XeBit6.1 mejora ligeramente la calidad (KL 0,0660) con 4,92 GiB más de VRAM. No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva del runtime `xe-serve v0.5.0+`: no es un checkpoint portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso fuera del ecosistema Intel Arc.
- Requiere descargar por separado la tabla PLE (`ngram_int8_row128.bin` o la variante de 9,54 GiB); sin ella el modelo no funciona.
- El contexto máximo depende fuertemente de la configuración de hardware: 112K en una sola B60 frente a 1M en 2× B65/B70. Planificar el despliegue en consecuencia.
- La cuantización introduce degradación medible: KL de 0,0749 en WikiText-2 y 0,1351 en código frente a BF16, con Top-1 de 88,1% y 91,9% respectivamente. Para tareas de alta precisión puede ser preferible XeBit6.1 u 8.6.
- El adaptador Looped (`--loop`) es experimental y sus deltas de KL y Top-1 frente a T=1 están dentro del ruido del benchmark.
- El soporte de B570 y B580 en modo host-RAM MoE no está disponible hasta `xe-serve v0.6.0`.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas en la información proporcionada; deben evaluarse sobre el modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de las métricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.9
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- Colección completa: https://huggingface.co/collections/SergiioB/xe-serve-qwen4-35b-a3b-arc-pro-b50-b60-b70-6b13db5dbb20ee56eb44363f
- Variante XeBit4.3: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.3
- Variante XeBit6.1: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit6.1
- Variante XeBit8.6: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit8.6
- Variante XeBit3 (B50): https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Tabla PLE compartida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Drafter DFlash-2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Adaptador Looped: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
