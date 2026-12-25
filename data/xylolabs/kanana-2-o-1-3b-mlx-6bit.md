# Xylolabs/kanana-2-o-1.3b-MLX-6bit

## Resumen

kanana-2-o-1.3b-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo multimodal kanana-2-o-1.3b de Kakao, publicada por Xylolabs para ejecución en Apple Silicon mediante `mlx-lm >= 0.31.3`. El modelo base es un modelo ómnimodal compacto de unos 1,53B de parámetros totales (1,29B de LLM más codificadores de visión y audio de 98,7M y 122M respectivamente) que entiende texto, imagen y audio y responde en texto, con foco en coreano e inglés.

Esta variante cuantizada ocupa 1,27 GB y está pensada para inferencia local en Macs con 8 GB o más de memoria unificada, manteniendo ventanas de contexto de 32K o más. La cuantización aplica 6 bits con grupo `g64` a las proyecciones del decodificador, 8 bits con `g64` a `embed_tokens` y `lm_head`, y deja las capas de normalización en BF16.

Su relevancia radica en que permite desplegar un modelo ómnimodal con reconocimiento de voz multihablante, comprensión de documentos e imágenes y tool calling en hardware de consumo Apple, algo poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LLM kanana-2-1.3b-instruct) con codificadores de visión y audio y proyectores MLP / 1-D C-Abstractor |
| Parametros totales | ~1,53B en el modelo base (1,29B LLM + 98,7M visión + 6,8M proyector visión + 122M audio + 11M proyector audio); cuantizado a 6 bits en este repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K o más (según la model card, cabe con 32K+ de contexto en Macs de 8 GB+) |
| Tipos de cuantizacion | 6 bits g64 en proyecciones del decodificador, 8 bits g64 en `embed_tokens` y `lm_head`, normas en BF16; el repo base ofrece también 8-bit, 4-bit y 3-bit MLX, además de w4a16 |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Kanana Open License Agreement (licencia `other`, `kanana-open-license`) |
| Formato de pesos | safetensors (MLX); tamaño del repo 1,3 GB, pesos de 1,27 GB |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un modelo ómnimodal construido sobre el LLM kanana-2-1.3b-instruct de Kakao, al que se añaden dos codificadores: kanana-2-vision-encoder-tiny (98,7M) con un proyector MLP de fusión de parches 2×2 (6,8M), y kanana-2-audio-encoder-tiny (122M) con un proyector 1-D C-Abstractor (11M). El conjunto suma aproximadamente 1,53B de parámetros y procesa texto, imagen y audio en una sola petición, generando siempre respuesta en texto.

La model card del modelo base no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Sí se menciona la existencia de un modelo draft de ~259M (`dflash2`) para decodificación especulativa, orientado a reducir la latencia de generación.

Esta variante de Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento con 6 bits `g64` en las proyecciones del decodificador y 8 bits `g64` en los embeddings y la cabeza de salida. Las métricas de fidelidad frente a BF16 se midieron en `mlx-lm 0.31.3` sobre WikiText-2, chat y texto bilingüe reservado.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Comprensión de imágenes y documentos en una misma petición junto con texto.
- Reconocimiento de voz (ASR) con transcripción multihablante de hasta 7 hablantes y hasta 20 minutos, con etiquetas de hablante y marcas de tiempo.
- Streaming STT y traducción entre coreano e inglés mientras llega el audio, emitiendo texto en bloques para subtítulos e interpretación en directo.
- Respuesta a preguntas habladas (spoken QA) y preguntas sobre imágenes o documentos.
- Tool calling desde peticiones escritas o habladas mediante la interfaz estándar `tools` de OpenAI.
- Capacidad multimodal combinada: preguntar por voz sobre una foto o dar instrucciones escritas sobre un clip de audio.

## Casos de uso

- Subtitulado en directo: el modelo transcribe y traduce audio en streaming emitiendo texto en bloques, adecuado para captions de baja latencia en coreano e inglés.
- Interpretación simultánea ligera: la traducción en streaming ko/en permite montar un asistente de interpretación local en un Mac sin depender de la nube.
- Actas de reuniones multihablante: transcribe conversaciones de hasta 7 personas y 20 minutos con etiquetas de hablante y timestamps, útil para generar resúmenes posteriores.
- Asistente por voz con acciones: el tool calling desde peticiones habladas permite ejecutar funciones (calendario, búsqueda, automatización) dictadas por voz.
- Comprensión de documentos con preguntas: el codificador de visión permite extraer información de facturas, formularios o capturas y responder preguntas sobre ellas en local.
- Atención al cliente bilingüe en el dispositivo: conversaciones multi-turno en coreano e inglés con 32K de contexto, desplegables en equipos Apple sin servidor.
- Prototipado de agentes locales: integración con `mlx-lm` y la interfaz `tools` para probar flujos de agente en un portátil antes de pasar a modelos mayores.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a BF16 en `mlx-lm 0.31.3`, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| **Xylolabs MLX 6-bit** | **1,27 GB** | **0,003622** | **96,49%** | **0,003245** | **97,61%** | **0,003524** | **96,69%** | **6/7** |
| Xylolabs MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| Xylolabs MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria: la model card indica que cabe en cualquier Mac con Apple Silicon y 8 GB o más, con contexto de 32K o más.
- Pesos: 1,27 GB en disco (6 bits); el repo completo ocupa 1,3 GB.
- GPU recomendadas: Apple Silicon (M1 en adelante); no está pensado para GPU NVIDIA, ya que usa el backend MLX.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `mlx_lm.generate` o API Python de mlx-lm). No es compatible con vLLM, llama.cpp, TGI ni Ollama en su forma MLX.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo base ofrece un draft de ~259M (`dflash2`) para decodificación especulativa, pero no hay cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs kanana-2-o-1.3b-MLX-6bit | ~1,53B (base) | 32K+ | Texto, imagen, audio | Kanana Open License | MLX, safetensors |
| Xylolabs kanana-2-o-1.3b-MLX-8bit | ~1,53B (base) | 32K+ | Texto, imagen, audio | Kanana Open License | MLX, 1,58 GB, mayor fidelidad (97,51% top-1 en WikiText-2) |
| Xylolabs kanana-2-o-1.3b-MLX-4bit | ~1,53B (base) | 32K+ | Texto, imagen, audio | Kanana Open License | MLX, 0,98 GB, menor fidelidad (90,06% top-1) |
| kakaocorp/kanana-2-o-1.3b (BF16) | ~1,53B | 32K+ | Texto, imagen, audio | Kanana Open License | Pesos originales, revisión `main`, `w4a16` y draft `dflash2` |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo admite coreano e inglés; no hay soporte declarado para castellano.
- Esta variante es solo de texto en su interfaz MLX: la model card la describe como "Text-only MLX 6-bit quantization", por lo que las capacidades de visión y audio del modelo base pueden no estar operativas en este paquete.
- La licencia Kanana Open License no es una licencia open source estándar; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- La cuantización introduce degradación medible: KL de 0,0036 en WikiText-2 y 96,49% de acuerdo top-1 frente a BF16, con un 6/7 en la comprobación de respuestas; para tareas sensibles a la precisión conviene valorar la variante de 8 bits.
- Riesgo de alucinación inherente a un modelo de 1,3B; no hay evaluaciones publicadas de sesgo ni de robustez.
- Dependencia estricta de `mlx-lm >= 0.31.3` y de hardware Apple Silicon; no hay soporte para CUDA.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Variante 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencias arXiv citadas en los tags: arxiv:2605.27984 y arxiv:2604.19782
