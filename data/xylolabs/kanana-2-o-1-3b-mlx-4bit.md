# Xylolabs/kanana-2-o-1.3b-MLX-4bit

## Resumen

kanana-2-o-1.3b-MLX-4bit es una cuantización en 4 bits del modelo multimodal kanana-2-o-1.3b de Kakao, convertida al formato MLX para su ejecución en Apple Silicon. El modelo base es un modelo ómnimodal de unos 1.53B parámetros totales que comprende texto, imagen y audio, y responde en texto; está desarrollado por Kakao y orientado a los idiomas coreano e inglés. Esta variante concreta la publica Xylolabs y pesa 0.98 GB en disco.

El modelo resuelve tareas de chat general, comprensión de imágenes y documentos, reconocimiento de voz (incluida transcripción con múltiples hablantes), preguntas habladas y tool calling desde peticiones escritas o habladas. Su relevancia radica en que concentra capacidades de visión y audio en un tamaño compacto que cabe en cualquier Mac con Apple Silicon de 8 GB o más, con contexto de 32K o superior según el autor de la cuantización.

La cuantización aplica 4 bits (`g64`) a las proyecciones del decodificador de texto, mantiene `embed_tokens` y `lm_head` en 8 bits (`g64`) y conserva las normas en BF16. Requiere `mlx-lm >= 0.31.3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM kanana-2-1.3b-instruct + encoder de visión tiny + encoder de audio tiny) |
| Parametros totales | ~1.53B en el modelo base (LLM 1.29B, visión 98.7M, proyector visión 6.8M, audio 122M, proyector audio 11M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K+ (según el autor de la cuantización; el modelo base no especifica cifra exacta en la información disponible) |
| Tipos de cuantizacion | 4-bit MLX (proyecciones del decodificador en 4-bit g64; embed_tokens y lm_head en 8-bit g64; normas en BF16). Existen variantes 8-bit, 6-bit y 3-bit del mismo autor |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Kanana Open License Agreement (licencia "other") |
| Formato de pesos | safetensors (MLX), repositorio de 1.0 GB |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b combina un LLM de 1.29B parámetros (kanana-2-1.3b-instruct) con dos encoders pequeños: uno de visión de 98.7M parámetros con un proyector MLP de fusión de parches 2×2 (6.8M) y uno de audio de 122M parámetros con un proyector 1-D C-Abstractor (11M). El conjunto suma aproximadamente 1.53B parámetros y procesa texto, imagen y audio en una misma petición, respondiendo siempre en texto.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Sí se menciona que el modelo soporta decodificación especulativa mediante un modelo draft específico (kanana-2-o-1.3b-dflash2, ~259M parámetros, rama `dflash2` del repositorio base). La cuantización MLX 4-bit de Xylolabs se evaluó frente a BF16 en WikiText-2, chat y texto bilingüe retenido, con una comprobación de respuestas de 6/7 correctas, igual que las variantes de 8, 6 y 3 bits.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Comprensión de imágenes y documentos (visión).
- Reconocimiento de voz (ASR) y transcripción con múltiples hablantes: hasta 7 hablantes y hasta 20 minutos, con etiquetas de hablante y marcas de tiempo.
- STT en streaming y traducción entre coreano e inglés mientras llega el audio, emitiendo texto en bloques cortos para subtítulos e interpretación en directo.
- Preguntas habladas (spoken question answering) y respuestas en texto.
- Tool calling desde peticiones escritas o habladas mediante la interfaz estándar `tools` de OpenAI.
- Comprensión multimodal combinada: preguntar por voz sobre una foto o un documento, o dar instrucciones escritas sobre un clip de audio.
- Razonamiento multi-paso y uso en agentes: no se detalla explícitamente en la información disponible, aunque el soporte de tool calling lo habilita parcialmente.

## Casos de uso

- Atención al cliente automatizada en coreano e inglés: el modelo gestiona conversaciones multi-turno con contexto de 32K+ tokens y puede invocar funciones mediante la interfaz `tools` para consultar pedidos o abrir incidencias.
- Transcripción de reuniones y entrevistas: con soporte de hasta 7 hablantes y 20 minutos por audio, etiqueta hablantes y marcas de tiempo, útil para actas y análisis posteriores.
- Subtitulado e interpretación en directo: el modo de STT en streaming emite texto en bloques cortos mientras llega el audio, adecuado para subtítulos de baja latencia y traducción coreano-inglés.
- Asistente de accesibilidad por voz: responde preguntas habladas sobre imágenes o documentos, por ejemplo describir una foto o leer un documento enviado por el usuario.
- Procesamiento de documentos con visión: extracción de información de imágenes y documentos combinada con tool calling para volcar resultados estructurados a sistemas externos.
- Automatización de voz en dispositivos: al caber en Mac con Apple Silicon de 8 GB o más, permite prototipos locales de asistentes de voz sin depender de la nube.
- Traducción de audio coreano-inglés en tiempo real: combinación de ASR en streaming y traducción en el mismo modelo para escenarios de atención bilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor de la cuantización sí publica métricas de fidelidad frente a BF16 en `mlx-lm 0.31.3`:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1.58 GB | 0.001099 | 97.51% | 0.000655 | 98.43% | 0.000917 | 97.64% | 6/7 |
| MLX 6-bit | 1.27 GB | 0.003622 | 96.49% | 0.003245 | 97.61% | 0.003524 | 96.69% | 6/7 |
| MLX 4-bit | 0.98 GB | 0.033129 | 90.06% | 0.038114 | 90.79% | 0.036385 | 90.10% | 6/7 |
| MLX 3-bit | 0.84 GB | 0.152931 | 79.49% | 0.192692 | 80.83% | 0.160870 | 79.85% | 6/7 |

## Requisitos de hardware

- VRAM/unified memory estimada: el autor indica que la cuantización 4-bit (0.98 GB de pesos) cabe en cualquier Mac con Apple Silicon de 8 GB o más con contexto de 32K+.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensada para GPUs NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon de 8 GB o superior; no aplica a GPUs de consumo NVIDIA/AMD en este formato.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada. El modelo base dispone de un draft model para decodificación especulativa (dflash2, ~259M), aunque esta cuantización MLX no documenta su uso conjunto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-4bit (esta ficha) | ~1.53B (base) | 32K+ | Texto, imagen, audio | Kanana Open License | Hugging Face, formato MLX |
| kanana-2-o-1.3b (base, BF16) | ~1.53B | no disponible | Texto, imagen, audio | Kanana Open License | Hugging Face |
| kanana-2-o-1.3b-w4a16 | ~1.53B | no disponible | Texto, imagen, audio | Kanana Open License | Hugging Face (rama w4a16) |
| Xylolabs kanana-2-o-1.3b-MLX-8bit | ~1.53B (base) | 32K+ | Texto, imagen, audio | Kanana Open License | Hugging Face, formato MLX |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a coreano e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La cuantización 4-bit degrada la fidelidad frente a BF16: top-1 de ~90% y KL de ~0.033 en WikiText-2, frente a ~97.5% y 0.0011 en 8-bit. Para tareas sensibles a precisión conviene valorar la variante 8-bit.
- La cuantización es solo de texto: la model card indica "text-only MLX 4-bit quantization", por lo que las capacidades de visión y audio del modelo base no están garantizadas en esta variante.
- Riesgo de alucinación: no hay datos específicos publicados; como en cualquier LLM de 1.3B, es esperable en tareas de conocimiento factual.
- Restricciones de licencia: Kanana Open License Agreement; es necesario revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- Formato MLX: no es portable directamente a entornos CUDA; requiere Apple Silicon y `mlx-lm >= 0.31.3`.
- El contexto de 32K+ lo afirma el autor de la cuantización; el modelo base no publica una cifra exacta en la información disponible.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Variante 8-bit de Xylolabs: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Variante 6-bit de Xylolabs: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Variante 3-bit de Xylolabs: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Rama w4a16 del modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16
- Rama dflash2 (draft model): https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/dflash2
