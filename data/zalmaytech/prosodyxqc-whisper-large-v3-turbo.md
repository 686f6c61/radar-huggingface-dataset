# zalmaytech/prosodyxqc-whisper-large-v3-turbo

## Resumen

ProsodyXQC es un modelo de reconocimiento automático del habla (ASR) derivado de `openai/whisper-large-v3-turbo` mediante ajuste fino con LoRA dual sobre el codificador de audio y el decodificador de texto. Lo desarrolla el usuario de Hugging Face `zalmaytech` y su objetivo es transcribir voz de forma literal e inyectar etiquetas inline compactas que capturan intensidad (volumen), afecto emocional y énfasis a nivel de palabra, pensadas para alimentar sistemas de dictado con LLM posteriores.

El modelo mantiene la arquitectura Whisper Large-v3-Turbo (32 capas de codificador, 4 de decodificador, 128 bins mel) y añade 20 tokens atómicos especiales inicializados semánticamente a partir de embeddings de palabras descriptivas. La propuesta diferencial es que el habla neutra permanece sin etiquetar (sin sobrecoste de tokens), mientras que las expresiones marcadas reciben etiquetas como `[calm]`, `[loud]`, `[frustrated]` o `<emphasis>palabra</emphasis>`.

Es relevante porque separa la transcripción de la prosodia en un único modelo de ASR, evitando pipelines separados de emoción y énfasis. El repositorio ocupa 2,6 GB, la licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con LoRA dual en encoder y decoder |
| Parametros totales | No disponible (el recuento del repo no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s; no se indica en la ficha) |
| Tipos de cuantizacion | int8_float16 (ejemplo oficial con faster-whisper); otras no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,6 GB); compatible con CTranslate2/faster-whisper |

## Arquitectura y entrenamiento

El backbone es `openai/whisper-large-v3-turbo`, con 32 capas de codificador, 4 capas de decodificador y 128 bins mel. Sobre él se aplica un adaptador LoRA dual (encoder y decoder) con `r=32`, `lora_alpha=64`, módulos objetivo `[q_proj, k_proj, v_proj, out_proj, fc1, fc2]` y `modules_to_save=[embed_tokens, proj_out]`. Se añaden 20 tokens especiales atómicos inicializados semánticamente desde embeddings de palabras descriptivas, lo que permite que el decodificador emita etiquetas de prosodia como tokens normales.

La mezcla de datos de entrenamiento combina Expresso (habla humana expresiva), LibriSpeech (controles neutros limpios para anti-alucinación), dictado sintético de desarrollador y ventanas empaquetadas contrastivas multi-segmento. El esquema de etiquetas v1.0 incluye intensidad (`[whisper]`, `[calm]`, `[loud]`, `[shout]`), emoción (`[excited]`, `[frustrated]`, `[angry]`, `[sad]`, `[urgent]`) y énfasis (`<emphasis>palabra</emphasis>`), todas con etiqueta de cierre correspondiente. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Transcripción literal de voz en inglés con soporte de etiquetado prosódico inline.
- Detección de intensidad/volumen: `[whisper]`, `[calm]`, `[loud]`, `[shout]`.
- Detección de afecto emocional: `[excited]`, `[frustrated]`, `[angry]`, `[sad]`, `[urgent]`.
- Marcado de énfasis a nivel de palabra con `<emphasis>palabra</emphasis>`.
- Salida sin etiquetas para habla neutra (sin sobrecoste de tokens).
- Compatible con `faster-whisper` / CTranslate2 y con `transformers` (`WhisperForConditionalGeneration` + `WhisperProcessor`).
- No se indica soporte de tool calling, agentes, visión ni audio más allá de ASR.
- Capacidad multilingüe limitada al inglés declarado.

## Casos de uso

