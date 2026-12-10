# Synapsr/komz-mini-v1

## Resumen

Komz Mini v0.1 es un modelo de reconocimiento automático del habla (ASR) especializado en breton (con soporte secundario de francés), desarrollado por Synapsr dentro de la familia de modelos Komz. Se distribuye como un paquete compacto de 136,5 MB en formato ONNX INT8, listo para su uso con el runtime sherpa-onnx en movil, escritorio y servidores sin GPU. Su proposito es cubrir una laguna clara: el breton es una lengua celta minorizada con muy pocos recursos ASR de calidad, y este modelo ofrece una alternativa ligera y desplegable en dispositivo.

Tecnicamente parte del checkpoint `nvidia/stt_fr_fastconformer_hybrid_large_pc` y lo adapta al breton mediante un tokenizador BPE dedicado (Peurunvan) combinado con francés, sobre una arquitectura FastConformer Hybrid (CTC + RNN-T) de 115 millones de parametros. Se entreno con 208 horas de audio: 167 horas de radio bretona de cuatro emisoras, 29,2 horas de audio "Gold" transcrito por humanos y 12 horas de radio francesa.

Es relevante para desarrolladores que necesiten ASR de breton en aplicaciones moviles o entornos sin GPU, con un rendimiento de 75x tiempo real en CPU (4 hilos). Cabe senalar que esta version v0.1 esta marcada como legacy por el propio autor: recomienda usar `komz-mini-v0.3` o `komz-pro-v0.3` para produccion, y mantiene esta publicada unicamente por reproducibilidad y comparacion historica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | 115 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio) |
| Tipos de cuantizacion | INT8 (encoder, decoder y joiner en `.int8.onnx`) |
| Idiomas soportados | Breton (br) y francés (fr), con cambios de codigo |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt + config.json |
| Modelo base | nvidia/stt_fr_fastconformer_hybrid_large_pc |
| Tokenizador | BPE dedicado breton (Peurunvan) + francés, 1.024 tokens |
| Entrada de audio | PCM mono a 16 kHz, feature_dim=80 |
| Tamano del paquete INT8 | 136,5 MB |
| Runtime | sherpa-onnx (CPU) |
| Corpus de entrenamiento | 208 h (167 h radio bretona + 29,2 h Gold breton + 12 h radio francesa) |

## Arquitectura y entrenamiento

El modelo emplea FastConformer Hybrid, una variante eficiente del Conformer que combina capas de atencion con subsampling agresivo para reducir la longitud de secuencia. La cabeza hibrida integra decodificacion CTC y RNN-T, lo que permite elegir entre una decodificacion greedy rapida (usada en el ejemplo de sherpa-onnx) o un transductor completo. El checkpoint base es el modelo frances de NVIDIA `stt_fr_fastconformer_hybrid_large_pc`, sobre el que se realizo una adaptacion al breton con un tokenizador BPE propio (Peurunvan) que comparte vocabulario con el frances para manejar cambios de codigo.

El entrenamiento se realizo con 208 horas de audio: 167 horas de radio bretona de cuatro emisoras, 29,2 horas de audio Gold transcrito por humanos y 12 horas de radio francesa. La model card no detalla el uso de RLHF, DPO ni tecnicas de aumento de datos especificas. El modelo se exporta a ONNX en INT8 para su despliegue con sherpa-onnx, y la evaluacion se hizo sobre tres conjuntos de test estrictamente separados (sin solapamiento de hablantes ni episodios con el entrenamiento). El autor reporta cero bucles de repeticion y un 100% de exito en las pruebas de silencio y musica con Silero VAD.

## Capacidades

