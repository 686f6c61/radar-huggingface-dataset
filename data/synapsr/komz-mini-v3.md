# Synapsr/komz-mini-v3

## Resumen

Komz Mini v0.3 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton (br) y frances (fr), desarrollado por Synapsr dentro de la familia Komz. Se construye mediante ajuste fino del checkpoint NVIDIA FastConformer Hybrid Large (CTC + RNN-T) sobre un corpus curado de 544,7 horas de audio breton y bilingue, e incorpora un tokenizador BPE especifico de breton Peurunvan junto con frances (1.024 tokens). El modelo resuelve el problema de la transcripcion de una lengua minoritaria con escasos recursos, donde los sistemas multilingues genericos rinden de forma deficiente.

La version v0.3 se distribuye empaquetada para `sherpa-onnx` en formato ONNX, con un paquete INT8 de 136,5 MB y cinco ficheros listos para integracion en movil, escritorio y servidor. Segun el autor, alcanza 86,3x tiempo real en 4 hilos de CPU y 1.458,9x tiempo real en GPU BF16, sin bucles de alucinacion en las pruebas de estres con silencio y musica.

Es relevante ahora porque demuestra que un modelo compacto derivado de un checkpoint frances puede superar a alternativas basadas en Whisper en breton (mejora de -6,21 puntos de WER en el conjunto Public Gold) con una huella 12 veces menor que Whisper Large-v3-Turbo. No obstante, el autor marca esta version como legacy y recomienda las versiones v0.4 para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | 115 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, `feature_dim=80`) |
| Tipos de cuantizacion | INT8 (paquete sherpa-onnx) y BF16 (via NeMo) |
| Idiomas soportados | Breton (br) y frances (fr), incluido cambio de codigo |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner en INT8), `tokens.txt`, `config.json`; BF16 via NeMo |
| Tamano del paquete | 136,5 MB (INT8) |
| Tokenizador | BPE especifico breton Peurunvan + frances, 1.024 tokens |
| Modelo base | nvidia/stt_fr_fastconformer_hybrid_large_pc |
| Libreria | sherpa-onnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer Hybrid de NVIDIA, que combina una cabeza CTC y una cabeza RNN-T sobre un encoder convolucional-aumentado de tipo transformer. Parte del checkpoint `nvidia/stt_fr_fastconformer_hybrid_large_pc` (115 M de parametros) y se ajusta con un tokenizador BPE propio de 1.024 tokens que cubre breton Peurunvan y frances.

El corpus de entrenamiento suma 544,7 horas: 452 horas de audio de radio breton de seis emisoras obtenidas mediante consenso de doble arquitectura, 29,2 horas de breton Gold anotado por humanos y 14,2 horas de radio francesa. El entrenamiento se realiza en dos etapas: una fase completa con datos mixtos y un pulido posterior de alta precision sobre el conjunto Gold. La evaluacion se hace sobre tres conjuntos de test estrictamente reservados, sin solapamiento de hablantes ni episodios con el entrenamiento.

## Capacidades

- Transcripcion de voz a texto en breton y frances, incluido cambio de codigo dentro de una misma locucion.
- Reconocimiento sobre audio de radio, con robustez declarada frente a silencio y musica cuando se combina con VAD Silero (100% PASS en pruebas de estres, cero alucinaciones).
- Inferencia en CPU (INT8, sherpa-onnx) y en GPU (BF16, NeMo).
- Integracion en movil y escritorio mediante el paquete sherpa-onnx de cinco ficheros.
- Manejo de audio de entrada a 16 kHz mono PCM con `feature_dim=80`.
- No dispone de tool calling, capacidades de agente, vision ni audio generativo: es un modelo puramente ASR.

## Casos de uso

