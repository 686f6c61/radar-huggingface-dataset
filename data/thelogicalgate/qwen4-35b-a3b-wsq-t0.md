# thelogicalgate/Qwen4-35B-A3B-WSQ-T0

## Resumen

Qwen4-35B-A3B-WSQ-T0 es una cuantización extrema del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario thelogicalgate. Emplea una técnica propietaria denominada WSQ (Weight-Sparsity Quantization) con el nivel de compresión T0, que reduce los expertos enrutados del MoE a 2,15 bits mientras mantiene las capas sensibles (atención densa, GDN, expertos compartidos, lm_head, cabezal MTP y encoder de visión) en 8 bits g64 o BF16. El resultado es un tronco efectivo de 3,13 bits por peso y un tamaño en disco de 27,4 GB.

El modelo está diseñado específicamente para Apple Silicon mediante MLX y el servidor MLX-Serve (v26.12.2), con el objetivo de ejecutar un MoE multimodal de 35B parámetros en Macs de 16 a 24 GB de RAM unificada. Para cargarlo es obligatorio instalar un plugin nativo precompilado de código cerrado (`wsq.dylib`), lo que constituye una dependencia crítica y un riesgo de seguridad relevante.

La relevancia de esta ficha radica en que ejemplifica una tendencia de cuantización agresiva para hardware de consumo, pero también en las advertencias que arrastra: binario cerrado, autor sin historial verificable, cero descargas y una discrepancia notable entre el nombre del modelo (35B) y los parámetros reales almacenados en safetensors (6.772.960.011).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con vision encoder Qwen3-VL ViT, capas densas de atención, GDN y cabezal MTP nativo |
| Parámetros totales | 6.772.960.011 según safetensors (el nombre comercial indica 35B-A3B; discrepancia no aclarada) |
| Parámetros activos | A3B según nomenclatura del modelo base (no verificado en la información disponible) |
| Longitud de contexto | 64K según los cálculos de RAM activa de la model card (no se especifica máximo oficial) |
| Tipos de cuantización | WSQ-T0: 2,15 bits en bancos de expertos MoE enrutados, 8 bits g64 en densas/atención/MTP, BF16 en visión, embeddings, routers y norms, 4 bits g32 en ngram_table.bin |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 120 bancos de expertos enrutados, capas de atención densa, componentes GDN (probablemente Gated Delta Network u operación similar), expertos compartidos y un cabezal MTP (Multi-Token Prediction) nativo para decodificación especulativa. Incluye además un encoder de visión Qwen3-VL ViT en BF16 completo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación de esta variante es el esquema WSQ, que combina cuantización de muy baja precisión (2,15 bits) en los expertos enrutados con precisión alta en las capas críticas, más una tabla n-gram de 4 bits (12,8 GB) mapeada en CPU bajo demanda para decodificación especulativa. El autor reporta una retención de calidad del 100,2% frente a MLX 8-bit sobre 376 ítems, y un throughput de 163 tok/s en decodificación de un slot y 2.857 t/s en prefill de 16K sobre un M5 Max de 40 GPU. No se documenta el proceso de calibración ni la metodología exacta del benchmark de calidad.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline image-text-to-text, con encoder de visión BF16 completo.
- Procesamiento de imágenes: soporte de entrada visual mediante el ViT Qwen3-VL, desactivable con `--no-vision`.
- Decodificación especulativa nativa: cabezal MTP incluido en 8 bits g64 para acelerar la generación en MLX-Serve.
- Tabla n-gram para PLE (probablemente Prompt Lookup / n-gram speculative decoding) mapeada en CPU.
- Soporte de contexto largo: hasta 64K tokens según las mediciones de RAM de la model card.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo base podría soportarlo, pero no se documenta.

## Casos de uso

- Inferencia local en Macs de 16 GB: el modelo cabe con 15,4 GiB de RAM activa a 64K de contexto (sin visión), lo que permite ejecutar un MoE multimodal en un MacBook Air o Pro base. Es el caso de uso principal declarado por el autor.
- Asistentes multimodales en Apple Silicon: con el encoder de visión BF16 activo (+0,83 GiB), se puede usar para describir imágenes, responder preguntas sobre capturas o extraer texto de documentos escaneados en local.
- Prototipado de agentes con contexto largo: los 64K tokens permiten mantener conversaciones multi-turno extensas o analizar repositorios de código y documentos largos sin truncar.
- Generación de texto a alta velocidad en local: con 163 tok/s de decodificación en M5 Max, es viable para chat interactivo y generación de borradores en tiempo real.
- Prefill rápido de prompts largos: 2.857 t/s en prefill de 16K facilita el procesamiento de documentos extensos antes de la generación.
- Evaluación de técnicas de cuantización extrema: útil para investigadores que quieran medir la degradación de calidad de un MoE a 2,15 bits frente a alternativas de 4 u 8 bits.
- Despliegue de un servidor MLX-Serve local: integrable como backend OpenAI-compatible en MLX-Serve para aplicaciones locales que requieran privacidad de datos.

