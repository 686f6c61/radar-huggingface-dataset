# Vetrocml/qwen3-tts-1.7b-ru-narrator

## Resumen

Vetrocml/qwen3-tts-1.7b-ru-narrator es un modelo de texto a voz (TTS) en ruso, derivado de Qwen/Qwen3-TTS-12Hz-1.7B-Base, publicado por el usuario Vetrocml. Se trata de un modelo fusionado ("merged standalone") realizado sobre un fine-tuning con LoRA del modelo base, correspondiente a la epoca 3 de entrenamiento con un factor de escala de LoRA de 0,35. El objetivo es ofrecer una voz de narrador en ruso lista para uso directo, con el adaptador ya integrado en los pesos en lugar de requerir la carga separada del LoRA.

El modelo se distribuye tanto en formato safetensors como en varias compilaciones GGUF (BF16, Q8_0, Q6_K y Q4_K_M) acompañadas de un proyector multimodal y vocoder compartido (`mmproj`) en BF16. La arquitectura es la de Qwen3-TTS en su variante de tasa de 12 Hz, con aproximadamente 1,7 mil millones de parametros. Por su tamano y las cuantizaciones disponibles, es viable en GPU de consumo: los datos del autor indican que la variante Q4_K_M requiere unos 3,30 GiB de VRAM con contexto de 4096.

