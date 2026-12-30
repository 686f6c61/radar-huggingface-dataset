# StargateAfrica/Ukuzola-0.77B

## Resumen

Ukuzola-0.77B es un modelo de reconocimiento automático del habla (ASR) desarrollado por StargateAfrica, obtenido mediante ajuste fino (fine-tuning) de `openai/whisper-medium`. Está especializado en cuatro lenguas bantúes del sur de África: xhosa (xh), zulú (zu), ndebele del sur (nr) y swati (ss), todas ellas con recursos limitados en los sistemas ASR comerciales habituales.

El modelo parte de aproximadamente 770 millones de parámetros (de ahí su denominación "0.77B") y hereda la arquitectura encoder-decoder transformer de la familia Whisper, con capacidad de transcripción y traducción de voz a texto. Su relevancia actual reside en que cubre un hueco de cobertura lingüística: estas cuatro lenguas suman decenas de millones de hablantes y apenas disponen de modelos ASR abiertos de calidad contrastada.

El acceso al repositorio es restringido (gated): es necesario aceptar las condiciones de la licencia Stargate Africa Research & Academic Licence en Hugging Face antes de descargar los pesos. El repositorio ocupa 10,7 GB, lo que sugiere la presencia de múltiples formatos de pesos (incluyendo checkpoints del framework original y posiblemente conversiones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), derivada de openai/whisper-medium |
| Parametros totales | ~770 M (0.77B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible (el repositorio ocupa 10,7 GB, compatible con conversiones a GGUF/ONNX mediante herramientas externas) |
| Idiomas soportados | Xhosa (xh), zulú (zu), ndebele del sur (nr), swati (ss) |
| Licencia | Stargate Africa Research & Academic Licence (uso académico y de investigación) |
| Formato de pesos | No disponible (checkpoint de Hugging Face; repo de 10,7 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai/whisper-medium`, un transformer encoder-decoder de ~770 millones de parámetros diseñado para ASR. El encoder procesa espectrogramas log-Mel de ventanas de 30 segundos y el decoder genera secuencias de tokens de texto, permitiendo tareas de transcripción y traducción. Se mantiene el pipeline `automatic-speech-recognition` del framework Transformers.

Los detalles del procedimiento de ajuste fino (número de horas de audio, composición del dataset, uso de técnicas como LoRA, regularización o decodificación con restricciones) no están disponibles en la información proporcionada. Tampoco se han documentado innovaciones técnicas específicas más allá de la propia especialización lingüística. El repositorio incluye la etiqueta `base_model:finetune:openai/whisper-medium`, lo que confirma el ajuste supervisado sobre el modelo base.

## Capacidades

- Transcripción de voz a texto en xhosa, zulú, ndebele del sur y swati.
- Hereda del modelo base las capacidades generales de Whisper: segmentación temporal de audio de hasta 30 segundos por ventana y manejo de audio de larga duración mediante chunking.
- Procesamiento de audio en formato de 16 kHz, como es estándar en Whisper.
- Capacidad de identificación de idioma entre las lenguas de entrenamiento (heredada del modelo base).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio más allá del ASR estándar.
- No se ha documentado modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de entrevistas de campo y archivos orales en lenguas bantúes del sur de África: el modelo permite convertir grabaciones etnográficas, orales o periodísticas a texto en xhosa, zulú, ndebele o swati, facilitando su indexación y estudio en investigación lingüística.
- Subtitulado de contenido audiovisual local: cadenas de televisión y productoras en Sudáfrica, Eswatini y Zimbabue pueden integrar el modelo en flujos de postproducción para generar subtítulos automáticos en las lenguas locales.
- Atención ciudadana y servicios públicos: administraciones que atienden consultas telefónicas o de voz en estas lenguas pueden transcribir automáticamente las llamadas para su registro y posterior análisis.
- Investigación sociolingüística y preservación de patrimonio: el modelo puede alimentar corpus orales digitales con transcripciones preliminares que después revisen hablantes nativos.
- Educación y acceso a la información: aplicaciones de dictado o lectura asistida para estudiantes en contextos donde estas lenguas son mayoritarias pero la oferta ASR comercial es escasa.
- Pipeline de entrenamiento de ASR adicional: al partir de Whisper-medium y estar especializado en lenguas bantúes, puede servir como punto de partida para ajustes posteriores en variedades dialectales relacionadas o como generador de pseudotranscripciones en investigación.
- Monitorización de medios y análisis de opinión en radio local: agentes de análisis sociopolítico pueden transcribir emisiones radiofónicas regionales para su análisis textual posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Con ~770 M de parámetros en precisión fp16, la inferencia requiere aproximadamente 1,5–2 GB de VRAM; en fp32, ~3–3,5 GB.
- Con cuantización a int8 (mediante conversiones a GGUF con llama.cpp u ONNX), el modelo cabría en menos de 1 GB de VRAM.
- Cabe con holgura en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 (cualquier GPU con ≥4 GB de VRAM es suficiente para fp16 en streaming y para lotes pequeños).
- Para uso en CPU, es viable con whisper.cpp/llama.cpp u ONNX Runtime, con latencia mayor; para producción en servidor se recomienda vLLM no aplica (modelo encoder-decoder de ASR), pero sí frameworks como Transformers con FastAPI, WhisperX, faster-whisper (con conversión compatible), TGI para Whisper o servidores El Lobo.
- No se dispone de datos de latencia o throughput específicos para este modelo en la información proporcionada.
- El repositorio completo (10,7 GB) requiere espacio en disco suficiente; para servir solo el checkpoint fp16 basta un subconjunto.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad | Contexto ASR |
|---|---|---|---|---|---|
| Ukuzola-0.77B | ~770 M | xh, zu, nr, ss | Stargate Africa Research & Academic | Gated en HF | Ventanas 30 s |
| openai/whisper-medium | 769 M | Multilingüe (99 idiomas) | MIT | Abierta | Ventanas 30 s |
| openai/whisper-large-v3 | 1,55 B | Multilingüe (incluye algunas lenguas africanas) | MIT | Abierta | Ventanas 30 s |
| Modelos ASR bantúes comunitarios (p. ej. ajustes de Whisper o wav2vec2 para zu/xh) | Variable | Variable | Variable | Disponible parcialmente | No disponible |

Comparado con `openai/whisper-medium`, Ukuzola-0.77B comparte arquitectura y tamaño, pero concentra su entrenamiento en cuatro lenguas con cobertura pobre en Whisper estándar, a costa de perder cobertura multilingüe amplia. Frente a `whisper-large-v3`, ofrece menor tamaño (menos requisitos de VRAM) pero menor capacidad general. La licencia de tipo académico y la restricción de acceso lo hacen menos adecuado para productos comerciales directos.

## Limitaciones y advertencias

- El acceso requiere aceptar la licencia y las condiciones de uso del repositorio (gated). No está permitido automáticamente el uso comercial; la licencia Stargate Africa Research & Academic está orientada a investigación y docencia, por lo que cualquier uso comercial debe verificarse con el autor.
- Al ser un ajuste sobre Whisper-medium, puede heredar sesgos y sesgos de dominio del corpus original, además de un rendimiento inferior a whisper-large en condiciones acústicas desfavorables.
- Riesgo de alucinación típico de los modelos Whisper: en silencios, ruido o audio fuera de dominio pueden generar transcripciones plausibles pero inventadas. En producción conviene validar con VAD y tasas de confianza.
- Ventana de audio de 30 segundos: para audio largo es necesario trocear; errores en puntos de corte pueden degradar la calidad.
- Cobertura lingüística restringida a xh, zu, nr y ss: el rendimiento en otras lenguas (incluidas variedades dialectales cercanas) no está documentado y probablemente será pobre o errático.
- Sin benchmarks públicos disponibles: la evaluación real del modelo en producción corre a cargo del equipo adoptante.
- El repositorio de 10,7 GB puede incluir múltiples pesos o checkpoints; si solo se necesita inferencia, descargar únicamente los archivos necesarios.
- Vocabulario y ortografía de lenguas con poca estandarización (incluidos tonos no marcados en texto) pueden inducir inconsistencias; conviene una capa de normalización posterior.

## Enlaces

- Hugging Face: https://huggingface.co/StargateAfrica/Ukuzola-0.77B
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio de Whisper (código de referencia): https://github.com/openai/whisper
