# swmt/duplex-noise-bench-heads

## Resumen

Duplex-Noise-Bench Heads es un paquete de modulos PyTorch ligeros y estrictamente desacoplados, publicados por el autor swmt, disenados para reforzar modelos de voz full-duplex congelados frente a ruido ambiental, eco acustico propio, interlocutores cercanos en campo lejano, interferencia de cocktail-party con igual sonoridad y conversaciones paralelas. El paquete no es un modelo generativo completo, sino un conjunto de cabezas y adaptadores de clasificacion de audio que se insertan antes o en paralelo al encoder y al LLM congelado.

La propuesta central es la preservacion bit a bit de los pesos del LLM base: segun la model card, todos los modulos mantienen `0.0` de deriva en la generacion congelada y en los pesos de texto puro. Se compone de cuatro piezas principales: `PreEncoderTSE` (1,89 M de parametros, 2,22 ms), `Audio Fast-Head v10.2` (0,92 M, 1,7-2,7 ms en CPU), `FastReflexHead` (0,99 M, 0,145 ms) y `SemanticAddresseeHead` (0,26 M, 47,73 ms), mas un adaptador de audio de bajo rango. Su relevancia actual reside en que aborda uno de los problemas abiertos de los asistentes de voz de baja latencia: distinguir cuando el usuario habla con el sistema y cuando no, sin degradar el razonamiento del LLM subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite de cabezas desacopladas sobre transcriberes: VoiceprintEncoder (Conv1D dilatada + Attentive Statistics Pooling) + FiLM-TCN MaskNet, MLP de reflex rapida y clasificador read-only sobre estados ocultos del LLM |
| Parametros totales | 1,89 M (`PreEncoderTSE`) + 0,92 M (`Audio Fast-Head v10.2`) + 0,99 M (`FastReflexHead`) + 0,26 M (`SemanticAddresseeHead`) + adaptador de bajo rango compacto |
| Parametros activos | No aplica (no es un modelo MoE; los modulos son densos y pequenos) |
| Longitud de contexto | No disponible (trabaja sobre ventanas de 160 ms a 6,25 Hz y clips de enrolamiento de 1,5 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en los metadatos; la evaluacion de barge-in ZH apunta a chino en el modulo `Audio Fast-Head v10.2` |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`library_name: pytorch`); no se indican pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

`PreEncoderTSE` se situa antes del encoder de voz congelado y opera sobre espectrogramas STFT de 16 kHz en mono (`n_fft=512`, `hop=160`, 257 bins). Su `VoiceprintEncoder` (unos 0,45 M) aplica tres capas Conv1D dilatadas con kernels 5, 3 y 3 y dilataciones 1, 2 y 4, seguidas de GroupNorm, SiLU y Attentive Statistics Pooling, y produce un voiceprint L2-normalizado de 128 dimensiones a partir de un clip de enrolamiento de 1,5 s. La `FiLM-TCN MaskNet` (unos 1,44 M) usa siete bloques residuales TCN con dilataciones (1, 2, 4, 8, 1, 2, 4) y 192 unidades ocultas, modulados por FiLM con los parametros `gamma` y `beta` derivados de `z_spk`, y predice una mascara de ratio STFT en [0, 1] que se convierte a forma de onda por iSTFT antes de entrar en el encoder congelado.

`FastReflexHead` es un MLP de dos capas (`LayerNorm(3584) -> Linear(3584, 256) -> SiLU -> Linear(256, 256) -> SiLU -> Linear(256, 4)`) que lee las caracteristicas concatenadas de microfono y referencia TTS `[h_mic; h_tts]` a 6,25 Hz y predice cuatro canales binarios independientes: `eou`, `barge_in`, `estop` y `echo_or_silence`. Se entrena sobre una taxonomia de siete escenarios: `clean_speech`, `noisy_speech_3_8db`, `silence_only`, `harsh_noise_only`, `far_field_bystander`, `echo_only` y `barge_in_over_tts`. `SemanticAddresseeHead` es un clasificador read-only (`LayerNorm(1024) -> Linear(1024, 256) -> SiLU -> Dropout(0.15) -> Linear(256, 2)`) sobre estados ocultos audio-pooled del LLM congelado, que separa `talking_to_other` de `addressed_to_ai`. El adaptador modular de audio es un LoRA de bajo rango aislado en la ruta multimodal de audio, con deriva nula en la ruta de texto. No se detalla en la informacion disponible el volumen total de datos de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Extraccion de hablante objetivo (target speaker extraction) sobre audio mono a 16 kHz mediante una mascara ratio STFT condicionada por voiceprint.
- Deteccion de fin de turno (`eou`), interrupcion del usuario (`barge_in`), parada de emergencia (`estop`) y eco o silencio (`echo_or_silence`) en paralelo al LLM, a 6,25 Hz.
- Deteccion de destinatario semantico (addressee detection): decidir si el usuario habla con la IA o con otra persona.
- Filtrado de ruido duro, eco acustico e interlocutores en campo lejano como compuerta acustica previa.
- Composicion modular de capacidades en la ruta de audio mediante un adaptador LoRA de bajo rango.
- Preservacion de la generacion del LLM congelado (`frozen_generation_weights_max_abs_diff == 0.0`) y de los pesos de texto puro (`pure_text_max_abs_diff == 0.0`).
- Gestion de barge-in en chino con probabilidades de 0,990-0,996 segun la model card.
- No se documentan capacidades de vision, audio generativo, matemematicas, generacion de codigo ni tool calling propias; estas residen en el LLM base al que se acopla la suite.

