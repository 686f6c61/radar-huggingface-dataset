# Nice0o0/RWKV7-G1n-2.9B-L2-FullDuplex

## Resumen

RWKV7-G1n-2.9B-L2-FullDuplex es un conjunto de pesos y complementos publicados por el usuario Nice0o0 sobre el modelo base BlinkDL/rwkv7-g1, orientado a asistentes de voz con capacidad de *full-duplex* (escucha y habla simultaneamente) y control de turnos de conversacion. No es un modelo nuevo de cero a cien: es una capa de adaptacion (L2) sobre RWKV-7 2.9B que anade un plugin de control de turnos de 44 MB, un adaptador de audio nativo de 13,65 M de parametros y pesos cuantizados en formato W8A16 para inferencia local sin PyTorch.

La relevancia practica esta en la arquitectura: RWKV-7 es un modelo de estado recurrente (no transformer clasico), lo que permite un bucle de audio continuo con estado recurrente rollback en menos de 1 ms. Combinado con el encoder SenseVoice en ONNX (CPU, sin VRAM) y un plugin que se acopla a cualquier RWKV-7 2.9B oficial sin modificar el backbone, el paquete promete un asistente de voz en tiempo real sobre una unica GPU de consumo NVIDIA, con decodificacion de turnos (incompleto / ignorar / responder) en 8,83 ms en una RTX 5070 Ti.

