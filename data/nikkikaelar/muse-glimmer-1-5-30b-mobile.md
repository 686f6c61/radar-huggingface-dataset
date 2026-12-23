# nikkikaelar/muse-glimmer-1.5-30b-mobile

## Resumen

Muse Glimmer 1.5 30B Mobile es una compilación cuantizada y podada del modelo base Muse-Glimmer-1.5-30B (desarrollado por meta-models), publicada por nikkikaelar bajo el paraguas del proyecto ANTIMEME Systemworks. Su objetivo es comprimir un modelo de 30B (23.601.769.984 parámetros según metadatos del Hub) hasta un GGUF de 8.685 GB en disco (8.384 GB residentes en RAM) que quepa en un teléfono Android de 16 GB, manteniendo una retención funcional completa (16/16 tareas) respecto al profesor cuantizado Q4_K_S.

La técnica combina poda estructurada Wanda sobre SwiGLU con refit ridge, manteniendo las 52 capas del modelo original en lugar de eliminar capas, más cuantización IQ2_M con imatrix de WikiText-2 (64 chunks) y QAD (quantization-aware distillation) con calibración disjunta. El resultado es un modelo de texto en inglés con ventana de contexto operativa de 4096 tokens (con atención SWA-2048 en el modelo base) que logra 112.05 tok/s en base y 222.82 tok/s con decodificación especulativa DFlash-2 sobre una RTX 5090.

Es relevante ahora porque demuestra que un modelo de 30B puede ejecutarse en hardware móvil con calidad funcional intacta en tool calling y código, aunque con un coste de perplejidad del +24.8% respecto al profesor. La release v2 corrige problemas de solapamiento calibración/evaluación de la v1 y elimina los GGUF rotos de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con SwiGLU y atención SWA-2048 (52 capas, 19968 de ancho en el profesor; podado a 15872 en este build) |
| Parametros totales | 23.601.769.984 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración recomendada); SWA-2048 en el modelo base |
| Tipos de cuantizacion | IQ2_M (build principal); Q4_K_S (profesor de control); QAD empaquetado (variantes APK) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también empaquetado QAD para PyTorch Triton |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer de 52 capas con activación SwiGLU y atención de ventana deslizante SWA-2048, según los detalles que expone la model card del derivado. La versión móvil aplica poda Wanda sobre las matrices SwiGLU con refit ridge, reduciendo el ancho de 19968 a 15872 sin eliminar capas: el autor verifica que mantener las 52 capas con poda de ancho supera a la eliminación de capas en ambos niveles de compresión. Sobre el modelo podado se aplica cuantización IQ2_M con una imatrix calculada sobre 64 chunks de WikiText-2, y se compara con QAD (quantization-aware distillation) usando conjuntos disjuntos de calibración y evaluación.

El pipeline de evaluación se ejecutó con llama.cpp b13578 y con PyTorch Triton para las variantes QAD. La decodificación especulativa DFlash-2 de Meta se usa como drafter con `--spec-draft-n-max 15`, logrando un factor de aceleración de 1.99x con una tasa de aceptación del 23.4% en el build IQ2_M. La release v2 corrige el solapamiento entre calibración y evaluación de la v1 y retira los GGUF de 12 GB que estaban rotos.

## Capacidades

- Generación de texto en inglés con ventana de contexto de 4096 tokens.
- Tool calling y function calling: 8/8 tareas JSON de tool calling superadas en la suite de evaluación.
- Generación de código Python: 4/4 tareas de código superadas.
- Razonamiento multi-paso con ventana de atención deslizante: 4/4 sondas SWA-2048 hasta 4102 tokens.
- Decodificación especulativa DFlash-2 integrada con llama.cpp para acelerar la inferencia.
- Capacidad de visión presente en el modelo base (1.460 GB de pesos de visión), pero descargada por defecto en la configuración móvil.
- Modo conversacional (pipeline_tag text-generation, tag conversational).
- Sin capacidades de audio ni multilingües declaradas (solo inglés).

## Casos de uso

