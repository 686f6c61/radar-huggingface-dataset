# rmb707/riku-en-110m

## Resumen

Riku English 110M v5 es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por NorfBay LLC y publicado bajo el identificador `rmb707/riku-en-110m`. Se trata de un fine-tuning del modelo `nvidia/parakeet-tdt_ctc-110m` de NVIDIA, optimizado para dictado en dispositivo (on-device) con sherpa-onnx, de modo que el audio nunca abandona el dispositivo del usuario.

La propuesta central es la eficiencia: el paquete completo ocupa 64,7 MB desempaquetado (60,9 MB comprimido), un 52,6 % menos que el modelo base de 136,5 MB, mediante cuantización de pesos en 4 bits con bloques de 64 y 8 bits. Pese a esa reducción, el autor reporta un WER del 6,99 % en 600 clips (10.690 palabras), frente al 9,89 % del modelo base, además de cero alucinaciones en 480 clips de silencio y ruido real sin necesidad de guarda de silencio.

El modelo emplea la arquitectura TDT/CTC de Parakeet (encoder acústico, red de predicción y red conjunta en tres ficheros ONNX) y está orientado a aplicaciones de dictado local en Mac, Windows, Android e iOS, donde alimenta los productos PrivateFlow y NB Code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT/CTC (Parakeet): encoder acustico + red de prediccion + red conjunta |
| Parametros totales | 110M (segun el identificador del modelo base `parakeet-tdt_ctc-110m`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa audio en fragmentos, no contexto de texto) |
| Tipos de cuantizacion | Pesos en 4 bits con bloque de 64 y 8 bits (ficheros `.int8.onnx`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 (copyright NorfBay LLC) |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) + `tokens.txt` |
| Tamano en disco | 64,67 MB desempaquetado (60,9 MB en `.tar.bz2`) |
| Entrada requerida | WAV de 16 kHz, 16 bits, mono |
| Libreria | sherpa-onnx 2.0.4 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura TDT/CTC de NVIDIA Parakeet, dividida en tres componentes desplegables por separado: un encoder acústico de 59,3 MB, una red de predicción de 4,0 MB y una red conjunta (joiner) de 1,4 MB, más un vocabulario `tokens.txt` de menos de 0,1 MB. El encoder es el componente dominante y es el que concentra la cuantización agresiva (4 bits con bloques de 64 y 8 bits), lo que explica la reducción del 52,6 % respecto al modelo base sin degradar el WER.

El fine-tuning se realizó sobre LibriSpeech, AMI Meeting Corpus y VCTK (CC-BY-4.0), VoxPopuli (CC0-1.0), YODAS-Granary (CC-BY-3.0), pausas de sala y ruido no verbal de ESC-50 folds 1–3 (el fold 5 se reservó estrictamente para evaluación). El autor indica que no se usaron grabaciones de usuarios ni del propietario. La decodificación empleada en las evaluaciones es búsqueda por haz modificada con 4 rutas, y el modelo genera puntuación, mayúsculas y números formateados de forma nativa mediante `nb_itn.py`, sin etiquetas de control de post-procesado.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de texto transcrito.
- Puntuación, mayúsculas y formateo de números nativos (inverse text normalization mediante `nb_itn.py`), sin etiquetas de control.
- Dictado en dispositivo (on-device): el audio se procesa localmente sin salida a red.
- Robustez ante ruido: entrenado con ruido de ESC-50 y pausas de sala, con 0 alucinaciones en 480 clips de silencio y ruido real.
- Funcionamiento sin guarda de silencio (silence guard) gracias a la ausencia de alucinaciones en no-voz.
- Ejecución mediante sherpa-onnx en Mac, Windows, Android e iOS.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (es un modelo ASR puro).

## Casos de uso

- Dictado de voz en escritorio y móvil: el modelo transcribe audio de 16 kHz mono en local con 64,7 MB de huella, adecuado para aplicaciones como PrivateFlow en Mac, Windows, Android e iOS donde la privacidad del audio es requisito.
- Transcripción de reuniones: con un WER del 7,13 % en el corpus AMI (auriculares, 2.104 palabras), es apto para actas y notas de reuniones grabadas con micrófono de auricular.
- Subtitulado y transcripción de discursos: con un WER del 6,22 % en VoxPopuli (3.248 palabras), sirve para transcribir grabaciones de voz pública y conferencias.
- Procesamiento de audio con ruido de fondo: el WER del 8,15 % en LibriSpeech con ruido a 10 dB y la ausencia de alucinaciones en ruido ESC-50 lo hacen adecuado para grabaciones de campo o entornos domésticos ruidosos.
- Integración en pipelines de software de código: el modelo alimenta NB Code y puede integrarse en herramientas de dictado para programadores que transcriben comentarios o documentación por voz.
- Aplicaciones de accesibilidad: transcripción local de voz a texto para usuarios con movilidad reducida, sin enviar audio a servidores externos.
- Procesado por lotes en dispositivos con recursos limitados: el tamaño de 64,7 MB permite desplegarlo en móviles y dispositivos embebidos donde un modelo de 136,5 MB no cabría con holgura.

## Benchmarks y rendimiento

Evaluación sobre 600 clips (10.690 palabras) con búsqueda por haz modificada (4 rutas) y formateo de números mediante `nb_itn.py` (sherpa-onnx 2.0.4). Menor es mejor.

