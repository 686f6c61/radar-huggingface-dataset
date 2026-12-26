# vanch007/SherryOmni-1.0-MLX-4bit

## Resumen

SherryOmni-1.0-MLX-4bit es una conversion a 4 bits para Apple Silicon (formato MLX) del modelo multimodal any-to-any `valendra/sherryomni-1.0`, orientado a conversacion de voz a voz (speech-to-speech) continua con entrada y salida de audio y texto. La publica el usuario `vanch007` a partir del modelo original de Valendra (Jose Carlos Garcia Ortega y Marta Barea-Sepulveda), presentado en el articulo *SherryOmni: How Far Can One GPU Take You?* (arXiv:2612.40932).

El snapshot original en BF16 ocupa 122,75 GB; esta conversion lo reduce a 34,79 GiB (3,27 veces menos) integrando un Thinker Qwen4-35B-A3B MoE de 40 capas con 256 expertos (top-8), un Talker MoE de 20 capas y 128 expertos (top-6), un CodePredictor de 5 capas, un codificador acustico Cohere Transcribe 2.0 FastConformer de 48 capas y un vocoder BigVGAN de 24 kHz. Con el modo opcional `--mmap-ngram` la memoria unificada pico baja a 26,05-26,52 GiB, lo que permite ejecutarlo en Macs de 36-48 GB o mas sin CUDA, sin vLLM y sin PyTorch en tiempo de ejecucion.

Su relevancia radica en que ofrece inferencia nativa de un sistema completo de voz conversacional (sin ASR intermedio) en hardware de consumo de Apple, con soporte para es, en, pt, fr, it, de y zh, tool calling silencioso y seis voces integradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker MoE Qwen4-35B-A3B (40 capas, 256 expertos top-8, Hyper-Connections de 4 flujos, GatedDeltaNet, QSA) + Talker MoE (20 capas, 128 expertos top-6) + CodePredictor (5 capas) + codificador FastConformer de 48 capas (6,25 Hz) + vocoder BigVGAN SnakeBeta a 24 kHz |
| Parametros totales | No disponible en detalle; el Thinker es Qwen4-35B-A3B (35B totales, 3B activos segun el sufijo) y la tabla PLE n-gram contiene 160.003.584 entradas x 128 |
| Parametros activos | 3B en el Thinker (A3B); Talker y CodePredictor no disponibles |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine con grupo de 64 en Thinker, ngram, Talker y code_predictor; 8-bit affine (g64) en el codificador acustico; BF16 en normas, routers, HC, PLE, indexer, speech_embedding y code2wav; FP32 en el proyector SwiGLU |
| Idiomas soportados | es, en, pt, fr, it, de, zh (el chino, aunque listado en metadatos, se prueba como no listado en la model card) |
| Licencia | MIT (modificaciones de Valendra) + Apache 2.0 (Qwen4-35B-A3B, Cohere Transcribe 2.0 y Qwen3-Omni Talker/Code2Wav); etiqueta `mit-and-apache-2.0` |
| Formato de pesos | Safetensors MLX (directorio `thinker/`, `talker/`, `acoustic/`, `code2wav/`) y binarios empaquetados `ngram_{weight,scales,biases}.bin` |

## Arquitectura y entrenamiento

La arquitectura combina varias piezas: un Thinker MoE basado en Qwen4-35B-A3B con 40 capas, 256 expertos y top-8, que incorpora Hyper-Connections de 4 flujos, capas GatedDeltaNet, QSA (indexer de atencion) y una tabla PLE (Per-Layer Embeddings) de n-gramas con 160.003.584 entradas x 128 almacenada en `ngram/`. Sobre el opera un Talker MoE de 20 capas y 128 expertos (top-6) con un CodePredictor de 5 capas que genera tokens acusticos y seis voces integradas (`dave`, `alba`, `bruno`, `clara`, `mateo`, `piper`). El audio entra por un codificador FastConformer (Cohere Transcribe 2.0, 48 capas, salida a 6,25 Hz) y se sintetiza con un Transformer de ventana deslizante de 8 capas y SnakeBeta BigVGAN a 24 kHz.

