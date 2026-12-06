# pfluo/k2fsa-zipformer-chinese-english-mixed

## Resumen

k2fsa-zipformer-chinese-english-mixed es un modelo de reconocimiento automatico del habla (ASR) en streaming desarrollado por el usuario pfluo, basado en la arquitectura Zipformer implementada en el framework k2/icefall de Xiaomi. El modelo esta disenado para transcribir audio mezclado en chino y ingles, un escenario especialmente relevante en entornos bilingues donde los hablantes alternan idiomas dentro de una misma frase (code-switching).

El modelo se entrena sobre el conjunto de datos Wenetspeech en su subconjunto de 12.000 horas, lo que le permite manejar vocabulario y acentos variados del chino mandarin, ademas de segmentos en ingles. Utiliza una arquitectura transducer (RNN-T) con encoder Zipformer de cinco etapas, lo que le confiere capacidad de decodificacion en streaming con un tamano de chunk configurable.

Es relevante porque ofrece una solucion ligera y de licencia permisiva (Apache 2.0) para ASR bilingue en tiempo real, con pesos exportados en formato ONNX que facilitan el despliegue en produccion sin dependencias de PyTorch. Los resultados publicados en AIShell-1 (3,04 % CER) y en los testsets de Wenetspeech (8,97 % y 8,83 % CER) lo sitúan como una opcion competitiva dentro del ecosistema k2/icefall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (RNN-T) en streaming, implementado en k2/icefall |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en chunks; decode-chunk-len configurable, 64 en la decodificacion publicada) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | chino (mandarin) e ingles, incluyendo mezcla de ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 6,0 GB); el entrenamiento original usa checkpoints de icefall (epoch-14.pt) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer en su variante `pruned_transducer_stateless7_streaming`, un encoder basado en transformer con modulos convolucionales (CNN) y factores de downsampling progresivos (`1,2,4,8,2`). Consta de cinco etapas con un numero de capas `2,4,3,2,4`, dimensiones de encoder de 384, dimensiones de atencion de 192, ocho cabezas de atencion por etapa y kernels convolucionales de 31. El decodificador y el joiner tienen dimension de 512. La entrada son features fbank de 80 dimensiones con un factor de subsampling de 4. El vocabulario es de 6.254 unidades, con tokenizacion char+BPE definida en `data/lang_char_bpe/tokens.txt`.

El entrenamiento se realizo durante 30 epocas con 8 GPUs (`world-size 8`), `max-duration 360`, learning rate base de 0,01 con 5.000 batches de warmup y 3,5 epocas de decaimiento, usando SpecAugment (time warp factor 80) y MUSAN para aumentacion de datos. El checkpoint publicado corresponde a la epoca 14. La decodificacion se realiza con `modified_beam_search`, beam size 4 y `decode-chunk-len 64`, lo que confirma el diseno para inferencia en streaming. El modelo se entreno sobre el subconjunto `12k_hour` de Wenetspeech, que combina audio en chino e ingles.

## Capacidades

- Reconocimiento automatico del habla en streaming con baja latencia gracias al diseno chunk-based de Zipformer.
- Transcripcion bilingue chino-ingles, incluyendo code-switching dentro de una misma intervencion.
- Decodificacion con beam search modificado y soporte de shallow fusion con modelo de lenguaje (lm scale 0,1), que mejora el CER en AIShell-1 de 3,04 a 2,77.
- Salida a nivel de caracter y subpalabra (char+BPE), adecuada para texto mixto chino-ingles.
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, agentes ni razonamiento multi-step: es exclusivamente un modelo ASR.
- No dispone de capacidades de vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones bilingues: el modelo puede procesar audio en streaming con chunks de 64 frames, adecuado para actas de reuniones donde los participantes alternan chino e ingles, con CER de 8,83 % en el testset TEST_MEETING de Wenetspeech.
- Subtitulado en tiempo real: su naturaleza streaming y su formato ONNX permiten integrarlo en pipelines de subtitulado de baja latencia para retransmisiones o videoconferencias.
- Asistentes de voz para atencion al cliente: transcripcion de llamadas en centros de contacto bilingues, con la ventaja de la licencia Apache 2.0 para uso comercial sin restricciones.
- Indexacion y busqueda de audio: conversion de archivos de audio historicos a texto para su indexacion en sistemas de busqueda, aprovechando el soporte de vocabulario amplio (6.254 tokens) y el entrenamiento sobre 12.000 horas.
- Transcripcion de contenido multimedia educativo: cursos o ponencias donde el ponente mezcla terminologia tecnica en ingles dentro de una exposicion en chino.
- Despliegue en dispositivos edge: la exportacion ONNX y el diseno streaming permiten ejecutar el modelo en entornos con recursos limitados, sin necesidad de GPU dedicada en funcion del chunk configurado.
- Preprocesamiento para pipelines de NLP: generacion de transcripciones que alimenten sistemas de resumen, traduccion o analisis de sentimiento en contextos bilingues.

