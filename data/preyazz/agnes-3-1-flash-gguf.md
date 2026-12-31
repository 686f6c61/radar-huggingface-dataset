# Preyazz/Agnes-3.1-Flash-GGUF

## Resumen
Agnes-3.1-Flash-GGUF es la colección de cuantizaciones GGUF calibradas con importance matrix (imatrix) del modelo multimodal Agnes-AI/Agnes-3.1-Flash, publicada por el usuario Preyazz. Se trata de un modelo vision-language (pipeline image-text-to-text) con 63.175.741.952 parámetros en pesos completos, arquitectura MoE híbrida (capas lineales de estado fijo más capas de atención global) y una ventana de contexto nativa de 1.048.576 tokens.

El problema que resuelve esta ficha concreta es el despliegue en llama.cpp: convierte los safetensors BF16 originales (120,6 GiB) en ficheros de 33,3 GiB (IQ4_XS) o 36,1 GiB (Q4_K_M), preservando la torre de visión en un mmproj separado y la capa MTP, con una pérdida de calidad medida de +0,0197 y +0,0258 de perplejidad sobre WikiText-2 frente a Q8_0. Es relevante porque permite ejecutar un modelo de 63B con contexto de hasta 1M en equipos con 128 GB de memoria unificada, dejando la tabla n-gram de 20B en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 36 capas lineales de estado fijo (linear/delta SSM) + 12 capas de atención global con 2 cabezas KV; torre de visión Qwen3-VL ViT de 27 capas; MTP y hyper-connections |
| Parámetros totales | 63.175.741.952 (metadatos Hub); incluye tabla n-gram por capa de 20B |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativa, verificado en IQ4_XS) |
| Tipos de cuantización | IQ4_XS, Q4_K_M, Q8_0 (expertos enrutados IQ4_XS/Q4_K_M; expertos compartidos, atención, SSM, hyper-connections y PLE en Q8_0; embeddings y output en Q6_K; tabla n-gram en Q4_0; mmproj en F16/BF16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (texto), GGUF mmproj F16 y BF16 (visión), imatrix GGUF |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura MoE híbrida con 256 expertos enrutados por capa, expertos compartidos, proyecciones PLE, hyper-connections y una capa MTP (multi-token prediction). Combina 36 capas de atención lineal de estado fijo con 12 capas de atención global de 2 cabezas KV, lo que permite sostener contexto de 1M de tokens con memoria de estado acotada. Incluye además una tabla n-gram por capa de 20B parámetros, lo que explica que los pesos completos alcancen 63B pese a ser un modelo "Flash".

La variante GGUF es solo de cuantización: no se entrenaron ni ajustaron pesos. El proceso partió de los safetensors BF16 del upstream con llama.cpp (commit d175e9b782f77cc0caad010ecb8c0093a4ab5e5c) y un parche mínimo del conversor que registra `AgnesMoeForConditionalGeneration` sobre `Qwen4ExpTextModel`/`Qwen4ExpVisionModel` y mapea `agnes_delta_attention` a `linear_attention` y `agnes_global_attention` a `full_attention`. La imatrix se calculó sobre Q8_0 con 80 fragmentos de 512 tokens (40.960 tokens) de `calibration_data_v3.txt`, manteniendo mayor precisión en tensores sensibles no-expertos. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en el modelo base.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno.
- Modo de razonamiento (thinking) activable o destergable por petición mediante `enable_thinking` o `reasoning_effort`; el autor señala una peculiaridad known de Jinja con la etiqueta think literal en mensajes de usuario.
- Tool calling nativo compatible con la API OpenAI, verificado con OpenAI native tool calling y roundtrip multi-turno de herramientas.
- Capacidades de agentes y razonamiento multi-paso mediante tool calling y contexto largo de 1M tokens.
- Visión: image-text-to-text con OCR y lectura de gráficas, usando mmproj F16 o BF16 (ViT Qwen3-VL de 27 capas).
- Multilingüe limitado a inglés y chino; verificado con generación en chino y Python.
- Conversacional con plantilla de chat (`chat_template.jinja`) y `--jinja` en llama-server.

## Casos de uso
- Atención al cliente automatizada: gestionar conversaciones multi-turno con historial muy largo gracias a la ventana nativa de 1.048.576 tokens, manteniendo coherencia en hilos extensos sin truncar.
- Procesamiento documental con OCR: usar el mmproj F16/BF16 para extraer texto de facturas, formularios o informes escaneados e integrarlo en pipelines de digitalización en local sin API externa.
- Análisis de gráficas y capturas de pantalla: interpretar gráficos y paneles en inglés o chino para generar resúmenes o extraer series de datos mediante el encoder de visión integrado en llama-server.
- Agentes de código con tool calling: integrar el modelo en flujos de agente con herramientas (ejecución de Python, búsqueda, ficheros) usando el soporte nativo de OpenAI tool calling y el roundtrip multi-turno verificado.
- Razonamiento de larga duración sobre corpus extensos: analizar repositorios, contratos o logs de más de 128K tokens en escenarios donde la memoria de estado de las 36 capas lineales acota el coste de KV.
- Despliegue local de bajo coste con llama.cpp: ejecutar una variante cuantizada IQ4_XS de 33,3 GiB en un equipo con 128 GB de memoria unificada (Ryzen AI MAX+ 395) con la tabla n-gram en CPU, útil para prototipado sin GPU de datacenter.
- Generación bilingüe inglés/chino: redacción y traducción técnica entre ambos idiomas en entornos conversacionales.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD Ryzen AI MAX+ 395 / Radeon 8060S (Vulkan0, RADV GFX1151), llama.cpp b13263, con `-ngl 999 -fa on -ot "per_layer_token_embd.weight=CPU"`. Perplejidad y KLD sobre WikiText-2 (64 × 512 tokens = 32.768 tokens):

| Modelo | Tamaño | WikiText-2 PPL | Delta PPL vs Q8_0 | KLD media | Top-1 igual | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 (referencia) | 62,6 GiB | 6,4968 ± 0,1244 | - | - | - | - | - |
| Q4_K_M (n-gram Q4_0) | 36,1 GiB | 6,5165 ± 0,1250 | +0,0197 (+0,30 %) | 0,0286 | 92,57 % | 1.063,6 | 43,48 |
| IQ4_XS (n-gram Q4_0) | 33,3 GiB | 6,5226 ± 0,1250 | +0,0258 (+0,40 %) | 0,0340 | 91,90 % | 1.137,6 | 44,15 |
| IQ4_XS (n-gram Q8_0) | 42,8 GiB | 6,4955 ± 0,1241 | -0,0014 (-0,02 %) | 0,0325 | 92,20 % | - | - |

Escalado de contexto verificado en Vulkan0 con IQ4_XS sobre 128 GB de memoria unificada: 42,6 tok/s a 128K, 42,2 tok/s a 256K, 42,3 tok/s a 512K y 40,2 tok/s a 1M tokens. La cuantización de la tabla n-gram a Q4_0 ahorra 9,5 GiB de RAM/disco frente a Q8_0 a cambio de +0,0015 de KLD. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~23 GiB con IQ4_XS y ~25-26 GiB con Q4_K_M para los pesos MoE, más ~10,5 GiB de RAM del host para la tabla n-gram en Q4_0 (colocada en CPU con `-ot "per_layer_token_embd.weight=CPU"`). El mmproj añade 858 MiB (F16) o 861 MiB (BF16).
- Para contexto largo (hasta 1M) se requiere memoria unificada de 128 GB o superior; el autor lo verificó en un AMD Ryzen AI MAX+ 395 / Radeon 8060S. En GPUs más pequeñas recomienda ajustar `-c` a 131.072 o 262.144 tokens.
- GPUs recomendadas: no hay lista explícita, pero la configuración validada es un APU/GPU integrada Radeon 8060S con 128 GB de memoria unificada. Con GPUs discretas de 24 GB no caben los pesos MoE completos; sería necesario offload adicional a CPU.
- No cabe íntegramente en GPUs de consumo de 24 GB sin offload; con offload parcial a RAM del host es viable en equipos con ≥48 GB de memoria total.
- Despliegue: llama.cpp (llama-server y llama-mtmd-cli), con `-ngl 999 -fa on --jinja`. No se mencionan vLLM, TGI ni Ollama para esta variante GGUF; el upstream dispone de `vllm_plugin` oficial.
- Throughput medido en el hardware citado: 1.063-1.137 tok/s en prefill (pp512) y 43-44 tok/s en generación (tg128) con 128K-1M de contexto, según cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización GGUF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-GGUF (esta ficha) | 63,17B totales | 1.048.576 | IQ4_XS 33,3 GiB / Q4_K_M 36,1 GiB | Apache-2.0 | Hugging Face (Preyazz) |
| Agnes-AI/Agnes-3.1-Flash (base BF16) | 63,17B totales | 1.048.576 (según cuantización verificada) | safetensors BF16, 120,6 GiB | Apache-2.0 | Hugging Face (Agnes-AI) |
| Qwen3-VL (torre de visión referenciada) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos externos de la misma categoría (vision-language MoE con contexto de 1M) no está disponible en la información proporcionada; la única alternativa documentada es el propio modelo base en BF16, respecto al cual esta versión reduce el tamaño en un factor de 3,6 (IQ4_XS) con una degradación de 0,40 % de perplejidad.

## Limitaciones y advertencias
- Solo se han verificado dos idiomas (inglés y chino); el rendimiento en castellano u otros idiomas no está documentado y puede degradarse.
- La cuantización introduce pérdida medible: +0,30 % de perplejidad en Q4_K_M y +0,40 % en IQ4_XS frente a Q8_0, con 92,57 % y 91,90 % de coincidencia top-1 respectivamente.
- La tabla n-gram de 20B en Q4_0 ocupa ~10,5 GiB de RAM del host; omitirla o cuantizarla distinto altera el rendimiento y el consumo de memoria.
- Riesgo de alucinación y sesgos no evaluados en la información disponible; no hay datos de evaluaciones de seguridad ni de sesgo.
- Peculiaridad de plantilla Jinja: una etiqueta think literal dentro de un mensaje de usuario se codifica como tokens BPE ordinarios en el encoder de referencia Python, mientras que el renderizado Jinja emite el token especial 248068; puede causar discrepancias entre tokenizadores.
- Conflicto al desactivar thinking: pasar `reasoning_effort: "off"` con `enable_thinking=true` por defecto en llama-server dispara una comprobación de conflicto en la plantilla upstream; debe usarse `chat_template_kwargs: {"enable_thinking": false}` o `--reasoning off`.
- El parche del conversor (`llama-cpp-agnes-3.1-flash.patch`) es necesario para convertir desde BF16; la reproducibilidad depende del commit de llama.cpp citado (d175e9b782f77cc0caad010ecb8c0093a4ab5e5c).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base debe verificarse por separado por si añade restricciones (no documentadas aquí).
- El repositorio es reciente (creado el 31 de diciembre de 2026) y no registra descargas ni likes; no hay validación comunitaria todavía.

## Enlaces
- [Hugging Face: Preyazz/Agnes-3.1-Flash-GGUF](https://huggingface.co/Preyazz/Agnes-3.1-Flash-GGUF)
- [Modelo base: Agnes-AI/Agnes-3.1-Flash](https://huggingface.co/Agnes-AI/Agnes-3.1-Flash)
- [llama.cpp (ggml-org)](https://github.com/ggml-org/llama.cpp)
- [vllm_plugin oficial mencionado en la model card](https://huggingface.co/Agnes-AI/Agnes-3.1-Flash) (referencia indirecta desde el base)
- Paper, blog o demo oficiales: no disponibles en la información proporcionada.
