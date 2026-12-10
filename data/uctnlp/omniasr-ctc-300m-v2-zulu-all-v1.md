# uctnlp/omniASR-CTC-300M-v2-Zulu-All-v1

## Resumen

omniASR-CTC-300M-v2-Zulu-All-v1 es un modelo de reconocimiento automatico del habla (ASR) para isiZulu, una de las lenguas oficiales de Sudafrica. Lo publica el grupo uctnlp (Universidad de Ciudad del Cabo) como un fine-tuning del checkpoint facebook/omniASR-CTC-300M, que a su vez deriva del sistema OmniLingual de Meta. El modelo se ha entrenado sobre la totalidad de los datos de entrenamiento de isiZulu disponibles en la mezcla del autor y se ha convertido desde el formato original fairseq2 al formato `transformers` de Hugging Face.

Tecnicamente es un `Wav2Vec2ForCTC` con 24 capas de encoder, tamano oculto de 1024, 16 cabezas de atencion y una FFN de 4096, con un total de 325.983.920 parametros (unos 326 millones). La salida es una secuencia de logits CTC sobre un vocabulario SentencePiece de 10.288 tokens. El autor declara una verificacion de paridad numerica frente al checkpoint original de fairseq2 con una tolerancia de `atol=1e-4` sobre una muestra de audio reservada.

