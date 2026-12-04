# Synapsr/komz-pro-v3

## Resumen

Komz Pro v3 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton, desarrollado por Synapsr dentro de la familia Komz. Se construye mediante ajuste fino del checkpoint NVIDIA Parakeet-TDT 0.6b v3, una arquitectura FastConformer con transductor Token-and-Duration (TDT) de 627 millones de parametros, adaptada a un idioma de bajos recursos como el breton y con soporte secundario de frances para code-switching.

El modelo resuelve el problema de la transcripcion automatica de audio en breton, un idioma con escasisimos recursos ASR publicos y donde las alternativas basadas en Whisper presentan tasas de error elevadas. Komz Pro v3 se distribuye en formato sherpa-onnx (encoder, decoder y joiner en ONNX INT8) para despliegue en CPU, movil y servidor, ademas de un checkpoint NeMo BF16 para inferencia en GPU.

Es relevante ahora porque declara mejoras sustanciales frente a su version anterior (Komz Pro v2) y frente a alternativas Whisper en breton, con cero bucles de repeticion en BF16 y un rendimiento en tiempo real muy alto (539,8x RT en GPU, 25,2x RT en CPU con 4 hilos). El repositorio ocupa 3,9 GB e incluye tanto los artefactos ONNX como el checkpoint NeMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (FastConformer + Token-and-Duration Transducer) |
| Parametros totales | 627 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, feature_dim 128) |
| Tipos de cuantizacion | INT8 (ONNX) y BF16 (NeMo); el autor advierte perdida de precision en INT8 para el joiner TDT |
| Idiomas soportados | Breton (br) y frances (fr); tokenizer multilingue de 25 idiomas europeos con 8.192 tokens SentencePiece |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx), tokens.txt, config.json y checkpoint .nemo |

## Arquitectura y entrenamiento

Komz Pro v3 emplea la arquitectura Parakeet-TDT de NVIDIA: un encoder FastConformer combinado con un transductor Token-and-Duration (TDT), que predice conjuntamente tokens y su duracion, lo que reduce el numero de pasos de decodificacion frente a transductores clasicos. El tokenizer es un SentencePiece de 8.192 tokens que cubre 25 idiomas europeos mas breton, lo que facilita el manejo de code-switching con frances. La entrada de audio es PCM mono a 16 kHz con feature_dim de 128.

El entrenamiento se realizo sobre 544,7 horas de audio curado en breton y bilingue: 452 horas de radio bretona de seis emisoras obtenidas por consenso entre dos arquitecturas, 29,2 horas de breton Gold anotado por humanos y 14,2 horas de radio francesa. El autor menciona un entrenamiento en dos etapas. No se detalla en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones posteriores, ni el numero total de tokens de entrenamiento en terminos de texto.

## Capacidades

- Reconocimiento automatico del habla en breton con salida de texto plano.
- Soporte de code-switching breton-frances, con una prueba de estres en 20 clips de radio que arroja un 13,00 % de WER.
- Deteccion robusta de silencio y musica con Silero VAD: 100 % PASS y cero alucinaciones declaradas en esas pruebas.
- Cero bucles de repeticion en BF16 (0 loops), un problema habitual en modelos tipo Whisper.
- Decodificacion greedy search en sherpa-onnx y soporte de inferencia en GPU via NeMo.
- Ejecucion en CPU, movil y servidor mediante sherpa-onnx con los tres ficheros ONNX.
- No se declaran capacidades de vision, audio generativo, tool calling ni agentes; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de archivos de radio bretona: el modelo se entrena en parte con radio de seis emisoras y obtiene 21,11 % de WER en BF16 sobre el conjunto Selaou Gold Radio, por lo que es adecuado para digitalizar y buscar en archivos sonoros de emisoras bretonas.
- Subtitulado automatico de contenido audiovisual en breton: la salida de texto con timestamps a nivel de token permite generar subtitulos para television o video online en un idioma con poca oferta de herramientas ASR.
- Aplicaciones moviles de dictado en breton: el paquete INT8 de 670,6 MB se integra directamente en sherpa-onnx sobre Android e iOS, con 25,2x RT en CPU de 4 hilos, lo que permite dictado en tiempo real sin conexion.
- Asistentes de voz y transcripcion en entornos con GPU: con 539,8x RT en BF16 sobre GPU, se puede procesar grandes volumenes de audio en lote para servicios de transcripcion en la nube.
- Investigacion linguistica y corpus orales: la combinacion de bajo WER en breton y soporte de code-switching con frances permite construir corpus transcritos para estudios de linguistica y para entrenar otros modelos.
- Accesibilidad y documentacion de patrimonio oral: transcripcion de entrevistas, cuentos y grabaciones de patrimonio inmaterial en breton, con deteccion de silencio y musica que evita alucinaciones en fragmentos no hablados.
- Integracion en pipelines de subtitulado y busqueda: el uso de sherpa-onnx permite desplegar el modelo en servidores CPU sin GPU, reduciendo costes en flujos de transcripcion por lotes.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre conjuntos de test estrictamente separados:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---|---:|---:|---:|---:|---:|
| Komz Pro v3 (CPU INT8) | 670,6 MB | 25,2x RT CPU (4 hilos) | 23,69 % / 12,02 % | 54,26 % / 29,78 % | 35,97 % / 17,11 % | 0 |
| Komz Pro v3 (GPU BF16) | NeMo | 539,8x RT GPU | 21,11 % / 10,47 % | 47,14 % / 24,14 % | 26,33 % / 10,74 % | 0 |
| Synapsr/bretagne-whisper-ct2 (referencia) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

