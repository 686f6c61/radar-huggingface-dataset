# rmb707/riku-en-110m

## Resumen

Riku English 110M v4 es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por NorfBay (publicado bajo el usuario `rmb707` de Hugging Face) y optimizado para dictado en dispositivo (*on-device*). Deriva por ajuste fino (*fine-tuning*) del modelo `nvidia/parakeet-tdt_ctc-110m` de NVIDIA y se distribuye en formato ONNX cuantizado a 4 y 8 bits para ejecutarse con la librería `sherpa-onnx` en ordenadores y teléfonos, sin enviar audio a la nube.

Su relevancia reside en la relación entre tamaño y precisión: ocupa 63 MB desempaquetado (58 MB de descarga), un 54 % menos que el modelo base (136 MB), y reporta un WER del 7,07 % sobre 600 clips (10 690 palabras), frente al 9,89 % del modelo base. Además, mejora especialmente en condiciones difíciles: 8,45 % frente a 14,35 % en ruido de 10 dB y 7,75 % frente a 12,40 % en reuniones (AMI). No es un modelo de lenguaje generativo ni multimodal, sino un sistema ASR especializado (arquitectura híbrida TDT/CTC con codificador, decodificador y joiner) orientado a la transcripción de voz de 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR híbrido TDT/CTC (transducer/CTC) de NVIDIA Parakeet, exportado a ONNX |
| Parametros totales | 110 M (según el tamaño nominal del modelo base `parakeet-tdt_ctc-110m`; el dato exacto no está desglosado en la model card) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; opera sobre audio de 16 kHz, 16 bits, mono; sin ventana de texto declarada) |
| Tipos de cuantizacion | INT8 en los tres componentes (encoder, decoder y joiner); la model card menciona pesos de 4/8 bits para el total de ONNX, sin detallar la distribución exacta por tensor |
| Idiomas soportados | Inglés únicamente (`en`) |
| Licencia | CC-BY-4.0 (copyright NorfBay LLC) |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) + `tokens.txt`; archivo de release `riku-en-110m-v4.tar.bz2` |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/parakeet-tdt_ctc-110m`, un ASR híbrido que combina *transducer* (TDT, *Token-and-Duration Transducer*) y CTC en una misma red. La exportación a ONNX divide la inferencia en tres ficheros: `encoder.int8.onnx` (57,6 MB), `decoder.int8.onnx` (4,0 MB) y `joiner.int8.onnx` (1,4 MB), más el vocabulario `tokens.txt`. La cuantización INT8 reduce el paquete a 62,98 MB en disco (57,9 MB comprimido en `.tar.bz2`). La model card reporta además una ganancia de velocidad del 19 % frente a Riku v3 en el mismo benchmark de CPU de un solo hilo.

El ajuste fino se realizó sobre LibriSpeech, AMI Meeting Corpus, VCTK (CC-BY-4.0), VoxPopuli (CC0-1.0) y YODAS-Granary (CC-BY-3.0); la model card afirma explícitamente que no se usaron grabaciones de usuarios ni del propietario. No se detallan el número de tokens de audio, la duración total de las horas de entrenamiento ni los hiperparámetros del ajuste. El modelo incorpora un módulo de puntuación y normalización de números (`nb_itn.py`) que escribe signos de puntuación, mayúsculas y cifras como dígitos; la evaluación de WER declarada se realizó con esa normalización.

## Capacidades

- Transcripción de voz a texto en inglés para audio WAV de 16 kHz, 16 bits, mono.
- Reconocimiento de voz en tiempo real o en diferido mediante `sherpa-onnx` 2.0.4, con decodificación *modified beam search* de 4 caminos.
- Puntuación y capitalización automática, y normalización de números escritos en dígitos (`nb_itn.py`).
- Dictado de comandos cortos: 384 de 384 clips transcritos con 367 coincidencias exactas.
- Funcionamiento local en Mac, Windows, Android e iOS (aplicaciones PrivateFlow).
- No soporta generación de texto libre, visión, audio de entrada distinto de voz, agentes ni *tool calling*; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado en dispositivo: sustitución local del dictado del sistema en Mac, Windows, Android o iOS; el audio no sale del terminal y el paquete de 63 MB cabe en aplicaciones móviles sin problemas de almacenamiento.
- Transcripción de reuniones: el modelo obtiene 7,75 % de WER en el corpus AMI con auriculares, por lo que es adecuado para actas y notas automáticas de reuniones grabadas en oficina.
- Aplicaciones de privacidad regulatoria: en entornos sanitarios o legales donde no se permite enviar audio a la nube, la arquitectura ONNX local permite un pipeline ASR completo en el propio dispositivo.
- Accesibilidad y escritura por voz: entrada de texto para usuarios con movilidad reducida en aplicaciones de escritorio, con latencia baja al ejecutarse en CPU de un solo hilo.
- Asistentes y comandos cortos: 367 de 384 combinaciones exactas en comandos cortos, adecuado para activar acciones por voz sin necesidad de un modelo generativo.
- Transcripción por lotes en servidores ligeros: al ser ONNX e INT8, puede desplegarse en CPU en contenedores pequeños (sherpa-onnx) para procesar grabaciones de centro de llamadas donde no se requiere streaming y se prima el coste por hora.
- Integración con sistemas de subtitulado en directo en inglés: combinado con un VAD o *energy gate*, sirve para subtitular charlas y seminarios en lugar de usar APIs en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 600 clips (10 690 palabras), con decodificación *modified beam search* de 4 caminos y números normalizados por `nb_itn.py`:

| Benchmark | Riku v4 | Riku v3 | NVIDIA `parakeet-tdt_ctc-110m` |
| --- | ---: | ---: | ---: |
| Tamaño desempaquetado | 63 MB | 86 MB | 136 MB |
| Tamaño de descarga (`.tar.bz2`) | 58 MB | 75 MB | — |
| Todos los clips (10 690 palabras) | 7,07 % (756) | 7,35 % (786) | 9,89 % (1 057) |
| Reuniones (AMI headset, 2 104 palabras) | 7,75 % (163) | 7,94 % (167) | 12,40 % (261) |
| Habla leída en ruido de 10 dB (LibriSpeech, 2 710 palabras) | 8,45 % (229) | 8,93 % (242) | 14,35 % (389) |
| Habla leída (LibriSpeech test-other, 2 628 palabras) | 6,20 % (163) | 6,93 % (182) | 7,38 % (194) |
| Discursos (VoxPopuli, 3 248 palabras) | 6,19 % (201) | 6,00 % (195) | 6,56 % (213) |

Métricas adicionales de silencio y ruido:

| Prueba | Riku v4 | Riku v3 | Base |
| --- | ---: | ---: | ---: |
| Ruido ambiental (ESC-50, 176 clips sin habla) | 4 de 176 con palabras | 12 de 176 | no disponible |
| Audio sin habla en bruto (432 clips) | 132 de 432 | 170 de 432 | 29 de 432 |
| Audio sin habla con guarda de ruido de `transcribe.py` | 2 de 432 | no disponible | no disponible |
| Comandos cortos (384 clips) | 384/384 transcritos, 367 exactos | no disponible | no disponible |

No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K, WER de LibriSpeech test-clean con protocolo oficial) más allá de las métricas anteriores. La propia model card indica que modelos de voz más grandes suelen ser más precisos y que no se ha comparado con Whisper ni Moonshine en estos clips.

## Requisitos de hardware

- Huella en disco: 62,98 MB de ficheros ONNX (63 MB desempaquetados) y 57,9 MB comprimidos; media muy baja para aplicaciones móviles.
- VRAM estimada: no disponible de forma explícita; con 63 MB de pesos cuantizados en INT8, el consumo de memoria es del orden de unos cientos de MB y permite ejecución en CPU sin GPU.
- GPU: no se requiere; el modelo está pensado para inferencia en CPU (la model card cita un benchmark de CPU de un solo hilo). No se publican requisitos ni recomendaciones de GPU (A100, H100, RTX 4090, etc.).
- GPU de consumo: cabe por tamaño en cualquier GPU, aunque el despliegue previsto es en CPU.
- Opciones de despliegue: `sherpa-onnx` 2.0.4 (`pip install sherpa-onnx==2.0.4 numpy`); el script `transcribe.py` carga los pesos colocados junto a él. No se documentan otras rutas (vLLM, llama.cpp, Ollama o TGI no aplican a un modelo ONNX ASR de este tipo).
- Latencia y *throughput*: la model card solo indica que es un 19 % más rápido que Riku v3 en el mismo benchmark de CPU de un solo hilo con los 600 clips; no se publican valores absolutos de segundos ni RTF.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto / modalidad | Rendimiento (referencia) | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Riku English 110M v4 | 63 MB (INT8 ONNX) | ASR inglés, audio 16 kHz | WER 7,07 % (600 clips propios) | CC-BY-4.0 | Hugging Face (`rmb707/riku-en-110m`) |
| NVIDIA Parakeet TDT/CTC 110M (base) | 136 MB | ASR inglés/otros según NVIDIA NeMo | WER 9,89 % en los mismos clips | CC-BY-4.0 | `nvidia/parakeet-tdt_ctc-110m` |
| Riku English 110M v3 | 86 MB | ASR inglés | WER 7,35 % en los mismos clips | no disponible en la ficha | Versión anterior del autor |
| Whisper y Moonshine | no disponible en esta información | ASR multilingüe o inglés según variante | No comparados por el autor en estos clips | no disponible en esta información | No disponible en esta información |

La comparativa directa solo es fiable frente a parakeet-tdt_ctc-110m y Riku v3; el autor no ha publicado comparación con Whisper ni Moonshine, y los resultados corresponden a un conjunto de 600 clips elegido y ejecutado por NorfBay.

## Limitaciones y advertencias

- Solo inglés; no soporta otros idiomas pese a que el modelo base de NVIDIA puede estar entrenado sobre corpus más amplios.
- El conjunto de evaluación fue elegido y ejecutado por el propio autor, por lo que las cifras de WER deben verificarse sobre audio propio antes de usarlas en producción o en publicaciones.
- 132 de 432 clips de audio sin habla produjeron palabras en bruto; es obligatorio emparejar el modelo con un VAD o una compuerta de energía (como la de `transcribe.py`) antes de transcribir micrófono continuo, o el resultado empeora con la entrada de silencio.
- El modelo no dispone de benchmarks estándar públicos (MMLU, GSM8K, HumanEval o LibriSpeech oficial), por lo que la comparación con otros sistemas ASR se limita a las cifras del autor.
- La licencia CC-BY-4.0 exige atribución a NorfBay LLC y cumplir el `NOTICE.txt`; permite uso comercial con esa condición.
- Es un modelo de ASR y no de lenguaje: no genera respuestas, no admite *tool calling* ni razonamiento; cualquier aplicación conversacional requiere un ASR y un LLM adicionales.
- Excluye explícitamente grabaciones de usuarios; no hay detalle sobre posible presencia de datos sintéticos o de acentos concretos del conjunto YODAS-Granary.
- El tamaño de descarga en Hugging Face figura como 0,1 GB; el paquete final es de 57,9 MB, pero conviene verificar el *checksum* SHA-256 publicado (`37dba09b1a787bcfcf04bac6ad16867cf2bff8edfc9d96d105c6289f6aafb532`) al descomprimir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rmb707/riku-en-110m
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Sitio del proyecto: https://norfbay.ai/riku
- Resultados completos: https://norfbay.ai/results/riku
- Código y releases: https://github.com/rmb707/riku
- Librería de inferencia: https://github.com/k2-fsa/sherpa-onnx
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
