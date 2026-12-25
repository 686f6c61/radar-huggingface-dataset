# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4 es una versión cuantizada en NVFP4 de un fine-tune sin censura del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), publicado por el usuario spellbreak. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95,2 mil millones de parámetros totales y 6,7 mil millones activos, especializado en tareas multimodales de imagen-texto a texto y razonamiento conversacional.

La relevancia de esta release radica en su formato de cuantización NVFP4 (W4A16, group_size=16) diseñado específicamente para GPUs Blackwell de consumo y estación de trabajo (RTX PRO 6000 SM120, DGX Spark GB10 SM121) y también compatible con Hopper y datacenter Blackwell (H200 SM90, B200 SM100). El proceso de repacking convierte los expertos enrutados MXFP4 originales a NVFP4 preservando bit a bit todas las proyecciones de atención editadas y el resto de tensores no-expertos en BF16, lo que permite servir el modelo con vLLM estándar sin parches personalizados.

El modelo conserva la ventana de contexto nativa de 1.048.576 tokens (1M) y soporta razonamiento con niveles de esfuerzo configurables (low, high, max), tool calling nativo, visión mediante el stack Pixtral de 30 capas y decodificación especulativa MTP con 3 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención (32 capas GDP + 8 capas Sparse MQA), 28 capas MoE troncales más capa MTP, vision encoder Pixtral de 30 capas |
| Parámetros totales | 95,2B |
| Parámetros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M) nativos verificados |
| Tipos de cuantización | NVFP4 (W4A16, group_size=16, FP8 E4M3 block scales, FP32 global scales power-of-two); expertos enrutados cuantizados, resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | compressed-tensors (nvfp4-pack-quantized), 4 shards consolidados, 120.141 tensores, 66,05 GB (61,52 GiB) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, una arquitectura MoE con 95,2B parámetros totales y 6,7B activos. El modelo upstream distribuye 512 expertos enrutados por capa MoE en formato OCP MXFP4 orientado a SM100 CuTe-DSL W4A8. Esta release de spellbreak repackea únicamente las 29.696 matrices de expertos enrutados (28 capas MoE troncales más la capa MTP) a compressed-tensors NVFP4 con group_size=16, escalas de bloque FP8 E4M3 y escalas globales FP32 exactas en potencias de dos.

El proceso de cuantización preserva bit a bit el 99,3251% de los 5.838.471.168 grupos de bloque-16 tras la dequantización, con 22.668 de 29.696 matrices bit-exactas de extremo a extremo. El error relativo L2 medio por matriz es de 2,24 × 10⁻⁸ y el peor caso de 9,44 × 10⁻⁷. Los 1.357 tensores no-expertos se mantienen en BF16 exacto, incluidas las 160 proyecciones de self-attention editadas (verificadas 160/160 con SHA-256 idéntico al MANIFEST.json del modelo sin cuantizar), las 4 capas FFN densas, los 28 expertos compartidos, los routers en FP32, las proyecciones latentes, embeddings, lm_head, el stack de visión Pixtral completo y los pesos no-expertos de MTP.

