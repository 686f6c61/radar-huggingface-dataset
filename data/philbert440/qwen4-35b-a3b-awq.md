# philbert440/Qwen4-35B-A3B-AWQ

## Resumen

Qwen4-35B-A3B-AWQ es una cuantización de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario philbert440. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 56.823.261.843 parámetros totales en el checkpoint cuantizado, orientado a tareas de image-text-to-text, razonamiento y tool calling. La cuantización emplea GPTQ con formato W4A16-AWQ (group_size=32, zero_point=true, versión gemm) y está específicamente optimizada para ejecutarse en GPUs Tesla V100 de 32 GB (arquitectura SM70), un hardware que habitualmente queda fuera del soporte de los kernels modernos de vLLM.

La relevancia de esta ficha radica en que el autor no se limita a publicar los pesos: aporta un motor parcheado (1Cat-vLLM), scripts de despliegue para TP=1, TP=2 y TP=4, y mediciones reproducibles sobre V100 sin throttling. El modelo conserva la ventana de contexto nativa de 1.048.576 tokens sin escalado YaRN ni RoPE, e incorpora decodificación especulativa DFlash2 con k=7, además de atención lineal GDN y shards PLE cuantizados en FP8.

El resultado es una receta completa para servir un MoE multimodal de ~57.000 millones de parámetros (con ~3.000 millones activos por token, según la nomenclatura A3B) en hardware Volta, con throughput medido de hasta 608,9 tok/s en configuraciones de 4 GPUs y una calidad de cuantización verificada mediante KLD frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atención lineal GDN, hyper-connections y shards PLE |
| Parametros totales | 56.823.261.843 (checkpoint cuantizado) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | 1.048.576 tokens nativos (rope_type default, rope_theta 10000000, sin YaRN) |
| Tipos de cuantizacion | GPTQ W4A16-AWQ, 4 bits, group_size=32, zero_point=true, version gemm; shards PLE en FP8; capas preservadas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 47,42 GB totales, con SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención lineal GDN, hyper-connections, router gates y un módulo MTP (multi-token prediction), además de un codificador visual (prefijo `visual.*`) que habilita la modalidad image-text-to-text. La cuantización de philbert440 se aplicó capa por capa en streaming mediante GPTQ con búsqueda de clipping basada en Hessiano diagonal sobre todos los expertos MoE enrutados. Los shards PLE (n-gram) se cuantizaron globalmente en FP8: 160.003.584 filas repartidas en 4 shards que ocupan 19,074 GiB. Embeddings, `lm_head`, self-attention, atención lineal GDN, expertos compartidos, router gates, hyper-connections, `mtp` y el codificador visual se preservaron a la precisión del modelo fuente.

El conjunto de calibración empleado fue de 1.024 secuencias de 2.048 tokens (2.097.152 tokens en total), compuesto por 512 muestras de OpenThoughts3-1.2M, 256 de Magpie-Reasoning-V1-150K y 256 de WikiText-2. La revisión BF16 fijada como referencia es `849378c8db0d4537b7c6731738147378729d8920`. La innovación técnica más destacable es la combinación de decodificación especulativa DFlash2 (k=7) con un motor vLLM parcheado para SM70, que permite servir el contexto completo de 1M tokens en V100 con KV cache INT8 por token y cabeza.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) soportado por el parser `qwen3`.
- Capacidad multimodal image-text-to-text mediante el codificador visual incluido en el checkpoint.
- Tool calling y function calling nativo, con parser `qwen3_coder` y `--enable-auto-tool-choice`.
- Razonamiento matemático y de código, calibrado parcialmente con datasets de razonamiento (OpenThoughts3, Magpie-Reasoning).
- Contexto largo de hasta 1.048.576 tokens, útil para documentos extensos, repositorios completos o conversaciones muy prolongadas.
- Decodificación especulativa DFlash2 con k=7 para acelerar la inferencia en V100.
- Soporte de despliegue en 1, 2 o 4 GPUs V100 con tensor parallelism.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto nativo, el modelo puede ingerir libros completos, expedientes o bases de código sin truncamiento, y responder preguntas sobre ellos en una sola pasada.
- Asistente de código en producción: el soporte de tool calling y el parser `qwen3_coder` permiten integrarlo en pipelines de CI/CD para revisión automática de parches, generación de tests y explicación de errores de compilación.
- Razonamiento con imágenes: al ser image-text-to-text, puede emplearse en tareas de inspección visual de documentos escaneados, capturas de pantalla o diagramas técnicos combinadas con preguntas textuales.
- Atención al cliente automatizada: las conversaciones multi-turno largas caben holgadamente en la ventana de contexto, y el modo thinking permite respuestas razonadas en consultas complejas.
- Investigación sobre hardware legacy: sirve como banco de pruebas reproducible para estudiar el rendimiento de MoE cuantizados en V100, gracias a los scripts y métricas publicados por el autor.
- Despliegue en infraestructura Volta existente: organizaciones con clústeres de V100 32GB pueden servir un modelo de ~57B parámetros sin migrar a Ampere o Hopper, usando las recetas TP=1/2/4 del repositorio.
- Agentes autónomos con herramientas: la combinación de tool calling, contexto de 1M y decodificación especulativa permite construir agentes que planifican y ejecutan pasos con latencia medida de hasta 608,9 tok/s en TP=4.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre V100-SXM2-32GB sin throttling (1530 MHz SM / 1026 MHz HBM2), con 1Cat-vLLM 1.6.1+cu128.qwen4sm70 y DFlash2 k=7, KV INT8:

