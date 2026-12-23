# wangzi6224/SE-DiCoW-MLX-fp16

## Resumen

SE-DiCoW-MLX-fp16 es una conversión a precisión media (float16) de SE-DiCoW, un modelo de reconocimiento automático del habla (ASR) orientado a hablante objetivo desarrollado originalmente por BUT Speech@FIT, JHU CLSP/HLTCOE y CMU LTI. Su particularidad es que transcribe únicamente al hablante indicado, incluso cuando otras personas hablan simultáneamente por encima de él, lo que lo hace útil en escenarios de solapamiento vocal (reuniones, entrevistas, grabaciones multi-hablante).

El modelo está derivado de OpenAI Whisper large-v3-turbo (fine-tuning) y cuenta con aproximadamente 1.019 millones de parámetros (1.019.013.128 según los metadatos del Hub). Esta versión concreta ha sido convertida por el usuario wangzi6224 para ejecutarse con MLX en Apple Silicon, manteniendo los nombres y formas de los tensores originales, redondeando de float32 a float16 y eliminando 10 tensores de la rama CTC del codificador.

Es relevante porque permite ejecutar localmente en hardware Apple un modelo especializado en diarización condicionada por hablante sin necesidad de infraestructura GPU dedicada, aunque el repositorio solo contiene pesos y requiere una implementación MLX propia de la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder derivado de Whisper large-v3-turbo (con rama CTC eliminada en esta conversión) |
| Parametros totales | 1.019.013.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (redondeo half-to-even desde float32); sin cuantizacion entera |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, float16) |

## Arquitectura y entrenamiento

SE-DiCoW parte de Whisper large-v3-turbo y añade mecanismos de condicionamiento por hablante objetivo que permiten transcribir una voz concreta cuando hay solapamiento vocal. La arquitectura es un transformer encoder-decoder estándar de Whisper, con la particularidad de que la rama CTC del codificador (empleada en decodificación conjunta CTC) no está incluida en esta conversión MLX: se han eliminado 10 tensores correspondientes a `additional_*layer`, `lm_head` y `subsample_conv1/2`.

El modelo original fue entrenado con datos que incluyen AMI, NOTSOFAR-1, mezclas de LibriSpeech y LibriMix, con ruido añadido de MUSAN. La versión con ruido de LibriMix contiene ruido de WHAM!, licenciado bajo CC BY-NC 4.0. Esta conversión no ha sido reentrenada ni fusionada: solo se han redondeado los pesos de float32 a float16 y se han mantenido los nombres y formas de los tensores. Los pesos de convolución conservan el layout de PyTorch, por lo que deben transponerse al cargarlos en capas MLX.

## Capacidades

- Reconocimiento automático del habla (ASR) condicionado por hablante objetivo: transcribe solo la voz seleccionada.
- Manejo de habla solapada (overlapped speech) y escenarios multi-hablante.
- Producción de palabras, marcas temporales (word times) y puntuaciones de confianza.
- Soporte exclusivo de inglés.
- No incluye soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje generativo general).
- No dispone de modo de pensamiento (thinking) ni capacidades de visión o audio más allá del ASR.
- Compatible con el ecosistema MLX en Apple Silicon.

## Casos de uso