- Asistente de tool calling en móvil: el modelo supera 8/8 tareas JSON de tool calling con 4096 tokens de contexto, lo que permite integrarlo en asistentes Android que invocan APIs locales mediante function calling sin salir del dispositivo.
- Generación de código en el dispositivo: 4/4 tareas Python superadas, adecuado para autocompletado y generación de scripts en editores móviles o entornos de desarrollo ligeros donde no hay conectividad.
- Chat conversacional offline en Android de 16 GB: con 8.384 GB residentes y 6.22 tok/s estimados en Snapdragon 8 Elite Gen 2, es viable para conversaciones multi-turno sin red.
- Evaluación de compresión de modelos: el repositorio incluye `data/results_summary.json`, `data/eval_*.json` y `data/ablation_*.json` con métricas canónicas, útil para investigadores que estudian el compromiso entre poda de ancho, bits y retención funcional.
- Prototipado de decodificación especulativa: la integración con DFlash-2 y el drafter `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` sirven como referencia reproducible para medir speedups de speculative decoding en llama.cpp.
- Despliegue en escritorio con llama-server: el comando documentado con `-ngl 99 -fa on --mmap` permite servir el modelo en una RTX 5090 a 112.05 tok/s base y 222.82 tok/s con DFlash-2 para pruebas de integración antes de portar a móvil.
- Investigación de QAD con calibración disjunta: las variantes `android_ultra` y `universal_12gb` documentan el efecto de QAD sobre KL y perplejidad, útiles como línea base para métodos de cuantización consciente de la destilación.

## Benchmarks y rendimiento

Suite congelada de n=16 tareas (8 tool calls JSON, 4 tareas Python, 4 sondas SWA-2048 hasta 4102 tokens, 6 pasajes held-out), n=570 tokens, ejecutada con llama.cpp b13578.

| Build | Runtime | Tool (n=8) | Code (n=4) | SWA (n=4) | Total (n=16) | Func Delta | Held-Out PPL (Delta) | KL nats [95% CI] | Top-1 / Top-5 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Teacher w19968 Q4_K_S | llama.cpp b13578 | 8/8 | 4/4 | 4/4 | 16/16 | 0.0% (ref) | 2.4497 +/- 0.2106 | ref | ref |
| w15872-IQ2_M.gguf (clean) | llama.cpp b13578 | 8/8 | 4/4 | 4/4 | 16/16 | 0.0% | 3.0566 (+24.8%) | n/a | n/a |
| w9216-IQ2_XS (neg. ctrl) | llama.cpp b13578 | 0/8 | 2/4 | 4/4 | 6/16 | -62.5% | 5.9164 (+141.5%) | n/a | n/a |
| w7168-IQ2_M (neg. ctrl) | llama.cpp b13578 | 0/8 | 0/4 | 3/4 | 3/16 | -81.2% | 7.2975 (+197.9%) | n/a | n/a |
| android_ultra Pre-QAD (v2) | PyTorch Triton | 8/8 | 4/4 | 4/4 | 16/16 | 0.0% | 7.44 (+29.7%) | 0.3027 [0.269, 0.340] | 78.4% / 96.7% |
| android_ultra QAD (clean) | PyTorch Triton | 8/8 | 4/4 | 4/4 | 16/16 | 0.0% | 7.69 (+34.0%) | 0.2833 [0.251, 0.317] | 80.0% / 97.2% |
| universal_12gb Pre-QAD (v2) | PyTorch Triton | 0/8 | 0/4 | 2/4 | 2/16 | -87.5% | 19.52 (+240.2%) | 1.2403 [1.125, 1.365] | 57.0% / 81.8% |
| universal_12gb QAD (clean) | PyTorch Triton | 1/8 | 2/4 | 4/4 | 7/16 | -56.2% | 16.75 (+191.9%) | 1.0059 [0.900, 1.126] | 62.1% / 85.4% |

Throughput medido en RTX 5090 (llama-server b13578, n=640, temp=0, -fa on) con DFlash-2:

| Build | RTX 5090 Base (measured) | RTX 5090 DFlash-2 (measured) | DFlash-2 Speedup / Accept | Mobile Analytical Roofline (est.) |
|---|---:|---:|---|---|
| Teacher w19968 Q4_K_S | 65.00 tok/s | 190.56 tok/s | 2.93x (21.6%) | No cabe |
| w15872-IQ2_M.gguf (clean) | 112.05 tok/s | 222.82 tok/s | 1.99x (23.4%) | 6.22 tok/s (SD 8 Elite Gen 2, 76.8 GB/s x 0.65) |
| android_ultra QAD (packed) | Solo PyTorch | n/a | n/a | 6.13 tok/s (SD 8 Elite Gen 2, 76.8 GB/s x 0.65) |
| universal_12gb QAD (packed) | Solo PyTorch | n/a | n/a | 8.99 tok/s (Apple A19 Pro, 68.0 GB/s x 0.68) |

