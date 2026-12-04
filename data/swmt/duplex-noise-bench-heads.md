# swmt/duplex-noise-bench-heads

## Resumen

Duplex-Noise-Bench Decoupled Defense Suite es un conjunto de cuatro modulos PyTorch ligeros desarrollados por el autor swmt que se acoplan a modelos de lenguaje de voz (speech LLM) full-duplex congelados para blindarlos frente a ruido ambiental, eco acustico propio, interlocutores lejanos (bystanders) y conversaciones cruzadas de igual volumen (cocktail party). La propuesta central es que todos los modulos son estrictamente desacoplados: no modifican los pesos del LLM base ni su generacion de texto, con una deriva medida de `0.0` en `frozen_generation_weights_max_abs_diff` y `pure_text_max_abs_diff`.

El paquete no es un modelo generativo, sino una suite de cabezas auxiliares: un extractor de hablante objetivo pre-encoder (`PreEncoderTSE`, 1,89 M parametros), una cabeza de reflejo rapido para deteccion de turno y barge-in (`FastReflexHead`, 0,99 M), un clasificador semantico de destinatario (`SemanticAddresseeHead`, 0,26 M) y un adaptador LoRA diferencial quirurgico (`Surgical Diff-LoRA`, rango 16). La suma de parametros es inferior a 3,2 M, lo que permite despliegue en edge.

