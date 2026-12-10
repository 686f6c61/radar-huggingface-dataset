# sil-ai/wav2vec2-bloom-speech-mya

## Resumen

wav2vec2-bloom-speech-mya es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI (Summer Institute of Linguistics) como parte del proyecto Bloom Speech, una iniciativa orientada a crear tecnologia de voz para lenguas de bajos recursos. El modelo esta especializado en birmano (mya), una lengua de la familia sino-tibetana hablada principalmente en Myanmar por unos 33 millones de personas. Se distribuye como un checkpoint fine-tuneado de wav2vec2, la arquitectura autocontenida de representaciones de voz preentrenadas de Meta AI.

El modelo resuelve el problema de la transcripcion automatica en una lengua con escasez de corpus etiquetados y con una tradicion de investigacion en ASR muy limitada en comparacion con lenguas mayoritarias como el ingles o el castellano. Al estar entrenado sobre el dataset Bloom Speech, forma parte de un esfuerzo coordinado por cubrir decenas de lenguas africanas y asiaticas con modelos acusticos reutilizables.

Es relevante ahora porque el ecosistema de ASR multilingue sigue dominado por modelos entrenados con miles de horas por lengua, mientras que las lenguas de bajos recursos dependen de aproximaciones como el fine-tuning de wav2vec2 con pocas horas. Este checkpoint es un ejemplo representativo de esa estrategia y su licencia restringida refleja las cautelas habituales cuando los datos de voz provienen de comunidades con acuerdos especificos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer, preentrenamiento autocontenido) |
| Parametros totales | no disponible (checkpoint base wav2vec2, tamanos tipicos entre 90M y 300M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de wav2vec2, del orden de decenas de segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | birmano (mya, my) |
| Licencia | other (acceso restringido, requiere aceptar condiciones en Hugging Face) |
| Formato de pesos | PyTorch (transformers), repo de 3.8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2: una pila de capas convolucionales que extraen representaciones latentes del audio crudo y un encoder transformer que modela dependencias temporales. El preentrenamiento original de wav2vec2 se realiza de forma autocontenida sobre audio sin transcripcion, y el fine-tuning posterior anade una cabeza de clasificacion CTC para producir secuencias de caracteres o subpalabras. En este checkpoint, el fine-tuning se ha realizado sobre el subconjunto birmano del dataset Bloom Speech, con la cabeza CTC adaptada al vocabulario de la lengua.

No se dispone de informacion detallada sobre el numero de horas de audio, la composicion exacta del corpus ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. La model card indica que el modelo fue generado con la libreria `transformers` mediante `Trainer` y que se registran metricas de entrenamiento con TensorBoard, pero no se documentan hiperparametros, semillas ni particiones del corpus mas alla de la evaluacion sobre el split de test de Bloom Speech mya.

## Capacidades

- Transcripcion de voz a texto en birmano a partir de audio en formato compatible con `transformers` (16 kHz, mono).
- Reconocimiento de habla continua, no solo palabras aisladas, gracias a la cabeza CTC sobre el encoder.
- Funcionamiento como modelo acustico base para pipelines de ASR con un modelo de lenguaje externo.
- Uso como extractor de caracteristicas acusticas para tareas posteriores (diarizacion, deteccion de palabras clave).
- No soporta tool calling ni function calling: es un modelo puramente acustico, sin interfaz de instrucciones.
- No dispone de modo de razonamiento, vision ni audio generativo.
- Capacidad multilingue limitada al birmano; no se documenta transferencia a otras lenguas.

## Casos de uso

- Transcripcion de reuniones y notas de voz en birmano: el modelo convierte grabaciones de audio en texto plano, util para actas o subtitulado interno en organizaciones que operan en Myanmar.
- Subtitulado automatico de contenido audiovisual: se puede integrar en un pipeline que segmenta el audio en ventanas y aplica el modelo para generar subtitulos en birmano.
- Digitalizacion de archivos orales: entrevistas, historias orales o grabaciones de campo en birmano pueden transcribirse para su indexacion y busqueda textual.
- Asistencia a la transcripcion medica o legal: como borrador inicial que un humano revisa, reduciendo el tiempo de tecleo en entornos donde el birmano es la lengua de trabajo.
- Investigacion linguistica: generacion de transcripciones preliminares para analisis fonetico o lexico, con revision manual posterior dada la tasa de error.
- Educacion y aprendizaje de lenguas: transcripcion de material didactico en birmano para crear ejercicios o glosarios a partir de audio.
- Integracion en asistentes de voz locales: como modulo de reconocimiento en aplicaciones de voz para hablantes de birmano, combinado con un modulo de sintesis o de dialogo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor | Dataset |
|---|---|---|
| Test WER | 87,36 | Bloom Speech mya |
| Test CER | 10,82 | Bloom Speech mya |

El WER del 87,36 % indica que la transcripcion a nivel de palabra es muy poco fiable en este checkpoint, mientras que el CER del 10,82 % sugiere que a nivel de caracter la salida conserva cierta proximidad al texto de referencia. Esta discrepancia es habitual en lenguas con escritura sin separacion clara de palabras o con tokenizacion agresiva, y debe interpretarse con cautela: un CER bajo no garantiza transcripciones utilizables sin revision.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 3,8 GB en el repositorio, por lo que la inferencia en FP32 requiere del orden de 4-6 GB de VRAM; en FP16 se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia comoda. Para procesamiento por lotes de audio largo, se recomienda una RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (GTX 1660 Ti, RTX 2060 y superiores).
- Opciones de despliegue: `transformers` con `Wav2Vec2ForCTC`, `pipeline("automatic-speech-recognition")`, servidores de inferencia compatibles con `transformers` (TGI no soporta wav2vec2 de forma nativa), y exportacion a ONNX para despliegue en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sil-ai/wav2vec2-bloom-speech-mya | wav2vec2 + CTC | no disponible | no disponible | other (gated) | Hugging Face, acceso restringido |
| facebook/wav2vec2-large-xlsr-53 | wav2vec2 + CTC | ~317M | no disponible | Apache 2.0 | Hugging Face, abierto |
| openai/whisper-small | Transformer encoder-decoder | ~244M | 30 s de audio | MIT | Hugging Face, abierto |
| sil-ai/wav2vec2-bloom-speech-* (otras lenguas) | wav2vec2 + CTC | no disponible | no disponible | other (gated) | Hugging Face, acceso restringido |

La comparacion con Whisper es la mas relevante en terminos de uso practico: Whisper cubre birmano entre sus lenguas soportadas y suele ofrecer un WER sustancialmente menor en condiciones limpias, aunque su licencia y su tamano son distintos. El checkpoint de SIL AI se justifica por su especializacion y por formar parte de un ecosistema coordinado de lenguas de bajos recursos, no por superar a los modelos generalistas en rendimiento bruto.

## Limitaciones y advertencias

- El WER del 87,36 % en el split de test indica un rendimiento bajo para uso directo en produccion sin revision humana.
- El modelo solo cubre birmano; no se documenta soporte para otras lenguas ni para code-switching.
- Acceso restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar su uso en pipelines automatizados.
- La licencia "other" no especifica en la informacion disponible los terminos exactos de uso comercial; debe revisarse el acuerdo asociado al acceso.
- Riesgo de alucinacion y de sustituciones foneticas en audio con ruido, acentos no representados en el corpus o habla espontanea.
- No se documentan sesgos demograficos ni la composicion de hablantes del corpus Bloom Speech mya, lo que impide evaluar su robustez por genero, edad o region.
- El checkpoint se creo en 2022 y no consta una actualizacion de pesos posterior; la fecha de actualizacion del repositorio (2026) puede corresponder a cambios en metadatos, no al modelo.
- No se recomienda su uso en aplicaciones de accesibilidad o medicas sin una evaluacion previa sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-mya
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI en Hugging Face: https://huggingface.co/sil-ai
- Paper de wav2vec 2.0 (Baevski et al., 2020): https://arxiv.org/abs/2006.11477
- Repositorio transformers: https://github.com/huggingface/transformers