- Transcripcion de archivos de radio bretona: el modelo esta entrenado sobre 452 horas de seis emisoras, por lo que es adecuado para digitalizar y buscar contenido de archivo en emisoras regionales.
- Subtitulado de contenido audiovisual bilingue breton-frances: su WER de 10,71% en cambio de codigo permite generar subtitulos en programas donde los locutores alternan idiomas.
- Aplicaciones moviles de dictado en breton: el paquete INT8 de 136,5 MB y las 86,3x tiempo real en 4 hilos de CPU permiten ejecucion en dispositivo sin conexion.
- Herramientas de accesibilidad para hablantes de breton: transcripcion en tiempo real de conversaciones o clases con una huella de memoria reducida.
- Investigacion linguistica y corpus: generacion de transcripciones a gran escala para estudios de lengua bretona, con la ventaja de un tokenizador Peurunvan dedicado.
- Servicios de atencion al ciudadano en regiones bretonas: transcripcion de llamadas o mensajes de voz en frances y breton para su posterior procesamiento.
- Pipelines de datos para entrenamiento de otros modelos: transcripcion masiva de audio en CPU con VAD para filtrar silencio y musica sin bucles de alucinacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre tres conjuntos de test reservados:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.3 (CPU INT8) | 136,5 MB | 86,3x RT CPU (4 hilos) | 19,02% / 10,20% | 46,00% / 25,42% | 22,52% / 10,10% | 0 |
| Komz Mini v0.3 (GPU BF16) | NeMo | 1.458,9x RT GPU | 18,76% / 10,01% | no disponible | 21,50% / 9,24% | 0 |
| Synapsr/bretagne-whisper-ct2 (ref.) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10% / 8,51% | 52,21% / 29,79% | 17,14% / 11,79% | 1 |

Datos adicionales declarados: prueba de estres de cambio de codigo frances (20 clips de radio) con 10,71% WER; perdida de solo 0,26 puntos de WER al pasar de BF16 a INT8 en Selaou Gold Radio (18,76% a 19,02%). En Common Voice 22 el CER del modelo (10,10% INT8 / 9,24% BF16) supera al de Whisper (11,79%), aunque en WER Whisper obtiene mejor resultado en ese conjunto (17,14% frente a 22,52%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete INT8 de 136,5 MB cabe holgadamente en cualquier GPU consumer y en memoria de movil.
- GPU recomendadas: cualquier GPU NVIDIA con soporte NeMo para BF16; para INT8 basta CPU.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de memoria libre; el modo INT8 esta pensado para CPU.
- Opciones de despliegue: sherpa-onnx (movil, escritorio y servidor CPU), NeMo (GPU BF16), y por extension cualquier runtime ONNX compatible.
- Latencia y throughput: 86,3x tiempo real en 4 hilos de CPU (INT8) y 1.458,9x tiempo real en GPU (BF16), segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER breton (Public Gold) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Mini v0.3 | 115 M | no disponible | 46,00% | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| Synapsr/bretagne-whisper-ct2 | no disponible | no disponible | 52,21% | no disponible | Hugging Face |
| Whisper Large-v3-Turbo | no disponible | no disponible | no disponible (17,14% en Common Voice 22) | no disponible | Amplia |

Komz Mini v0.3 mejora a bretagne-whisper-ct2 en Public Gold (-6,21 puntos de WER) con un paquete 12 veces menor, pero queda por detras de Whisper en Common Voice 22 en WER (22,52% frente a 17,14%) y en Selaou Gold Radio (19,02% frente a 15,10%). La ventaja principal es el tamano y la velocidad en CPU.

## Limitaciones y advertencias

- Version legacy: el autor recomienda explicitamente las versiones v0.4 (komz-mini-v0.4, komz-max-v0.4) para produccion; v0.3 se mantiene por reproducibilidad.
- El WER en Public Gold Dev es alto (46,00%), lo que indica un rendimiento limitado en dominios alejados del corpus de radio.
- Los resultados de benchmarks no estan verificados (`verified: false`) y proceden del propio autor.
- El modelo solo cubre breton y frances; no es multilingue general.
- Riesgo de alucinacion mitigado con VAD Silero, pero no eliminado en audio ruidoso o fuera de dominio.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar las condiciones del checkpoint base NVIDIA.
- No dispone de tool calling, agentes ni capacidades multimodales; su uso esta acotado a ASR.
- El tokenizador Peurunvan puede no cubrir variantes ortograficas minoritarias del breton.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-mini-v3
- Catalogo Komz: https://komz.synapsr.io
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Version recomendada Komz Mini v0.4: https://huggingface.co/Synapsr/komz-mini-v0.4
- Version Komz Max v0.4: https://huggingface.co/Synapsr/komz-max-v0.4
- Version Komz Pro v0.3: https://huggingface.co/Synapsr/komz-pro-v0.3
- Referencia Whisper CT2: https://huggingface.co/Synapsr/bretagne-whisper-ct2
