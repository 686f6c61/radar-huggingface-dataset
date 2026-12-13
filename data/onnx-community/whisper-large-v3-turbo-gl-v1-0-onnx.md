# onnx-community/whisper-large-v3-turbo-gl-v1.0-ONNX

## Resumen

whisper-large-v3-turbo-gl-v1.0-ONNX es la conversión al formato ONNX del modelo proxectonos/whisper-large-v3-turbo-gl-v1.0, un ajuste fino de OpenAI Whisper Large-v3-Turbo para reconocimiento automático de voz (ASR) en gallego. Lo desarrolla Proxecto Nós, un proyecto de la Universidade de Santiago de Compostela financiado en el marco del proyecto ALIA (Ministerio para la Transformación Digital y de la Función Pública, NextGenerationEU), con desarrollo técnico de Balidea. La conversión ONNX la realiza la comunidad onnx-community mediante un Space automático de Hugging Face.

El modelo resuelve un problema concreto: Whisper Large-v3-Turbo, pese a su cobertura multilingüe, presenta un rendimiento limitado en gallego, un idioma de recursos medios. Tras el ajuste fino sobre más de 171.000 enunciados en gallego, el modelo alcanza un WER combinado del 9,62 % (7,95 % con normalización de texto) en el conjunto de test, con resultados especialmente buenos en dominios in-domain como FalAI (0,97 % de WER).