El modelo esta en chino e ingles, con licencia Apache 2.0, y se publica el 16 de diciembre de 2026 con actualizaciones hasta el 25 de diciembre de 2026. El repositorio ocupa 16,3 GB e incluye varias generaciones de adaptadores (v1 archivado, v2 recomendado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (estado recurrente lineal, no transformer); adaptadores L2 sobre el backbone |
| Parametros totales | 2.9B (backbone); adaptador de audio nativo 13,65 M; plugin de control 44 MB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens segun el checkpoint base citado (`rwkv7-g1n-2.9b-20261212-ctx65536.pth`) |
| Tipos de cuantizacion | W8A16 (`.rwkvq`); pesos BF16 sin cuantizar en `.pth` |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rwkvq` (W8A16), `.pth` (BF16), `.npz` (adaptadores y cabezales en NumPy puro), ONNX (encoder SenseVoice) |

## Arquitectura y entrenamiento

El backbone es RWKV-7 G1n 2.9B, un modelo recurrente de la familia RWKV con atencion lineal y estado recurrente de formato `time_state` en 32 bloques (`blocks.0..31.att.time_state`, formato BlinkDL `[V, K]`). El paquete anade tres piezas: un plugin de control L2 (`plugin_v1/`) de 44 MB con un `CausalAudioProjector` que fusiona tramas de voz `6×512` con cabeceras de SenseVoice (`[emo_vec, event_vec]` de 1024 dimensiones), un estado recurrente inicial obtenido por State Tuning (BF16) y un cabezal lineal `Linear(2560 -> 3)` que lee el estado oculto posterior a `ln_out` y clasifica en `[incomplete, ignore, response]`. El plugin se entrena en 1200 pasos sobre 450 clips SmoothConv (35,6 horas de audio dual-perspectiva) y, segun el autor, no degrada la inteligencia de texto (0,00 % de degradacion) y transfiere en zero-shot de G1n a G1m.

El adaptador de audio nativo v2.1.1 (`native_audio_v2/`) introduce embeddings continuos de voz a 8,33 Hz directamente en `inputs_embeds`, sin pasar texto ASR al backbone de chat. Se entrena con autodestilacion KL online profesor-alumno con el G1n 2.9B congelado como profesor (`disable_adapter()`), alineacion coseno de estados ocultos en `Assistant:` y un ancla KL de texto puro para evitar deriva en tareas de texto. El LoRA resultante tiene rango 32 (192 matrices) y se puede fusionar mediante `scripts/merge_l2_delta_to_pth.py`. El frontend de audio (`local_bundle/`) usa SenseVoiceSmall en ONNX con cuantizacion dinamica INT8, cabezal CTC en NumPy y parametros Kaldi CMVN + LFR(7,6), ejecutandose en CPU con 0 MB de VRAM.

## Capacidades

- Control de turnos full-duplex con tres decisiones explicitas: incompleto, ignorar y responder.
- Deteccion de barge-in (interrupcion del usuario mientras el asistente habla) con cambio de tema sin prefijos de disculpa reflexivos.
- Entrada de audio nativa sin ASR intermedio (embeddings continuos a 8,33 Hz) con el adaptador v2.1.1.
- Salida de voz mediante TTS local Matcha descargable con `./rwkv-duplex --download-tts matcha`.
- Reconocimiento de habla implicitamente mediante SenseVoice: cabeceras de idioma, emocion, evento y normalizacion inversa de texto (`[lang, emotion, event, itn]`).
- Conversacion bilingue chino-ingles con code-switching y vocabulario tecnico.
- Generacion de texto, razonamiento y conversacion multi-turno con el backbone RWKV-7 (heredados del modelo base).
- Robustez a microfono real con SNR 12-24 dB, segun metricas del autor.
- Soporte de inferencia en C++20 sin PyTorch mediante `RWKV-Infer4CUDA`.
- No se documenta tool calling, function calling ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente de voz doméstico en tiempo real: el modelo combina el adaptador de audio nativo (8,33 Hz) con el plugin de control de turnos para mantener una conversacion hablada continua en una RTX 5070 Ti, sin pasar por ASR textual intermedio, lo que reduce la latencia del bucle de voz.
- Atencion al cliente con interrupciones: la deteccion de barge-in y el cambio de tema sin disculpas reflexivas permiten gestionar usuarios que interrumpen o cambian de tema a mitad de respuesta, un patron habitual en telefonos de soporte.
- Transcripcion y analisis de llamadas: SenseVoice aporta cabeceras de emocion y eventos junto con el texto, de modo que el mismo pipeline puede etiquetar llamadas por estado emocional sin un segundo modelo.
- Demo interactiva en portatil con GPU de consumo: los pesos W8A16 de 2,99 GiB y el frontend ONNX en CPU permiten ejecutar el asistente completo en una unica GPU NVIDIA de gama media sin servicios en la nube.
- Evaluacion de investigacion en dialogos full-duplex: el repositorio separa plugin, adaptador nativo y LoRAs fusionables (`r=32`), lo que permite ablaciones controladas sobre el mismo backbone sin reentrenar RWKV-7.
- Asistente bilingue chino-ingles con code-switching: el adaptador se entrena especificamente con datos de cambio de codigo y vocabulario tecnico, adecuado para entornos de ingenieria donde el usuario mezcla ambos idiomas.
- Control de agentes con interrupcion en bucle de voz: el clasificador lineal de tres clases (`incomplete`, `ignore`, `response`) actua como compuerta antes de invocar el modelo de lenguaje, evitando respuestas prematuras cuando el usuario aun esta hablando.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| AISHELL-1 Test CER | 0,86 % | Reconocimiento de habla en chino con frontend SenseVoice |
| LibriSpeech Val WER | 6,48 % | Reconocimiento de habla en ingles |
| Fiabilidad con microfono real corto (`v2_short_mic_ok`) | 100,0 % (24/24) | Cero rechazos falsos de tipo "no se oyo bien" |
| Cambio de tema tras barge-in (`v2_topic_pivot_ok`) | 100,0 % (16/16) | Sin prefijos de disculpa reflexivos |
| Deriva de inteligencia en texto puro (`text_iq_drift`) | -0,0561 | 0,6434 frente a 0,6994 del G1n congelado |
| Fugas de marca (`v2_brand_leaks`) | 0 | — |
| Latencia del cabezal de control | 8,83 ms | Clasificacion `[incomplete, ignore, response]` en RTX 5070 Ti |
| Incremento de precision no vista por State Tuning | +12,9 % | Ablacion del estado recurrente inicial |
| Similitud coseno del estado inicial vs FLA | 0,99994 | Verificacion del `ctrl_init_state.pth` |
| Similitud coseno del adaptador nativo vs PyTorch | 1,000000 | Implementacion Eigen3 en C++ |

No se han publicado resultados de benchmarks de razonamiento o codigo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos W8A16 del backbone ocupan 2,99 GiB; el adaptador nativo anade 52,10 MB y el plugin 44 MB en disco, de modo que la inferencia cabe holgadamente en 8-12 GB de VRAM segun el contexto activo.
- GPU recomendadas: RTX 5070 Ti (referencia de latencia del autor, 8,83 ms en el cabezal de control); funciones validas en cualquier GPU NVIDIA con soporte CUDA para `RWKV-Infer4CUDA`.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; el frontend SenseVoice se ejecuta en CPU con 0 MB de VRAM.
- Opciones de despliegue: binario C++20 `rwkv-duplex` con `RWKV-Infer4CUDA` (sin PyTorch); descarga de dependencias con `./rwkv-duplex --download-plugin`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,83 ms para la clasificacion de turno en RTX 5070 Ti; rollback de estado DMA en menos de 1 ms; adaptador de audio en menos de 2 ms en CPU Eigen3. No se publica throughput de generacion de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Audio nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RWKV7-G1n-2.9B-L2-FullDuplex | 2.9B | 65.536 tokens | Si (plugin L2) | Si (adaptador v2.1.1) | Apache 2.0 | Hugging Face, C++20 |
| BlinkDL/rwkv7-g1 (modelo base) | 2.9B | 65.536 tokens | No documentado | No documentado | no disponible en la informacion | Hugging Face |
| Modelos de voz full-duplex tipo Moshi o Qwen-Audio | no disponible | no disponible | Si en el caso de Moshi | no disponible | no disponible | no disponible |

La comparativa con alternativas externas no puede cerrarse con datos verificados en la informacion disponible; la unica comparacion documentada es frente al modelo base G1n, del que este paquete hereda arquitectura y licencia.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay evidencia de rendimiento en castellano.
- La deriva de inteligencia en texto puro es pequena pero no nula (-0,0561 en la metrica del autor); el autor la atribuye a ruido de evaluacion, pero conviene medirla en la tarea concreta antes de produccion.
- El plugin de turnos solo se valida con `W8A16 .rwkvq` oficial de RWKV-7 2.9B y con el adaptador v2.1.1; el uso con otras cuantizaciones o versiones no esta documentado.
- El repositorio mezcla varias generaciones (v1 archivado con mezcla WiSE-FT 40/60, v2.1.1 recomendado); usar v1 en produccion no es aconsejable.
- La inferencia depende de un binario C++20 propio y de `RWKV-Infer4CUDA`; no hay integracion documentada con ecosistemas estandar como vLLM, Ollama o llama.cpp.
- El uso comercial esta permitido por Apache 2.0, pero los componentes de terceros (SenseVoice ONNX, TTS Matcha) tienen sus propias licencias que deben revisarse antes de distribuir.
- La robustez a ruido solo se documenta para SNR 12-24 dB; no hay datos para entornos mas degradados.
- No hay datos publicados de sesgos, alucinacion ni evaluaciones de seguridad; las decisiones de turno ("ignore", "response") pueden producir falsos descartes en audio de baja calidad.
- El tamano del repositorio (16,3 GB) y la presencia de multiples checkpoints pueden complicar el despliegue si no se seleccionan solo los archivos de la version activa.

## Enlaces

- Hugging Face: https://huggingface.co/Nice0o0/RWKV7-G1n-2.9B-L2-FullDuplex
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Repositorio de inferencia RWKV-Full-Duplex: https://github.com/Nice0o0/RWKV-Full-Duplex
- Documentacion de metodologia de audio nativo: `docs/NATIVE_AUDIO_V2_PLAN.md` (dentro del repositorio anterior)
- Script de fusion de LoRA: `scripts/merge_l2_delta_to_pth.py` (dentro del repositorio anterior)
