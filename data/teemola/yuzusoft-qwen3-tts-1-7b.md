# teemola/yuzusoft-qwen3-tts-1.7b

## Resumen

Yuzusoft Qwen3-TTS 1.7B es un modelo de síntesis de voz (text-to-speech) afinado a partir de `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` por el usuario teemola. Reproduce las voces de tres heroínas de novelas visuales de la desarrolladora japonesa Yuzusoft: Hitachi Mako y Lena Liechtenauer (de *Senren * Banka*) y Arihara Nanami (de *RIDDLE JOKER*). Se trata de un proyecto no oficial de fans, sin afiliación con Yuzusoft, sus distribuidores ni el reparto de voces.

El modelo permite sintetizar voz a partir de un identificador de hablante (`mako`, `lena`, `nanami`) sin necesidad de audio de referencia, en japonés, mandarín e inglés, con control de emoción y estilo mediante instrucciones en lenguaje natural. Está entrenado para funcionar tanto en síntesis offline con prefill completo como en streaming incremental de baja latencia (Dual-Track). El repositorio incluye dos checkpoints emparejados: `arm_c1_emo_checkpoint-step-728` (recomendado, con etiquetas de emoción en japonés) y `arm_c1_checkpoint-step-728` (línea base sin instrucciones de emoción en las líneas de las heroínas).

Es relevante porque demuestra la viabilidad de especializar un modelo TTS multi-hablante de 1.7B parámetros en voces de personaje concretas mediante full fine-tuning en fp32, manteniendo las 9 voces predefinidas originales del modelo base y añadiendo control emocional multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (text-to-speech, checkpoint `custom_voice`), full fine-tune del modelo base |
| Parametros totales | 1.7B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, master fp32, autocast bf16) |
| Idiomas soportados | japonés (ja), mandarín (zh), inglés (en) |
| Licencia | unofficial-fan-model (licencia `other`, sin derechos otorgados) |
| Formato de pesos | safetensors |
| Voces | 3 voces de personaje (`mako`=3020, `lena`=3021, `nanami`=3022) + 9 voces predefinidas del modelo base |
| Tamano del repositorio | 8.4 GB |
| Libreria | qwen-tts |
| Fecha de entrenamiento | 2026-12-15 |

## Arquitectura y entrenamiento

El modelo es un full fine-tune (pesos maestros en fp32, autocast bf16) de `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice`. Al partir de la variante `CustomVoice` en lugar de `Base`, se conservan las 9 voces predefinidas originales (con deriva de pesos verificada de 0.0) y el condicionamiento mediante `instruct` en lenguaje natural. El repositorio incluye `tokenizer.json` y `speech_tokenizer/`.

Los datos de entrenamiento suman 8.717 filas: 6.107 líneas limpias de personaje en japonés (extraídas de 7.257 conservadas / 9,73 horas repartidas en train/val/test), 1.792 clips de replay nativo en mandarín e inglés (55 hablantes auxiliares), 506 clips de replay multilingüe con instrucciones on-policy y 312 clips pseudo-mandarín con control de acceso. La validación consta de 627 filas sin solapamiento de escenas. El checkpoint recomendado (`Arm C1+Emo`) añade 397 anotaciones de emoción en japonés estrictamente revisadas, repartidas en 13 categorías, con `instruct_dropout=0.30`; la línea base (`Arm C1`) usa los mismos 8.717 clips pero con `instruct=""` en todas las líneas de las heroínas.

Como innovación técnica destacable, el modelo se entrenó con un 50% de aumento Dual-Track con `lead ∈ {0, 1..24}` (texto por delante), de modo que funciona correctamente tanto en síntesis offline como en streaming incremental en tiempo real con `lead=16/24`. El 75% de las filas llevan identificador de idioma explícito (`p_auto=0.25`), lo que permite evitar el acento japonés al sintetizar mandarín o inglés.

## Capacidades

- Síntesis de voz multi-hablante con tres voces de personaje invocables por identificador (`mako`, `lena`, `nanami`), sin audio de referencia.
- Conservación de las 9 voces predefinidas del modelo base `CustomVoice`.
- Soporte multilingüe: japonés, mandarín e inglés, con identificador de idioma explícito (`language="Japanese" / "Chinese" / "English"`).
- Control de emoción y estilo mediante el parámetro `instruct` en lenguaje natural, con 13 categorías de emoción revisadas en japonés en el checkpoint `Arm C1+Emo`.
- Streaming Dual-Track de baja latencia, compatible con síntesis offline de prefill completo y con streaming incremental en tiempo real.
- Replay multilingüe con 55 hablantes auxiliares para mantener la naturalidad del mandarín y del inglés.
- No dispone de capacidades de visión, audio de entrada, tool calling ni razonamiento de múltiples pasos: es un modelo exclusivamente text-to-speech.