El desglose de memoria residente del build principal: 7.929 GB de pesos activos, 0.024 GB de working set mmap, 0.099 GB de KV híbrido para 4096 tokens y 0.333 GB de scratch, total 8.384 GB. Los pesos de visión (1.460 GB) permanecen descargados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 8.384 GB residentes para el build IQ2_M con contexto de 4096 tokens (7.929 GB de pesos activos + 0.099 GB de KV + 0.333 GB de scratch + 0.024 GB mmap). El profesor Q4_K_S requiere 15.833 GB residentes.
- GPU recomendadas: RTX 5090 para las cifras publicadas (112.05 tok/s base, 222.82 tok/s con DFlash-2). No se publican mediciones en A100, H100 ni RTX 4090.
- Consumer GPU: el build IQ2_M cabe en cualquier GPU con más de 8.5 GB de VRAM; los GGUF de 12 GB (w9216, w7168) están excluidos por rotos.
- Móvil: objetivo declarado 16 GB Android (ceiling <= 8.5 GB). Los 12 GB no están recomendados hoy (máximo 7/16 tareas tras QAD disjunto).
- Opciones de despliegue: llama.cpp >= b13578 (requiere soporte `muse-glimmer`), llama-server, PocketPal AI en Android con Context 4096, Flash Attention ON, KV q4_1 y mmap ON. Las variantes QAD empaquetadas requieren PyTorch Triton.
- Latencia y throughput: 6.22 tok/s analítico en Snapdragon 8 Elite Gen 2 (76.8 GB/s x 0.65) y 8.99 tok/s analítico en Apple A19 Pro para la variante universal_12gb. El decode en PyTorch Triton pasa de 0.55 a 4.50 tok/s con dequant-GEMV fusionado (8.13x).
- Comando de referencia: `llama-server -m muse-glimmer-1.5-30b-w15872-IQ2_M.gguf -md dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf --spec-type draft-dflash2 --spec-draft-n-max 15 -c 4096 -ngl 99 -ngld 99 -fa on --mmap`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Retencion funcional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Mobile (w15872-IQ2_M) | 23.6B totales (metadatos Hub) | 4096 | 16/16 tareas, PPL +24.8% vs profesor | Apache 2.0 | GGUF en Hub |
| Muse Glimmer 1.5 30B INT4 (profesor) | No disponible | No disponible | 16/16 (referencia) | No disponible | Referenciado como base_model |
| Muse Glimmer 1.5 30B Q4_K_S (profesor de control) | No disponible | No disponible | 16/16 (referencia) | No disponible | Control del repo |
| universal_12gb QAD (misma familia) | No disponible | No disponible | 7/16 tareas, PPL +191.9% | Apache 2.0 | Solo metricas (APK) |

No se dispone de comparativas con modelos de otras familias (Llama, Qwen, Mistral) en la informacion proporcionada. La comparativa se limita a los builds de la misma familia Muse Glimmer documentados en el repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la informacion disponible; al ser un derivado cuantizado de un modelo base en inglés, hereda los sesgos del base.
- Riesgo de alucinacion: la perplejidad held-out sube un +24.8% respecto al profesor (3.0566 vs 2.4497), lo que indica mayor degradacion en la distribucion de salida; los controles negativos w9216 y w7168 directamente repiten el prompt y estan excluidos.
- Limitaciones de contexto e idioma: solo inglés; contexto operativo de 4096 tokens (SWA-2048 en el base). No hay soporte multilingue declarado.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion; el modelo base es de meta-models y su licencia no se detalla en la informacion proporcionada.
- Caveats de produccion: los gates estrictos de distribucion (KL <= 0.04, PPL <= +2%) fallan en todos los builds de 2 bits; el build IQ2_M no tiene KL ni Top-1/Top-5 medidos (n/a). Los 12 GB no son recomendables hoy (7/16 tareas). Requiere llama.cpp >= b13578 con soporte `muse-glimmer`. La release v1 tenia solapamiento calibracion/evaluacion y un GGUF roto; usar solo la v2. Los pesos de vision estan descargados por defecto.
- El throughput movil es analitico (roofline), no medido en telefono.

## Enlaces

- Hugging Face: https://huggingface.co/nikkikaelar/muse-glimmer-1.5-30b-mobile
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Repositorio llama.cpp (soporte muse-glimmer, b13578): no disponible como enlace en la informacion proporcionada
- Drafter DFlash-2: `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` (referenciado en la model card, sin URL directa)
- Paper o blog del proyecto ANTIMEME Systemworks: no disponible en la informacion proporcionada