Es relevante porque el isiZulu es una lengua de bajos recursos dentro del ecosistema ASR: los modelos multilingues comerciales suelen tener un rendimiento muy inferior en lenguas bantu, y este checkpoint ofrece una alternativa abierta con licencia Apache 2.0, formato nativo de `transformers` y un WER de validacion declarado de 27,25. El modelo tiene un uso muy concreto (transcripcion de voz en isiZulu) y no cubre otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con cabecera CTC (encoder convolucional + transformer, 24 capas, hidden 1024, 16 cabezas, FFN 4096) |
| Parametros totales | 325.983.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la duracion del audio de entrada; no se especifica limite en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | isiZulu (`zu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `transformers`) |
| Clase HF | `Wav2Vec2ForCTC` |
| Vocabulario | 10.288 tokens SentencePiece |
| Frecuencia de muestreo | 16.000 Hz |
| Framework origen | fairseq2 (checkpoint `omniASR_CTC_300M_v2`) |
| Verificacion de paridad | confirmada, `atol=1e-4` frente al checkpoint fairseq2 |
| Tamano del repo | 1,3 GB |
| Descargas en HF | 24 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2 estandar para ASR: un extractor de caracteristicas convolucional sobre la forma de onda cruda a 16 kHz, seguido de un encoder transformer de 24 capas con atencion de 16 cabezas, hidden size 1024 y FFN de 4096. Sobre la salida del encoder se aplica una proyeccion lineal a 10.288 clases (vocabulario SentencePiece) y se entrena con la funcion de perdida CTC, lo que permite alinear audio y transcripcion sin necesidad de alineamientos forzados previos.

El entrenamiento parte del checkpoint facebook/omniASR-CTC-300M (originalmente `omniASR_CTC_300M_v2` de OmniLingual, en fairseq2) y se hace fine-tuning sobre "todos los datos de entrenamiento de isiZulu" de la mezcla del autor. La model card no detalla el numero de horas de audio, la composicion del dataset, ni si hubo aumentacion de datos o regularizacion especifica. El mejor WER de validacion reportado es 27,25, alcanzado en el paso 80.000. Tras el fine-tuning, los pesos se convirtieron de fairseq2 a `transformers` y se verifico la equivalencia numerica con el checkpoint original dentro de `atol=1e-4`.

## Capacidades

- Transcripcion de voz a texto en isiZulu a partir de audio mono a 16 kHz.
- Salida CTC con logits por frame y decodificacion greedy mediante el procesador SentencePiece.
- Manejo de habla espontanea y vocabulario amplio gracias al vocabulario de 10.288 subpalabras.
- Integracion directa con `transformers` (`Wav2Vec2ForCTC` + `AutoProcessor`), lo que permite usarlo en pipelines estandar de ASR.
- No soporta traduccion, diarizacion, deteccion de idioma ni otras tareas: es exclusivamente un modelo ASR.
- No se documenta soporte de tool calling, agentes, vision ni audio distinto de la transcripcion.
- Capacidad multilingue: no, esta especializado en un unico idioma.

## Casos de uso

- Transcripcion de archivos de audio en isiZulu para subtitulado: el modelo convierte directamente un WAV remuestreado a 16 kHz en texto con el procesador SentencePiece, adecuado para generar subtitulos de contenido audiovisual en esta lengua.
- Archivado y busqueda de material oral: transcripcion de entrevistas, programas de radio o archivos historicos en isiZulu para indexarlos y hacerlos consultables por texto.
- Atencion al cliente en lengua local: integrado en un pipeline ASR + LLM, permite transcribir consultas de usuarios que hablan isiZulu antes de procesarlas con un modelo de lenguaje, cubriendo un hueco que los ASR comerciales suelen dejar mal resuelto en lenguas bantu.
- Investigacion linguistica y corpus: generacion de transcripciones a escala para estudios de fonetica, lexicografia o analisis de discurso en isiZulu, con la ventaja de ser un modelo abierto y reproducible.
- Accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en contextos donde la lengua vehicular es el isiZulu (educacion, sanidad, administracion).
- Prototipado de asistentes de voz en dispositivos: con 326 millones de parametros, el modelo es lo bastante pequeno para desplegarse en CPU o GPU de gama media, lo que permite integrarlo en aplicaciones de dictado o asistentes locales sin depender de la nube.
- Evaluacion comparativa de ASR de bajos recursos: sirve como linea base reproducible para medir mejoras en isiZulu frente a otros modelos multilingues.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER de validacion | 27,25 | Mejor checkpoint, paso 80.000, sobre la particion de validacion del autor |
| Paridad numerica | `atol=1e-4` | Frente al checkpoint fairseq2 original, sobre una muestra de audio reservada |

No se han publicado resultados de benchmarks comparativos (MMLU, FLEURS, Common Voice u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB de pesos mas el estado de activaciones; con audio de duracion moderada, cabe en menos de 4 GB de VRAM.
- En fp16 o bf16, los pesos ocupan unos 650 MB, lo que reduce aun mas el requisito.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o alta concurrencia, A100 o H100 aportan margen.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para audio de corta duracion.
- Opciones de despliegue: `transformers` con PyTorch (via `Wav2Vec2ForCTC`), pipeline `automatic-speech-recognition` de Hugging Face, y servidores de inferencia compatibles con `transformers` como TGI. No se documenta soporte nativo en llama.cpp u Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo y la arquitectura Wav2Vec2, se espera inferencia en tiempo real o mas rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| uctnlp/omniASR-CTC-300M-v2-Zulu-All-v1 | 326 M | no especificado | isiZulu | Apache 2.0 | Fine-tuning especifico, WER val. 27,25 |
| facebook/omniASR-CTC-300M | 300 M aprox. | no especificado | multilingue (OmniLingual) | no disponible en la informacion | Modelo base; cobertura amplia pero sin ajuste fino a isiZulu |
| Whisper (variantes de OpenAI) | 39 M a 1,55 B | 30 s por ventana | multilingue | MIT | Referencia generalista; rendimiento en isiZulu variable y sin datos comparativos publicados aqui |
| Modelos ASR especificos de lenguas bantu (p. ej. variantes de Wav2Vec2 de uctnlp) | variable | no disponible | segun checkpoint | variable | No se dispone de datos de rendimiento comparables en la informacion proporcionada |

No hay datos de benchmarks que permitan una comparacion cuantitativa con estos modelos en isiZulu; la tabla recoge solo caracteristicas estructurales.

## Limitaciones y advertencias

- El WER de validacion de 27,25 es relativamente alto: se esperan errores frecuentes en nombres propios, terminos tecnicos y audio con ruido o acento marcado.
- Modelo monoidioma: no transcribe otras lenguas ni detecta cambios de idioma; usarlo con audio no isiZulu producira salidas sin sentido.
- No se documentan sesgos especificos, pero al entrenarse con una mezcla de datos no descrita, puede reflejar sesgos de dominio (por ejemplo, sobrerrepresentacion de cierto tipo de habla o registro).
- Riesgo de alucinacion en el sentido de transcripciones plausibles pero incorrectas, especialmente en segmentos con silencio, ruido o habla solapada.
- No se especifica la duracion maxima de audio soportada ni el comportamiento con entradas muy largas; conviene segmentar el audio en fragmentos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la procedencia y derechos de los datos de entrenamiento.
- El modelo solo esta disponible en safetensors en su precision original; no hay versiones cuantizadas publicadas, aunque la cuantizacion es tecnicamente posible.
- El numero de descargas (24) y la ausencia de likes indican un modelo poco validado por la comunidad; conviene evaluarlo en el dominio objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uctnlp/omniASR-CTC-300M-v2-Zulu-All-v1
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
- Repositorio OmniLingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