La model card no detalla el dataset de entrenamiento, el numero de tokens ni si se emplearon RLHF o DPO. El Thinker expone niveles de esfuerzo de razonamiento (`none`, `low`, `high`, `xhigh`) y etiquetas think y tool_call silenciosas (no se emiten en la salida de voz). La conversion a MLX la realiza un runtime propio (`sherryomni-mlx`), no `mlx-lm`, porque requiere soporte para Hyper-Connections de Qwen4, busqueda n-gram PLE, GatedDeltaNet, indexer QSA, FastConformer, Talker y Code2Wav.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`none`, `low`, `high`, `xhigh`).
- Conversacion de voz a voz continua sin ASR intermedio, con tokens acusticos a 6,25 Hz.
- Entrada y salida de audio y texto (any-to-any; solo audio y texto, sin imagen ni video).
- Tool calling silencioso en formato `qwen3_xml`; un unico tool call automatico por turno.
- Auto-correccion en la misma intervencion: el ejemplo de pedido AB7429 corregido a AB7492 se resuelve silenciosamente con `lookup_order` y confirmacion hablada.
- Multilingue: es, en, pt, fr, it, de y zh, con traduccion cruzada de voz (es->en) y code-switching en+es.
- Memoria de voz larga: 24,4 s de audio se transcriben a solo 222 tokens de prompt.
- Robustez acustica: 6 de 6 llamadas correctas a `get_weather` con SNR de 10, 5 y 0 dB, espanol a 1,35x, paso banda telefonico de 300-3400 Hz y entrada a -18 dB.
- Seis voces integradas (`dave`, `alba`, `bruno`, `clara`, `mateo`, `piper`); no hay clonacion zero-shot.

## Casos de uso

- Atencion al cliente por voz: gestiona conversaciones multi-turno en es/en/pt/fr/it/de/zh con tool calling silencioso para consultar pedidos, cancelar reservas y confirmar acciones habladas, sin pasar por un ASR separado.
- Asistentes locales en Mac sin nube: inferencia pura en MLX en Apple Silicon de 48 GB o mas permite desplegar un asistente conversacional privado sin CUDA ni GPU dedicada.
- Notas de voz y extraccion de datos: un audio de 24,4 s se comprime a 222 tokens de prompt y permite extraer JSON estructurado (unidades, precio, fecha corregida, asignados) dentro de un flujo de dictado.
- Sistemas de telefonia o atencion con ruido: el modelo mantiene 6 de 6 llamadas correctas a `get_weather` con SNR de 0-10 dB, filtro telefonico 300-3400 Hz y volumen bajo (-18 dB), adecuado para centralitas o recepcionistas automatizadas.
- Traduccion e interpretacion de voz: soporta S2S es->en y code-switching en+es, util en soportes multilingues o reuniones bilingues.
- Automatizacion de agente con un solo tool call por turno: pipelines donde el modelo razona, decide una accion y confirma verbalmente, como en el ejemplo `lookup_order` -> confirmacion -> `cancel_order`.
- Prototipado y evaluacion en investigacion: la licencia MIT/Apache 2.0 y los benchmarks publicados en la model card permiten reproducir resultados en Apple Silicon sin CUDA.

## Benchmarks y rendimiento

Datos medidos por el autor en un Mac M3 Max de 128 GiB, MLX 0.31.0, modelo cargado desde SSD externo USB exFAT:

| Modo | RAM activa | RAM pico | Carga en frio | TTFT Thinker | Decode Thinker | Talker | Code2Wav | RTF de voz |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| RAM | 34,79 GiB | 35,41-37,33 GiB | 62,8 s | 331-1.028 ms | 15,68-16,61 tok/s | 17,5-19,3 f/s | ~35x RT | 0,676-0,743 |
| `--mmap-ngram` | 24,13 GiB | 26,05-26,52 GiB | 58,3 s | 401-497 ms | 15,63 tok/s (caliente: 18,2-26,3 tok/s) | 15,0-19,3 f/s | ~35x RT | 0,679-0,894 |