| Benchmark | Riku v5 | Riku v4 | Riku v3 | Base (`parakeet-110m`) | v5 vs Base |
|---|---:|---:|---:|---:|---:|
| Tamano desempaquetado | 64,7 MB | 63,0 MB | 85,7 MB | 136,5 MB | -52,6 % |
| Tamano de descarga (`.tar.bz2`) | 60,9 MB | 57,9 MB | 75,0 MB | no disponible | no disponible |
| Todos los 600 clips (10.690 palabras) | 6,99 % (747) | 7,07 % (756) | 7,35 % (786) | 9,89 % (1.057) | -29,3 % errores |
| Reuniones (AMI headset, 2.104 palabras) | 7,13 % (150) | 7,75 % (163) | 7,94 % (167) | 12,40 % (261) | -42,5 % errores |
| Habla leida con ruido a 10 dB (LibriSpeech, 2.710 palabras) | 8,15 % (221) | 8,45 % (229) | 8,93 % (242) | 14,35 % (389) | -43,2 % errores |
| Habla leida (LibriSpeech test-other, 2.628 palabras) | 6,62 % (174) | 6,20 % (163) | 6,93 % (182) | 7,38 % (194) | -10,3 % errores |
| Discursos (VoxPopuli, 3.248 palabras) | 6,22 % (202) | 6,19 % (201) | 6,00 % (195) | 6,56 % (213) | -5,2 % errores |

Alucinaciones en silencio y ruido real (sin guarda de silencio; 128 clips de silencio/pausas de sala y 352 clips de ruido ambiental ESC-50 Fold-5, decodificacion con beam=4, 8 hilos):

| Modelo | Tamano | WER en 600 clips | Tiempo de decodificacion | Silencio y sala (128) | ESC-50 Fold-5 (352) |
|---|---:|---:|---:|---:|---:|
| Riku v5 | 64,7 MB | 6,99 % (747) | 69,7 s | 0 (0 palabras) | 0 (0 palabras) |
| Riku v4 | 63,0 MB | 7,07 % (756) | 84,7 s | 12 (58 palabras) | 4 (10 palabras) |
| Peel Listen 1 (46 MB) | 46,0 MB | 7,10 % (759) | 56,0 s | 9 (37 palabras) | 13 (21 palabras) |
| Peel Listen 1 (71 MB) | 70,7 MB | 6,89 % (737) | 95,4 s | 15 (52 palabras) | 20 (28 palabras) |

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecucion on-device en CPU mediante sherpa-onnx; el tiempo de decodificacion reportado para 600 clips es de 69,7 s con 8 hilos.
- VRAM estimada: no disponible; el modelo esta pensado para CPU y no se publican requisitos de GPU.
- GPU recomendadas: no disponible; no se especifican GPU concretas (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible como dato explicito, aunque el tamano de 64,7 MB sugiere que cabria en cualquier GPU de consumo.
- Opciones de despliegue: sherpa-onnx (libreria principal, version 2.0.4), con soporte en Mac, Windows, Android e iOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 600 clips en 69,7 s con beam=4 y 8 hilos; no se publican cifras de latencia por clip ni de throughput en tiempo real.

## Comparativa con modelos similares

| Modelo | Tamano | WER (600 clips) | Alucinaciones silencio/ruido | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Riku v5 | 64,7 MB | 6,99 % | 0 / 480 | CC-BY-4.0 | Hugging Face `rmb707/riku-en-110m` |
| Riku v4 | 63,0 MB | 7,07 % | 12 / 4 | CC-BY-4.0 | misma familia, version anterior |
| Peel Listen 1 (46 MB) | 46,0 MB | 7,10 % | 9 / 13 | no disponible | no disponible |
| Peel Listen 1 (71 MB) | 70,7 MB | 6,89 % | 15 / 20 | no disponible | no disponible |
| Base `parakeet-tdt_ctc-110m` | 136,5 MB | 9,89 % | no disponible | CC-BY-4.0 | Hugging Face `nvidia/parakeet-tdt_ctc-110m` |

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue.
- Es un modelo ASR puro: no ofrece generacion de texto, razonamiento, codigo, tool calling ni capacidades multimodales.
- La entrada debe ser WAV de 16 kHz, 16 bits y mono; otras frecuencias o formatos requieren remuestreo y conversion previos.
- Aunque no se reportan alucinaciones en los 480 clips de silencio y ruido evaluados, no se garantiza ausencia total de alucinaciones en dominios o condiciones acusticas no cubiertos por la evaluacion.
- El WER en LibriSpeech test-other (6,62 %) es ligeramente peor que en Riku v4 (6,20 %), por lo que en habla leida dificil la version anterior puede ser preferible.
- La licencia CC-BY-4.0 exige atribucion a NorfBay LLC y permite uso comercial con esa condicion; debe revisarse `NOTICE.txt` para los terminos completos.
- El modelo deriva de `nvidia/parakeet-tdt_ctc-110m` (CC-BY-4.0, NVIDIA NeMo y Suno.ai), por lo que las obligaciones de atribucion del modelo base tambien aplican.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa independiente.
- El repositorio ocupa 0,1 GB y los ficheros se distribuyen como ONNX cuantizados; no se ofrecen pesos en safetensors ni GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rmb707/riku-en-110m
- Web del modelo: https://norfbay.ai/riku
- Resultados completos de benchmarks: https://norfbay.ai/results/riku
- Codigo y releases: https://github.com/rmb707/riku
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base NVIDIA Parakeet: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