| Config | C1 T=0.0 (tok/s) | C1 T=1.0 (tok/s) | C2 / C4 / C8 (tok/s) | 1M Decode / Needle | mm_tool |
|---|---:|---:|---:|---:|---|
| 1× V100 (TP=1, language-model-only) | 119,8 | 99,1 | — | 9/9 | 2/2 |
| 2× V100 (TP=2 NV2, PLE_HOST_GIB=10) | 166,4 | 129,8 | 235,9 / 342,7 / — | — | 3/3 |
| 4× V100 (TP=4, pure-GPU 1M) | 252,7 | 198,9 | 324,3 / 429,3 / 608,9 | 137,8 tok/s · 9/9 | 3/3 |

| Métrica de calidad | Resultado |
|---|---|
| GPQA Diamond (198/198, TP=4, DFlash2 k=7, xhigh) | 169/198 (85,35%), 0 errores |
| WikiText-2 Perplexity (seq_len=2048, stride=512, 578 ventanas) | 6,7083 |
| KLD frente a BF16 (8.160 tokens fijos) | media 0,042714; mediana 0,007319; p99 0,5787; max 3,625 |
| Top-1 agreement con BF16 | 93,284% |
| Top-1 de referencia dentro del top-5 | 99,669% |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 47,42 GB en disco; en TP=1 el formato AWQ g32 consume +1,89 GiB más de VRAM que NVFP4A16 por los metadatos de escala/sesgo de 4 bytes.
- GPUs soportadas: Tesla V100 32GB (SM70) en configuraciones de 1, 2 o 4 unidades. No hay datos de rendimiento para A100, H100 ni RTX 4090 en la información proporcionada.
- 1× V100: requiere `--language-model-only` para el contexto completo de 1M con DFlash2 k=7 (1.048.576 KV tokens, Hot=32K); sin configuración especulativa caben Vision + 1M (1.107.622 KV tokens).
- 2× y 4× V100: Vision + DFlash2 k=7 + 1M caben simultáneamente; en TP=2 se recomienda `VLLM_QWEN4EXP_PLE_HOST_GIB=10` y `--gpu-memory-utilization 0.95`.
- Motor de despliegue: 1Cat-vLLM 1.6.1+cu128.qwen4sm70 (wheel `qwen4-sm70-20261205-v2`, sha256 96280d2fcd35784df56573ae48d428f1bc1fba89e5d3e466b885975df6839754). También existe una familia GGUF para llama.cpp y MLX para Apple Silicon, aunque no se detallan sus requisitos.
- Throughput: entre 119,8 tok/s (TP=1, greedy) y 608,9 tok/s (TP=4, C8); decodificación a 1M tokens en TP=4 medida en 137,8 tok/s.
- Cabe en GPU consumer: no disponible; no se han publicado pruebas en RTX 4090 ni similares.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-AWQ (esta ficha) | 56.823.261.843 (cuantizado) | 1.048.576 | Apache 2.0 | Hugging Face, pesos safetensors |
| Qwen4-35B-A3B (BF16 base) | no disponible en la información | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4A16 (misma familia) | no disponible | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF (misma familia) | no disponible | 1.048.576 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (por ejemplo, Llama o Mistral) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KLD media de 0,042714 frente a BF16 y top-1 agreement del 93,284%, con cola hasta KLD máximo 3,625. En tareas sensibles a la fidelidad exacta conviene validar contra el modelo BF16.
- El soporte está centrado en V100 (SM70) con un motor vLLM parcheado; no hay garantía de funcionamiento en otras arquitecturas ni con vLLM upstream.
- El modo TP=1 con contexto completo exige `--language-model-only`, lo que desactiva la modalidad visual; para visión + 1M simultáneos se necesitan al menos 2 GPUs.
- Los idiomas soportados no están documentados en la información disponible, por lo que no puede confirmarse cobertura multilingüe.
- Riesgo de alucinación inherente a los modelos generativos; el modo thinking puede producir cadenas de razonamiento largas que incrementan el consumo de tokens.
- El autor reporta descargas (305) y likes (1) muy bajos, lo que sugiere poca validación comunitaria independiente de las métricas publicadas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El checkpoint depende de `--trust-remote-code` y de una plantilla de chat específica en `tokenizer-compat/chat_template.jinja`; su omisión puede degradar el formato de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/Qwen4-35B-A3B-AWQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor y recetas: https://github.com/philbert440/qwen4-v100
- Modelo especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante NVFP4A16: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- Variante GGUF: https://huggingface.co/philbert440/Qwen4-35B-A3B-GGUF
- Variante MLX 4-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/philbert440/Qwen4-35B-A3B-MLX-6bit
