# Petrouil/cohere-transcribe-2.0-nano-greek

## Resumen

Cohere Transcribe 2.0 Nano — Greek Enhanced es una adaptacion afinada del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario Petrouil. Mantiene la arquitectura original FastConformer encoder-decoder de aproximadamente 456 millones de parametros, el inventario de 14 idiomas, la seleccion automatica de idioma y la carga estandar mediante Transformers, pero incorpora un ajuste especifico para mejorar la transcripcion en griego moderno.

El modelo resuelve la necesidad de transcripcion de voz precisa en griego sin sacrificar el rendimiento multilingue del modelo base. Se distribuye en tres variantes de inferencia derivadas de los mismos pesos: el checkpoint estandar en Transformers (almacenamiento FP16, ejecucion FP32), un decodificador optimizado FastDecoder solo para CUDA y un paquete ONNX cuantizado a INT4 para CPU. La version 1.1.0 anade registros de benchmarks verificados y un toolkit opcional (`cohere_nano_asr` 1.2.0) con segmentacion VAD de audio largo, vocabulario contextual y CLI.

Es relevante porque demuestra un flujo de trabajo reproducible de ajuste fino y cuantizacion sobre un modelo ASR pequeno, con documentacion tecnica publica y resultados medidos en conjuntos griegos (STOMA, VoxForge, Common Voice 17, FLEURS) e ingleses (LibriSpeech).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder-decoder (familia Cohere ASR v2) |
| Parametros totales | 455.985.527 (~456 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentacion VAD acotada en el toolkit para audio largo) |
| Tipos de cuantizacion | FP16 (almacenamiento), FP32 (ejecucion), ONNX INT4 (cuantizacion parcial de pesos en rutas MatMul) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), ONNX (bundle INT4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura FastConformer encoder-decoder del modelo base CohereLabs/cohere-transcribe-2.0-nano, con aproximadamente 456 millones de parametros. Se trata de un modelo de reconocimiento automatico del habla que admite seleccion automatica de idioma, modos de transcripcion limpia y verbatim, y marcas de tiempo a nivel de palabra (estas ultimas requieren `torchaudio`).

El ajuste se realizo sobre el modelo base utilizando conjuntos de datos griegos y multilingues: aangelakis/STOMA, google/fleurs, mozilla-foundation/common_voice_17_0 y openslr/librispeech_asr. No se dispone de informacion detallada sobre el numero de tokens de audio, la composicion exacta del dataset de ajuste ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

Como innovacion tecnica destacable, el autor publica un repositorio de investigacion sobre cuantizacion (`cohere-nano-quantization-research`) con un preprint academico sobre auditoria de una correccion determinista W8A8 en un NPU embebido, un informe tecnico y un articulo de ingenieria. El toolkit opcional `cohere_nano_asr` 1.2.0 anade backends explicitos, transcripcion por lotes, vocabulario contextual, segmentacion VAD acotada para audio largo y diagnosticos offline. Las tres opciones distribuidas (Transformers estandar, FastDecoder y ONNX INT4) no son modelos entrenados por separado, sino representaciones y optimizaciones de inferencia sobre los mismos pesos.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas, con enfasis en griego moderno.
- Seleccion automatica de idioma sin configuracion manual.
- Modos de transcripcion limpia y verbatim.
- Marcas de tiempo a nivel de palabra (requieren `torchaudio` en la ruta estandar).
- Transcripcion por lotes mediante el toolkit `cohere_nano_asr`.
- Vocabulario contextual para sesgar el reconocimiento hacia terminos especificos.
- Segmentacion VAD acotada para procesar audio de larga duracion.
- Diagnosticos offline y CLI en el toolkit opcional.
- Inferencia en CPU (via ONNX INT4) y en GPU (via Transformers estandar o FastDecoder en CUDA).
- No dispone de capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en griego: el modelo puede convertir audio multi-hablante en texto con marcas de tiempo por palabra, lo que facilita la generacion de actas y la busqueda dentro de la grabacion.
- Subtitulado automatico de video en griego: las marcas de tiempo a nivel de palabra permiten alinear subtitulos con precision sobre contenido audiovisual en griego moderno.
- Atencion al cliente en centros de llamadas griegos: la transcripcion por lotes del toolkit y el vocabulario contextual permiten sesgar el reconocimiento hacia nombres de productos y terminologia interna.
- Archivado y busqueda de audio historico: la segmentacion VAD acotada para audio largo hace viable procesar grabaciones extensas sin dividirlas manualmente, generando indices de texto consultables.
- Investigacion linguistica y sociolinguistica: los resultados medidos en STOMA, VoxForge, Common Voice 17 y FLEURS permiten usar el modelo como linea base reproducible en estudios de variacion dialectal griega.
- Despliegue en dispositivos sin GPU: el bundle ONNX INT4 de aproximadamente 465 MiB permite ejecutar transcripcion en CPU con un coste de almacenamiento un 46,7 % menor que el checkpoint estandar.
- Evaluacion comparativa de cuantizacion: el repositorio de investigacion asociado y el preprint sobre correccion W8A8 en NPU embebido convierten al modelo en un caso de estudio para medir el impacto de la cuantizacion en ASR.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Dataset | Metrica | Valor | Detalle |
|---|---|---|---|
| STOMA Greek test | WER | 5,43 | Convencional, 1.478 enunciados; hablantes in-domain |
| VoxForge Greek test | WER | 9,99 | Convencional, 674 enunciados |
| Common Voice 17 Greek | WER | 10,77 | Convencional, 1.701 enunciados |
| FLEURS Greek | WER | 7,56 | Convencional, 650 enunciados |
| LibriSpeech test-clean | WER | 2,37 | Convencional, 2.620 enunciados |
| LibriSpeech test-other | WER | 4,41 | Convencional, 2.939 enunciados |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base CohereLabs/cohere-transcribe-2.0-nano ni frente a otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint estandar ocupa aproximadamente 873 MiB en disco (915.556.427 bytes) con almacenamiento FP16 y ejecucion FP32, por lo que la huella en memoria es del orden de 1-2 GB segun el backend.
- GPU recomendadas: no se especifican modelos concretos; FastDecoder requiere CUDA. Cualquier GPU NVIDIA con soporte CUDA deberia ser suficiente dado el tamano del modelo.
- Cabe en GPU consumer: si, dado el tamano de ~456 M de parametros; no se detallan modelos concretos.
- Opciones de despliegue: Transformers estandar (CPU o GPU), FastDecoder (solo CUDA), ONNX INT4 (CPU), toolkit `cohere_nano_asr` 1.2.0 con CLI y diagnosticos offline.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Petrouil/cohere-transcribe-2.0-nano-greek | ~456 M | no disponible | WER 5,43 en STOMA Greek; 2,37 en LibriSpeech test-clean | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano (modelo base) | ~456 M | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa detallada con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados de forma independiente.
- El bundle ONNX INT4 aplica cuantizacion de 4 bits solo en rutas MatMul cubiertas; el resto de pesos y activaciones permanecen en punto flotante, por lo que no es un modelo uniformemente 4 bits.
- El bundle ONNX INT4 tiene un coste de precision medido y carece de cabezas de alineacion, por lo que no ofrece marcas de tiempo a nivel de palabra.
- FastDecoder solo funciona en CUDA; las marcas de tiempo en esa ruta se obtienen mediante el camino estandar.
- El modelo esta especializado en ASR y no ofrece capacidades de generacion de texto, razonamiento, tool calling ni vision.
- El rendimiento en griego varia segun el dominio y el hablante: el WER pasa de 5,43 en STOMA (hablantes in-domain) a 10,77 en Common Voice 17.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de ajuste pueden tener condiciones adicionales que deben revisarse antes de produccion.
- El preprint academico asociado es publico pero no ha sido revisado por pares.
- No se dispone de informacion sobre sesgos demograficos, dialectales o de genero en el reconocimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Petrouil/cohere-transcribe-2.0-nano-greek
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de investigacion sobre cuantizacion: https://github.com/PetrouilFan/cohere-nano-quantization-research
- Preprint academico: https://github.com/PetrouilFan/cohere-nano-quantization-research/releases/download/v1.1.1/cohere_nano_preprint.pdf
- Informe tecnico: https://github.com/PetrouilFan/cohere-nano-quantization-research/blob/v1.1.1/paper/technical_report.pdf
- Articulo de ingenieria: https://github.com/PetrouilFan/cohere-nano-quantization-research/blob/v1.1.1/docs/ENGINEERING_ARTICLE.md
- CHANGELOG del modelo: https://huggingface.co/Petrouil/cohere-transcribe-2.0-nano-greek/blob/main/CHANGELOG.md
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
