# sil-ai/wav2vec2-bloom-speech-ceb

## Resumen

wav2vec2-bloom-speech-ceb es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI (Summer Institute of Linguistics) para el cebuano (ceb), una lengua austronesia hablada principalmente en Filipinas por mas de 20 millones de personas. Forma parte de la familia Bloom Speech, una iniciativa orientada a lenguas de bajos recursos, y se entrena sobre el corpus del mismo nombre alojado en Hugging Face.

El modelo se construye sobre la arquitectura wav2vec2 de Meta AI, un transformer convolucional auto-supervisado disenado originalmente para representaciones del habla, y se afina con el objetivo Connectionist Temporal Classification (CTC) para transcripcion directa de audio a texto. El repositorio ocupa 5,0 GB y se distribuye en formato PyTorch (weights binarios y safetensors) bajo licencia "other" con acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de la descarga.

Su relevancia radica en que cubre una lengua sin apenas recursos ASR publicos y ofrece un punto de partida medido (WER 20,23 y CER 5,75 sobre el split de test de Bloom Speech ceb) para investigadores que trabajen en documentacion linguistica, preservacion de lenguas o aplicaciones de voz en Filipinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder de atencion, cabeza CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de wav2vec2, ~30 s por segmento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | cebuano (ceb) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | PyTorch (bin/safetensors), compatible con transformers |
| Frecuencia de muestreo | 16 kHz (estandar wav2vec2) |
| Tarea | automatic-speech-recognition (CTC) |
| Tamano del repositorio | 5,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2: un extractor de caracteristicas convolucional que procesa la onda de audio cruda a 16 kHz, seguido de un encoder transformer con atencion multi-cabeza que produce representaciones contextualizadas, y una cabeza lineal de clasificacion CTC que emite directamente la secuencia de caracteres sin modelo de lenguaje externo. Esta estructura es la habitual en ASR de lenguas de bajos recursos porque permite entrenar con pares audio-transcripcion sin alineamientos forzados.

El afinamiento se realiza sobre el corpus Bloom Speech (dataset `sil-ai/bloom-speech`, configuracion `ceb`), un conjunto de audio y transcripciones en cebuano recopilado por SIL AI. La model card indica que el modelo se ha generado con la libreria `transformers` mediante `Trainer` (tag `generated_from_trainer`) y que se monitoriza con TensorBoard. No se detallan en la informacion proporcionada el numero de horas de audio, la composicion exacta del dataset, el numero de pasos de entrenamiento ni si se aplicaron tecnicas de aumento de datos o decodificacion con modelo de lenguaje.

## Capacidades

- Transcripcion de voz a texto en cebuano a partir de audio de 16 kHz.
- Salida a nivel de caracter con decodificacion CTC (greedy o beam search con modelo de lenguaje opcional).
- Reconocimiento de habla continua sin necesidad de segmentacion manual previa por palabra.
- Integrable en pipelines de `transformers` (`pipeline("automatic-speech-recognition")`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acustico.
- No dispone de modo thinking, vision, audio generativo ni capacidades multimodales.
- Multilingue limitado: solo cebuano; no se ha entrenado para otras lenguas.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Documentacion linguistica de campo: transcribir grabaciones de hablantes nativos de cebuano para corpus y diccionarios, reduciendo el trabajo manual de transcripcion sobre audio de entrevistas y narraciones.
- Subtitulado automatico de contenido audiovisual en cebuano: generar subtitulos preliminares para videos, podcasts o programas regionales, con revision humana posterior sobre el WER base de ~20 %.
- Atencion al cliente en Filipinas: integrar el modelo en un pipeline ASR + NLU para atender consultas habladas en cebuano en centros de contacto, aprovechando que es una de las lenguas mas habladas del pais.
- Accesibilidad: transcripcion en tiempo real de clases, reuniones o servicios publicos para personas con discapacidad auditiva en comunidades cebuano-parlantes.
- Preservacion del patrimonio oral: digitalizar y transcribir mitos, canciones y tradiciones orales en cebuano para archivos culturales, donde la escasez de herramientas ASR especificas es un cuello de botella.
- Investigacion en ASR de bajos recursos: servir como linea base y punto de comparacion para nuevos modelos (por ejemplo, fine-tuning de whisper o MMS) sobre el mismo split de Bloom Speech ceb.
- Sistemas de dictado o asistentes de voz locales: alimentar comandos de voz en cebuano en aplicaciones moviles o de escritorio mediante inferencia con `transformers` o `onnxruntime`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Bloom Speech ceb (test) | WER | 20,23 |
| Bloom Speech ceb (test) | CER | 5,75 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del repositorio (5,0 GB) y la arquitectura wav2vec2 tipica (~300 M parametros), la inferencia en fp32 requiere del orden de 1-2 GB de VRAM, y en fp16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090) es suficiente para inferencia; para afinamiento se recomienda RTX 3090/4090, A100 o H100.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 4 GB o mas.
- Opciones de despliegue: `transformers` (PyTorch), Hugging Face Inference Endpoints, `onnxruntime`/`optimum` para CPU, y exportacion a otros runtimes; no se documenta soporte nativo de vLLM, llama.cpp ni Ollama (no aplican a wav2vec2).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | WER ceb |
|---|---|---|---|---|---|
| wav2vec2-bloom-speech-ceb | no disponible (~300 M estimado) | ~30 s por segmento | ceb | other (gated) | 20,23 |
| wav2vec2-large-xlsr-53 | ~300 M | ~30 s por segmento | 53 lenguas (sin ceb especifico) | Apache 2.0 | no disponible |
| Whisper (small/medium) | 244 M / 769 M | 30 s | 99 lenguas (ceb no oficial) | MIT | no disponible |
| MMS (facebook/mms-1b) | 1 B | variable | 1000+ lenguas | CC-BY-NC 4.0 | no disponible |

La comparativa con alternativas es orientativa: no se dispone de resultados publicados de WER en cebuano para los modelos citados en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; revisar los terminos de la licencia "other" antes de uso comercial.
- WER de 20,23 sobre el test de Bloom Speech ceb: en produccion implica una tasa de error significativa que exige revision humana o un modelo de lenguaje de rescoring.
- Entrenado exclusivamente en cebuano; no generaliza a tagalo, ingles ni otras lenguas filipinas.
- Riesgo de alucinacion en segmentos con ruido, habla solapada o acentos no representados en el corpus de entrenamiento.
- Sin modelo de lenguaje integrado: la decodificacion CTC greedy puede producir errores ortograficos y de puntuacion; se recomienda beam search con LM externo.
- Sesgos potenciales derivados de la composicion del corpus Bloom Speech (posible sobrerrepresentacion de determinadas variedades, edades o generos).
- No se documentan en la informacion disponible el numero de horas de entrenamiento, la composicion demografica del dataset ni evaluaciones por subgrupo.
- Formato de pesos PyTorch; no se garantiza compatibilidad directa con runtimes cuantizados (GGUF, ONNX) sin conversion manual.
- Modelo de 2022 con actualizacion de metadatos en 2026: verificar si existen versiones mas recientes de la familia Bloom Speech antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-ceb
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI: https://huggingface.co/sil-ai
- Paper original de wav2vec2 (Meta AI): https://arxiv.org/abs/2006.11477
- Repositorio transformers: https://github.com/huggingface/transformers
- Documentacion de ASR en transformers: https://huggingface.co/docs/transformers/tasks/asr
