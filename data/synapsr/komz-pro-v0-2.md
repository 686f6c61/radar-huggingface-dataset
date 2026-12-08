# Synapsr/komz-pro-v0.2

## Resumen

Komz Pro v0.2 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton, desarrollado por Synapsr dentro de la familia Komz. Se construye mediante ajuste fino del checkpoint NVIDIA Parakeet-TDT de 627 millones de parametros sobre un corpus de audio en breton y frances, y se distribuye empaquetado para el runtime sherpa-onnx como un modelo plug-and-play orientado a aplicaciones moviles, de escritorio y servidores sin GPU. Resuelve el problema de la transcripcion automatica de una lengua minoritaria con escasos recursos, el breton, para la que los modelos multilingues genericos rinden de forma deficiente.

Tecnicamente es un modelo transducer TDT (Token-and-Duration Transducer) con tokenizador SentencePiece multilingue de 8.192 tokens que cubre 25 lenguas europeas mas breton, entrada de audio PCM mono a 16 kHz con `feature_dim=128` y salida de texto. El paquete INT8 ocupa 670,6 MB y esta pensado para inferencia en CPU con un rendimiento declarado de 18,8 veces tiempo real en 4 hilos.

Es relevante ahora por dos motivos: por un lado, demuestra que es viable adaptar un modelo base moderno a una lengua de bajos recursos con un corpus modesto (208 horas) y obtener resultados utilizables; por otro, el propio autor lo marca como version legacy, sustituida por Komz Pro v0.3, que mejora las cifras de WER de forma notable. Esta ficha documenta v0.2 por su valor de referencia y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (transducer TDT) |
| Parametros totales | 627 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa segmentos de audio, no texto) |
| Tipos de cuantizacion | INT8 (paquete sherpa-onnx), BF16 (inferencia NeMo en GPU) |
| Idiomas soportados | breton (br), frances (fr, con code-switching) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder/decoder/joiner en INT8), NeMo para BF16 |
| Tamano del paquete | 670,6 MB (INT8) |
| Entrada de audio | PCM mono 16 kHz, `feature_dim=128` |
| Tokenizador | SentencePiece, 8.192 tokens, 25 lenguas europeas + breton |
| Runtime | sherpa-onnx / ONNX Runtime |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/parakeet-tdt-0.6b-v3`, un transducer TDT de 627 millones de parametros. La arquitectura TDT predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso de decodificacion y reduce el coste computacional frente a los transducers RNN-T clasicos. El ajuste fino se realizo sobre un corpus de 208 horas de audio compuesto por 167 horas de radio en breton de cuatro emisoras, 29,2 horas de audio en breton con transcripcion humana (Gold Breton) y 12 horas de radio en frances. El tokenizador multilingue de 8.192 tokens se reutiliza del modelo base, lo que facilita el manejo de code-switching breton-frances.

No se detalla en la informacion disponible si se aplicaron tecnicas de aumento de datos, especificacion de decodificacion o RLHF (no aplicable en ASR). El modelo se empaqueta en tres componentes ONNX (encoder, decoder y joiner) cuantizados a INT8 para su uso directo con sherpa-onnx, y se evalua tambien en BF16 sobre NeMo para medir el impacto de la cuantizacion. El autor declara cero bucles de repeticion en las pruebas y un 100% de exito en pruebas de estres con silencio y musica al usar Silero VAD.

## Capacidades

- Transcripcion de voz a texto en breton con salida de texto plano.
- Manejo de code-switching breton-frances: prueba de estres en 20 clips de radio franceses con 11,66% de WER.
- Reconocimiento robusto ante silencio y musica cuando se combina con Silero VAD (100% de exito, cero alucinaciones declaradas).
- Inferencia en CPU sin GPU mediante sherpa-onnx, con paquete INT8 de 670,6 MB.
- Inferencia en GPU en BF16 mediante NeMo, con mayor precision.
- Integracion directa en aplicaciones moviles y de escritorio mediante los cinco ficheros raiz (encoder, decoder, joiner, tokens y config).
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion; es un modelo ASR puro.

## Casos de uso

- Subtitulado de emisiones de radio en breton: el modelo transcribe audio de 16 kHz procedente de emisoras y permite generar subtitulos para archivos de radio publica, aprovechando su entrenamiento especifico con 167 horas de radio bretona.
- Aplicaciones moviles de dictado en breton: el paquete INT8 de 670,6 MB y el runtime sherpa-onnx permiten embeber el modelo en apps Android/iOS o de escritorio sin depender de servidores, con inferencia a 18,8 veces tiempo real en CPU de 4 hilos.
- Archivado y busqueda de fondos sonoros: transcripcion masiva de grabaciones historicas en breton para indexacion y busqueda textual, usando la version INT8 en servidores CPU para abaratar costes.
- Investigacion linguistica y corpus: generacion de transcripciones para anotacion asistida de corpus de breton, con la version BF16 en GPU cuando se requiera mayor precision (26,6% de WER frente a 29,48% en INT8 sobre Selaou Gold).
- Educacion y aprendizaje de la lengua: transcripcion de material didactico en breton y frances para crear ejercicios y subtitulos, apoyandose en el manejo de code-switching.
- Prototipado de asistentes de voz para servicios publicos en Bretana: integracion en pipelines de atencion ciudadana en breton con VAD previo para filtrar silencios y musica y evitar alucinaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre tres conjuntos de prueba estrictamente reservados, sin solapamiento de hablantes ni episodios con el entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER) | Public Gold Dev (WER) | Common Voice 22 (WER) | Bucles |
|---|---|---:|---:|---:|---:|---:|
| Komz Pro v0.2 (CPU INT8) | 670,6 MB | 18,8x RT CPU (4 hilos) | 29,48% | 56,32% | 45,12% | 0 |
| Komz Pro v0.2 (GPU BF16) | NeMo | 234,6x RT GPU | 26,60% | no disponible | no disponible | 0 |
| Synapsr/bretagne-whisper-ct2 (referencia) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10% | 52,21% | 17,14% | 1 |

Datos adicionales declarados: 11,66% de WER en la prueba de estres de code-switching frances (20 clips de radio) y 100% de exito en pruebas de silencio y musica con Silero VAD.

## Requisitos de hardware

- VRAM estimada para inferencia GPU en BF16: no disponible de forma explicita; por el tamano del modelo (627 M de parametros) se situa en el orden de unos pocos GB, aunque la cifra exacta no se publica.
- CPU: el paquete INT8 funciona sin GPU; el autor reporta 18,8 veces tiempo real con 4 hilos.
- GPU recomendadas: no especificadas; la version BF16 se ejecuta mediante NeMo y el autor declara 234,6 veces tiempo real en GPU sin detallar el modelo de tarjeta.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: sherpa-onnx (CPU, movil y escritorio) y NeMo (GPU, BF16).
- Latencia y throughput: 18,8x RT en CPU de 4 hilos (INT8) y 234,6x RT en GPU (BF16), segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER Selaou Gold | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Pro v0.2 | 627 M | Audio 16 kHz | 29,48% (INT8) / 26,60% (BF16) | 45,12% | CC-BY-4.0 | Hugging Face |
| Synapsr/bretagne-whisper-ct2 | no disponible | Audio 16 kHz | 15,10% | 17,14% | no disponible | Hugging Face |
| Komz Pro v0.3 | 627 M | Audio 16 kHz | mejora de -5,49 pts sobre v0.2 | mejora de -18,79 pts sobre v0.2 | CC-BY-4.0 | Hugging Face |
| Komz Mini v0.3 | no disponible (136,5 MB INT8) | Audio 16 kHz | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Version legacy: el propio autor recomienda no usarla en produccion y migrar a Komz Pro v0.3 o Komz Mini v0.3.
- Precision limitada: el WER en Common Voice 22 (45,12%) y en Public Gold Dev (56,32%) es alto, lo que indica un rendimiento fragil fuera del dominio de radio.
- Inferior a la referencia Whisper en los conjuntos evaluados: bretagne-whisper-ct2 obtiene 15,10% y 17,14% de WER frente a 29,48% y 45,12% de Komz Pro v0.2, a costa de un paquete mayor (1.620 MB) y menor velocidad en CPU.
- Riesgo de alucinacion en audio no vocal: aunque el autor declara cero alucinaciones con Silero VAD, sin VAD el comportamiento en silencio y musica no esta garantizado.
- Cobertura linguistica limitada a breton y frances; no debe usarse para otras lenguas pese a que el tokenizador cubra 25 lenguas europeas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor y conservar el aviso de licencia.
- Benchmarks no verificados: todas las cifras proceden del model-index del autor y no han sido validadas de forma independiente.
- Sin soporte de contexto textual largo ni de tareas generativas: es un modelo ASR puro, no un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v0.2
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Version sucesora Komz Pro v0.3: https://huggingface.co/Synapsr/komz-pro-v0.3
- Version Komz Mini v0.3: https://huggingface.co/Synapsr/komz-mini-v0.3
- Catalogo Komz: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Sumas de verificacion SHA-256: https://huggingface.co/Synapsr/komz-pro-v0.2/resolve/main/sha256sums.txt
