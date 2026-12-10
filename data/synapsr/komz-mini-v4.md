# Synapsr/komz-mini-v4

## Resumen

Komz Mini v0.4 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton, desarrollado por Synapsr dentro de la familia Komz. Se construye mediante fine-tuning del checkpoint NVIDIA FastConformer Hybrid en su variante francesa (`nvidia/stt_fr_fastconformer_hybrid_large_pc`), adaptandolo al breton con un tokenizador BPE dedicado (Peurunvan + frances, 1.024 tokens) y un corpus de 854,2 horas de audio dialectalmente equilibrado. Resuelve el problema de la transcripcion de una lengua minoritaria con escasa representacion en los sistemas ASR comerciales.

Tecnicamente es un FastConformer Hybrid de 115 millones de parametros con cabezas CTC y RNN-T, exportado a ONNX e integrado en el runtime sherpa-onnx. Su empaquetado INT8 ocupa 177,8 MB, lo que permite inferencia en movil y CPU a 125,5 veces tiempo real sobre 4 hilos, con cero bucles de alucinacion en los conjuntos de evaluacion. La version BF16 alcanza 1.376,5 veces tiempo real en GPU.

La relevancia actual radica en que demuestra que un modelo pequeno y cuantizado puede igualar o superar a su version BF16 en WER (44,48 % frente a 44,66 % en Public Gold) y superar a alternativas Whisper-based mucho mayores en precision sobre breton con una huella nueve veces menor. La model card marca esta version como Legacy, superada por `Synapsr/komz-mini-v0.5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | 115 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, `feature_dim=80`; ventana efectiva no declarada) |
| Tipos de cuantizacion | INT8 (QInt8, `per_channel=True`, solo MatMul) y BF16 |
| Idiomas soportados | breton (br) y frances (fr) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (encoder/decoder/joiner en INT8), BF16 en NeMo; bundle sherpa-onnx con `tokens.txt` y `config.json` |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/stt_fr_fastconformer_hybrid_large_pc`, un FastConformer con cabezas hibridas CTC y RNN-T. La adaptacion al breton incluye un tokenizador BPE especifico de 1.024 tokens que combina Peurunvan y frances, y un corpus de 854,2 horas: 89,3 horas de audio humano Gold (Komzou, Treuz, BSDB, CV22 y ABC), 586 horas de radio bretona de seis emisoras etiquetadas por consenso entre dos arquitecturas (incluidas 134,7 horas de etiquetas de contexto largo de Komz Max v0.4) y 14,2 horas de frances.

El entrenamiento emplea SpeedPerturbation, BPE-dropout con tasa 0,1, un pulido Gold de 25 horas por emisora para las seis variantes dialectales y un Cross-Phase SWA Soup (promediado de pesos entre fases). La exportacion INT8 se limita a operaciones MatMul con cuantizacion por canal, lo que explica la practica ausencia de perdida frente a BF16. No se documenta RLHF ni DPO, al tratarse de una tarea ASR supervisada.

## Capacidades

- Transcripcion de voz a texto en breton en sus seis dialectos principales, con refuerzo explicito de Gwenedeg/Vannetais.
- Reconocimiento bilingue breton-frances con cambio de codigo, con 10,33 % WER en la prueba de estres de 20 clips de radio.
- Inferencia en tiempo real en CPU (125,5 veces RT con 4 hilos) y en GPU (1.376,5 veces RT en BF16).
- Cero bucles de alucinacion en Selaou y Common Voice 22; pruebas de silencio y musica con Silero VAD con 100 % de exito.
- Salida CTC y RNN-T segun la cabeza empleada en el runtime.
- No soporta tool calling, agentes, vision ni audio generativo; es un modelo puramente ASR.

## Casos de uso

