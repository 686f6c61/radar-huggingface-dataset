# OnkarJ/sravaani-1.5-coreml

## Resumen

SraVaani 1.5 Core ML es la conversion a Core ML de SraVaani 1.5, un modelo de reconocimiento automatico del habla (ASR) desarrollado por ARTPARK y el Indian Institute of Science (IISc) para 67 idiomas y dialectos de la India, incluidas las 22 lenguas programadas del pais. Esta version, publicada por OnkarJ, empaqueta el modelo original en tres ficheros `.mlmodelc` compilados para ejecutarse integramente en Apple silicon sin Python, PyTorch ni conexion de red.

El modelo emplea una arquitectura híbrida TDT-CTC transducer con encoder FastConformer de 17 capas y red de prediccion LSTM, con 458.207.878 parametros en la ruta TDT. El paquete completo ocupa 520 MB: encoder cuantizado a int8 (467 MB), paso de decodificador en fp16 (50 MB) y front end de audio en fp32 (2 MB). Es relevante para desarrollo en macOS porque demuestra una conversion fiel verificada frente al original (diferencia de WER de ±0,22 puntos y 87,4 % de enunciados con tokens identicos) con aceleracion por Neural Engine y un rendimiento aproximado de 86 veces tiempo real en un M1 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer híbrido TDT-CTC (NeMo `EncDecHybridRNNTCTCBPEModel`); encoder FastConformer de 17 capas, d_model 1024, 8 cabezas, FFN 4096, atencion relativa, kernel conv 9 y subsampling con stride 8 (80 ms por frame); prediccion con embedding 16.385 x 640 y LSTM de 1 capa (640); joint 1024/640 -> 640 -> 16.390 |
| Parametros totales | 458.207.878 (ruta TDT) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (atencion de contexto completo en el encoder; la ventana efectiva viene determinada por el paquete de audio procesado) |
| Tipos de cuantizacion | Encoder en int8 (computo fp16); decodificador en fp16; front end en fp32 |
| Idiomas soportados | 67 idiomas y dialectos de la India: las 22 lenguas programadas, ingles y 44 lenguas y dialectos no programados |
| Licencia | Apache 2.0 para la conversion; pesos y tokenizador originales bajo MIT (c) ARTPARK-IISc |
| Formato de pesos | Core ML ML Program compilado (`.mlmodelc`): `Preprocessor.mlmodelc`, `Encoder.mlmodelc`, `Step.mlmodelc` |

## Arquitectura y entrenamiento

La arquitectura es un transducer híbrido TDT-CTC de NVIDIA NeMo. El encoder FastConformer procesa espectrogramas mel de 128 bandas (16 kHz mono, ventana Hann de 25 ms, hop de 10 ms, FFT de 512 puntos, normalizacion por caracteristica) con un subsampling por depthwise convolution de stride 8 que produce un frame cada 80 ms. El decodificador combina una red de prediccion LSTM de 640 unidades con una red conjunta que proyecta encoder y prediccion a un espacio comun de 16.390 salidas (16.384 tokens, blank y 5 duraciones). La decodificacion es TDT voraz con duraciones {0, 1, 2, 3, 4} frames y como maximo 10 simbolos por frame. El tokenizador es SentencePiece unigram con 16.384 piezas y byte fallback.

Todo el entrenamiento, los datos y el diseno del modelo son obra de los autores originales (ARTPARK-IISc); este repositorio solo aporta la conversion y su validacion. La conversion se reconstruyo en PyTorch plano a partir del grafo TorchScript de los autores, cargando todos los pesos del checkpoint `.nemo` original sin tensores faltantes ni sobrantes, y se verifico en cuatro etapas: grafo, numerica, tokens y WER. El paso del decodificador fusiona red de prediccion, joint, mascara de escritura y argmax en un unico modelo. El repositorio no documenta datos de RLHF, DPO ni detalle del corpus de entrenamiento.

## Capacidades

- Reconocimiento automatico del habla en 67 idiomas y dialectos de la India, incluidas las 22 lenguas programadas y el ingles.
- Mezcla de escrituras: puede escribir palabras en ingles con alfabeto latino dentro de discurso en idiomas indios.
- Restriccion de escritura dentro del modelo (metodo de los autores) para diez escrituras indices con su variante latina, arabe (urdu, cachemira), Ol Chiki (santali), Meetei Mayek (manipuri) y Saurashtra; 31 filas en `masks.json`.
- Decodificacion por transducer TDT con duraciones explicitas, que reduce el numero de pasos de decodificacion frente a RNNT clasico.
- Ejecucion integra en dispositivo: conversion de audio a texto completamente en Core ML, incluido el front end.
- Aceleracion por Apple Neural Engine para el encoder y por GPU para el front end.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni modo de pensamiento: es un modelo exclusivamente ASR.

## Casos de uso