- Dictado con LLM posterior: el transcript etiquetado se pasa a un LLM con un system prompt que interpreta las etiquetas para ajustar tono, priorizar urgencias y desescalar frustración; el modelo es adecuado porque separa prosodia y texto en una sola pasada.
- Atención al cliente con detección de enfado: llamadas en inglés donde las etiquetas `[frustrated]` o `[angry]` permiten enrutar a agentes humanos o activar protocolos de escalado sin un clasificador de emoción aparte.
- Análisis de reuniones y entrevistas: transcripción con marcas de énfasis y volumen para localizar momentos clave (`<emphasis>`, `[loud]`) en grabaciones largas segmentadas en ventanas de 30 s.
- Accesibilidad y subtitulado enriquecido: subtítulos que reflejan no solo el texto sino la intensidad y emoción, útil para contenido audiovisual en inglés.
- Evaluación de calidad de locución: comparar la prosodia detectada (`[calm]` frente a `[loud]`) para auditar grabaciones de locutores o agentes.
- Investigación en habla expresiva: usar el modelo como extractor de anotaciones prosódicas automáticas sobre corpus como Expresso o LibriSpeech, con métricas de F1 por etiqueta ya reportadas.
- Pipelines de voz a texto para desarrolladores: dictado técnico con énfasis en términos clave, integrándose en editores o herramientas de notas.

## Benchmarks y rendimiento

Evaluación sobre 348 clips de test retenidos (Expresso, LibriSpeech, dictado sintético de desarrollador y ventanas contrastivas empaquetadas):

| Metrica | Whisper Large-v3-Turbo (base) | ProsodyXQC LoRA (merged) |
|---|---|---|
| Plain WER (etiquetas eliminadas) | — | 3,35 % |
| Normalized WER (minusculas, sin puntuacion) | — | 1,51 % |
| Tag Micro-F1 (P / R / F1) | 0,000 | 0,785 (0,872 / 0,713) |
| Tag Macro-F1 (10 etiquetas) | 0,000 | 0,837 |
| Emotion F1 | 0,000 | 0,948 |
| Intensity F1 | 0,000 | 0,538 |
| Word Emphasis Span F1 | 0,000 | 0,630 (palabra exacta: 0,341) |
| Mean Span Boundary IoU | 0,000 | 0,826 |
| Neutral Hallucination Rate (109 clips neutros) | 0,00 % | 3,67 % |
| Tag Grammar Validity Rate | 100,00 % | 100,00 % |

Desglose por etiqueta (F1): `whisper` 1,000 (soporte 1); `calm` 0,326 (18); `loud` 0,759 (16); `shout` 1,000 (2); `excited` 0,993 (73); `frustrated` 0,957 (106); `angry` 1,000 (2); `sad` 0,846 (40); `urgent` 0,857 (4); `emphasis` 0,630 (216).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 2,6 GB en safetensors. Con cuantización `int8_float16` (ejemplo oficial de faster-whisper) el modelo debería caber en GPUs consumer de 8 GB o superiores, aunque no se confirma en la ficha.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU consumer: previsiblemente sí en GPUs de 8-12 GB con cuantización int8, pero no confirmado por el autor.
- Despliegue: `faster-whisper` / CTranslate2 (documentado) y `transformers` (documentado). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prosodia/emocion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProsodyXQC (este) | No disponible | No disponible (ventanas 30 s) | Si, etiquetas inline | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | No disponible en la ficha | Ventanas 30 s | No | Apache 2.0 | Hugging Face |
| Whisper large-v3 | No disponible en la ficha | Ventanas 30 s | No | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos de ASR con prosodia (por ejemplo, variantes de emoción sobre Whisper) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés declarado; no hay soporte multilingüe verificado.
- La etiqueta `calm` tiene un F1 bajo (0,326) y `intensity` global queda en 0,538, por lo que la detección de volumen es la dimensión más débil.
- El énfasis a nivel de palabra exacta tiene F1 de 0,341; el span F1 (0,630) es más fiable que la palabra concreta.
- Tasa de alucinación en habla neutra del 3,67 % (frente al 0,00 % del base), un caveat para producción en clips neutros.
- Algunas etiquetas tienen soportes muy bajos en test (`whisper` 1, `shout` 2, `angry` 2, `urgent` 4), por lo que sus F1 de 1,000 o 0,857 no son estadísticamente robustos.
- El modelo inyecta etiquetas en el texto; los consumidores deben parsearlas o eliminarlas antes de usar el transcript como texto plano.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni términos de uso responsable.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM verificados.

## Enlaces

- Hugging Face: https://huggingface.co/zalmaytech/prosodyxqc-whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset Expresso: https://huggingface.co/datasets/ylacombe/expresso
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
