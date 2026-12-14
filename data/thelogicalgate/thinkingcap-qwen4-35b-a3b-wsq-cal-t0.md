# thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T0

## Resumen
ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T0 es una cuantización calibrada WSQ-Cal (tier T0) del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, publicada por el usuario thelogicalgate. Se trata de una variante multimodal image-text-to-text basada en arquitectura Qwen4 MoE, orientada a ejecución en Apple Silicon mediante MLX-Serve. El paquete comprime los bancos de expertos enrutados del MoE a 2,15 bits calibrados y mantiene el tronco denso en 8 bits (g64), con un tamaño en disco de 27,4 GB.

El modelo conserva el codificador de visión BF16 completo (Qwen3-VL ViT, 0,89 GB) y una cabeza MTP nativa de 8 bits para decodificación especulativa. La calibración se realizó específicamente sobre el modelo base, con una KL media retenida de 0,19850 en 40 capas frente a la referencia de 8 bits. Es relevante porque permite ejecutar un MoE multimodal de 35B con A3B activos en Macs con memoria unificada moderada (unos 15,4-15,5 GiB activos a 64K de contexto, sin contar la tabla n-gram en CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE) con codificador de visión Qwen3-VL ViT y cabeza MTP nativa |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (A3B, según nomenclatura del modelo base) |
| Longitud de contexto | No disponible de forma explícita; se reportan pruebas a 64K de contexto |
| Tipos de cuantizacion | WSQ-Cal T0: MoE enrutado 2,15 bits calibrados; tronco denso 8 bits g64; visión BF16; embeddings, routers y normas BF16; tabla n-gram 4 bits g32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), requiere plugin wsq.dylib |

## Arquitectura y entrenamiento
El modelo es una cuantización del base bottlecapai/ThinkingCap-Qwen4-35B-A3B, una variante "shorter-thinking" de Qwen4-35B-A3B. La arquitectura subyacente es un transformer MoE con 40 capas, 120 bancos de expertos enrutados y componentes densos de atención, GDN y expertos compartidos. El codificador de visión es un Qwen3-VL ViT en BF16 completo.

La cuantización WSQ-Cal aplica calibración de activaciones específica del modelo sobre el base, manteniendo capas sensibles en alta precisión (atención densa, GDN, expertos compartidos, lm_head y cabeza MTP en 8 bits g64; embeddings, routers y normas en BF16 exacto). Los 120 bancos de expertos MoE se comprimen a 2,15 bits, dando un tronco efectivo de 3,13 bpw. No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento reducido (variante "shorter-thinking").
- Generación de código, verificado con generación de código Python a 160,6 tok/s.
- Capacidades matemáticas y STEM (evaluado en tokens de STEM con PPL 3,519).
- Procesamiento multimodal image-text-to-text mediante codificador Qwen3-VL ViT en BF16, con OCR de imágenes verificado sin errores.
- Recuperación en contexto largo (needle retrieval verificado a 64K).
- Salida JSON estricta verificada.
- Decodificación especulativa mediante cabeza MTP nativa de 8 bits.
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada.

## Casos de uso
- Generación de código en local sobre Mac: el modelo produce código Python a 160,6 tok/s con MLX-Serve, adecuado para asistentes de programación en Apple Silicon sin depender de la nube.
- OCR y extracción de texto de imágenes: el codificador de visión BF16 permite procesar capturas y documentos, con salida JSON estricta para integrarse en pipelines de extracción estructurada.
- Recuperación en contexto largo: la ventana de 64K verificada permite resumir y consultar documentos extensos, útil para análisis de contratos o informes.
- Asistente multimodal de escritorio: combinando visión y generación de texto con un consumo de ~15,4-15,5 GiB activos, encaja en Macs con memoria unificada de 32 GB o superior.
- Razonamiento STEM asistido: la PPL de 3,519 en tokens STEM y el modo de pensamiento reducido lo hacen apto para resolución de problemas técnicos con latencia baja.
- Despliegue en entornos con restricciones de memoria: el tier T0 (3,13 bpw efectivo) permite ejecutar un MoE de 35B en hardware donde los tiers T1/T2 no caben, a costa de mayor KL (0,199).
- Generación estructurada para integración en APIs: la salida JSON estricta verificada facilita su uso como backend de funciones que requieren respuestas parseables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de calidad proporcionados son métricas de cuantización:

| Metrica | Valor |
|---|---|
| KL media retenida (40 capas, vs 8 bits) | 0,19850 |
| Tokens retenidos evaluados | 9.216 (Prose / Code / STEM) |
| PPL Prose | 9,611 (KL 0,3530) |
| PPL Code | 2,153 (KL 0,0459) |
| PPL STEM | 3,519 (KL 0,1965) |
| Throughput verificado (código Python) | 160,6 tok/s |

## Requisitos de hardware
- RAM activa estimada a 64K de contexto: ~15,4-15,5 GiB para el LM más KV; +0,83 GiB si se habilita visión.
- La tabla n-gram de 4 bits (11,9 GiB) se mapea en CPU bajo demanda y no consume VRAM de GPU salvo que se active `--ple-gpu`.
- Hardware objetivo: Apple Silicon (M1-M5) con memoria unificada; el plugin wsq.dylib usa MSL 3.0+.
- No cabe en GPUs consumer NVIDIA estándar: el formato MLX y el plugin wsq.dylib son específicos de Apple Silicon.
- Despliegue: MLX-Serve v26.12.4 o v26.12.2 con wsq.dylib v1.0.3; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 160,6 tok/s en generación de código Python (verificado en MLX-Serve v26.12.4).

## Comparativa con modelos similares

| Modelo | MoE Precision | Tronco efectivo | Disco | RAM activa @ 64K | KL retenida |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T2 | 3,15 bits | 4,05 bpw | 31,5 GB | ~19,5 GiB | 0,076 |
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T1 | 2,65 bits | 3,59 bpw | 29,5 GB | ~17,4-18,7 GiB | 0,118 |
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T0 (este) | 2,15 bits | 3,13 bpw | 27,4 GB | ~15,4-15,5 GiB | 0,199 |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T0 (sin calibración) | No disponible | No disponible | No disponible | No disponible | No disponible |

Frente a los tiers superiores, T0 sacrifica calidad (KL 0,199 frente a 0,076 en T2) a cambio de reducir el consumo de memoria en unos 4 GiB, lo que permite ejecutarlo en Macs con menos RAM unificada.

## Limitaciones y advertencias
- Requiere el plugin wsq.dylib, un binario nativo precompilado de código cerrado que se ejecuta en proceso con mlx-serve; el autor recomienda verificar su SHA-256 y advierte de que se instala bajo responsabilidad del usuario.
- Sin el plugin correspondiente, MLX-Serve no puede decodificar los bancos de expertos WSQ.
- La cuantización T0 introduce mayor degradación que T1/T2 (KL 0,199, PPL Prose 9,611 frente a 8,91 en T2).
- Exclusivo de Apple Silicon y MLX-Serve; no hay soporte para CUDA ni para otros runtimes.
- El recuento de parámetros (35B totales, 3B activos) no está verificado y procede de la nomenclatura del modelo base.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- Licencia Apache-2.0 en el modelo, pero el plugin wsq.dylib es de código cerrado y su licencia no se detalla.
- El modelo base es una variante "shorter-thinking", por lo que puede ofrecer menor profundidad de razonamiento que la versión completa de Qwen4-35B-A3B.

## Enlaces
- Hugging Face: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T0
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Tier T1: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T1
- Tier T2: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T2
- Variante sin calibración: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T0
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- VirusTotal del binario v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