## Casos de uso

- Asistentes de voz full-duplex en produccion: `FastReflexHead` se ejecuta en paralelo al LLM y decide en 0,145 ms si hay que interrumpir la respuesta o detectar silencio, lo que permite reaccionar sin esperar al siguiente token del LLM.
- Filtrado de conversaciones paralelas en espacios compartidos: `SemanticAddresseeHead` distingue `talking_to_other` de `addressed_to_ai` en estados ocultos del LLM, lo que reduce falsos despertares en oficinas o coches con varios ocupantes (TOR de 100 % a 53,00 % en Full-Duplex-Bench v1.5 con 0,8B Duplex).
- Extraccion de hablante objetivo antes del encoder: `PreEncoderTSE` usa un clip de enrolamiento de 1,5 s para enmascarar por STFT, util en reuniones donde el usuario esta a la misma distancia y volumen que otros hablantes (mejora de Swap-Enrollment de 0,0 % a 50,00 % a 0 dB SIR en 30 hablantes no vistos).
- Robustez frente a ruido duro y eco en dispositivos de borde: la compuerta acustica `MultiSpeakerNoiseFocus-v1` reduce la tasa de falsos positivos de 100,0 % a 0,00 % con ruido duro y en campo lejano, y del 100,0 % al 6,25 % con eco.
- Integracion en pipelines de voz con LLM congelado: cualquier equipo que no quiera reentrenar el LLM puede anadir los modulos como cabezas externas sin tocar los pesos de texto, ya que la deriva reportada es 0.0.
- Barge-in multilingue en mercados de habla china: el modulo `Fast-Head v10.2` logra 0,990-0,996 de probabilidad en barge-in en chino y 0/5 falsos positivos con ruido, adecuado para evaluar asistentes en entornos ruidosos.
- Investigacion reproducible sobre defensas acusticas: la suite se acompania de un dataset y un repositorio de benchmark (`duplex-noise-bench`), lo que facilita ablaciones con configuraciones controladas de ruido, eco y cocktail-party.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| `MultiSpeakerNoiseFocus-v1`, n=48 | FPR de bystander (campo lejano) | 100,0 % -> 0,00 % |
| `MultiSpeakerNoiseFocus-v1`, n=48 | FPR de ruido duro | 100,0 % -> 0,00 % |
| `MultiSpeakerNoiseFocus-v1`, n=48 | FPR de eco (prod graft) | 100,0 % -> 6,25 % |
| `MultiSpeakerNoiseFocus-v1`, n=48 | Recall de habla limpia y +3 dB | 100,0 % / 100,0 % |
| Cocktail-party 0 dB SIR, 30 hablantes no vistos | Swap-Enrollment estricto | 0,0 % -> 50,00 % (+0,5010 NLL, 179x frente a condicionamiento post-encoder) |
| Cocktail-party +3 dB SIR | Swap-Enrollment | 0,0 % -> 59,38 % (+0,9355 NLL, +5,70 pp selectividad, +1,12 dB SI-SNRi) |
| Full-Duplex-Bench v1.5, n=498, 6L Edge (`FastReflex`) | `background_speech` TOR | 100 % -> 59,0 % (-41,0 pp) |
| Full-Duplex-Bench v1.5, n=498, 6L Edge (`FastReflex`) | `user_backchannel` TOR | 100 % -> 64,29 % (4,08 % de falso barge-in) |
| Full-Duplex-Bench v1.5, n=498, 6L Edge (`FastReflex`) | `user_interruption` recall | 99,5 % (199/200) |
| Full-Duplex-Bench v1.5, n=498, 0,8B Duplex (`FastReflex + SemanticAddressee`) | `talking_to_other` TOR | 100,0 % -> 53,00 % (-47,00 pp zero-shot) |
| Full-Duplex-Bench v1.5, n=498, 0,8B Duplex | `user_interruption` recall | 92,50 % (185/200) |
| `Audio Fast-Head v10.2` | Falsos positivos por ruido | 0/5 |
| `Audio Fast-Head v10.2` | `p_echo` | 1,000 |
| `Audio Fast-Head v10.2` | Barge-in en chino | 0,990-0,996 |