La versión ONNX está pensada para su ejecución en el navegador y en entornos JavaScript/Node mediante Transformers.js, lo que facilita el despliegue de transcripción en gallego sin infraestructura de GPU dedicada. La arquitectura subyacente es el encoder-decoder transformer de Whisper Large-v3-Turbo (aproximadamente 809 millones de parámetros), con una ventana de contexto de audio de 30 segundos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large-v3-Turbo) |
| Parámetros totales | no disponible (el modelo base Whisper Large-v3-Turbo tiene ~809 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (arquitectura Whisper) |
| Tipos de cuantización | no disponible (el repo contiene pesos ONNX; se desconoce el detalle de variantes) |
| Idiomas soportados | gallego (gl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamaño del repo | 14,0 GB |
| Pipeline | automatic-speech-recognition |
| Librería | transformers.js |
| Modelo base | proxectonos/whisper-large-v3-turbo-gl-v1.0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de OpenAI Whisper Large-v3-Turbo: un transformer encoder-decoder con atención multitarea que procesa espectrogramas Mel de 80 canales y genera transcripciones de forma autorregresiva. La versión Turbo reduce el número de capas del decoder respecto a Large-v3, lo que rebaja el coste de inferencia manteniendo una calidad cercana. Esta variante ONNX conserva esa arquitectura y solo cambia el formato de serialización de los pesos para su uso con Transformers.js.

El ajuste fino se realizó sobre un corpus combinado en gallego que incluye Common Voice v23 (gallego), OpenSLR Speech Translation GL-EN, FLEURS GL-EN, FalAI (20 % del split validado) y Transcrispeech (gallego). Todos los audios se normalizaron a 16 kHz en formato homogéneo (audio, texto). El conjunto de entrenamiento consta de 171.619 enunciados, con 22.209 de validación y 21.542 de test. El entrenamiento usó Seq2SeqTrainer de Transformers, batch efectivo de 16, learning rate de 1e-5, 800 pasos de warmup, hasta 53.630 pasos, precisión FP16 y selección del mejor checkpoint por WER de validación. No se documenta uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en gallego con calidad ajustada al idioma.
- Procesamiento de audio de hasta 30 segundos por ventana (con la posibilidad de encadenar ventanas para audios más largos).
- Ejecución en navegador y en Node.js mediante Transformers.js y pesos ONNX.
- Reconocimiento de habla leída, semiespontánea y en condiciones acústicas variadas, según los corpus de entrenamiento.
- No soporta traducción de voz ni uso multilingüe general: está especializado en gallego.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripción de reuniones y actas en gallego: el modelo puede procesar audio segmentado en ventanas de 30 segundos y generar transcripciones con un WER combinado por debajo del 10 %, adecuado para documentación interna y revisión posterior.
- Subtitulado de vídeo en gallego: integrado en un pipeline que trocea el audio y alinea los segmentos, permite generar subtítulos en aplicaciones web sin backend de GPU, gracias al formato ONNX y Transformers.js.
- Atención al cliente en gallego: transcripción de llamadas o mensajes de voz para su análisis o enrutamiento, con especial buen rendimiento en dominios in-domain (FalAI, 0,97 % de WER).
- Herramientas de accesibilidad: dictado y transcripción en tiempo real en el navegador para usuarios gallegohablantes, sin enviar audio a servidores externos.
- Investigación lingüística y corpus orales: generación de transcripciones para anotación de corpus en gallego, con CER del 2,96 % en el test combinado.
- Digitalización de archivos sonoros: transcripción de entrevistas, conferencias o material audiovisual en gallego para su indexación y búsqueda textual.
- Aplicaciones educativas: transcripción de clases o materiales didácticos en gallego para generar apuntes y subtítulos.

## Benchmarks y rendimiento

Resultados de WER y CER publicados por el autor en el conjunto de test (modelo ajustado, sin normalización de texto):

| Corpus | N | WER | CER |
|---|---|---|---|
| FalAI | 4776 | 0,0097 | 0,0034 |
| CommonVoice | 14563 | 0,0688 | 0,0153 |
| OpenSLR | 282 | 0,0808 | 0,0378 |
| FLEURS | 212 | 0,1980 | 0,0730 |
| Transcrispeech | 1710 | 0,2097 | 0,0770 |
| TOTAL (combinado) | 21543 | 0,0962 | 0,0296 |

Con normalización de texto (puntuación, mayúsculas, espaciado):

| Corpus | N | WER | CER |
|---|---|---|---|
| FalAI | 4776 | 0,0093 | 0,0033 |
| OpenSLR | 282 | 0,0648 | 0,0341 |
| FLEURS | 212 | 0,1709 | 0,0661 |
| Transcrispeech | 1710 | 0,1836 | 0,0697 |
| TOTAL (combinado) | 21543 | 0,0795 | 0,0256 |

No se proporcionan resultados comparativos frente al modelo base Whisper Large-v3-Turbo ni frente a otros modelos ASR en gallego.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ONNX ocupa 14,0 GB, lo que sugiere que la inferencia en FP32 puede requerir del orden de 3-4 GB de memoria, y menos en cuantizaciones ONNX.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está orientado a ejecución en navegador (WebGPU/WASM) y CPU mediante Transformers.js.
- Compatibilidad con GPU de consumo: previsiblemente sí en cuantizaciones ligeras, pero no se documenta.
- Opciones de despliegue: Transformers.js (navegador y Node.js), y en general cualquier runtime compatible con ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia de categoría, el modelo base OpenAI Whisper Large-v3-Turbo (~809 M de parámetros, licencia MIT, multilingüe) y variantes ajustadas al gallego de otros proyectos podrían ser alternativas, pero no se dispone de datos de rendimiento comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| whisper-large-v3-turbo-gl-v1.0-ONNX | no disponible (~809 M base) | 30 s audio | Apache 2.0 | ASR gallego, ONNX |
| OpenAI Whisper Large-v3-Turbo | ~809 M | 30 s audio | MIT | ASR multilingüe |
| Alternativas ajustadas al gallego | no disponible | no disponible | no disponible | ASR gallego |

## Limitaciones y advertencias

- Especializado exclusivamente en gallego; no está pensado para uso multilingüe ni traducción de voz.
- El rendimiento decae en habla muy espontánea o audio con ruido elevado (WER del 18-21 % en FLEURS y Transcrispeech).
- Como todos los modelos Whisper, puede alucinar en segmentos con baja señal o silencios.
- La ventana de audio es de 30 segundos; audios más largos requieren segmentación y pueden introducir errores en las fronteras.
- No se documentan sesgos específicos, pero al entrenarse con corpus públicos puede heredar sesgos de acento y dialecto.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los corpus de entrenamiento subyacentes.
- La conversión ONNX es automática; no se garantiza paridad exacta con el modelo original en PyTorch.
- No se dispone de información sobre cuantizaciones específicas ni sobre latencia en producción.

## Enlaces

- Hugging Face (ONNX): https://huggingface.co/onnx-community/whisper-large-v3-turbo-gl-v1.0-ONNX
- Modelo base en PyTorch: https://huggingface.co/proxectonos/whisper-large-v3-turbo-gl-v1.0
- Space de conversión a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
- Documentación de Transformers.js (pipeline ASR): https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.AutomaticSpeechRecognitionPipeline
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto del proyecto: proxecto.nos@usc.gal