- Dictado por voz en macOS: la aplicacion NoteOwl lo emplea para dictado en 42 idiomas indios; al ejecutarse en Neural Engine con 86 veces tiempo real en un M1 Pro, permite transcripcion continua sin red y con latencia baja.
- Actas de reuniones offline: transcripcion de reuniones y grabaciones importadas en Mac sin enviar audio a servidores, util en entornos con requisitos de privacidad o sin conectividad.
- Subtitulado y transcripcion de archivos de audio en lote: el throughput de ~86x tiempo real permite procesar horas de grabacion en minutos en un portatil Apple silicon.
- Aplicaciones de accesibilidad: dictado y lectura de texto para usuarios de lenguas indias poco representadas en los ASR comerciales, cubriendo las 22 lenguas programadas.
- Procesamiento en el borde en aplicaciones iOS/macOS: al ser Core ML y no requerir Python ni PyTorch, se integra en apps nativas distribuidas a usuarios finales.
- Investigacion linguistica de campo: transcripcion de grabaciones en lenguas no programadas (santali, bodo, dogri, konkani, manipuri, cachemira, etc.) en portatiles sin conexion.
- Control de escritura en entornos multilingues: fijando la mascara de escritura adecuada se evita mezclar alfabetos en transcripciones donde se conoce el idioma dominante.

## Benchmarks y rendimiento

El repositorio no publica tablas de benchmarks estandar (MMLU, HumanEval, GSM8K). La evaluacion documentada es la fidelidad frente al modelo original sobre el conjunto de test de FLEURS, con diferencia de WER de ±0,22 puntos en todos los idiomas evaluados y un 87,4 % de enunciados con tokens identicos. Idiomas evaluados: hindi, marati, bengali, gujarati, punyabi, canares, tamil, telugu, malayalam, odia, assames, nepali e ingles.

| Metrica | Resultado |
|---|---|
| Diferencia de WER frente al original | ±0,22 puntos en todos los idiomas evaluados |
| Enunciados con tokens identicos | 87,4 % |
| Rendimiento en M1 Pro | ~86x tiempo real |
| WER por idioma | no disponible en la informacion proporcionada |

## Requisitos de hardware

- Hardware: Apple silicon exclusivamente; el modelo es Core ML ML Program y no se ejecuta en CPU x86 ni en GPUs NVIDIA.
- Sistema operativo: macOS 15 o posterior (en el repo se indica macOS 15; el target de Core ML es Apple silicon).
- Memoria y almacenamiento: paquete de 520 MB en disco (encoder 467 MB, decodificador 50 MB, front end 2 MB); la VRAM/unified memory necesaria para inferencia no esta cuantificada en la informacion disponible.
- Reparto de computo: encoder en Neural Engine (`cpuAndNeuralEngine`), front end en GPU (`cpuAndGPU`) y decodificador en CPU (`cpuOnly`).
- Rendimiento: aproximadamente 86 veces tiempo real en un M1 Pro; no se publican cifras para M1, M2, M3, M4 ni Mac Studio.
- Opciones de despliegue: carga directa de `.mlmodelc` mediante Core ML en apps macOS; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.

## Comparativa con modelos similares

| Aspecto | SraVaani 1.5 Core ML | ARTPARK-IISc/SraVaani-1.5 | Whisper large-v3 |
|---|---|---|---|
| Formato | Core ML (.mlmodelc) | NeMo / PyTorch | PyTorch, GGUF, CTranslate2 |
| Parametros | 458.207.878 | 458.207.878 | no disponible en la informacion |
| Idiomas | 67 idiomas y dialectos de la India + ingles | 67 idiomas y dialectos de la India + ingles | multilingue amplio |
| Licencia | Apache 2.0 (conversion) y MIT (original) | MIT (c) ARTPARK-IISc | MIT |
| Ejecucion en dispositivo Apple | Si, Native Core ML | No nativa | Via conversiones de terceros |
| Rendimiento | ~86x tiempo real en M1 Pro | no disponible | no disponible |

Nota: los datos de Whisper large-v3 no provienen de la informacion proporcionada y se listan solo como referencia de categoria; no se dispone de comparativas cuantitativas verificadas con otros modelos ASR de la India.

## Limitaciones y advertencias

- Solo disponible para Apple silicon y macOS 15 o posterior; no es desplegable en servidores Linux ni GPUs NVIDIA.
- Orientado a idiomas de la India e ingles: el rendimiento en otras lenguas no esta documentado.
- La cobertura de evaluacion publicada se limita a 13 idiomas sobre FLEURS; los otros 54 no tienen cifras verificadas en este repositorio.
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion puede producir palabras inexistentes en audio con ruido o silencios largos; no se documenta el comportamiento en esos casos.
- La licencia de la conversion es Apache 2.0, pero los pesos y el tokenizador permanecen bajo MIT (c) ARTPARK-IISc; cualquier despliegue debe conservar la atribucion.
- No se especifica el tamano maximo de audio por inferencia ni el coste en memoria del decodificador en produccion.
- El modelo no genera texto libre ni ejecuta instrucciones: cualquier uso fuera de transcripcion requiere un pipeline adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OnkarJ/sravaani-1.5-coreml
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- Aplicacion NoteOwl: https://www.noteowl.ai