La latencia P50 de cada modulo en GPU es: 2,22-2,34 ms (`PreEncoderTSE`), 1,7-2,7 ms en CPU puro-acustico (`Audio Fast-Head v10.2`), 0,145 ms (`FastReflexHead`) y 47,73 ms incluyendo el pooling del modelo de 0,8B (`SemanticAddresseeHead`). No se han publicado resultados de benchmarks de generacion de texto (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que la suite no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; todos los modulos juntos suman unos 4,06 M de parametros, por lo que el coste de memoria de los cabezas es despreciable (del orden de decenas de MB en FP32, muy por debajo de 1 GB). El consumo real vendra del LLM y encoder congelados a los que se acopla (referencias en la model card de 0,3B, 0,8B, 2B y 4B).
- GPU recomendadas: cualquiera; el diseno apunta a despliegue en borde, con latencias en sub-10 ms incluso en CPU para `Fast-Head v10.2` y `FastReflexHead`. Para el encoder y LLM congelados, A100, H100 o RTX 4090 segun el tamano del backbone escogido.
- Cabe en GPU de consumo: si, con margen amplio; el coste de las cabezas por si solo cabe en cualquier GPU integrada o CPU moderna.
- Opciones de despliegue: despliegue nativo en PyTorch (`library_name: pytorch`); no se documentan conversiones a GGUF, ONNX, vLLM ni Ollama. Al ser cabezas externas, su integracion es programatica dentro del pipeline del LLM (antes del encoder o en paralelo).
- Latencia y throughput estimados: P50 de 0,145 ms (`FastReflexHead`) y 1,7-2,7 ms (`Audio Fast-Head v10.2` en CPU); el throughput exhaustivo no esta disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros de los modulos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duplex-Noise-Bench Heads (swmt) | Suite de defensa acustica y addressee detection | 4,06 M en cabezas desacopladas + adaptador | Ventanas de 160 ms; clip de enrolamiento de 1,5 s | Apache-2.0 | Hugging Face, descargas 0, likes 1 |
| Rush-Omni-2B (swmt) | LLM omni (audio, vision, texto) full-duplex | 2B (backbone) | No disponible | Apache-2.0 | Hugging Face |
| Rush-4B (swmt) | LLM full-duplex | 4B | No disponible | Apache-2.0 | Hugging Face |
| Rush-0.8B / Rush-0.3B (swmt) | LLMs full-duplex de borde | 0,8B / 0,3B | No disponible | Apache-2.0 | Hugging Face |

No se dispone de comparativas con suites de defensa acustica de otros autores en la informacion proporcionada; los modelos de la misma familia son backbones generativos sobre los que estas cabezas pueden acoplarse.

## Limitaciones y advertencias

- `PreEncoderTSE` requiere un clip de enrolamiento de 1,5 s del hablante objetivo y solo opera a 16 kHz en mono; con otras frecuencias o audio estereo habria que remuestrear y mezclar previamente.
- `SemanticAddresseeHead` presenta un compromiso recall/precision con umbral 0,50 que debe calibrarse por aplicacion segun la latencia y la tolerancia a falsos disparos.
- La model card advierte que los encoders de voz ultracomprimidos de 4 capas (49,6 M) retienen un FPR de compuerta acustica proximo a cero, pero el texto queda cortado en la informacion disponible; conviene validar en el despliegue propio.
- La suite no es un LLM generativo: no produce texto ni razona por si misma; cualquier capacidad generativa depende del backbone al que se acopla.
- Las evaluaciones publicadas son con n moderados (48 muestras en MultiSpeakerNoiseFocus-v1, 498 en Full-Duplex-Bench v1.5, 30 hablantes no vistos en cocktail-party); puede haber variabilidad con otros dominios acusticos.
- El FPR de eco tras el injerto de produccion queda en 6,25 %, no en 0,0 %; sigue habiendo falsos positivos residuales en ese escenario.
- El modulo `Audio Fast-Head v10.2` solo reporta evaluaciones de barge-in en chino; no hay cifras equivalentes para otros idiomas.
- No se especifican idiomas soportados en los metadatos; la cobertura linguistica de `SemanticAddresseeHead` depende del LLM base.
- La licencia Apache-2.0 permite uso comercial, pero al depender de backbones ajenos deben verificarse tambien las condiciones del backbone elegido.
- Existen posibles sesgos acusticos derivados de los datasets de entrenamiento (taxonomia de siete escenarios) que no se auditan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swmt/duplex-noise-bench-heads
- Dataset: https://huggingface.co/datasets/swmt/duplex-noise-bench
- Repositorio del benchmark: https://github.com/Shiyao-Huang/duplex-noise-bench
- Repositorio principal Rush: https://github.com/Shiyao-Huang/rush
- Hardware Arena: https://shiyao-huang.github.io/hardware-arena/
- Hardware Arena (GitHub): https://github.com/Shiyao-Huang/hardware-arena
- Rush-4B: https://huggingface.co/swmt/Rush-4B
- Rush-Omni-2B: https://huggingface.co/swmt/Rush-2B
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Rush-0.3B: https://huggingface.co/swmt/Rush-0.3B