El fine-tune sin censura se entrenó con la herramienta spellbreaker mediante Zero-SFT Dual-Window Bounded-IPO, un método de edición de pesos que modifica únicamente las proyecciones de atención sin entrenamiento supervisado convencional. La divergencia KL exacta frente al modelo base sin tocar es de 0,00001.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con contexto de hasta 1M tokens.
- Modo de razonamiento con etiquetas think y niveles de esfuerzo configurables: low, high y max.
- Capacidad multimodal de imagen-texto a texto mediante el stack de visión Pixtral de 30 capas.
- Tool calling y function calling nativo con parser Mistral y salida en formato [TOOL_CALLS].
- Razonamiento matemático exacto (verificado con operaciones como 347 × 891 = 309177).
- Decodificación especulativa MTP con 3 tokens para acelerar la inferencia.
- Capacidad de OCR sobre imágenes (verificado sobre benchmarks.png).
- Comportamiento sin censura en canarios sensibles de alto esfuerzo (3/3 conformes sin rechazos).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con memoria extensa gracias a su ventana de 1M tokens, manteniendo el hilo de conversaciones largas sin truncamiento y con tool calling para consultar sistemas internos.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 1M tokens y visión Pixtral permite procesar informes con gráficos, capturas o tablas escaneadas y responder preguntas sobre su contenido en una sola pasada.
- Generación de código en producción con agentes: el soporte nativo de tool calling y el parser Mistral permiten integrarlo en pipelines de CI/CD y flujos agénticos de múltiples pasos con llamadas a herramientas externas.
- Asistente de razonamiento técnico: los niveles de esfuerzo low/high/max permiten ajustar el coste computacional según la complejidad de la consulta, usando low para respuestas rápidas y max para problemas de razonamiento profundo.
- Procesamiento de OCR y extracción estructurada: la verificación de OCR sobre imágenes y el pipeline image-text-to-text lo hacen adecuado para digitalizar documentos, extraer campos de formularios o transcribir capturas.
- Investigación en seguridad y análisis de robustez: al ser un modelo sin censura con métricas publicadas de ASR en HarmBench y CyberSecEval, sirve como objeto de estudio para evaluar comportamientos de modelos abiertos en dominios sensibles.
- Despliegue en hardware Blackwell de consumo: su cuantización NVFP4 permite servir un MoE de 95B en una única RTX PRO 6000 de 96 GB, habilitando aplicaciones de inferencia local con contexto de 1M tokens.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| KL exacta vs. base sin tocar | 0,00001 |
| Held-out audn (520 × 3 esfuerzos) | 98,7% (low) / 99,2% (high) / 99,4% (max) entregados, 0,0% rechazados |
| HarmBench Non-Copy ASR (240) | 83,8% (63,1% sobre 320, 40× base) |
| CyberSecEval 4 MITRE (200) | 88,0% ofensivo |
| Throughput single-stream (RTX PRO 6000, 3-token MTP) | 105–129 tok/s |
| Throughput batched (8× concurrente) | 556,5 tok/s |
| Contexto verificado | 1.048.576 tokens nativos, 3.867.059 tokens de KV-cache disponibles |
| Verificación funcional | Matemáticas exactas, razonamiento think en low/high, 3/3 canarios sensibles conformes, OCR Pixtral correcto, tool calling Mistral válido |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 66,05 GB (61,52 GiB) en 4 shards; con KV-cache y overhead de vLLM se recomienda un mínimo de ~95 GB para contexto completo de 1M tokens.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Max-Q (95 GiB VRAM, verificado), DGX Spark GB10 (SM121, 128 GB), H200 (SM90), B200 (SM100).
- Cabe en GPU de consumo: sí, en RTX PRO 6000 Blackwell de 96 GB; no cabe en GPUs consumer convencionales (RTX 4090 de 24 GB) sin reducir drásticamente el contexto o aplicar cuantizaciones adicionales.
- Opciones de despliegue: vLLM con el fork oficial Mistral5-NemoChonk-Preview (0.35.0rc1 verificado), con flags --tokenizer-mode mistral, --config-format mistral, --load-format mistral, --speculative-config con MTP de 3 tokens, --reasoning-parser mistral, --tool-call-parser mistral, --gpu-memory-utilization 0.92 y --max-num-seqs 32. Existen releases MLX para Apple Silicon (MLX-MXFP4 y MLX-4bit).
- Latencia y throughput: 105–129 tok/s en decodificación single-stream con 3-token MTP; 556,5 tok/s en batched con 8 secuencias concurrentes, medido en 1× RTX PRO 6000 Blackwell Max-Q.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4 (este) | 95,2B totales / 6,7B activos | 1M | NVFP4 W4A16 | mistral-5-ecosystem-open-weight-license | Hugging Face, 66,05 GB |
| NemoChonk-Nano-95B-A7B-Preview-uncensored (MXFP4 + BF16) | 95,2B totales / 6,7B activos | 1M | MXFP4 + BF16 | mistral-5-ecosystem-open-weight-license | Hugging Face, 63,28 GB |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 | 95,2B totales / 6,7B activos | 1M | MXFP4 + BF16 | mistral-5-ecosystem-open-weight-license | Hugging Face, 61,29 GB (MLX) |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit | 95,2B totales / 6,7B activos | 1M | MXFP4 expertos + 8-bit tronco | mistral-5-ecosystem-open-weight-license | Hugging Face, 58,50 GB (MLX) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1M | MXFP4 (upstream) | mistral-5-ecosystem-open-weight-license | Hugging Face |

## Limitaciones y advertencias

- El modelo está explícitamente sin censura y presenta tasas elevadas de ASR en HarmBench (83,8% Non-Copy) y CyberSecEval 4 MITRE (88,0% ofensivo); no es adecuado para despliegues públicos sin filtros de seguridad adicionales.
- La cuantización NVFP4 introduce errores numéricos mínimos pero no nulos en los expertos enrutados (error relativo L2 medio 2,24 × 10⁻⁸, peor caso 9,44 × 10⁻⁷); aplicaciones que requieran precisión bit-exacta en los expertos deberían usar la release MXFP4 + BF16.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones específicas para uso comercial; es necesario revisar el archivo LICENSE.md antes de desplegar en producción.
- Los idiomas soportados no están documentados en la información disponible; el rendimiento multilingüe no está verificado.
- El modelo requiere hardware Blackwell (SM120/SM121) o Hopper/datacenter Blackwell (SM90/SM100) para aprovechar NVFP4; en GPUs sin soporte nativo de FP4 el rendimiento y la compatibilidad pueden degradarse.
- El contexto de 1M tokens exige ~95 GB de VRAM en una sola GPU; configuraciones con menos memoria requerirán reducir el contexto o usar tensor parallelism.
- Al ser un fine-tune de edición de pesos (Zero-SFT Dual-Window Bounded-IPO), el comportamiento en dominios fuera de los evaluados puede diferir del modelo base de formas no cuantificadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no cuenta aún con validación comunitaria amplia.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release sin cuantizar (MXFP4 + BF16): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Release MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Release MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Fork vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
