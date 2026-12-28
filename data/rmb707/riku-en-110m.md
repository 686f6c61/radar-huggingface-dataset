# rmb707/riku-en-110m

## Resumen

Riku English 110M v4 es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por NorfBay LLC, que se distribuye en formato ONNX cuantizado para ejecución local mediante la librería sherpa-onnx. Deriva mediante fine-tuning del modelo base nvidia/parakeet-tdt_ctc-110m (arquitectura TDT/CTC de NVIDIA NeMo), y está orientado a dictado en dispositivo ("on-device"), de modo que el audio no abandona el equipo del usuario.

El modelo ocupa 63 MB descomprimido (58 MB en el archivo `.tar.bz2`), lo que supone un 54 % menos que el modelo base de 136 MB, y se compone de tres ficheros ONNX cuantizados en int8 (encoder, decoder y joiner) más el vocabulario `tokens.txt`. Incluye posprocesado de puntuación, mayúsculas y formateo de números mediante `nb_itn.py`, y alimenta la aplicación de dictado local PrivateFlow para Mac, Windows y Android.

Su relevancia actual radica en la combinación de tamaño reducido, mejora de precisión frente al modelo base (7,07 % de WER en 600 clips frente a 9,89 % del base) y ejecución en CPU de un solo hilo, lo que lo hace apto para dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT/CTC (Token-and-Duration Transducer / Connectionist Temporal Classification) derivada de nvidia/parakeet-tdt_ctc-110m; encoder, decoder (prediction network) y joiner |
| Parametros totales | 110M (según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | int8 (ficheros `encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`); la model card menciona pesos de 4 y 8 bits |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 (copyright NorfBay LLC) |
| Formato de pesos | ONNX (sherpa-onnx); archivo de release `.tar.bz2` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura TDT/CTC de NVIDIA Parakeet, compuesta por un encoder acústico (57,6 MB en int8), una prediction network o decoder (4,0 MB) y una joint network o joiner (1,4 MB). La inferencia se realiza con sherpa-onnx 2.0.4 y decodificación modified beam search con 4 caminos. La entrada debe ser WAV mono, 16 kHz y 16 bits.

El fine-tuning parte de nvidia/parakeet-tdt_ctc-110m (CC-BY-4.0, de NVIDIA NeMo y Suno.ai) y se realizó sobre LibriSpeech, AMI Meeting Corpus, VCTK (CC-BY-4.0), VoxPopuli (CC0-1.0) y YODAS-Granary (CC-BY-3.0). La model card indica que no se usaron grabaciones de usuarios ni del propietario. La cuantización a int8 reduce el tamaño en disco un 54 % respecto al base, y el autor reporta una mejora del 19 % en velocidad frente a Riku v3 en el mismo benchmark de CPU de un solo hilo sobre los 600 clips.

## Capacidades

- Reconocimiento automático del habla en inglés con transcripción a texto.
- Puntuación, mayúsculas y formateo de números mediante el módulo `nb_itn.py`.
- Dictado en dispositivo sin envío de audio a servidores externos.
- Ejecución en CPU de un solo hilo (benchmark del autor) y en dispositivos móviles mediante sherpa-onnx.
- Procesamiento de audio de reuniones (AMI headset), habla leída (LibriSpeech) y discursos (VoxPopuli).
- Transcripción de comandos cortos de dictado (384/384 transcritos, 367/384 con coincidencia exacta).
- Guarda de silencio/ruido en `transcribe.py` para audio continuo de micrófono.
- No soporta tool calling, agentes, visión ni audio de salida; es un modelo ASR puro.

## Casos de uso

- Dictado local en escritorio y móvil: integrado en PrivateFlow (Mac, Windows, Android) para transcribir voz a texto sin salir del dispositivo, aprovechando los 63 MB de huella en disco y la ejecución en CPU.
- Transcripción de reuniones: con 7,75 % de WER en el conjunto AMI headset (2.104 palabras), es adecuado para actas y notas de reuniones grabadas con auricular, siempre con una puerta de silencio o VAD.
- Subtitulado y transcripción de discursos: 6,19 % de WER en VoxPopuli (3.248 palabras), útil para generar transcripciones de charlas y presentaciones en inglés.
- Aplicaciones de accesibilidad: dictado por voz en entornos sin conexión o con requisitos de privacidad, donde no se permite enviar audio a la nube.
- Procesamiento por lotes en servidores modestos: al ejecutarse en CPU de un solo hilo con sherpa-onnx, permite transcribir archivos WAV en máquinas sin GPU.
- Transcripción de comandos cortos: 367/384 coincidencias exactas en comandos de dictado, apto para asistentes de voz con vocabulario acotado.
- Filtrado previo en pipelines de ASR: su reducido tamaño permite usarlo como primera etapa o en dispositivos embebidos antes de modelos mayores.

## Benchmarks y rendimiento

Datos reportados por el autor (NorfBay) sobre 600 clips y 10.690 palabras, con modified beam search de 4 caminos y formateo de números mediante `nb_itn.py` en sherpa-onnx 2.0.4. Menor WER es mejor. El autor advierte que eligió los clips y ejecutó la prueba, por lo que conviene medirlo con audio propio.

| Benchmark | Riku v4 | Riku v3 | Base (parakeet-110m) | v4 vs base |
|---|---:|---:|---:|---:|
| Tamano descomprimido | 63 MB | 86 MB | 136 MB | -54 % |
| Tamano de descarga (`.tar.bz2`) | 58 MB | 75 MB | no disponible | no disponible |
| Todos los 600 clips (10.690 palabras) | 7,07 % (756) | 7,35 % (786) | 9,89 % (1.057) | -28,5 % errores |
| Reuniones (AMI headset, 2.104 palabras) | 7,75 % (163) | 7,94 % (167) | 12,40 % (261) | -37,5 % errores |
| Habla leida con ruido de 10 dB (LibriSpeech, 2.710 palabras) | 8,45 % (229) | 8,93 % (242) | 14,35 % (389) | -41,1 % errores |
| Habla leida (LibriSpeech test-other, 2.628 palabras) | 6,20 % (163) | 6,93 % (182) | 7,38 % (194) | -16,0 % errores |
| Discursos (VoxPopuli, 3.248 palabras) | 6,19 % (201) | 6,00 % (195) | 6,56 % (213) | -5,6 % errores |

Pruebas de silencio, ruido y comandos cortos:

| Prueba | Clips | Riku v4 | Riku v3 | Notas |
|---|---:|---:|---:|---|
| Ruido ambiental (ESC-50, sin voz) | 176 | 4 alucinaciones | 12 | Menor es mejor |
| Silencio y tono de sala (modelo crudo) | 432 | 132 | 170 | Base: 29; usar con puerta |
| Silencio y tono de sala (guarda de `transcribe.py`) | 432 | 2 | no disponible | Mantener guarda o VAD en apps |
| Comandos cortos de dictado | 384 | 384/384 transcritos | no disponible | 367/384 coincidencia exacta |

No se han publicado resultados de benchmarks frente a Whisper o Moonshine en estos clips según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo de 63 MB cabe en cualquier GPU con menos de 1 GB de memoria disponible.
- GPU recomendadas: no disponible (el autor no publica benchmarks en GPU); el diseño está orientado a CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX o GPU integrada por el reducido tamaño; también en dispositivos móviles.
- Opciones de despliegue: sherpa-onnx 2.0.4 con Python y numpy (`pip install sherpa-onnx==2.0.4 numpy`), ejecución mediante `transcribe.py`; el formato ONNX permite otros runtimes ONNX.
- Latencia y throughput: el autor indica un 19 % más rápido que Riku v3 en un benchmark de CPU de un solo hilo sobre los 600 clips; no se publican valores absolutos de latencia ni de RTF.
- Entrada requerida: WAV de 16 kHz, 16 bits, mono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Riku English 110M v4 | 110M | no disponible | 7,07 % WER en 600 clips (autor) | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| nvidia/parakeet-tdt_ctc-110m (base) | 110M | no disponible | 9,89 % WER en los mismos clips | CC-BY-4.0 | Hugging Face |
| Riku v3 | no disponible | no disponible | 7,35 % WER; 86 MB | CC-BY-4.0 (según autor) | Hugging Face |
| Whisper / Moonshine | no disponible | no disponible | no comparado por el autor | no disponible | no disponible |

La model card señala que los modelos de habla más grandes suelen ser más precisos que un modelo de 110M y que Riku no se ha comparado con Whisper ni Moonshine en estos clips.

## Limitaciones y advertencias

- Solo inglés; no soporta otros idiomas.
- Debe combinarse siempre con una puerta de silencio/ruido (como la guarda de `transcribe.py` o un VAD) antes de transcribir audio continuo de micrófono: en el modelo crudo se detectaron 132 alucinaciones en 432 clips de silencio y tono de sala, que bajan a 2 con la guarda.
- Riesgo de alucinación en ruido ambiental: 4 alucinaciones en 176 clips de ESC-50.
- Los benchmarks fueron elegidos y ejecutados por el autor (NorfBay); conviene validar con audio propio antes de confiar en ellos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; revisar `NOTICE.txt` para los términos de atribución de NorfBay LLC y del modelo base.
- El modelo base es de NVIDIA NeMo y Suno.ai bajo CC-BY-4.0; las obligaciones de atribución se heredan.
- No se publican datos de sesgo, latencia absoluta ni rendimiento en GPU.
- Al ser un modelo ASR puro, no ofrece razonamiento, generación de código ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/rmb707/riku-en-110m
- Web del proyecto: https://norfbay.ai/riku
- Resultados completos de benchmarks: https://norfbay.ai/results/riku
- Código y releases: https://github.com/rmb707/riku
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