Sonda de los 5 primeros frames (0,4 s de PCM) de Talker + Code2Wav: 270-403 ms (313,6 ms en ingles con `dave`, 402,5 ms en espanol con `alba`). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM unificada: 34,79 GiB en modo RAM completa; 24,13 GiB activos y 26,05-26,52 GiB pico con `--mmap-ngram`.
- Mac recomendados: 48 GB o mas en modo RAM o `--mmap-ngram`; 36 GB obliga a `--mmap-ngram` (mejor con SSD NVMe interno para evitar latencias de paginas frias por USB); 32 GB es limite y puede fallar con los limites de memoria cableada de macOS.
- GPU: solo Apple Silicon (MLX); no hay soporte CUDA, vLLM ni PyTorch/transformers en el runtime de esta conversion.
- Opciones de despliegue: runtime propio `sherryomni-mlx` (no es compatible todavia con `mlx-lm`).
- Rendimiento medido en M3 Max 128 GiB: TTFT de 331 a 1.028 ms, 15,6-16,6 tok/s en Thinker, 15-19,3 frames/s en Talker, Code2Wav a ~35x tiempo real y RTF de voz de 0,676 a 0,894.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SherryOmni-1.0-MLX-4bit | Qwen4-35B-A3B MoE (3B activos) + Talker + FastConformer + BigVGAN | no disponible | es, en, pt, fr, it, de, zh | MIT + Apache 2.0 | Hugging Face (MLX, Apple Silicon) |
| valendra/sherryomni-1.0 (BF16) | Mismo modelo base, 122,75 GB | no disponible | es, en, pt, fr, it, de, zh | MIT + Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2.0 (solo encoder usado aqui) | 48 capas FastConformer, 6,25 Hz | no disponible | no disponible | Apache 2.0 | Uso como componente |

No se dispone de datos de benchmarks comparativos con otros sistemas speech-to-speech en la informacion proporcionada.

## Limitaciones y advertencias

- Antes del Talker conviene normalizar simbolos: `$`, `%`, `÷`, `=`, parentesis, Markdown (`**`) y siglas como `GraphQL` pueden provocar errores de pronunciacion; hay que instruir al Thinker para que genere palabras habladas sin simbolos ni Markdown.
- Hay que fijar una identidad de sistema explicita: los pesos de Qwen4-35B-A3B estan congelados y, sin prompt de persona, el modelo se identifica como "Qwen / Tongyi Lab".
- Alcance: solo audio y texto (sin imagen ni video); seis voces fijas sin clonacion zero-shot; clips limitados a 20 ms - 30 s; un unico tool call automatico por turno (`qwen3_xml`).
- El runtime es propio (`sherryomni-mlx`), no `mlx-lm`; puede haber incompatibilidades con herramientas MLX estandar.
- En Macs de 32 GB el modo `--mmap-ngram` puede fallar por los limites de memoria cableada de macOS; en 36 GB usar SSD NVMe interno para evitar caidas de latencia.
- La licencia es mixta (MIT para las modificaciones de Valendra, Apache 2.0 para los componentes Qwen4, Cohere Transcribe 2.0 y Qwen3-Omni); hay que revisar `LICENSE`, `LICENSE-Qwen4` y `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de generacion; no consta evaluacion publica de sesgos ni de exactitud en tool calling fuera de los casos reportados.
- No compatible con CUDA ni vLLM; el despliegue en servidores NVIDIA requiere otra version del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/SherryOmni-1.0-MLX-4bit
- Modelo base: https://huggingface.co/valendra/sherryomni-1.0
- Articulo *SherryOmni: How Far Can One GPU Take You?*: https://arxiv.org/abs/2612.40932
- Perfil del autor: https://huggingface.co/vanch007