## Benchmarks y rendimiento

Resultados publicados en la model card con decodificacion `modified_beam_search` en streaming (checkpoint epoch-14):

| Metodo de decodificacion | AIShell-1 (CER %) | TEST_NET (CER %) | TEST_MEETING (CER %) |
|---|---|---|---|
| modified_beam_search | 3,04 | 8,97 | 8,83 |
| modified_beam_search + SF (lm scale=0,1) | 2,77 | no disponible | no disponible |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ONNX ocupa 6,0 GB, por lo que la inferencia en FP32 requeriria del orden de esa cifra, reducible con cuantizacion (no documentada).
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo con 8 GPUs (world-size 8) y CUDA 11.3; para inferencia basta una GPU consumer moderna.
- Cabe en GPU consumer: probablemente si, dado el tamano del repo ONNX y la naturaleza streaming del modelo; no se confirma en la documentacion.
- Opciones de despliegue: runtime ONNX (onnxruntime), sherpa-onnx del ecosistema k2-fsa, o el propio `decode.py` de icefall con PyTorch. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama (no aplicables a ASR).
- Latencia y throughput: no disponibles. La configuracion `decode-chunk-len 64` y `num_left_chunks 4` define la ventana de streaming, pero no se publican cifras de RTF.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pfluo/k2fsa-zipformer-chinese-english-mixed | Zipformer transducer (RNN-T) | zh, en | Streaming (chunk-based) | Apache 2.0 | Hugging Face (ONNX) |
| Modelos Zipformer de icefall/k2-fsa (p. ej. aishell, wenetspeech) | Zipformer transducer | zh (mayoria) | Streaming | Apache 2.0 | Hugging Face / repos icefall |
| Whisper (OpenAI) | Encoder-decoder transformer | Multilingue (99 idiomas) | No streaming nativo (por ventanas) | MIT | Hugging Face, OpenAI |
| Wav2Vec2 / XLS-R (Meta) | Self-supervised + CTC | Multilingue | No streaming nativo | MIT / Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de CER entre estos modelos en la informacion proporcionada; la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre Wenetspeech, puede presentar sesgo hacia el mandarin estandar y acentos presentes en dicho corpus.
- Riesgo de alucinacion: inherente a los modelos ASR; en segmentos con ruido o silencio puede generar texto espurio, especialmente con beam search y shallow fusion.
- Limitaciones de contexto e idioma: aunque soporta chino e ingles, el vocabulario char+BPE de 6.254 tokens puede limitar la cobertura de terminos tecnicos o nombres propios poco frecuentes; no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no obstante, conviene verificar las licencias de los datos de entrenamiento (Wenetspeech) para usos especificos.
- Caveat para produccion: el modelo se publico en 2023 y el repo no documenta cuantizaciones ni latencias; el formato ONNX de 6,0 GB puede requerir optimizacion adicional para despliegues de baja latencia. El checkpoint publicado corresponde a la epoca 14 de 30, no al mejor checkpoint validado.
- No es un modelo de lenguaje: no soporta generacion de texto libre, tool calling ni agentes; su uso esta acotado a transcripcion de audio.

## Enlaces

- Hugging Face: https://huggingface.co/pfluo/k2fsa-zipformer-chinese-english-mixed
- Repositorio icefall (k2-fsa): https://github.com/k2-fsa/icefall
- Repositorio k2: https://github.com/k2-fsa/k2
- Receta `pruned_transducer_stateless7_streaming` en icefall: https://github.com/k2-fsa/icefall/tree/master/egs/wenetspeech/ASR/pruned_transducer_stateless7_streaming
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Paper de Zipformer: https://arxiv.org/abs/2310.11230
- Conjunto de datos Wenetspeech: https://huggingface.co/datasets/Wenetspeech
