# thangldw/wav2vec2-large-zh-pinyin-tone-ctc

## Resumen

wav2vec2-large-zh-pinyin-tone-ctc es un modelo de reconocimiento fonético del mandarín desarrollado por el usuario thangldw, construido mediante fine-tuning con CTC sobre el modelo base TencentGameMate/chinese-wav2vec2-large. Su particularidad es que no transcribe caracteres hanzi ni texto en pinyin convencional, sino que emite un token por cada inicial o final con tono (por ejemplo, `zh`, `ang1`), lo que permite saber exactamente qué sonido se ha pronunciado y con qué tono.

El modelo está pensado para la retroalimentación de pronunciación: detectar qué inicial, final o tono se ha escuchado en una emisión de habla y compararlo con lo esperado. Es el motor fonético de Kowairo, un entrenador de pronunciación gratuito para hablantes de vietnamita, y se publica también en formato ONNX cuantizado a 4 bits para su ejecución en navegador con onnxruntime-web.

Con 315,7 millones de parámetros, licencia Apache-2.0 y soporte exclusivo de mandarín, el modelo resulta relevante para desarrolladores de aplicaciones de aprendizaje de idiomas o de evaluación automática de pronunciación que necesiten una salida granular a nivel de fonema y tono, algo que los sistemas ASR tradicionales orientados a texto no ofrecen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder con cabeza CTC) |
| Parametros totales | 315.722.645 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz, frames de 20 ms) |
| Tipos de cuantizacion | 4 bits (MatMul, archivo `model_q4.onnx`) y precisión completa (safetensors) |
| Idiomas soportados | mandarín (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento

El modelo parte de TencentGameMate/chinese-wav2vec2-large, un encoder wav2vec2 preentrenado por Tencent sobre WenetSpeech, y se ha ajustado con una cabeza CTC para predecir tokens de pinyin a nivel de inicial y final con tono. La salida es una secuencia de tokens como `n i2 h ao3`, con tonos del 1 al 5 (el 5 corresponde al tono neutro) y frames de 20 ms. La entrada esperada es audio mono a 16 kHz, normalizado a media cero y varianza unitaria, con 0,2 s de silencio añadido en ambos extremos.

El entrenamiento se realizó sobre aproximadamente 300 horas de audio de los corpus THCHS-30 (OpenSLR 18), AISHELL-3 (OpenSLR 93) y AISHELL-1 (OpenSLR 33), todos bajo licencia Apache-2.0. Las etiquetas son el pinyin de los corpus con los tonos tal como se pronuncian, aplicando sandhi tonal mediante pypinyin. El código de entrenamiento está disponible en el directorio `tools/zh-train/` del repositorio Kowairo.

## Capacidades

- Reconocimiento de fonemas del mandarín a nivel de inicial y final con tono (tonos 1 a 5).
- Detección de errores de pronunciación: identifica qué inicial, final o tono se ha escuchado y permite compararlo con la referencia esperada.
- Salida CTC alineada temporalmente (frames de 20 ms), apta para retroalimentación por segmentos.
- Ejecución en navegador mediante ONNX cuantizado a 4 bits con onnxruntime-web.
- Integración con transformers (Wav2Vec2ForCTC y Wav2Vec2Processor) para inferencia y fine-tuning adicional.
- No soporta tool calling, agentes, visión, audio de entrada distinto de voz ni capacidades multilingües más allá del mandarín.

## Casos de uso

- Aplicaciones de aprendizaje de pronunciación: comparar la secuencia de iniciales, finales y tonos emitida por el modelo con la transcripción esperada de una frase para señalar al alumno qué sonido ha fallado, como hace Kowairo con hablantes de vietnamita.
- Evaluación automática de exámenes orales de mandarín: el modelo permite puntuar por separado la precisión de tonos, consonantes y vocales, algo que un ASR orientado a texto no puede desglosar.
- Entrenadores de tonos: aislar la precisión tonal (97,4 % en habla nativa según el autor) para ejercicios específicos de los cuatro tonos y el tono neutro.
- Herramientas web sin backend: al disponer de `model_q4.onnx` y `vocab.json`, se puede ejecutar la inferencia en el navegador con onnxruntime-web, útil para aplicaciones de práctica offline o con requisitos de privacidad.
- Investigación en fonética y adquisición de segundas lenguas: el modelo sirve como anotador automático de corpus de aprendices, aunque con las cautelas de precisión descritas en la sección de limitaciones.
- Sistemas de feedback en tiempo casi real: la granularidad de 20 ms por frame permite resaltar en la interfaz el instante aproximado en que se produce un error de pronunciación.
- Filtrado o control de calidad de grabaciones: detectar tomas en las que el hablante no pronuncia los tonos esperados antes de enviarlas a un pipeline de transcripción o síntesis.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre FLEURS mandarín (`cmn_hans_cn`), conjunto no usado en entrenamiento. Los umbrales se ajustaron en una mitad del split y se midieron en la otra, replicando el funcionamiento real de la aplicación.

| Medida | dev este modelo | dev modelo anterior | test este modelo | test modelo anterior |
|---|---|---|---|---|
| Tono reconocido en habla nativa | 97,4 % | 85,8 % | 96,6 % | 85,3 % |
| Nativos marcados erróneamente | 2,1 % | 10,2 % | 2,6 % | 10,0 % |
| Tono erróneo detectado (tono objetivo intercambiado) | 98,8 % | 91,4 % | 98,4 % | 90,7 % |
| Iniciales y finales nativas por debajo del umbral | 1,5 % | 4,2 % | 1,5 % | 3,7 % |

Evaluación sobre habla de aprendices con el corpus OMPAL (46 aprendices franceses, 1.749 emisiones, CC BY 4.0), comparando el veredicto de "error" del modelo con la mayoría de tres evaluadores humanos:

| Sonido | F1 este modelo | F1 modelo anterior | Falsas alarmas este modelo | Falsas alarmas anterior | Errores detectados este modelo | Errores detectados anterior |
|---|---|---|---|---|---|---|
| Tono | 47,8 % | 45,3 % | 11,1 % | 18,6 % | 55 % | 65 % |
| Consonante | 29,9 % | 26,4 % | 5,0 % | 6,9 % | 62 % | 68 % |
| Vocal | 25,1 % | 19,0 % | 5,1 % | 7,9 % | 55 % | 56 % |

El propio autor advierte de que los intervalos de confianza al 95 % de los F1 se solapan, por lo que la mejora en F1 debe considerarse pequeña, y de que un evaluador humano individual frente a los otros dos alcanza un F1 de tono del 55,6 % con un 4,4 % de falsas alarmas.

## Requisitos de hardware

- VRAM estimada: en precisión completa (safetensors, 315,7 M de parámetros) alrededor de 1,3 GB solo para pesos en fp32, más activaciones; en ONNX 4 bits el modelo ocupa una fracción del repositorio de 1,5 GB y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para fp32 (RTX 3050, RTX 4060, T4); para lotes grandes o entrenamiento adicional, A100 o H100 no son necesarias pero aceleran el proceso.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja con al menos 4 GB de VRAM; también funciona en CPU con onnxruntime.
- Opciones de despliegue: transformers (PyTorch), onnxruntime y onnxruntime-web para navegador; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thangldw/wav2vec2-large-zh-pinyin-tone-ctc | 315,7 M | audio 16 kHz, frames de 20 ms | Fonemas de mandarín (inicial, final, tono) con CTC | Apache-2.0 | Hugging Face, ONNX 4 bits |
| TencentGameMate/chinese-wav2vec2-large | no disponible | audio 16 kHz | Modelo base preentrenado de habla china | MIT | Hugging Face |
| ASR mandarín orientado a texto (p. ej. Whisper large) | no disponible en la información | audio 30 s (Whisper) | Transcripción a texto, sin salida fonética por tono | MIT (Whisper) | Hugging Face |

La diferencia clave frente a un ASR estándar es la granularidad de salida: este modelo no produce texto sino iniciales, finales y tonos, lo que permite retroalimentación de pronunciación que un transcriptor de hanzi no puede dar directamente.

## Limitaciones y advertencias

- Solo soporta mandarín; no se ha evaluado en otros idiomas ni en variedades dialectales distintas del mandarín estándar.
- En habla de aprendices, el F1 es bajo (entre 25 % y 48 % según el sonido) y el modelo no debe usarse como único juez de la pronunciación de un estudiante.
- La evaluación con aprendices se hizo únicamente con hablantes nativos de francés (corpus OMPAL); aprendices con otras lenguas maternas pueden comportarse de forma distinta.
- El modelo detecta menos errores que la versión anterior en habla de aprendices (55 % frente a 65 % en tonos), aunque con menos falsas alarmas.
- Los umbrales de decisión se calibraron sobre FLEURS; usos fuera de ese dominio pueden requerir recalibración.
- La evaluación sobre FLEURS se hizo con umbrales ajustados en una mitad del split y medidos en la otra, y los resultados están declarados como no verificados por el autor.
- Riesgo de alucinación fonética: en audio ruidoso o con hablantes no nativos puede emitir secuencias de tokens plausibles pero incorrectas.
- Restricción de licencia: el modelo se publica como Apache-2.0, pero el modelo base fue preentrenado por Tencent sobre WenetSpeech, cuyos términos, según el autor, son de uso no comercial; los pesos base publicados llevan licencia MIT. Conviene revisar esta cadena de licencias antes de un uso comercial.
- No dispone de puntuación, transcripción a caracteres ni segmentación por palabras; la salida es únicamente la secuencia de fonemas con tono.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thangldw/wav2vec2-large-zh-pinyin-tone-ctc
- Repositorio Kowairo (código de entrenamiento en `tools/zh-train/`): https://github.com/thangldw/kowairo
- Modelo base: https://huggingface.co/TencentGameMate/chinese-wav2vec2-large
- Corpus OMPAL: https://github.com/phantomhsieh/OMPAL-corpus
- AISHELL-1 (OpenSLR 33): https://www.openslr.org/33/
- AISHELL-3 (OpenSLR 93): https://www.openslr.org/93/
- THCHS-30 (OpenSLR 18): https://www.openslr.org/18/
- FLEURS (Google): https://huggingface.co/datasets/google/fleurs
