# thantzinphyo/Wav2Vec2-XLS-R-300M-ASR

## Resumen

Wav2Vec2-XLS-R-300M-ASR es un modelo de reconocimiento automatico del habla (ASR) especializado en birmano, desarrollado por el usuario thantzinphyo. Se trata de un ajuste fino (fine-tuning) del modelo multilingue facebook/wav2vec2-xls-r-300m, uno de los modelos preentrenados de referencia de Meta AI para habla multilingue. El modelo resuelve el problema de la transcripcion automatica de audio en birmano, un idioma de bajos recursos para el que existen pocos sistemas ASR publicos y de calidad.

El modelo parte de una arquitectura Wav2Vec2 XLS-R con aproximadamente 315 millones de parametros y una cabeza CTC con un vocabulario de 64 tokens de caracteres birmanos. Se ha entrenado sobre un corpus de unas 22 horas de audio (24.560 enunciados) procedente de 13 hablantes sinteticos, con una division de entrenamiento, validacion y un conjunto de test con hablantes no vistos. La licencia Apache 2.0 y su tamano contenido lo hacen atractivo para despliegues en produccion y para investigacion sobre ASR de bajos recursos.

Su relevancia actual radica en que demuestra que un ajuste fino relativamente corto (2.000 pasos, unas 6 epocas) sobre un corpus pequeno pero estandarizado puede alcanzar un CER de 3,53 % en validacion y un chrF de 94,97, aunque el rendimiento cae de forma notable con hablantes no vistos (CER 6,58 %, WER 33,24 %). Es, por tanto, un modelo util como base para ASR en birmano, con margen claro de mejora en generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 XLS-R (transformer convolucional + attention, cabeza CTC) |
| Parametros totales | 315.505.346 (~317M segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada determinada por la duracion del audio y la configuracion de atencion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de PyTorch/transformers, no documentada por el autor) |
| Idiomas soportados | birmano (`my`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2 XLS-R de 300M, una arquitectura de ASR auto-supervisada que combina un extractor de caracteristicas convolucional con un transformer de atencion y una cabeza de clasificacion CTC. La entrada es audio mono a 16 kHz y la salida se decodifica a nivel de caracteres sobre un vocabulario de 64 tokens birmanos. No incorpora decodificador de lenguaje externo en la configuracion descrita.

El ajuste fino se realizo sobre el Burmese Daily Dialogue Corpus (BDDC), con unas 22 horas de audio y 24.560 archivos WAV (16 kHz, 16 bits PCM, mono) de 13 hablantes sinteticos. La particion usada fue de 11 hablantes para entrenamiento y validacion (20.699 y 2.300 enunciados respectivamente) y 2 hablantes no vistos para test (1.561 enunciados). La configuracion de entrenamiento incluye batch efectivo de 32 (4 por dispositivo x 8 de acumulacion de gradientes), learning rate pico de 3,0e-4 con scheduler lineal, 200 pasos de warmup, 2.000 pasos totales (unas 6 epocas), precision mixta BF16 y gradient checkpointing, sin aumento de datos. El texto se preproceso con Unicode birmano estandarizado, segmentacion de palabras unificada y eliminacion de puntuacion.

## Capacidades

- Transcripcion de audio a texto en birmano a partir de audio mono a 16 kHz.
- Decodificacion CTC a nivel de caracteres con vocabulario de 64 tokens.
- Reconocimiento de habla en conversaciones de dominio cotidiano (corpus de dialogo diario).
- Generalizacion limitada a hablantes no vistos (evaluada explicitamente en el test held-out).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acustico de ASR.
- No dispone de modo thinking, vision ni audio generativo; solo entrada de audio y salida de texto.
- Capacidad multilingue: no, unicamente birmano.

## Casos de uso

- Transcripcion de reuniones y conversaciones en birmano: el modelo puede convertir audio de dialogos cotidianos en texto con un CER bajo en hablantes conocidos, adecuado para actas o resumenes posteriores.
- Subtitulado automatico de contenido audiovisual birmano: integrado en un pipeline de ASR, permite generar subtitulos para videos, podcasts o clases grabadas en birmano.
- Asistentes de voz para atencion al cliente en birmano: como primer modulo de un sistema de voz a texto, transcribe la consulta del usuario para que un LLM posterior la procese.
- Digitalizacion de archivos orales y entrevistas: permite convertir grabaciones historicas o de campo en birmano a texto indexable y buscable.
- Investigacion en ASR de bajos recursos: sirve como baseline reproducible para experimentos de ajuste fino, aumento de datos o decodificacion con language model en birmano.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real de conversaciones o medios en birmano, con la latencia propia de un modelo de 300M en GPU consumer.
- Prototipado rapido de aplicaciones de voz: al ser Apache 2.0 y caber en GPU de consumo, permite iterar en productos de transcripcion sin costes de licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), evaluados sobre el Burmese Daily Dialogue Corpus (BDDC):

