# Phonepadith/qwen3-asr-laos

## Resumen

qwen3-asr-laos es un modelo de reconocimiento automatico del habla (ASR) para lao (ພາສາລາວ), obtenido por ajuste fino (fine-tuning) del modelo Qwen/Qwen3-ASR-0.6B-hf. Lo publica Phonepadith (Phoummavong, P.) bajo licencia AIDCTECH, desarrollado en el contexto de AIDC Technology. El modelo resuelve un problema concreto: el lao no forma parte del conjunto de idiomas soportados por Qwen3-ASR, por lo que este trabajo es una transferencia a un idioma no soportado y no una mejora sobre una capacidad previa.

La arquitectura es encoder-decoder generativa (familia Qwen3-ASR), con 782.426.112 parametros reales segun los pesos en safetensors y un repositorio de 1,6 GB. El modelo transcribe audio de 16 kHz mono en formato WAV y genera la transcripcion token a token. Alcanza un CER del 11,47 % sobre un conjunto de test reservado de 1.583 clips.

Su relevancia es doble: por un lado, aporta un punto de partida generativo para ASR en lao, un idioma con pocos recursos; por otro, el propio autor lo presenta como un ejercicio de transparencia comparativa, ya que en el mismo banco de pruebas los modelos CTC y transducer de menor tamano obtienen mejor precision y son aproximadamente diez veces mas rapidos. Es, por tanto, un modelo util para investigacion y para quien necesite un ASR generativo en lao, no el motor recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder generativa (Qwen3-ASR), transformer |
| Parametros totales | 782.426.112 (0,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrenado con clips de hasta 30 segundos |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | lao (lo) |
| Licencia | AIDCTECH (licencia propia; modelo base Apache-2.0) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-ASR-0.6B-hf |
| Entrada de audio | 16 kHz mono, WAV |
| Libreria | transformers |
| Tamano del repositorio | 1,6 GB |
| Descargas | 108 |
| Fecha de creacion / actualizacion | 2026-11-03 / 2026-11-20 |

## Arquitectura y entrenamiento

El modelo sigue el diseno encoder-decoder generativo de Qwen3-ASR: un encoder procesa el audio y un decoder autorregresivo genera la transcripcion token a token, en lugar de emitir una salida alineada por frames como hacen los modelos CTC. Esta eleccion aporta flexibilidad (por ejemplo, el prompt de idioma dentro de la plantilla de chat) pero encarece la inferencia, ya que cada token requiere un paso de decodificacion.

El ajuste fino se realizo con la receta oficial de Qwen (`qwen3_asr_sft.py`) en formato de plantilla de chat, durante 2 epocas y 1.800 pasos de optimizador, en precision bf16 y sobre una unica NVIDIA GB10 (aarch64, sm_121). La perdida final de entrenamiento fue 0,104; la perdida de validacion bajo de 0,1302 a 0,1243 en la segunda epoca y seguia descendiendo en el ultimo paso. No se midio CER de validacion durante el entrenamiento, solo perdida. Como el lao queda fuera del conjunto de idiomas del modelo base, el prompt objetivo nombra el idioma de forma explicita en la plantilla de chat en lugar de apoyarse en un token de idioma. El corpus de entrenamiento documentado en el paper asociado es de 112,4 horas y 31.996 clips, con 1.583 clips reservados para test.

## Capacidades

- Transcripcion de voz a texto en lao para audio de 16 kHz mono.
- Generacion autorregresiva de la transcripcion (decodificacion token a token).
- Control del idioma objetivo mediante prompt explicito en la plantilla de chat.
- Manejo de clips de hasta 30 segundos; el audio mas largo debe segmentarse.
- Integracion con el ecosistema transformers mediante AutoProcessor y Qwen3ASRForConditionalGeneration.
- Inferencia en bf16 sobre GPU.
- No incluye restauracion de puntuacion mas alla de la que el modelo infiera.
- Solo transcripcion de un unico hablante; la diarizacion requiere un modelo aparte.
- No dispone de soporte de tool calling, agentes ni vision segun la informacion disponible.

## Casos de uso

- Transcripcion de entrevistas y grabaciones de campo en lao: el modelo convierte clips de hasta 30 segundos en texto, adecuado para archivos orales y trabajo de documentacion linguistica, segmentando previamente el audio.
- Punto de partida para investigacion en ASR de bajo recurso: al ser un ajuste fino generativo sobre un modelo que no soporta lao, sirve como base para experimentar con decodificacion autorregresiva y comparar con arquitecturas CTC y transducer.
- Generacion de subtitulos para contenido audiovisual en lao: tras segmentar el audio en fragmentos cortos, el modelo produce transcripciones que pueden revisarse y sincronizarse manualmente.
- Prototipado de asistentes de voz en lao: util en fase de prueba de concepto para validar la viabilidad de un pipeline ASR generativo antes de invertir en un motor de produccion mas rapido.
- Evaluacion comparativa de arquitecturas ASR: el modelo forma parte de un banco de pruebas comun (mismos 1.583 clips y mismo scorer), por lo que sirve para reproducir y auditar la comparativa publicada.
- Analisis de llamadas o reuniones internas en lao: con segmentacion previa, permite obtener borradores de transcripcion para revision humana en entornos donde no existe un motor comercial para el idioma.
- Docencia y formacion: ejemplo practico de ajuste fino de un modelo ASR con la receta oficial de Qwen y de los problemas especificos del lao (marcas combinantes, descomposicion NFKC, normalizadores que borran marcas de tono).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Todos los modelos se evaluaron sobre los mismos 1.583 clips reservados y con el mismo scorer:

| Modelo | Parametros | CER | Velocidad |
|---|---|---|---|
| omniASR CTC v2 | 325M | 7,94 % | 0,09 s/clip |
| Typhoon FastConformer-T | 114M | 8,44 % | 0,09 s/clip |
| XLSR-53 | 317M | 8,82 % | 0,08 s/clip |
| qwen3-asr-laos (este modelo) | 0,78B | 11,47 % | ~1,0 s/clip |
| Whistle | 29MB | 12,31 % | 0,30 s/clip |

El autor senala que el CER es la metrica adecuada para el lao, ya que el idioma se escribe sin espacios entre palabras y el WER mide sobre todo donde el modelo decide cortar. Este modelo es el mas grande del conjunto y el menos preciso de los cuatro de tamano completo, y aproximadamente diez veces mas lento que los modelos CTC por su decodificacion token a token.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1,6 GB de pesos mas overhead de activaciones y audio; cabe holgadamente en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: cualquier GPU moderna con soporte bf16; el autor entreno en una NVIDIA GB10. Para produccion, A100 o H100 si se necesita throughput alto; RTX 4090 o similares para uso individual.
- Cabe en GPU de consumo: si, incluidas RTX 3060/4060 con 8 GB o superiores.
- Opciones de despliegue: transformers (ruta oficial documentada); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia: aproximadamente 1 segundo por clip, unas diez veces mas lento que los modelos CTC de la misma familia.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | CER (lao) | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-asr-laos | 0,78B | 11,47 % | ~1,0 s/clip | AIDCTECH | Hugging Face |
| omniASR CTC v2 | 325M | 7,94 % | 0,09 s/clip | no disponible | no disponible |
| Typhoon FastConformer-T | 114M | 8,44 % | 0,09 s/clip | no disponible | no disponible |
| XLSR-53 | 317M | 8,82 % | 0,08 s/clip | no disponible | no disponible |
| Whistle | 29MB | 12,31 % | 0,30 s/clip | no disponible | no disponible |

Los cuatro modelos alternativos pertenecen al mismo banco de pruebas del autor; la informacion disponible no detalla sus licencias ni sus repositorios. En terminos de precision y velocidad, los modelos CTC y transducer superan a este modelo en lao; la ventaja de qwen3-asr-laos es su caracter generativo y su integracion con transformers.

## Limitaciones y advertencias

- Lentitud: aproximadamente 1 segundo por clip, unas diez veces mas lento que los modelos CTC de la familia.
- Precision inferior: es el menos preciso de los cuatro modelos de tamano completo del banco de pruebas (CER 11,47 % frente a 7,94-8,82 %).
- Alucinacion: la decodificacion generativa puede inventar texto ante silencios o ruido, algo que los modelos CTC no pueden hacer por su propia estructura.
- Duracion: entrenado con clips de hasta 30 segundos; el audio mas largo debe segmentarse.
- Puntuacion: no restaura puntuacion mas alla de la que el modelo infiera.
- Hablantes: solo transcribe un unico hablante; la diarizacion necesita un modelo separado.
- Idioma: cubre unicamente el lao; el modelo base no lo soporta de forma nativa, por lo que la transferencia es experimental.
- Licencia: AIDCTECH (licencia propia, no estandar); el modelo base es Apache-2.0 y sus condiciones de atribucion se recogen en el fichero LICENSE. Revisar antes de uso comercial.
- Validacion: no se midio CER de validacion durante el entrenamiento, solo perdida; el CER de 11,47 % corresponde al test reservado y no ha sido verificado de forma independiente.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre un corpus de 112,4 horas, puede reflejar los dominios y acentos presentes en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phonepadith/qwen3-asr-laos
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Paper (DOI): https://doi.org/10.5281/zenodo.24391428
- PDF del benchmark en el repositorio: https://huggingface.co/Phonepadith/qwen3-asr-laos/blob/main/benchmarking-lao-stt-2026.pdf
- Licencia: https://huggingface.co/Phonepadith/qwen3-asr-laos/blob/main/LICENSE
