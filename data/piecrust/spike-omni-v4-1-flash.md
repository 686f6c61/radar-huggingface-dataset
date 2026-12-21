# Piecrust/Spike-Omni-V4.1-Flash

## Resumen

Spike-Omni-V4.1-Flash es un modelo multimodal omni (texto, vision y audio) publicado por Piecrust bajo licencia Apache 2.0. Se construye sobre el modelo de lenguaje DeepSeek-V4.1-Flash-1214-Abliterated (una variante "abliterated" y sin censura de DeepSeek-V4.1-Flash) al que se le acopla un encoder acustico de 314 millones de parametros extraido de Qwen3-ASR-1.7B y un proyector multimodal (audio aligner) de 36,73 millones de parametros en BF16, entrenado en fases sucesivas.

La propuesta tecnica es evitar el pipeline clasico STT → LLM: en lugar de transcribir el audio a texto, las embeddings acusticas entran directamente en DeepSeek junto con el contexto visual y conversacional, lo que preserva tono, prosodia y emocion y elimina errores de transcripcion en nombres propios, marcas o comandos mixtos aleman/ingles. El modelo mantiene intactos los pesos de texto, codigo, razonamiento y vision del modelo base (0,000 % de deriva segun el autor).

La release v2.1 ("Global-26 Polish") incorpora un pulido de 500 pasos sobre 28.969 clips sin fuga de datos, orientado a ortografia de nombres propios, pares minimos con acentos y alineacion de audio largo hasta 55 segundos. El repositorio ocupa 511,2 GB, con ventana de contexto de 1 millon de tokens y soporte declarado de 26 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal omni: LLM DeepSeek-V4.1-Flash (abliterated) + vision aligner + encoder acustico AuT (314M, de Qwen3-ASR-1.7B) + audio aligner MLP (36,73M, BF16) |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar; el repo pesa 511,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 tokens (6,25 tokens de audio por segundo + 2 delimitadores) |
| Tipos de cuantizacion | FP4, FP8 y BF16 en los shards del LLM; BF16 en el audio aligner; 8-bit en los tags del repo |
| Idiomas soportados | 26 idiomas globales: EU-8 (de, en, fr, es, it, nl, pl, pt), EMEA (sv, da, fi, cs, hu, ro, el, ru, tr, ar) y Asia (zh, yue, ja, ko, hi, vi, th, id). La metadata de la model card lista solo de, en, fr, es, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (48 shards FP4/FP8/BF16 para el LLM, `audio_tower.safetensors` de 628,7 MB y `audio_aligner.safetensors` de 73,5 MB) |

## Arquitectura y entrenamiento

El modelo es un ensamblaje de tres piezas. El nucleo es DeepSeek-V4.1-Flash-1214-Abliterated (510,3 GB, 48 shards en FP4/FP8/BF16 con su vision aligner), una variante abliterated del DeepSeek-V4.1-Flash que conserva el comportamiento de texto, codigo, razonamiento y vision. Sobre el se monta un encoder acustico AuT de 314 millones de parametros extraido de Qwen3-ASR-1.7B (sin su decodificador de texto de 1.700 millones), empaquetado como `audio_tower.safetensors` (628,7 MB), y un proyector MLP de 36,73 millones de parametros en BF16 (`audio_aligner.safetensors`, 73,5 MB) que traduce las embeddings acusticas al espacio del LLM.

El entrenamiento del adaptador se hizo en fases: v2 Fase 1 (`step_005500`), v2 Fase 2 (`step_000700`) y v2.1 Polish (`step_000500`), esta ultima sobre 28.969 clips libres de fuga de datos. El objetivo del pulido fue la ortografia de nombres propios y marcas, los pares minimos con acentos y la alineacion de audio largo hasta 55 segundos. Segun el autor, el proceso no modifica los pesos del LLM ni del vision aligner (deriva de 0,000 %). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion principal es la entrada nativa de audio (zero-STT) con una latencia de frontend de audio de 15 a 25 ms para un clip de 2 segundos, frente a unos 400 ms con un ASR externo.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas heredados integramente del LLM base DeepSeek-V4.1-Flash.
- Vision (image-text-to-text) con el vision aligner del modelo base, sin modificar.
- Entrada nativa de audio sin transcripcion intermedia (zero-STT), con 26 idiomas globales.
- Traduccion de voz, reconocimiento de emociones a partir de la onda (tono, prosodia, urgencia, calidez) y resumen de audio.
- Tareas de audio mas alla del ASR: preguntas y respuestas sobre audio, comandos en vivo y salida JSON estructurada ("Call JSON").
- Soporte de audio largo alineado hasta 55 segundos (servido en un solo paso hasta 45 segundos, con robustez a silencios y prefijos).
- Capacidades multilingues en 26 idiomas, con especial enfasis en aleman e ingles y en comandos mixtos entre ambos.
- Ventana de contexto de 1 millon de tokens, con 6,25 tokens de audio por segundo y 2 delimitadores.
- El autor no documenta de forma explicita soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de voz de escritorio con contexto visual: el usuario dicta comandos mientras el modelo ve la pantalla; las embeddings acusticas entran directamente en DeepSeek junto al contexto visual, evitando que un STT intermedio estropee nombres de aplicaciones o comandos mixtos aleman/ingles.
- Traduccion de voz en tiempo real: el modelo recibe el audio original y devuelve texto traducido, preservando la intencion y el tono en llamadas o reuniones multilingues de hasta 45 segundos por pasaje.
- Analisis de llamadas de atencion al cliente: con reconocimiento de emociones y salida JSON, se puede extraer intencion, sentimiento y campos estructurados de grabaciones sin pasar por un pipeline de transcripcion.
- Dictado tecnico con terminologia especializada: el pulido v2.1 reduce el WER en nombres propios tecnicos un 45 % (de 10,62 % a 5,79 %), lo que lo hace adecuado para documentacion de ingenieria, marcas y productos.
- Resumen y Q&A de audio largo: con alineacion hasta 55 segundos y contexto de 1 millon de tokens, sirve para resumir notas de voz, ponencias cortas o clips de podcast.
- Accesibilidad y control por voz: comandos en vivo con WER del 2,38 % (0,0 % en aleman, 5,0 % en ingles) permiten interfaces de voz de baja latencia (15-25 ms de frontend) para usuarios con movilidad reducida.
- Moderacion y analisis de contenido audiovisual: combinando vision y audio nativos, el modelo puede describir escenas y transcribir/interpretar el audio en una sola pasada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (v2.1 frente a v2.0):

