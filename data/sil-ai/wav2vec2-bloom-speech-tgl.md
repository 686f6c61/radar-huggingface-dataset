# sil-ai/wav2vec2-bloom-speech-tgl

## Resumen

wav2vec2-bloom-speech-tgl es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI (Summer Institute of Linguistics) y ajustado a partir de la arquitectura wav2vec2 de Meta. Esta especializado en la transcripcion de audio en tagalo (codigo ISO `tgl`), una de las lenguas principales de Filipinas, y forma parte de la familia Bloom Speech, una iniciativa orientada a cubrir idiomas de bajos recursos con tecnologia de voz de codigo abierto.

El modelo se distribuye a traves de Hugging Face con la libreria transformers y pesos en formato PyTorch (safetensors no confirmado en la informacion disponible), con un tamano de repositorio de 3,8 GB, lo que es coherente con la arquitectura wav2vec2 base o large. Se entreno sobre el corpus Bloom Speech, un dataset multilingue disenado especificamente para lenguas africanas y del sudeste asiatico con escasez de recursos.

Su relevancia actual radica en que el tagalo, pese a contar con mas de 70 millones de hablantes nativos, sigue estando infrarrepresentado en los sistemas ASR comerciales. Este modelo ofrece una alternativa abierta y entrenada especificamente para ese idioma, con un WER declarado del 24,57 % en el conjunto de test, lo que lo convierte en un punto de partida util para aplicaciones de transcripcion en contextos filipinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + autoatencion) |
| Parametros totales | no disponible (repo de 3,8 GB, compatible con variantes base/large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada, tipicamente segmentos de hasta ~30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tagalo (tgl), tagalo/filipino (tl) |
| Licencia | other (requiere aceptar condiciones en Hugging Face; acceso restringido) |
| Formato de pesos | PyTorch (checkpoint de transformers); safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, un modelo de representacion auto-supervisada de audio que combina un extractor de caracteristicas convolucional (que procesa la onda de audio cruda) con un codificador transformer que genera representaciones contextualizadas. Sobre esta base se anade una cabeza de clasificacion CTC para la transcripcion a nivel de caracter o subpalabra. La arquitectura es adecuada para ASR en idiomas de bajos recursos porque el preentrenamiento auto-supervisado reduce la dependencia de grandes volumentes de audio transcrito.

El ajuste fino se realizo sobre el corpus Bloom Speech, un dataset multilingue de voz disenado por SIL AI para lenguas con poca presencia en recursos ASR. La model card indica que el modelo se genero con la libreria `transformers` y el framework `generated_from_trainer`, lo que sugiere un proceso de entrenamiento estandarizado con `Trainer`. No se dispone de informacion detallada sobre el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas.

## Capacidades

- Reconocimiento automatico del habla en tagalo, transcribiendo audio a texto con salida CTC.
- Procesamiento de audio en formato de onda cruda (raw waveform) a traves del extractor convolucional de wav2vec2.
- Integracion con el pipeline `automatic-speech-recognition` de transformers.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acustico-linguistico de transcripcion.
- No dispone de modo thinking, vision ni audio generativo; su unica modalidad de salida es texto transcrito.
- Capacidad multilingue limitada a tagalo/filipino; no se declaran otros idiomas.

## Casos de uso

- Transcripcion de reuniones y entrevistas en tagalo: el modelo convierte grabaciones de audio en texto para actas o analisis posterior, aprovechando su entrenamiento especifico en el idioma frente a modelos multilingues genericos.
- Subtitulado automatico de contenido audiovisual filipino: util para plataformas de video que necesitan generar subtitulos en tagalo de forma economica y con licencia abierta.
- Atencion al cliente en call centers de Filipinas: permite transcribir llamadas para control de calidad, analisis de sentimiento o generacion de resumentes, reduciendo el coste frente a soluciones propietarias.
- Investigacion linguistica y documentacion de lenguas: SIL AI lo orienta a contextos de documentacion y preservacion linguistica, donde la transcripcion precisa de audio en tagalo es un paso previo al analisis.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido hablado en tagalo.
- Pipelines de datos para entrenamiento de otros modelos: las transcripciones generadas pueden servir para construir corpus de texto en tagalo para modelos de lenguaje o traduccion.
- Prototipado rapido en entornos de investigacion: al ser un checkpoint de transformers, se integra facilmente en notebooks y scripts de experimentacion con `pipeline("automatic-speech-recognition")`.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor | Dataset |
|---|---|---|
| Test WER | 24,57 % | Bloom Speech tgl |
| Test CER | 7,69 % | Bloom Speech tgl |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval u otros no aplican a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repo (3,8 GB) se estima un consumo en GPU de entre 4 y 8 GB en precision completa, menor con cuantizacion.
- GPU recomendadas: no especificadas por el autor. Por el perfil de wav2vec2, una GPU consumer como RTX 3060, RTX 4070 o RTX 4090 es suficiente para inferencia en tiempo real de segmentos cortos.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPUs con 8 GB o mas de VRAM.
- Opciones de despliegue: transformers con `pipeline`, Hugging Face Inference Endpoints (tag `endpoints_compatible`), y potencialmente ONNX Runtime o TorchScript si se exporta. No se confirma soporte de llama.cpp ni Ollama (no aplica a ASR).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER tagalo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-bloom-speech-tgl | no disponible (repo 3,8 GB) | segmentos de audio | 24,57 % (declarado) | other (gated) | Hugging Face, acceso restringido |
| wav2vec2-large-xlsr-53 | ~317 M | segmentos de audio | no disponible | Apache 2.0 | Hugging Face, abierto |
| Whisper (OpenAI) | 39 M – 1,55 B segun variante | 30 s por segmento | no disponible | MIT | Abierto, amplia adopcion |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los datos de WER de otros modelos para tagalo no se han facilitado.

## Limitaciones y advertencias

- El WER del 24,57 % es relativamente alto para produccion; puede requerir post-procesado o ajuste adicional para aplicaciones sensibles a la precision.
- El modelo solo cubre tagalo/filipino; no es multilingue y fallara en otros idiomas.
- Riesgo de alucinacion y errores en audio con ruido, acentos regionales marcados o habla espontanea no representada en el corpus de entrenamiento.
- Sesgos potenciales derivados de la composicion del corpus Bloom Speech (posible sobrerrepresentacion de determinados registros, hablantes o variedades dialectales).
- Licencia "other" con acceso restringido: es necesario aceptar condiciones en Hugging Face y verificar los terminos exactos antes de un uso comercial; no se garantiza uso libre sin revision legal.
- No se dispone de informacion sobre el numero de horas de entrenamiento ni sobre la verificacion independiente de los resultados, por lo que el WER debe tratarse como dato declarado por el autor.
- El checkpoint tiene fecha de creacion de 2022; puede estar desactualizado frente a alternativas mas recientes para ASR en tagalo.
- No soporta diarizacion de hablantes, puntuacion automatica ni normalizacion de texto de forma nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-tgl
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI en Hugging Face: https://huggingface.co/sil-ai
- Paper de wav2vec2 (Baevski et al., 2020): https://arxiv.org/abs/2006.11477
- Documentacion de transformers para ASR: https://huggingface.co/docs/transformers/tasks/asr