Prueba de estres de code-switching con frances (20 clips de radio): 13,00 % WER. Pruebas de silencio y musica con Silero VAD: 100 % PASS, cero alucinaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU (BF16 via NeMo): no disponible de forma explicita; con 627 M de parametros, el checkpoint en BF16 ocupa aproximadamente 1,25 GB, por lo que cabe en GPUs consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna con soporte BF16 (A100, H100, RTX 4090, RTX 3090, RTX 4080); el autor declara 539,8x RT en GPU sin especificar el modelo exacto.
- Cabe en GPU consumer: si, en tarjetas con al menos 4 GB de VRAM en BF16.
- Despliegue en CPU y movil: sherpa-onnx con los ficheros ONNX INT8 (670,6 MB), 25,2x RT en CPU de 4 hilos.
- Despliegue en servidor: NeMo para GPU, sherpa-onnx para CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: 539,8x RT en GPU BF16 y 25,2x RT en CPU INT8 con 4 hilos, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER Selaou Gold | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Pro v3 (BF16) | 627 M | audio 16 kHz, feature_dim 128 | 21,11 % | 26,33 % | CC-BY-4.0 | Hugging Face, ONNX y NeMo |
| Synapsr/bretagne-whisper-ct2 | no disponible | audio 16 kHz (Whisper) | 15,10 % | 17,14 % | no disponible | Hugging Face |
| Komz Pro v2 | no disponible | audio 16 kHz | no disponible (mejora declarada de -5,49 pts) | no disponible (mejora de -18,79 pts) | no disponible | Hugging Face |
| Synapsr/komz-mini-v3 | no disponible | audio 16 kHz | no disponible | no disponible | no disponible | Hugging Face, recomendado por el autor para CPU y movil |

## Limitaciones y advertencias

- El WER en el conjunto Public Gold Dev es alto (47,14 % en BF16 y 54,26 % en INT8), lo que indica que el rendimiento varia mucho segun el dominio y la calidad del audio.
- La cuantizacion INT8 degrada la precision del joiner TDT: el WER en Selaou sube de 21,11 % a 23,69 % y el CER de 10,47 % a 12,02 %; el autor recomienda BF16 en GPU y komz-mini-v3 en CPU y movil.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- El modelo esta especializado en breton y frances; no se declara soporte fiable para otros idiomas aunque el tokenizer cubra 25 lenguas europeas.
- Riesgo de alucinacion en audio no hablado mitigado con Silero VAD, pero no eliminado en todos los escenarios; el autor solo certifica pruebas de silencio y musica con VAD activo.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor y mantener el aviso de licencia.
- No se dispone de informacion sobre sesgos demograficos, acentos o variedades dialectales del breton (KLT, Gwenedeg, Leoneg) mas alla de lo que cubra el corpus de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v3
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Version mini recomendada para CPU y movil: https://huggingface.co/Synapsr/komz-mini-v3
- Alternativa Whisper en breton: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Sitio del proyecto Komz: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