## Benchmarks y rendimiento

| Métrica | WSQ-T0 | WSQ-T1 | WSQ-T2 | Referencia MLX 8-bit |
|---|---|---|---|---|
| Calidad retenida (376 ítems) | 100,2% (+0,2 pp) | 102,2% (+2,1 pp) | 101,5% (+1,4 pp) | 100% (base) |
| Decodificación 1 slot | 163 tok/s | 146 tok/s (182 con GPU PLE) | 167 tok/s | no disponible |
| Prefill 16K | 2.857 t/s | 2.719 t/s | 2.893 t/s | no disponible |
| Tamaño en disco | 27,4 GB | 29,5 GB | 31,5 GB | no disponible |
| RAM activa a 64K | 15,4 GiB | 17,4 GiB | 19,1 GiB | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de calidad y throughput proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- RAM unificada: 15,4 GiB activos a 64K de contexto sin visión; 16,2 GiB con visión activa. Recomendado 16-24 GB de RAM unificada.
- GPU: Apple Silicon exclusivamente (MLX). El autor reporta mediciones en un M5 Max de 40 GPU. No hay soporte para CUDA, ROCm ni CPU x86.
- Consumer GPU: no aplica; el modelo no está pensado para GPUs NVIDIA o AMD.
- Despliegue: MLX-Serve v26.12.2 con el plugin `wsq.dylib` obligatorio. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 27,4 GB en disco (13,7 GB tronco LM + 0,89 GB visión BF16 + 12,8 GB tabla n-gram de 4 bits).
- Latencia y throughput: 163 tok/s de decodificación y 2.857 t/s de prefill 16K en M5 Max 40 GPU, según el autor.
- En Macs de 16 GB se recomienda pasar `--no-vision` para liberar 0,83 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WSQ-T0 | 6,77B reales (35B-A3B nominal) | 64K | WSQ 2,15 bits MoE | Apache-2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-WSQ-T1 | 6,77B reales (35B-A3B nominal) | 64K | WSQ 2,65 bits MoE | Apache-2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-WSQ-T2 | 6,77B reales (35B-A3B nominal) | 64K | WSQ 3,15 bits MoE | Apache-2.0 | Apple Silicon (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | BF16 | Apache-2.0 | Multiplataforma |

No se dispone de datos de benchmarks estándar ni de comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE multimodales cuantizados para Apple Silicon) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un binario cerrado: `wsq.dylib` es un plugin nativo precompilado de código cerrado que se ejecuta en proceso con mlx-serve bajo los permisos del usuario. El propio autor advierte "install at your own risk". Aunque publica SHA-256 y un resultado de VirusTotal 0/47, no es auditable.
- Discrepancia de parámetros: el nombre indica 35B-A3B, pero safetensors reporta 6.772.960.011 parámetros totales. No se aclara si se debe a la compresión WSQ, a un error de etiquetado o a otra causa.
- Sin verificación independiente: cero descargas y cero likes en el momento de la consulta; las métricas de calidad y velocidad provienen únicamente del autor.
- Riesgo de alucinación: no cuantificado; la cuantización a 2,15 bits en expertos puede degradar la fidelidad factual en dominios especializados, aunque el autor reporte retención del 100,2%.
- Idiomas: no se documenta la cobertura lingüística; el modelo base Qwen suele ser multilingüe, pero no hay confirmación para esta variante.
- Contexto: 64K es el valor usado en las mediciones de RAM; no se confirma si es el máximo soportado por el modelo base.
- Licencia: Apache-2.0 permite uso comercial, pero la dependencia del binario cerrado puede introducir restricciones adicionales no especificadas.
- Hardware restringido: solo Apple Silicon con MLX-Serve; no hay soporte para CUDA, ROCm ni CPU genérica.
- Tabla n-gram de 12,8 GB: aunque se mapea en CPU por defecto, consume disco y puede afectar al rendimiento si se activa GPU PLE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante T1: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T1
- Variante T2: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T2
- Repositorio del plugin wsq-mlx-serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release del binario wsq.dylib: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.0-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Verificación VirusTotal del binario: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