- Transcripción de reuniones con múltiples participantes: dado un mapa de quién habla en cada momento, el modelo transcribe cada intervención por separado aunque varios hablen a la vez, gracias a su condicionamiento por hablante objetivo.
- Entrevistas y podcasts con solapamiento vocal: permite obtener la transcripción limpia de un entrevistado concreto sin contaminación de las voces superpuestas.
- Anotación de corpus de investigación en diarización y ASR multi-hablante: útil para generar transcripciones de referencia por hablante en datasets como AMI o NOTSOFAR-1.
- Sistemas de actas automáticas en entornos de sala de reuniones: combinado con un módulo de diarización previo que aporte los turnos de habla, SE-DiCoW produce texto atribuido a cada persona.
- Aplicaciones de accesibilidad en tiempo real: transcripción de la voz de un interlocutor concreto en entornos ruidosos o con varias personas hablando.
- Procesado local en Mac con Apple Silicon: al estar en formato MLX float16, puede ejecutarse en portátiles Apple sin GPU dedicada, útil para prototipado y despliegue en borde.
- Análisis forense o de grabaciones judiciales: extracción de la transcripción de un hablante específico en grabaciones con solapamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card reporta verificaciones cualitativas: en cinco grabaciones de entre uno y diecisiete minutos ejecutadas con una implementación MLX propia sobre Apple M5 Pro, las palabras, marcas temporales y confianzas fueron idénticas entre el archivo float32 oficial (convertido a float16 al cargar) y esta versión. Frente al código oficial de PyTorch en precisión completa, entre el 0% y el 1,9% de las palabras difirieron por grabación, y menos del 1% de las marcas temporales se desplazaron más de 0,1 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en float16 para los pesos (el repositorio ocupa 2,0 GB); la memoria efectiva depende de la implementación MLX y de la longitud de audio procesado.
- GPU recomendadas: hardware Apple Silicon (el autor verificó en Apple M5 Pro). No se especifican GPU NVIDIA porque el formato es MLX.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada; no aplica a GPU NVIDIA en este formato (habría que usar la versión PyTorch original).
- Opciones de despliegue: MLX (requiere implementación propia de la red, ya que el repositorio solo contiene pesos). Para PyTorch, usar el código oficial de BUT-FIT/SE-DiCoW o BUTSpeechFIT/DiCoW.
- Latencia y throughput estimados: no disponibles de forma cuantitativa; la model card solo indica que las pruebas se realizaron en Apple M5 Pro sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SE-DiCoW-MLX-fp16 (este) | 1.019.013.128 | no disponible | ASR por hablante objetivo, MLX float16 | Apache-2.0 | Hugging Face (solo pesos) |
| BUT-FIT/SE-DiCoW (original) | ~1.019 M | no disponible | ASR por hablante objetivo, PyTorch float32 | Apache-2.0 | Hugging Face + GitHub |
| OpenAI Whisper large-v3-turbo | no disponible | no disponible | ASR general multi-idioma | MIT | Hugging Face / openai |
| Whisper large-v3 | no disponible | no disponible | ASR general multi-idioma | MIT | Hugging Face / openai |

La diferencia clave frente a Whisper estándar es el condicionamiento por hablante objetivo y el manejo de solapamiento vocal; frente al SE-DiCoW original, esta versión solo cambia el formato (MLX float16) y elimina la rama CTC.

## Limitaciones y advertencias

- El repositorio contiene únicamente pesos: no hay código de inferencia MLX incluido; es necesario implementar la red o usar el código PyTorch oficial.
- Solo soporta inglés; no hay capacidades multilingües.
- Los pesos de convolución mantienen el layout de PyTorch y deben transponerse al cargarlos en MLX.
- Se han eliminado 10 tensores de la rama CTC, por lo que no es posible la decodificación conjunta CTC con esta conversión.
- La versión con ruido de LibriMix empleada en el entrenamiento original contiene ruido de WHAM! bajo CC BY-NC 4.0; aunque los pesos se publican como Apache-2.0, el autor advierte que el usuario debe evaluar si esto afecta a su caso de uso.
- Es una conversión independiente no avalada por los autores originales (BUT Speech@FIT, JHU CLSP/HLTCOE, CMU LTI).
- Riesgo de alucinación propio de los modelos Whisper en segmentos con silencio o ruido extremo.
- Sesgos heredados de los datos de entrenamiento (AMI, NOTSOFAR-1, LibriSpeech, LibriMix) en cuanto a acentos y condiciones acústicas.
- No se han publicado benchmarks cuantitativos en la información disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/wangzi6224/SE-DiCoW-MLX-fp16
- Modelo base SE-DiCoW: https://huggingface.co/BUT-FIT/SE-DiCoW
- Repositorio GitHub DiCoW: https://github.com/BUTSpeechFIT/DiCoW
- MLX (Apple): https://github.com/ml-explore/mlx