| Evaluacion | WER (%) | CER (%) | chrF | SER (%) | DER (%) | IER (%) |
|---|---|---|---|---|---|---|
| Validacion (paso 2000) | 24,25 | 3,53 | 94,97 | 69,13 | 3,77 | 3,07 |
| Test con hablantes no vistos | 33,24 | 6,58 | 87,69 | 91,35 | 5,87 | 2,57 |
| Baseline sin entrenar | 100,00 | 113,39 | 0,55 | 100,00 | 85,06 | 0,00 |

Evolucion en validacion: el CER baja de 17,40 (paso 250) a 3,53 (paso 2000) y el WER de 72,71 a 24,25. La perdida de validacion alcanza su minimo en el paso 1250 (0,2558) y repunta ligeramente hasta 0,3125 en el paso 2000, lo que sugiere un cierto sobreajuste en las ultimas etapas. No se han publicado comparaciones con otros modelos ASR en birmano en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3-1,5 GB solo de pesos, mas activaciones; en la practica unos 2-3 GB.
- En FP16/BF16: alrededor de 0,7-1 GB de pesos; cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para lotes grandes o alto throughput, A100/H100 o RTX 4090.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, e incluso en CPU para audio corto.
- Opciones de despliegue: pipeline de `transformers` (PyTorch), `torchaudio`, y exportacion a ONNX; no se documenta soporte nativo en vLLM, llama.cpp u Ollama (no son adecuados para este tipo de modelo acustico).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la duracion del audio, el hardware y el tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Contexto/entrada | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| thantzinphyo/Wav2Vec2-XLS-R-300M-ASR | ~315M | Birmano | Audio 16 kHz | 6,58 % (hablantes no vistos) | Apache 2.0 | Hugging Face |
| facebook/wav2vec2-xls-r-300m | ~317M | 128 idiomas (incluye birmano) | Audio 16 kHz | no disponible para birmano | Apache 2.0 | Hugging Face |
| whisper-small | ~244M | Multilingue (incluye birmano) | Audio 30 s | no disponible para birmano | MIT | Hugging Face / OpenAI |

El modelo base XLS-R es el punto de partida del ajuste fino y sirve como referencia de arquitectura, aunque sin fine-tuning especifico en birmano su rendimiento en ese idioma no esta documentado en la informacion disponible. Whisper-small es una alternativa multilingue de tamano comparable, pero no se dispone de resultados comparables en birmano en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con 13 hablantes sinteticos: la generalizacion a voces reales y diversas puede ser limitada, como refleja la caida de CER de 3,53 % a 6,58 % en hablantes no vistos.
- Corpus pequeno (unas 22 horas): insuficiente para cubrir variabilidad de acentos, ruido ambiental, edades y generos.
- Riesgo de alucinacion y errores de sustitucion en la transcripcion, especialmente en nombres propios, numeros y terminos fuera de dominio.
- Sin aumento de datos ni decodificacion con language model: el WER de 33,24 % en test sugiere margen de mejora con un LM externo.
- Solo soporta birmano; no es multilingue ni traduce.
- No es un modelo generativo ni de razonamiento: no soporta tool calling, agentes ni conversacion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias de calidad ni soporte.
- Resultados de benchmarks declarados por el autor y no verificados (`verified: false`); deben tomarse con cautela.
- El sobreajuste observado en las ultimas etapas de entrenamiento (perdida de validacion al alza) puede afectar a la robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thantzinphyo/Wav2Vec2-XLS-R-300M-ASR
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset: https://huggingface.co/datasets/thantzinphyo/Burmese-Daily-Dialogue-Corpus
- Paper de XLS-R (Meta AI): https://arxiv.org/abs/2111.09296
- Paper de Wav2Vec2 (Meta AI): https://arxiv.org/abs/2006.11477