- Transcripcion de voz a texto en breton (variedad Peurunvan) y frances.
- Manejo de cambios de codigo breton-frances dentro de la misma locucion (prueba de estres con 20 clips de radio: 11,85% WER).
- Decodificacion en streaming por segmentos mediante `sherpa-onnx.OfflineRecognizer`.
- Robustez frente a silencios y musica: 100% de exito en las pruebas con Silero VAD, sin alucinaciones.
- Ejecucion en CPU sin GPU, con 75x tiempo real en 4 hilos.
- Paquete de 136,5 MB apto para integracion en aplicaciones moviles y de escritorio.
- Sin soporte documentado de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado de radio y television en breton: el modelo transcribe audio de 16 kHz mono en tiempo real (75x RT en CPU), adecuado para generar subtitulos automaticos de emisiones en directo o en diferido con VAD para segmentar.
- Aplicaciones moviles de dictado en breton: el paquete INT8 de 136,5 MB y el runtime sherpa-onnx permiten integrar dictado offline en Android o iOS sin conexion ni GPU, cubriendo una lengua sin apenas alternativas.
- Archivado y busqueda de fondos audiovisuales: transcripcion masiva de archivos de radio bretona para indexar y hacer buscable el contenido, con la ventaja de que el modelo se ejecuta en servidores CPU estandar.
- Accesibilidad para personas sordas en comunidades bretonhablantes: generacion de transcripciones en directo de eventos y medios en breton, con soporte de cambios de codigo al frances frecuentes en la locucion real.
- Investigacion linguistica y preservacion del breton: generacion de transcripciones para corpus orales y analisis de variedades, aprovechando el tokenizador Peurunvan y el bajo coste de ejecucion en CPU.
- Prototipado rapido de productos de voz para lenguas minorizadas: al ser un modelo ONNX ligero con API de sherpa-onnx, sirve para validar pipelines ASR en entornos con recursos limitados antes de migrar a modelos mayores como komz-pro-v0.3.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre tres conjuntos de test sin fuga de datos:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.1 (CPU INT8) | 136,5 MB | 75,0x RT CPU (4 hilos) | 21,70% / 11,91% | 50,62% / no disponible | 27,25% / 12,45% | 0 |
| Synapsr/bretagne-whisper-ct2 (referencia) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10% / 8,51% | 52,21% / 29,79% | 17,14% / 11,79% | 1 |

Prueba de estres de cambios de codigo frances (20 clips de radio): 11,85% WER. Pruebas de silencio y musica con Silero VAD: 100% de exito.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el paquete INT8 de 136,5 MB se ejecuta en CPU.
- GPU recomendadas: no aplica para este modelo (runtime sherpa-onnx en CPU); el autor no documenta despliegue en GPU para esta version.
- Cabe en cualquier equipo consumer: moviles, Raspberry Pi y portatiles sin GPU dedicada, dado el tamano de 136,5 MB y la ejecucion en CPU.
- Opciones de despliegue: sherpa-onnx (recomendado, con `OfflineRecognizer.from_transducer`), runtime ONNX generico; no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR).
- Latencia y throughput: 75x tiempo real en CPU con 4 hilos, segun el autor; sin datos de latencia por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (Selaou) | WER (CV22) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Mini v0.1 | 115 M | no disponible | 21,70% | 27,25% | CC-BY-4.0 | Hugging Face (legacy) |
| Synapsr/bretagne-whisper-ct2 | no disponible | no disponible | 15,10% | 17,14% | no disponible | Hugging Face |
| Komz Mini v0.3 (sucesor) | 115 M (mismo tamano) | no disponible | -2,68 pts vs v0.1 | -4,73 pts vs v0.1 | CC-BY-4.0 | Hugging Face |
| Komz Pro v0.3 | 627 M (Parakeet-TDT) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo de referencia Whisper ofrece mejor WER en Selaou y Common Voice, pero ocupa 1.620 MB y es mucho mas lento en CPU (2,6x RT frente a 75x RT). El sucesor Komz Mini v0.3 mantiene el mismo tamano y mejora el WER en los tres conjuntos, por lo que para produccion es preferible.

## Limitaciones y advertencias

- Version legacy: el propio autor recomienda no usarla en produccion y migrar a komz-mini-v0.3 o komz-pro-v0.3.
- WER elevado en el conjunto Public Gold Dev (50,62%), lo que indica dificultad con audio fuera del dominio de radio; no es adecuado para dominios muy distintos sin evaluacion previa.
- El rendimiento en Common Voice 22 (27,25% WER) es sensiblemente peor que el de la referencia Whisper (17,14%), aunque con mucha menor huella y latencia.
- Cobertura limitada a breton y frances; no soporta otras lenguas.
- Riesgo de alucinacion en segmentos sin voz o con musica, aunque el autor reporta mitigacion con Silero VAD; sin VAD el riesgo aumenta.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos del checkpoint base de NVIDIA y de los datos de entrenamiento.
- Resultados de benchmarks declarados por el autor y no verificados de forma independiente.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-mini-v1
- Sucesor Komz Mini v0.3: https://huggingface.co/Synapsr/komz-mini-v0.3
- Sucesor Komz Pro v0.3: https://huggingface.co/Synapsr/komz-pro-v0.3
- Catalogo Komz: https://komz.synapsr.io
- Checkpoint base NVIDIA: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Sumas de verificacion: https://huggingface.co/Synapsr/komz-mini-v0.1/resolve/main/sha256sums.txt
- Referencia Breton Whisper: https://huggingface.co/Synapsr/bretagne-whisper-ct2
