# Sinensis/NemoChonk-Nano-95B-A7B-Preview-Derisked-MXFP4-W8A8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked-MXFP4-W8A8 es una cuantización text-only del modelo Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, a su vez un fine-tune de mistralai/NemoChonk-Nano-95B-A7B-Preview. El checkpoint, publicado por el usuario Sinensis, reproduce la receta de cuantización de Beling86/NemoChonk-Nano-95B-A7B-MXFP4-W8A8 sobre los pesos Derisked y está preparado para servirse en dos tarjetas RTX 3090 con ventanas de contexto de 1M, 0,5M o 200k tokens.

Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 95B parámetros totales con 7B activos, orientado a generación de texto. La cuantización combina expertos enrutados en MXFP4 (copiados byte a byte del modelo fuente) con 221 capas lineales en W8A8 INT8 mediante SmoothQuant y redondeo GPTQ, manteniendo el resto de tensores en BF16. El resultado ocupa 53,246 GiB en 12 shards de como máximo 4,5 GiB, frente a los 58,94 GiB del modelo fuente.

Su relevancia radica en que demuestra que un modelo MoE de 95B con contexto de hasta 1M tokens puede servirse íntegramente en VRAM en dos GPUs consumer de gama alta (RTX 3090, 48 GiB en total) con una degradación de calidad muy contenida: divergencia KL media de 0,0024 y acuerdo top-1 del 97,9 % frente al modelo sin cuantizar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con bloques de atención GDP y DSA, más capa MTP) |
| Parámetros totales | 95B |
| Parámetros activos | 7B |
| Longitud de contexto | Hasta 1.048.576 tokens (también configurable a 0,5M y 200k) |
| Tipos de cuantización | MXFP4 (expertos enrutados), W8A8 INT8 (221 lineales, con SmoothQuant + GPTQ), BF16 para el resto |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (12 shards, 60.694 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95B parámetros totales y 7B activos, con 28 capas MoE en el tronco más una capa MTP (multi-token prediction). Incluye bloques de atención GDP (32 bloques) y DSA (8 bloques), routers, indexadores DSA y expertos compartidos. La cuantización preserva intactos los 59.392 tensores de expertos enrutados empaquetados en MXFP4 (46,22 GiB, copias byte a byte del fuente), así como embeddings, LM head, routers, indexadores DSA, proyecciones down/up de expertos y parámetros de convolución y decaimiento, que permanecen en BF16 (algunos tensores pequeños en FP32).

Las 221 capas lineales cuantizadas a INT8 incluyen: en los 32 bloques GDP, las proyecciones `wq`, `wk`, `wv`, `wo_gate` y `wo`; en los 8 bloques DSA, `wq`, `wk` y `wv`; 32 entradas feed-forward (4 `ffn.ffn.w1` densas y 28 `shared_experts.w1`); y en `mtp_layers.0`, `wq`, `wk`, `wv`, `wo` y `shared_experts.w1`. Los pesos INT8 usan escala `float32` por fila de salida y las activaciones se cuantizan a INT8 por token en tiempo de ejecución. Los pliegues SmoothQuant mueven una escala por canal desde la ganancia de una normalización a las columnas de las lineales que la leen; al ser potencias de dos, el pliegue es exacto en BF16 y el modelo plegado sin INT8 produce logits idénticos bit a bit al fuente. La torre de visión fue eliminada: el checkpoint es solo texto.

La evaluación de calidad se realizó sobre 24 secuencias retenidas de 512 tokens (12.264 posiciones predichas), 8 de wikitext-103 test, 8 de C4 validation y 8 de codeparrot-clean-valid, ninguna usada en calibración. La divergencia KL se calcula sobre el vocabulario completo de 262.144 tokens en FP32.

## Capacidades

- Generación de texto en modo solo texto (la torre de visión fue eliminada en esta cuantización).
- Razonamiento y modelado de lenguaje de largo alcance gracias a ventanas de contexto de hasta 1M tokens.
- Capacidad de predicción multi-token mediante la capa MTP (`mtp_layers.0`), aunque el setup de serving del repositorio no la utiliza.
- Atención eficiente con bloques GDP y DSA, pensada para contextos muy largos.
- Servido con vLLM como librería principal.
- Capacidades multilingües: no disponible (los idiomas soportados no se detallan en la información proporcionada).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con una ventana de 1.048.576 tokens, el modelo puede procesar libros completos, expedientes o bases de código enteras en una sola pasada. El autor reporta haber respondido correctamente a un prompt de 911k tokens, lo que lo hace adecuado para resumen y preguntas sobre corpus muy largos.
- Servicio de inferencia en hardware consumer: al caber en 2× RTX 3090 (48 GiB VRAM totales) con caché KV de 8 bits de 1,30M tokens, permite desplegar un MoE de 95B en infraestructura de gama alta consumer en lugar de clústeres de A100/H100.
- Generación de código a gran escala: el checkpoint mantiene un acuerdo top-1 del 98,48 % en datos de código (codeparrot), por lo que es adecuado para autocompletado y generación de código en repositorios grandes que requieren contexto amplio.
- Procesamiento de lenguaje natural en producción con vLLM: la integración nativa con vLLM y el formato safetensors en 12 shards facilitan el despliegue en pipelines de serving estándar con cuantización INT8.
- Evaluación de técnicas de cuantización: al documentar métricas detalladas de KL, perplejidad y acuerdo top-1 frente al modelo sin cuantizar, sirve como referencia para investigar el impacto de MXFP4 + W8A8 en modelos MoE.
- Investigación sobre atención de contexto largo: la combinación de bloques GDP/DSA y ventanas de 1M tokens lo convierte en una plataforma para experimentar con recuperación de información en contextos masivos.
- Fine-tuning posterior sobre pesos cuantizados: al conservar los expertos enrutados intactos y solo cuantizar 221 lineales, es posible continuar el ajuste sobre el tronco BF16 sin degradar los expertos.

## Benchmarks y rendimiento

Calidad de la cuantización frente al modelo sin cuantizar (24 secuencias retenidas de 512 tokens, 12.264 posiciones):

| Métrica | Este checkpoint | Tarjeta Beling86 (modelo base, sus propios datos) |
|---|---|---|
| KL media (± SEM) | 0,002355 ± 0,000082 | 0,003225 ± 0,000125 |
| KL mediana | 0,000836 | 0,000704 |
| KL P90 / P95 / P99 | 0,00512 / 0,00855 / 0,02309 | 0,00723 / 0,01226 / 0,03121 |
| Acuerdo top-1 | 97,88 % | 98,12 % |
| Perplejidad, referencia → cuantizado | 5,7461 → 5,7508 | 3,687 → 3,684 |

Desglose por fuente de datos:

| Fuente | KL media | KL mediana | Acuerdo top-1 | Perplejidad, referencia → cuantizado |
|---|---|---|---|---|
| Prosa (wikitext-103) | 0,00253 | 0,00100 | 97,60 % | 6,159 → 6,167 |
| Web (C4) | 0,00202 | 0,00107 | 97,55 % | 10,787 → 10,795 |
| Código (codeparrot) | 0,00251 | 0,00024 | 98,48 % | 2,856 → 2,857 |

Verificación en el motor real (vLLM sobre 2× RTX 3090):

| Configuración | Perplejidad | Acuerdo top-1 con la ejecución BF16 |
|---|---|---|
| Fuente sin cuantizar, vLLM | 5,7474 | — |
| Fuente sin cuantizar, vLLM, segunda ejecución | 5,7498 | 98,59 % |
| Este checkpoint, vLLM | 5,7515 | 97,57 % |

Cabeza MTP: con tronco y capa MTP cuantizados, KL media de 0,0114 y acuerdo top-1 del 95,78 % (perplejidad 21,25 → 21,21). Cuantizar solo la capa MTP cuesta 0,00044 de KL media; el resto se hereda del tronco.

Rendimiento de serving: aproximadamente 39 tokens/s en decodificación con ventana de 1.048.576 tokens y caché KV de 8 bits de 1,30M tokens íntegramente en VRAM, con ambas tarjetas limitadas a 270 W (`nvidia-smi -pl 270`).

## Requisitos de hardware

- VRAM estimada: 53,246 GiB de pesos en 12 shards de hasta 4,5 GiB, más la caché KV. Con caché KV de 8 bits de 1,30M tokens cabe en 48 GiB totales (2× RTX 3090).
- GPU recomendadas: 2× RTX 3090 (48 GiB, configuración de referencia del autor); también cabe en A100 80GB, H100, o configuraciones multi-GPU Ampere (tag `sm80`).
- Cabe en GPU consumer: sí, en 2× RTX 3090; no en una sola GPU de 24 GB.
- Opciones de despliegue: vLLM (librería principal del repo); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: unos 39 tokens/s de decodificación en 2× RTX 3090 con las tarjetas limitadas a 270 W y contexto de 1M tokens.
- Nota de reproducibilidad: el motor no es bit-reproducible entre ejecuciones en este setup; la segunda ejecución del modelo sin cuantizar dio 98,59 % de acuerdo top-1 frente a la primera.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Sinensis) | 95B totales / 7B activos | Hasta 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (vLLM, safetensors) |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / 7B | No disponible | No disponible | Hugging Face (modelo fuente, 58,94 GiB) |
| Beling86/NemoChonk-Nano-95B-A7B-MXFP4-W8A8 | 95B / 7B | No disponible | No disponible | Hugging Face (receta de referencia) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | No disponible | No disponible | Hugging Face (modelo original) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint solo texto: la torre de visión fue eliminada, por lo que no procesa imágenes.
- La cuantización introduce una degradación pequeña pero medible: KL media de 0,0024, acuerdo top-1 del 97,88 % y perplejidad de 5,7461 a 5,7508 (+0,08 %). El motor de serving no es bit-reproducible entre ejecuciones.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-20) sin validación comunitaria.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other": deben revisarse los términos del archivo LICENSE.md antes de cualquier uso comercial.
- Los idiomas soportados no están documentados en la información disponible.
- El setup de serving del repositorio no utiliza la cabeza MTP, por lo que la capacidad de predicción multi-token no está aprovechada por defecto.
- Las métricas de calidad se midieron sobre 24 secuencias de 512 tokens; no hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- La comparación con la tarjeta Beling86 no se realizó sobre los mismos datos ni el mismo modelo, por lo que solo indica que los resultados están en el mismo rango.

## Enlaces

- Hugging Face: https://huggingface.co/Sinensis/NemoChonk-Nano-95B-A7B-Preview-Derisked-MXFP4-W8A8
- Modelo base: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Receta de referencia: https://huggingface.co/Beling86/NemoChonk-Nano-95B-A7B-MXFP4-W8A8
- Modelo original: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en la model card)
- Benchmarks del repositorio: `BENCHMARKS.md` (incluido en el repositorio de Hugging Face)
- Licencia: `LICENSE.md` (incluido en el repositorio de Hugging Face)