- Subtitulado de emisiones de radio bretona: el modelo se entrena con audio de seis emisoras y alcanza 18,26 % WER en Selaou Gold Radio, por lo que es directamente aplicable a transcripcion de archivo y emision en directo con VAD.
- Aplicaciones moviles de dictado en breton: el bundle INT8 de 177,8 MB se integra en sherpa-onnx para Android e iOS y corre a 125,5 veces RT en 4 hilos de CPU, sin necesidad de GPU.
- Transcripcion de entrevistas y corpus orales para investigacion linguistica: el equilibrio dialectal y el tokenizador Peurunvan facilitan la anotacion de materiales de campo.
- Atencion al ciudadano bilingue en Bretaña: el reconocimiento de cambio de codigo breton-frances (10,33 % WER) permite transcribir consultas mezcladas en servicios publicos.
- Archivado y busqueda de fondos sonoros: la velocidad de 1.376,5 veces RT en GPU permite procesar horas de audio en minutos para indexacion y recuperacion.
- Generacion de subtitulos accesibles para television y plataformas regionales: el rendimiento en CPU abarata el despliegue en servidores sin acelerador.
- Preetiquetado de datos para entrenar modelos mayores: la baja alucinacion en silencio y musica reduce el coste de limpieza posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre tres conjuntos de prueba estrictamente reservados, sin solapamiento de hablante ni episodio con el entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.4 (CPU INT8) | 177,8 MB | 125,5x RT CPU (4 hilos) | 18,26 % / 9,84 % | 44,48 % / 24,49 % | 18,47 % / 7,79 % | 0 |
| Komz Mini v0.4 (GPU BF16) | NeMo | 1.376,5x RT GPU | 18,03 % / 9,57 % | 44,66 % / 24,36 % | 18,51 % / 7,82 % | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

Prueba adicional de cambio de codigo frances (20 clips de radio): 10,33 % WER. Pruebas de silencio y musica con Silero VAD: 100 % de exito.

## Requisitos de hardware

- Inferencia INT8 en CPU: 177,8 MB de modelo, apto para movil y escritorio; 125,5 veces RT con 4 hilos.
- Inferencia BF16 en GPU: 1.376,5 veces RT; requiere NeMo y una GPU con soporte BF16 (A100, H100, RTX 4090 o superior).
- Cabe holgadamente en cualquier GPU de consumo, e incluso en CPU de un solo nucleo para uso no interactivo.
- Despliegue recomendado: sherpa-onnx (movil, escritorio y servidor), con los ficheros `encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `tokens.txt` y `config.json` en la raiz del repositorio.
- Alternativa en GPU: NeMo con pesos BF16.
- No se publican cifras de latencia por segmento ni de throughput en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Public Gold | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Mini v0.4 | 115 M | no disponible | 44,48 % | 18,47 % | cc-by-4.0 | Hugging Face, sherpa-onnx |
| `Synapsr/bretagne-whisper-ct2` | no disponible (1.620 MB) | no disponible | 52,21 % | 17,14 % | no disponible | Hugging Face |
| `Synapsr/komz-mini-v0.5` | no disponible | no disponible | 41,49 % (Full) | 16,23 % (clean) | no disponible | Hugging Face |
| `nvidia/stt_fr_fastconformer_hybrid_large_pc` | no disponible | no disponible | no disponible (modelo frances base) | no disponible | no disponible | Hugging Face, NeMo |

Komz Mini v0.4 supera a la alternativa Whisper en Public Gold (44,48 % frente a 52,21 % WER) y en CER sobre Common Voice 22 (7,79 % frente a 11,79 %), con una huella nueve veces menor, aunque queda por detras en Selaou Gold Radio (18,26 % frente a 15,10 %). La version v0.5 mejora a v0.4 en todos los conjuntos declarados.

## Limitaciones y advertencias

- Modelo marcado como Legacy en su propia model card: se recomienda migrar a `Synapsr/komz-mini-v0.5`.
- El WER en Public Gold Dev es alto (44,48 %), lo que indica sensibilidad al dominio y al registro; no es adecuado sin evaluacion previa en produccion generalista.
- Los resultados de benchmarks estan declarados por el autor y no verificados de forma independiente.
- Solo cubre breton y frances; no soporta otras lenguas ni traduccion.
- Riesgo de alucinacion mitigado con Silero VAD, pero no eliminado fuera de las condiciones de prueba.
- Sesgos dialectales posibles pese al equilibrio declarado entre seis variantes; el refuerzo de Gwenedeg puede penalizar otras variantes.
- Licencia cc-by-4.0: permite uso comercial con atribucion, sin garantias del autor.
- No dispone de soporte de tool calling, agentes ni multimodalidad; su uso esta acotado a transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-mini-v4
- Version recomendada: https://huggingface.co/Synapsr/komz-mini-v0.5
- Modelo base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Alternativa Whisper comparada: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Proyecto Komz: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Conjunto Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