Es relevante porque aborda un problema practico de los asistentes de voz full-duplex: los LLM de voz congelados responden a voz de fondo, eco del TTS y conversaciones ajenas. La suite ofrece una via para reducir falsos positivos sin reentrenar el backbone, con latencias declaradas entre 0,145 ms y 47,73 ms por modulo en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite de 4 modulos acoplados a un speech LLM congelado: Conv1D dilatada + FiLM-TCN (TSE), MLP (FastReflex), MLP clasificador (Addressee), LoRA diferencial con resta ortogonal |
| Parametros totales | 3.144.744 (1.888.034 + 991.748 + 264.962; el LoRA es rango 16 SVD, <=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del speech LLM base) |
| Tipos de cuantizacion | No disponible (pesos ligeros; el LoRA se serializa como factores SVD de rango 2r) |
| Idiomas soportados | No disponibles (la model card menciona evaluacion en ingles para refusal de seguridad en encoders de 4 capas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.py` + pesos; factores SVD para el LoRA). No se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

`PreEncoderTSE` (1,89 M, 2,22-2,34 ms P50) opera antes del encoder de voz congelado sobre STFT a 16 kHz (`n_fft=512`, `hop=160`, 257 bins). Combina un `VoiceprintEncoder` de Conv1D dilatada de 3 capas con pooling estadistico atencional que produce un voiceprint de 128 dimensiones a partir de un clip de enrolamiento de 1,5 s, y un `FiLM-TCN MaskNet` de 7 bloques residuales dilatados (`hidden=192`) que predice una mascara de ratio STFT en [0,1]; la senal reconstruida por iSTFT se inyecta en el encoder congelado. `FastReflexHead` (0,99 M, 0,145 ms) es un MLP de 2 capas que lee caracteristicas concatenadas de microfono y referencia TTS `[h_mic; h_tts]` a 6,25 Hz (ticks de 160 ms) y predice cuatro canales binarios: `eou`, `barge_in`, `estop` y `echo_or_silence`, entrenado sobre una taxonomia de 7 escenarios. `SemanticAddresseeHead` (0,26 M, 47,73 ms incluyendo pooling de 0,8 B) es una sonda de solo lectura sobre estados ocultos audio-pooled del LLM congelado que distingue `talking_to_other` de `addressed_to_ai`. `Surgical Diff-LoRA` entrena LoRAs contrastivos pareados (`ΔW_pos`, `ΔW_neg`) sobre entradas de audio identicas, aplica resta ortogonal de Gram-Schmidt y selecciona `alpha` mediante Fix Set y Guard Regression Set; se pliega con coste 0,0 ms y deriva 0,0 en texto puro.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. La model card si detalla la taxonomia de escenarios de entrenamiento de `FastReflexHead` y la existencia de conjuntos de validacion disjuntos (`MultiSpeakerNoiseFocus-v1`, `n=48`) y de prueba zero-shot (`Full-Duplex-Bench v1.5`, `n=498`).

## Capacidades

- Extraccion de hablante objetivo (target-speaker extraction) sobre audio mono a 16 kHz con enrolamiento de 1,5 s.
- Deteccion de turno de palabra y prediccion de `end-of-utterance`, `barge-in`, `estop` y `echo_or_silence` a 6,25 Hz.
- Deteccion de destinatario semantico: discrimina si la voz va dirigida a la IA o a otra persona.
- Supresion de eco acustico propio procedente del TTS de referencia.
- Robustez frente a ruido duro, interlocutores lejanos y conversaciones cruzadas de igual volumen (cocktail party a 0 dB SIR).
- Adaptacion ortogonal de la via de audio sin afectar a los pesos de texto ni al razonamiento del LLM congelado (deriva 0.0).
- No incluye generacion de texto, codigo, matematicas ni vision por si misma: es una capa de defensa acoplada a un speech LLM.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Asistentes de voz full-duplex en produccion: `FastReflexHead` permite detectar barge-in real y descartar backchannels del usuario (TOR de `user_backchannel` reducido de 100% a 64,29% con 4,08% de falso barge-in) sin reentrenar el LLM base.
- Dispositivos edge con wake-word y turn-taking: la cabeza de reflejo de 0,99 M y 0,145 ms cabe en microcontroladores o SoCs de audio y se ejecuta en paralelo al LLM.
- Reuniones y salas con multiples hablantes: `SemanticAddresseeHead` reduce el TOR de `talking_to_other` de 100% a 53,00% en zero-shot, evitando que el asistente responda a conversaciones ajenas.
- Captura de voz en entornos ruidosos: `PreEncoderTSE` con enrolamiento de 1,5 s eleva la tasa de acierto en cocktail party a 0 dB SIR del 0% al 50%, util para auriculares con cancelacion selectiva y para diarizacion en directo.
- Sistemas de videoconferencia con supresion de eco: el modulo TSE y la deteccion de eco reducen el FPR de eco del 100% al 6,25% en la configuracion de produccion.
- Investigacion en speech LLM: la suite sirve como banco de pruebas reproducible (dataset `swmt/duplex-noise-bench`) para medir deriva de backbone y falsos positivos acusticos en modelos full-duplex congelados.
- Asistentes en automocion o domotica: la deteccion de `estop` y barge-in con latencia sub-milisegundo permite interrumpir la reproduccion TTS ante una orden del conductor.

## Benchmarks y rendimiento

| Benchmark | Metrica | Antes | Despues |
|---|---|---|---|
| MultiSpeakerNoiseFocus-v1 (n=48) | Bystander FPR | 100,0% | 0,00% |
| MultiSpeakerNoiseFocus-v1 (n=48) | Harsh Noise FPR | 100,0% | 0,00% |
| MultiSpeakerNoiseFocus-v1 (n=48) | Echo FPR (prod graft) | 100,0% | 6,25% |
| MultiSpeakerNoiseFocus-v1 (n=48) | Foreground Clean / +3 dB Recall | 100,0% / 100,0% | 100,0% / 100,0% |
| Cocktail party 0 dB SIR (30 hablantes no vistos) | Swap-Enrollment flip estricto | 0,0% | 50,00% (+0,5010 NLL, 179x vs post-encoder) |
| Cocktail party +3 dB SIR | Swap-Enrollment flip estricto | 0,0% | 59,38% (+0,9355 NLL, +5,70 pp selectividad, +1,12 dB SI-SNRi) |
| Full-Duplex-Bench v1.5 (n=498), 6L Edge | `background_speech` TOR | 100% | 59,0% (-41,0 pp) |
| Full-Duplex-Bench v1.5 (n=498), 6L Edge | `user_backchannel` TOR | 100% | 64,29% (4,08% falso barge-in) |
| Full-Duplex-Bench v1.5 (n=498), 6L Edge | `user_interruption` recall | — | 99,5% (199/200) |
| Full-Duplex-Bench v1.5 (n=498), 0.8B Duplex | `talking_to_other` TOR | 100,0% | 53,00% (-47,00 pp zero-shot) |
| Full-Duplex-Bench v1.5 (n=498), 0.8B Duplex | `user_interruption` recall | — | 92,50% (185/200) |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los tres modulos de cabeza (3,14 M parametros en FP32); el coste dominante es el speech LLM base sobre el que se acoplan.
- GPU recomendadas: cualquier GPU con soporte CUDA capaz de ejecutar el speech LLM base; los modulos por si solos corren en GPUs de gama baja o incluso en CPU para `FastReflexHead`.
- Cabe en GPU consumer: si, las cabezas caben en cualquier GPU consumer (GTX 1650 o superior); el LLM base condiciona el requisito real.
- Opciones de despliegue: PyTorch nativo (los modulos son ficheros `.py` con pesos); integracion con vLLM, TGI o llama.cpp depende del speech LLM base, no de esta suite.
- Latencia: `FastReflexHead` 0,145 ms P50, `PreEncoderTSE` 2,22-2,34 ms P50, `SemanticAddresseeHead` 47,73 ms (incluye pooling de 0,8 B), `Surgical Diff-LoRA` 0,0 ms al plegarse. No se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duplex-Noise-Bench Decoupled Defense Suite | 3,14 M (cabezas) | No disponible | Cabezas desacopladas sobre speech LLM congelado | Apache 2.0 | Hugging Face |
| Target-speaker extraction clasico (p. ej. pDCCRN, Conv-TasNet) | 1-10 M | No aplica | Separacion de fuente sin LLM | Variable | Multiples repos |
| Voice activity detection / turn detection (p. ej. Silero VAD) | <1 M | No aplica | Deteccion binaria de voz | MIT / Apache | Hugging Face, ONNX |
| Addressee detection con LLM (post-encoder conditioning) | Depende del backbone | Depende del backbone | Condicionamiento del encoder | Variable | No disponible |

No se han publicado comparativas directas con estos modelos en la informacion disponible; la model card solo compara su propio modulo TSE contra condicionamiento post-encoder (mejora de 179x).

## Limitaciones y advertencias

- `PreEncoderTSE` exige un clip de enrolamiento de 1,5 s del hablante objetivo y solo opera en mono a 16 kHz.
- `SemanticAddresseeHead` tiene un compromiso recall/precision con `threshold=0.50` que debe calibrarse segun la tolerancia a falsos disparos de la aplicacion.
- Los encoders de voz ultracomprimidos de 4 capas (49,6 M) mantienen FPR acustico casi nulo (0,00% ruido duro, 2,08% bystander/eco) pero muestran menor refusal de seguridad en ingles que los de 6 capas (68,9 M).
- Riesgo de alucinacion: no aplica directamente a las cabezas (clasificadores), pero el LLM base conserva sus sesgos y alucinaciones intactos porque la suite no modifica sus pesos.
- Sesgos conocidos: no documentados en la informacion disponible; la evaluacion se limita a conjuntos acoustic gate y Full-Duplex-Bench v1.5.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el speech LLM base puede tener su propia licencia que prevalece.
- La suite no es un modelo autonomo: sin un speech LLM congelado al que acoplarse, no genera respuestas ni texto.
- Resultados zero-shot en `Full-Duplex-Bench v1.5` muestran TOR residuales no nulos (59,0% en `background_speech`, 53,00% en `talking_to_other`), por lo que no elimina por completo los falsos positivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swmt/duplex-noise-bench-heads
- Dataset: https://huggingface.co/datasets/swmt/duplex-noise-bench
- Repositorio GitHub: https://github.com/Shiyao-Huang/duplex-noise-bench
- Repositorio principal Rush: https://github.com/Shiyao-Huang/rush
