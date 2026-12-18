# PaulWCZ/NemoChonk-Nano-95B-A7B-Preview-MLX-Q3-Mixed-Vision-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-Q3-Mixed-Vision-MTP es una conversión cuantizada para Apple Silicon (framework MLX) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, también conocido como Mistral 5 Nano Preview. Lo publica el usuario PaulWCZ y su propósito es reducir el peso de un checkpoint de 63,3 GB (MXFP4 + BF16) hasta unos 45,7 GB en disco y 45-48 GB de RAM unificada, de modo que un modelo MoE de 95,2B parámetros totales y 6,7B activos por token pueda ejecutarse en Macs de 64 GB de memoria unificada sin swap.

La arquitectura combina 40 bloques híbridos: 32 de atención lineal GDP (`H=3`), 8 de MQA dispersa sin codificación posicional (NoPE), 28 bloques Shortcut Latent MoE con 512 expertos enrutados (top-10 más un experto compartido) y residuales anchos de tres flujos. Mantiene la ventana de contexto nativa de 1.048.576 tokens con un indexador Lightning DSA top-2048, además de torre de visión Pixtral de 30 capas y una cabeza de decodificación especulativa MTP incluida en el paquete.

Es relevante porque demuestra que un modelo de escala 95B con multimodalidad y contexto de 1M puede correr de forma local en hardware de consumo de gama alta (Apple Silicon), con throughput sostenido de 56-58 tokens/s mediante decodificación especulativa y kernels Metal personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 bloques (32 GDP linear attention `H=3` + 8 NoPE Sparse MQA + 28 Shortcut Latent MoE + 3-stream Wide Residuals) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token (512 expertos enrutados, top-10 + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) con DSA top-2048 Lightning Indexer |
| Tipos de cuantizacion | Q3-Mixed: expertos MoE en 3 bits afín (group size 64), atención/FFN densas/embeddings/LM head en 4 bits afín, capas sensibles en BF16/FP32; también disponible conversión nativa MXFP4 sin recuantizar |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (MLX), 11 shards principales + `mtp.safetensors` + `vision.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que alterna mecanismos de atención lineal (GDP, con estado recurrente de dimensión `H=3`) y atención MQA dispersa sin RoPE (NoPE), intercalados con bloques Shortcut Latent MoE. El enrutado usa 512 expertos con top-10 más un experto compartido, lo que da 6,7B parámetros activos sobre 95,2B totales. Los residuales anchos de tres flujos y el indexador Lightning DSA (top-2048) son las innovaciones que permiten sostener 1M de contexto sin que el coste cuadrático de atención se dispare.

La cuantización Q3-Mixed se aplicó con un conversor en streaming de menos de 3 GB de RAM pico: los expertos MoE provienen de MXFP4 (uint8 + E8M0) y se de-cuantizan en lotes de 32 expertos sobre Metal para recuantizarlos a 3 bits afín; el resto de pesos densos pasan de BF16 a 4 bits afín; routers, biases, normas y logits de residuales anchos se mantienen en BF16/FP32 por estabilidad numérica. Incluye además una cabeza MTP (1,46 GB) para decodificación especulativa y una torre de visión Pixtral de 30 capas (0,94 GB) con PatchMerger 2×2 y adaptador VL. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto en 12 idiomas (inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe e hindi).
- Comprensión de imágenes: pipeline `image-text-to-text` con torre de visión Pixtral de 30 capas.
- Razonamiento multi-paso configurable mediante el parámetro `reasoning_effort` con niveles `low`, `high` y `max`.
- Contexto largo real de hasta 1M de tokens, con indexador DSA que selecciona top-2048 por consulta.
- Decodificación especulativa integrada mediante cabeza MTP (aceptación de borrador del 70-88 % con `depth=1`).
- Capacidad de razonamiento matemático y de código implícita en el modelo base (no se han publicado benchmarks específicos en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac de 64 GB: el modelo cabe en 45-48 GB de RAM Metal y permite conversaciones multi-turno con contexto de hasta 1M tokens, útil para desarrolladores que quieren privacidad total sin depender de la nube.
- Análisis de documentos largos (informes, libros, expedientes): la ventana de 1M tokens con indexador top-2048 permite procesar corpus extensos en una sola pasada, con prefill en caché de prefijo a 2.303 tok/s.
- Comprensión de imágenes y documentos escaneados: la torre Pixtral permite hacer preguntas sobre capturas, diagramas o PDFs renderizados combinados con texto.
- Prototipado de agentes con razonamiento profundo: el modo `reasoning_effort=max` y la decodificación especulativa MTP permiten iteraciones rápidas en local antes de escalar a producción en GPU.
- Evaluación de modelos MoE en investigación: al ser una conversión reproducible con receta documentada, sirve para estudiar el impacto de la cuantización 3-bit mixta frente a MXFP4 nativo en calidad y velocidad.
- Generación de código en local para desarrolladores con hardware Apple: con 56-58 tok/s sostenidos y contexto de 1M, es viable integrarlo en editores y pipelines de revisión de código sin salida a red.
- Atención al cliente multilingüe en despliegues on-premise: los 12 idiomas soportados y el contexto largo permiten mantener historiales extensos de conversación sin truncar.

## Benchmarks y rendimiento

Resultados medidos en Apple M4 Pro con 64 GB de memoria unificada, `mlx==0.32.5`, kernels Metal personalizados y decodificación especulativa MTP activada:

| Metrica | Resultado medido |
|---|---|
| Carga del modelo + warmup | 9,1 – 9,9 s (95B + MTP + Vision) |
| RAM Metal pico | 45,01 GB (texto + MTP) / 47,86 GB (multimodal con Vision + MTP) |
| Prefill multi-turno en caché de prefijo | 2.303,5 tok/s (5,9× más rápido: 1,048 s → 0,178 s) |
| Decodificación sostenida (GDP `H=3` fusionado + MTP `depth=1`) | 56,2 – 57,7 tok/s (1,70–1,88 tok/step, 70–88 % de aceptación de borrador) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 44,76 GB activos, 45,0-47,9 GB pico en Metal con texto, MTP y visión cargados.
- Hardware recomendado: Apple Silicon Mac con 64 GB o más de memoria unificada (M4 Pro, M3 Max, M4 Max).
- Cabe en GPU de consumo Apple de 64 GB; no está pensado para GPUs NVIDIA consumer (el formato es MLX, no GGUF ni safetensors estándar de PyTorch).
- Para Macs de 96 GB o 128 GB existe la opción de conversión nativa MXFP4 sin recuantizar (bit-compatible con `mxfp4` de MLX), con mayor fidelidad y mayor huella de memoria.
- Opciones de despliegue: runtime propio `PaulWCZ/nemochonk_mlx` (scripts `generate.py`), framework MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: carga en 9-10 s, prefill en caché 2.303 tok/s, decodificación sostenida 56-58 tok/s.
- Parámetros de muestreo recomendados por Mistral: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-Q3-Mixed-Vision-MTP (esta ficha) | 95,2B totales / 6,7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX, 45,7 GB) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (MXFP4 + BF16, 63,3 GB, GPU H100/H200) |
| Conversión MXFP4 nativa para MLX (misma base, `--mode mxfp4`) | 95,2B totales / 6,7B activos | 1M tokens | mistral-5-ecosystem-open-weight-license | Generable con el runtime `PaulWCZ/nemochonk_mlx`; requiere 96 GB+ |

No se dispone de datos en la información proporcionada para comparar con modelos de otros fabricantes de tamaño o categoría similares.

## Limitaciones y advertencias

- La cuantización a 3 bits en expertos MoE y 4 bits en capas densas introduce pérdida de precisión frente al checkpoint original; no se han publicado evaluaciones de calidad que cuantifiquen esa degradación.
- Requiere `mistral-common>=1.13.0` para el tokenizador Tekken v15 (~262k de vocabulario); versiones anteriores fallarán.
- El modelo está orientado exclusivamente a Apple Silicon con MLX; no es portable directamente a CUDA sin reconversión.
- La licencia `mistral-5-ecosystem-open-weight-license` es una licencia "other" con términos propios; conviene revisar `LICENSE.md` antes de uso comercial.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026: es una conversión reciente de un tercero, no un artefacto oficial de Mistral.
- El checkpoint base está en estado "Preview"; su comportamiento en producción no está validado por el fabricante.
- No hay información sobre sesgos, tasas de alucinación ni evaluación multilingüe por idioma en la documentación disponible.
- El uso del modo `reasoning_effort=max` requiere `--max-tokens` elevado (el ejemplo de la model card se corta en 400), lo que incrementa el consumo de contexto y latencia.
- La memoria pico de 47,9 GB con visión y MTP deja poco margen en Macs de 64 GB si se ejecutan otras aplicaciones en paralelo.

## Enlaces

- Hugging Face: https://huggingface.co/PaulWCZ/NemoChonk-Nano-95B-A7B-Preview-MLX-Q3-Mixed-Vision-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del runtime MLX: https://github.com/PaulWCZ/nemochonk_mlx
- Framework MLX: https://github.com/ml-explore/mlx
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