Su relevancia ahora radica en que cubre una necesidad poco servida: TTS de calidad y ligero para ruso, con despliegue facil mediante `llama-tts` (que soporta inferencia GGUF con aceleracion CUDA y Flash Attention) y compatibilidad con endpoints, lo que facilita integrarlo en aplicaciones de narracion, audiolibros o asistentes de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS, tasa 12 Hz (familia Qwen3, ~1,7B, base Qwen/Qwen3-TTS-12Hz-1.7B-Base) |
| Parametros totales | ~1,7 B (según nombre del modelo y base; no verificado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (nota del autor: por defecto `llama-tts` usa n_ctx=32768; recomienda -c 4096) |
| Tipos de cuantizacion | GGUF: BF16 (16.00 BPW), Q8_0 (8.50 BPW), Q6_K (6.56 BPW), Q4_K_M (4.75 BPW); safetensors sin cuantizar |
| Idiomas soportados | Ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF (con `mmproj` en BF16) |
| Proyecto/proyector | `gguf/mmproj-Qwen3-TTS-12Hz-1.7B-Base-bf16.gguf` (0,62 GiB) |
| Pipeline | text-to-speech |
| Repo | 13,0 GB |

## Arquitectura y entrenamiento

El modelo es un *standalone merge* del base Qwen3-TTS-12Hz-1.7B-Base con un adaptador LoRA entrenado en ruso: según la model card, se corresponde con `epoch-03` y `lora_scale=0.35`, es decir, el adaptador se ha fusionado a los pesos con un factor de escala parcial. No se detalla información sobre el dataset de entrenamiento, número de tokens o si se usaron técnicas de RLHF/DPO; la información disponible solo recoge el origen LoRA y su ép.coca de entrenamiento.

Incluye un proyector vocoder/multimodal compartido (`mmproj` en BF16) necesario para la inferencia junto a los pesos del modelo. La arquitectura es la nativa de Qwen3-TTS (tasa de 12 Hz), cuyo paso de vocoder y decodificación permite inferencia en RTX de consumo; el autor reporta velocidad en RTX 3060 Ti con `-fa on -c 4096`.

## Capacidades

- Síntesis de voz (texto a voz) en ruso, orientada a narración.
- Clonación de voz mediante archivo de referencia (`--tts-speaker-file ref_audio.wav`).
- Generación condicionada por texto con salida en audio (por ejemplo, output.wav).
- Uso interactivo mediante `llama-tts` con parámetros de contexto, GPU layers y longitud de generación (`-n`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de información sobre tool calling, agentes o capacities adicionales.

## Casos de uso

- Narracion y audiolibros en ruso: el modelo sintetiza voz narradora continuada con un archivo de audio de referencia para fijar el timbre, configuración que encaja en flujos de producción de audiolibros.
- Asistentes y chats de voz: integración como capa de TTS en un fractal de asistente (por ejemplo, STT + LLM + este TTS) para responder en ruso con baja latencia en GPU moderada.
- Locucion de noticias o contenidos breves: generación de clips de texto a voz a partir de un texto plano (`-f input.txt -o output.wav`) para boletines, resúmenes o avisos.
- Prototipado de TTS en consumer GPU: validación rápida con Q4_K_M (~0,96 GiB de pesos) y context de 4096, útil en entornos de desarrollo con 8 GB de VRAM o menos.
- Produccion en local mediante `llama-tts` con CUDA: el autor documenta throughput de 2,4–3,2× RT en RTX 3060 Ti, suficiente para generación offline de audio.
- Integracion en aplicaciones de narracion de contenido (e-learning, ebooks, accesibilidad) donde se permite repositorio y despliegue con licencia disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MOS, WER) en la información disponible.

El autor sí reporta métricas de inferencia GGUF en RTX 3060 Ti (`-fa on -c 4096`):

| GGUF | BPW | Pesos | Pesos + mmproj | VRAM CUDA (`-c 4096`) | Velocidad |
|---|---|---:|---:|---:|---:|
| BF16 | 16.00 | 3,23 GiB | 3,85 GiB | ~5,15 GiB | 2,42× RT (31,0 frames/s) |
| Q8_0 | 8.50 | 1,72 GiB | 2,34 GiB | ~3,91 GiB | 2,79× RT (35,3 frames/s) |
| Q6_K | 6.56 | 1,33 GiB | 1,95 GiB | ~3,59 GiB | 3,18× RT (40,2 frames/s) |
| Q4_K_M | 4.75 | 0,96 GiB | 1,58 GiB | ~3,30 GiB | 3,01× RT (38,1 frames/s) |

## Requisitos de hardware

- VRAM estimada según cuantización (autor, `-c 4096`): BF16 ~5,15 GiB; Q8_0 ~3,91 GiB; Q6_K ~3,59 GiB; Q4_K_M ~3,30 GiB, incluyendo mmproj de 0,62 GiB.
- Cabe en GPU de consumo: RTX 3060 Ti (8 GB) según los datos reportados; cuantizaciones Q4_K_M/Q6_K permiten incluso GPUs de 4–8 GB.
- GPU recomendadas: RTX 3060 Ti y superiores de consumo; no se documentan requisitos para A100/H100.
- Despliegue: `llama-tts` con CUDA (`-ngl 99`, `-fa on -c 4096`); formatos safetensors y GGUF; compatibilidad con endpoints (`endpoints_compatible`).
- Latencia/throughput: 2,42–3,18× RT en RTX 3060 Ti según cuantización (ver tabla de benchmarks).
- Nota del autor: pasar `-c 4096` y `-fa on`; el valor por defecto `n_ctx=32768` (~3,58 GiB de KV cache) puede desbordar GPUs de 8 GB con BF16 o Q8_0.

## Comparativa con modelos similares

No se dispone de datos del modelo para comparar con alternativas (Parler-TTS, XTTS, F5-TTS, etc.) en la información proporcionada.

| Aspecto | Vetrocml/qwen3-tts-1.7b-ru-narrator | Alternativas similares |
|---|---|---|
| Parametros | ~1,7 B (base Qwen3-TTS) | no disponible |
| Contexto | no disponible (n_ctx recomendado 4096) | no disponible |
| Rendimiento | 2,42–3,18× RT (RTX 3060 Ti) | no disponible |
| Licencia | no disponible | no disponible |
| Disponibilidad | HF + GGUF | no disponible |

## Limitaciones y advertencias

- Modelo especializado en ruso; no hay evidencia de soporte multilingüe.
- Licencia no disponible en la model card: hay que verificarla en la fuente antes de uso comercial.
- No consta info sobre sesgos, alucinaciones o estabilidad de la voz; al ser un merge LoRA con `lora_scale=0.35` y `epoch-03`, el comportamiento puede ser sensible a la voz de referencia.
- Requiere el proyector `mmproj` en BF16 junto a los pesos; sin él la inferencia GGUF no funciona.
- El contexto por defecto de `llama-tts` (32768) provoca desbordes en GPUs de 8 GB; usar `-c 4096` y `-fa on`.
- Antes de producción: comprobar licencia del base `Qwen/Qwen3-TTS-12Hz-1.7B-Base` y del adaptador, y validar calidad con muestras propias (no hay benchmarks publicados).
- El conteo de parámetros no está verificado; no inferir tamaño de pesos o VRAM a partir del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/Vetrocml/qwen3-tts-1.7b-ru-narrator
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
