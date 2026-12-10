# sil-ai/wav2vec2-bloom-speech-bzi

## Resumen

wav2vec2-bloom-speech-bzi es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI (Summer Institute of Linguistics) y publicado en Hugging Face. Se trata de un ajuste fino de la arquitectura wav2vec2 de Meta sobre el corpus Bloom Speech, un conjunto de datos multilingue disenado para cubrir lenguas de bajos recursos. En concreto, este checkpoint esta especializado en el idioma identificado con el codigo ISO 639-3 "bzi", una lengua de la familia tibeto-birmana hablada en el suroeste de China.

El modelo resuelve el problema de la transcripcion automatica de voz para una lengua de bajos recursos, un escenario en el que los sistemas ASR comerciales suelen fallar por falta de datos de entrenamiento. Su relevancia radica en que forma parte de un esfuerzo mas amplio por extender la tecnologia del habla a comunidades linguisticas minorizadas, y en que su licencia y acceso restringido reflejan las salvaguardas eticas que SIL AI aplica a los datos de comunidades indigenas.

Arquitectonicamente es un transformer convolucional (wav2vec2) de aproximadamente 95 millones de parametros, entrenado con supervision CTC sobre representaciones de audio auto-supervisadas. El repositorio ocupa 8,8 GB, lo que sugiere la presencia de multiples checkpoints de entrenamiento ademas de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional con CTC) |
| Parametros totales | no disponible (arquitectura wav2vec2 base, ~95 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada, ventana tipica de ~30 s en wav2vec2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bzi |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors / pytorch (repositorio transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, compuesta por un extractor de caracteristicas convolucional que procesa la onda de audio cruda y un codificador transformer que genera representaciones contextuales. Sobre estas representaciones se aplica una cabeza de clasificacion entrenada con la funcion de perdida CTC (Connectionist Temporal Classification), que permite alinear secuencias de audio y texto sin necesidad de alineamientos foneticos explicitos.

El entrenamiento parte de un checkpoint preentrenado de wav2vec2 y se ajusta sobre el subconjunto "bzi" del corpus Bloom Speech. No se dispone en la informacion proporcionada del numero exacto de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. El modelo fue generado con la libreria `transformers` y la infraestructura `Trainer` (tag `generated_from_trainer`), con registro de entrenamiento en TensorBoard.

## Capacidades

- Transcripcion de voz a texto en el idioma bzi.
- Reconocimiento de habla continua con salida a nivel de caracter o subpalabra segun el tokenizador CTC.
- Procesamiento de audio de entrada en formato de onda cruda (16 kHz), sin necesidad de extractores de caracteristicas acusticas externos.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni uso como agente.
- Capacidad multilingue limitada exclusivamente al idioma bzi.
- No dispone de modo de razonamiento (thinking), vision ni audio generativo.

## Casos de uso

- Transcripcion de archivos de audio en bzi para documentacion linguistica: el modelo permite a investigadores convertir grabaciones de campo en texto alineado, facilitando la anotacion y el archivo de corpus orales.
- Subtitulado automatico de material audiovisual en bzi: util para television, radio comunitaria o contenidos educativos dirigidos a hablantes de la lengua.
- Preservacion y revitalizacion linguistica: la transcripcion sistematica de habla permite construir diccionarios y corpus anotados que alimenten programas de ensenanza de la lengua.
- Investigacion en ASR de bajos recursos: sirve como linea base y punto de comparacion para experimentos de adaptacion de dominio, aumento de datos o transferencia entre lenguas tibeto-birmanas.
- Atencion ciudadana o servicios publicos localizados: en entornos donde se atiende a hablantes de bzi, el modelo puede transcribir consultas para su posterior traduccion o derivacion.
- Analisis de entrevistas y encuestas orales: permite procesar grandes volumenes de grabaciones cualitativas y extraer texto para analisis estadistico o cualitativo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Conjunto de evaluacion | Valor |
|---|---|---|
| Test WER | Bloom Speech bzi | 8,02 % |
| Test CER | Bloom Speech bzi | 1,59 % |

No se han publicado en la informacion disponible resultados comparativos con otros modelos sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~95 M de parametros, la inferencia en precision completa requiere aproximadamente 0,4-0,5 GB de VRAM, mas el overhead de activaciones y del decodificador CTC.
- GPU recomendadas: cualquier GPU moderna es suficiente; se puede ejecutar en GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100 o H100 sin problemas de memoria.
- Cabe holgadamente en GPU de consumo e incluso en CPU para audio de duracion moderada.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), ONNX Runtime, TorchScript. No se documenta soporte especifico para vLLM, llama.cpp ni Ollama (no aplicables a ASR).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-bloom-speech-bzi | ~95 M (wav2vec2 base) | ventana tipica ~30 s | 8,02 % (bzi) | other (gated) | Hugging Face, acceso restringido |
| wav2vec2-base-960h (Meta) | ~95 M | ~30 s | no comparable (ingles) | Apache 2.0 | Hugging Face, abierto |
| Whisper small (OpenAI) | ~244 M | 30 s | no evaluado en bzi | MIT | Hugging Face, abierto |
| MMS (Meta) | ~1 B (por lengua) | variable | no disponible en bzi | CC-BY-NC | Hugging Face |

La comparacion directa es limitada porque los modelos alternativos no publican resultados sobre el corpus Bloom Speech bzi. Whisper y MMS cubren muchas lenguas, pero su cobertura de bzi no esta documentada en la informacion disponible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es de descarga libre.
- Licencia "other": las condiciones concretas no estan detalladas en la informacion proporcionada; es imprescindible revisarlas antes de cualquier uso comercial.
- El modelo solo cubre el idioma bzi; no es multilingue ni transferible directamente a otras lenguas sin reentrenamiento.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos no representados en el corpus o habla solapada.
- El WER del 8,02 % y el CER del 1,59 % son valores declarados por el autor y no verificados de forma independiente; pueden no reproducirse en dominios distintos al de evaluacion.
- Posibles sesgos derivados de la composicion del corpus Bloom Speech (demografia de hablantes, registro, calidad de grabacion).
- No dispone de puntuacion, diarizacion de hablantes ni marcas de tiempo a nivel de palabra de forma nativa.
- El uso con comunidades indigenas exige considerar consentimiento informado y salvaguardas eticas sobre los datos de habla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-bzi
- Corpus Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI en Hugging Face: https://huggingface.co/sil-ai
- Paper de wav2vec 2.0 (Baevski et al., 2020): https://arxiv.org/abs/2006.11477
- Repositorio transformers: https://github.com/huggingface/transformers