| Metrica | DS-V4.1-Flash Abliterated | Spike-Omni v2.0 | Spike-Omni v2.1 |
|---|---|---|---|
| Texto, codigo y razonamiento nativos | 100 % | 100 % | 100 % (deriva 0,000 %) |
| Vision nativa | 100 % | 100 % | 100 % |
| Entrada de voz nativa (zero-STT) | — | 26 idiomas | 26 idiomas |
| Latencia de frontend de audio (clip de 2 s) | ~400 ms (ASR externo) | ~15-25 ms | ~15-25 ms |
| Clip de audio alineado maximo | — | <= 45 s | <= 55 s |
| WER en aleman (held-out en vivo) | — | 12,17 % | 6,58 % (-46 % relativo) |
| WER held-out EU-8 / Asia | — | 8,14 % / 15,86 % | 7,24 % / 15,43 % |
| WER en nombres propios tecnicos | — | 10,62 % (50,0 % exactos) | 5,79 % (57,1 % exactos, -45 %) |
| WER en comandos en vivo zero-shot | — | 2,38 % (0,0 % DE, 5,0 % EN) | 2,38 % (0,0 % DE, 5,0 % EN, 7/8 exactos) |
| PPL en FLEURS-26 test oficial | — | EU-8 1,145 / EMEA 1,217 / Asia 1,248 | EU-8 1,159 / EMEA 1,222 / Asia 1,244 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repositorio pesa 511,2 GB y el recuento de parametros esta sin verificar, por lo que no se puede inferir el tamano real de pesos ni la VRAM necesaria.
- El LLM base ocupa 510,3 GB en shards FP4/FP8/BF16, lo que en la practica exige despliegues multi-GPU de centro de datos; el adaptador de audio anade 628,7 MB (encoder) y 73,5 MB (proyector).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el volumen de pesos, no cabe en GPUs de consumo (RTX 4090, etc.) en su configuracion completa.
- Opciones de despliegue: libreria `transformers` (el repo incluye tag `endpoints_compatible`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 15-25 ms de latencia de frontend de audio para un clip de 2 segundos; no hay datos de throughput de generacion de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spike-Omni-V4.1-Flash v2.1 | No disponible (repo de 511,2 GB) | 1M tokens | Texto + vision + audio | Apache 2.0 | Hugging Face (40 descargas, 1 like) |
| DeepSeek-V4.1-Flash-1214-Abliterated | No disponible (510,3 GB) | 1M tokens | Texto + vision | Apache 2.0 | Hugging Face (modelo base de este) |
| Qwen3-ASR-1.7B | 1.700M (decodificador de texto; encoder AuT de 314M) | No disponible | Audio a texto | No disponible en la informacion | Hugging Face (fuente del encoder acustico) |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria (omni texto+vision+audio) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": los filtros de seguridad del modelo base han sido eliminados deliberadamente, lo que implica riesgo de generar contenido inapropiado o danino sin las salvaguardas habituales; no es apto para despliegues orientados al publico sin moderacion externa.
- Riesgo de alucinacion inherente al LLM base y agravado en tareas de audio por la entrada de embeddings acusticos sin transcripcion verificable.
- El WER en idiomas asiaticos (15,43 %) y en EMEA (1,222 de PPL) es peor que en EU-8 (7,24 % de WER, 1,159 de PPL); el rendimiento no es homogeneo entre idiomas.
- La alineacion de audio esta limitada a 55 segundos (45 segundos en servicio de un solo paso); clips mas largos requieren troceado.
- El recuento de parametros del repositorio esta sin verificar y el tamano de 511,2 GB dificulta el despliegue en infraestructura modesto.
- La licencia Apache 2.0 permite uso comercial, pero la condicion de modelo abliterated puede entrar en conflicto con politicas de uso responsable y con requisitos regulatorios (por ejemplo, el AI Act europeo) en aplicaciones de alto riesgo.
- El modelo tiene un historial muy limitado en Hugging Face (40 descargas, 1 like, creado en diciembre de 2026), por lo que la validacion comunitaria es escasa.
- La metadata de idiomas de la model card (8 idiomas) no coincide con los 26 idiomas declarados en el cuerpo; conviene verificar el soporte real por idioma antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Piecrust/Spike-Omni-V4.1-Flash
- Modelo base: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Adaptador de audio drop-in: https://huggingface.co/Piecrust/Spike-Audio-Adapter-V4.1-Flash
- Encoder acustico de origen: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Coleccion Spike Omni & Audio: https://huggingface.co/collections/Piecrust/spike-omni-and-audio-6b22b08654927132396d5678
- Tag v1.0: https://huggingface.co/Piecrust/Spike-Omni-V4.1-Flash/tree/v1.0
- Tag v2.0: https://huggingface.co/Piecrust/Spike-Omni-V4.1-Flash/tree/v2.0