## Casos de uso

- Doblaje de fan para novelas visuales: sustituir o ampliar las voces de las heroínas en escenas de *Senren * Banka* y *RIDDLE JOKER* usando los identificadores de hablante directamente, sin grabar audio de referencia.
- Generación de voces para proyectos de traducción no oficiales (fan translations): sintetizar líneas en mandarín o inglés con el mismo timbre de personaje gracias al replay multilingüe y al identificador de idioma explícito.
- Streaming de voz en tiempo real para demos interactivas o chatbots de personaje: el entrenamiento Dual-Track con `lead=16/24` permite emitir audio incrementalmente con baja latencia, adecuado para aplicaciones de conversación.
- Creación de contenido derivado (vídeos, podcasts, mods): generar clips de voz con control emocional mediante `instruct` para escenas concretas (por ejemplo, "hablar con timidez" o "con alegría contenida").
- Investigación en TTS especializado: servir como caso de estudio de full fine-tuning en fp32 de un modelo TTS de 1.7B preservando las voces originales y añadiendo control emocional.
- Prototipado de videojuegos o visual novels independientes: disponer de un pipeline TTS multi-hablante con tres timbres diferenciados y soporte de emociones sin coste de licencia de voces reales (sujeto a las advertencias legales).
- Evaluación de robustez multilingüe: comparar la calidad del mandarín nativo frente al pseudo-mandarín con control de acceso para estudiar la transferencia entre idiomas en modelos TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.7B parámetros en bf16 se estima del orden de 3,4 GB solo para pesos, más overhead de tokenizador de voz y buffers de streaming (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no disponibles en la información proporcionada; el ejemplo de la model card usa `device_map="cuda"` con `dtype=torch.bfloat16`.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño (1.7B) es plausible en GPUs consumer con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: librería `qwen-tts` (`Qwen3TTSModel.from_pretrained`) con `transformers==4.57.3`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modelo está alineado para streaming Dual-Track de baja latencia, pero no se publican cifras concretas.
- Nota de carga: el repositorio contiene dos checkpoints emparejados, por lo que es necesario pasar `subfolder="arm_c1_emo_checkpoint-step-728"` o `"arm_c1_checkpoint-step-728"` (o descargar un solo subdirectorio con `huggingface_hub.snapshot_download`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuzusoft Qwen3-TTS 1.7B (este) | 1.7B | no disponible | ja, zh, en | unofficial-fan-model (sin derechos) | Hugging Face, 0 descargas |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (base) | 1.7B | no disponible | no disponible en esta ficha | licencia de Qwen (no detallada aquí) | Hugging Face oficial |
| Alternativas TTS multi-hablante de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificable en la información proporcionada es el modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice`, del que este modelo hereda arquitectura, tamano (1.7B) y las 9 voces predefinidas. No se dispone de datos de benchmarks ni de otros modelos TTS comparables en la información disponible.

## Limitaciones y advertencias

- Licencia `unofficial-fan-model`: no se otorgan derechos de ningún tipo. Es un proyecto no oficial de fans sin afiliación con Yuzusoft, NekoNyan, Hikari Field ni el reparto de voces; el uso comercial de las voces de personaje puede infringir derechos de imagen y de voz.
- Riesgo de alucinación y artefactos: la model card advierte de que la decodificación greedy provoca fallos neuronales; es necesario mantener muestreo estocástico (temperatura 0.75–0.9, top-k 50).
- Es obligatorio pasar el parámetro `language` de forma explícita; de lo contrario, el mandarín y el inglés pueden adquirir acento japonés.
- El repositorio almacena dos checkpoints emparejados; cargar sin `subfolder` puede fallar o cargar el checkpoint equivocado.
- Cobertura de emociones limitada a 13 categorías revisadas en japonés en el checkpoint `Arm C1+Emo`; la línea base no tiene instrucciones de emoción en las líneas de las heroínas.
- El pseudo-mandarín con control de acceso (312 clips) puede introducir sesgos o artefactos en esa porción del entrenamiento.
- No hay datos publicados de benchmarks, latencia ni calidad subjetiva (MOS), por lo que la evaluación en producción requiere pruebas propias.
- El modelo es exclusivamente TTS: no soporta tool calling, agentes, visión ni razonamiento multi-paso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/teemola/yuzusoft-qwen3-tts-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Licencia y uso responsable: https://huggingface.co/teemola/yuzusoft-qwen3-tts-1.7b#rights-and-responsible-use
- Referencia arXiv citada en los tags: arxiv:2601.15621 (no se proporciona URL directa en la información disponible)
