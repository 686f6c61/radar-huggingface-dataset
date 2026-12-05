# Synapsr/komz-mini-v4

## Resumen

Komz Mini v4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón, con soporte secundario de francés, desarrollado por Synapsr dentro de la familia Komz. Se distribuye como un paquete listo para usar con sherpa-onnx y está pensado para despliegue en dispositivos móviles y CPU sin GPU, con un tamano INT8 de 177,8 MB. El modelo parte del checkpoint NVIDIA FastConformer Hybrid (CTC + RNN-T) `nvidia/stt_fr_fastconformer_hybrid_large_pc` y ha sido adaptado mediante un corpus dialectalmente equilibrado de 854,2 horas.

La relevancia del modelo reside en su combinacion de tamano reducido, velocidad (125,5x tiempo real en 4 hilos de CPU) y calidad competitiva en bretón, un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales. El autor declara que supera a `Synapsr/bretagne-whisper-ct2` en WER y CER sobre conjuntos de evaluacion independientes, con una huella aproximadamente nueve veces menor.

La version v4.0 se presenta como la release de produccion recomendada de la familia Komz Mini, con mejoras sobre v3 en todos los benchmarks declarados y una exportacion QInt8 que, segun el autor, iguala o supera ligeramente el rendimiento en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | 115 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, `feature_dim=80`) |
| Tipos de cuantizacion | INT8 (QInt8 `per_channel=True`, solo MatMul) y BF16 |
| Idiomas soportados | Breton (br) y frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder, decoder y joiner en INT8), mas `tokens.txt` y `config.json` para sherpa-onnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer Hybrid de NVIDIA, que combina una cabeza CTC con un decoder RNN-T (transducer). El tokenizer es un BPE dedicado de 1.024 tokens que cubre bretón (ortografia Peurunvan) y frances. La entrada de audio es PCM mono a 16 kHz con 80 dimensiones de features, y la inferencia se realiza mediante `sherpa-onnx` con decodificacion greedy.

El entrenamiento se realizo sobre 854,2 horas de audio dialectalmente equilibrado, de las cuales 89,3 horas son Gold humano puro (Komzou, Treuz, BSDB, CV22 y ABC) y 586 horas proceden de radio bretona de seis emisoras con consenso entre dos arquitecturas, incluyendo 134,7 horas de etiquetas de contexto largo generadas por Komz Max v4, mas 14,2 horas de frances. Se aplicaron SpeedPerturbation, BPE-dropout (0,1), un pulido Gold de 25 horas por dialecto y estacion, y un SWA Soup entre fases. La exportacion INT8 se limita a operaciones MatMul con cuantizacion por canal, lo que segun el autor preserva la calidad respecto a BF16.

## Capacidades

- Transcripcion de voz a texto en bretón con cobertura equilibrada de los seis dialectos, incluyendo refuerzo de Gwenedeg/Vannetais.
- Reconocimiento bilingue bretón-frances, con soporte de code-switching en el mismo audio.
- Deteccion robusta de silencio y musica cuando se combina con Silero VAD, sin bucles de alucinacion declarados en las pruebas del autor.
- Ejecucion en CPU y dispositivos moviles mediante sherpa-onnx, sin necesidad de GPU.
- Decodificacion transducer (RNN-T) con busqueda greedy.
- No se declaran capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado automatico de radio y television en bretón: el modelo puede transcribir emisiones completas a velocidad muy superior al tiempo real en CPU, lo que permite procesar archivos por lotes en servidores sin GPU.
- Aplicaciones moviles de dictado en bretón: el paquete INT8 de 177,8 MB cabe en el almacenamiento de un telefono y se ejecuta con sherpa-onnx, habilitando transcripcion offline sin enviar audio a la nube.
- Archivado y busqueda de patrimonio oral: transcripcion de grabaciones dialectales para indexacion y consulta textual, aprovechando el equilibrio entre los seis dialectos.
- Atencion al ciudadano en oficinas publicas bilingues: transcripcion de conversaciones bretón-frances para generar actas o resumenes, con el soporte de code-switching declarado.
- Investigacion linguistica: generacion de transcripciones a gran escala para estudios de fonetica y lexico en bretón, con CER bajo en el conjunto Selaou (9,84 % en INT8).
- Integracion en pipelines de accesibilidad: conversion de audio a texto en entornos con recursos limitados, como Raspberry Pi o navegadores mediante WebAssembly, gracias a la exportacion ONNX.
- Preprocesado para sistemas de traduccion o resumen: el texto transcrito puede alimentar etapas posteriores de NLP en bretón, un idioma con pocas herramientas disponibles.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v4 (CPU INT8) | 177,8 MB | 125,5x RT CPU (4 hilos) | 18,26 % / 9,84 % | 44,48 % / 24,49 % | 18,47 % / 7,79 % | 0 |
| Komz Mini v4 (GPU BF16) | NeMo | 1.376,5x RT GPU | 18,03 % / 9,57 % | 44,66 % / 24,36 % | 18,51 % / 7,82 % | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

Datos adicionales declarados: WER de 10,33 % en una prueba de code-switching frances con 20 clips de radio, y 100 % de exito en pruebas de silencio y musica con Silero VAD.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo INT8 (ejecucion en CPU); en BF16 con NeMo se requiere una GPU con memoria suficiente para un modelo de 115 M de parametros (del orden de unos pocos cientos de MB, aunque el autor no especifica cifra exacta).
- GPU recomendadas: no disponibles; el modelo esta optimizado para CPU y movil.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con unos pocos GB de VRAM en BF16, aunque el caso de uso principal es CPU.
- Opciones de despliegue: sherpa-onnx (movil, escritorio y servidor CPU), ONNX Runtime; el checkpoint base permite NeMo para inferencia en GPU.
- Latencia y throughput: 125,5x tiempo real en 4 hilos de CPU con INT8 y 1.376,5x tiempo real en GPU con BF16, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Selaou | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Mini v4 | 115 M | no disponible | 18,26 % (INT8) | 18,47 % | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| `Synapsr/bretagne-whisper-ct2` | no disponible (1.620 MB) | no disponible | 15,10 % | 17,14 % | no disponible | Hugging Face |
| `nvidia/stt_fr_fastconformer_hybrid_large_pc` | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |

El modelo de referencia Whisper obtiene mejor WER en Selaou y CV22, pero con una huella nueve veces mayor y menor velocidad en CPU; Komz Mini v4 compensa con un CER notablemente inferior en CV22 (7,79 % frente a 11,79 %) y cero bucles de alucinacion declarados.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El WER en Public Gold Dev es elevado (44,48 %), lo que sugiere variabilidad importante segun el dominio y la calidad del audio.
- El soporte de frances es secundario y limitado a code-switching; no es un modelo ASR frances de proposito general.
- No se dispone de informacion sobre sesgos dialectales o demograficos mas alla de la afirmacion de equilibrio entre seis dialectos.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del checkpoint base de NVIDIA.
- El modelo no incluye capacidades de puntuacion, diarizacion ni traduccion; se limita a transcripcion.
- No se especifica la longitud maxima de audio procesable por segmento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-mini-v4
- Sitio del proyecto Komz: https://komz.synapsr.io
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Checkpoint base NVIDIA: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Modelo de referencia: https://huggingface.co/Synapsr/bretagne-whisper-ct2
