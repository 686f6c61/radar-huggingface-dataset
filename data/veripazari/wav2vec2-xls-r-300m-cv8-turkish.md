# veripazari/wav2vec2-xls-r-300m-cv8-turkish

## Resumen

`veripazari/wav2vec2-xls-r-300m-cv8-turkish` es un modelo de reconocimiento automático del habla (ASR) para turco, consistente en un ajuste fino de `facebook/wav2vec2-xls-r-300m` sobre el corpus Common Voice 8.0 en turco. El modelo original fue desarrollado por el usuario `mpoyraz` y esta ficha corresponde a una réplica archivada por VeriPazarı en Hugging Face, con la documentación traducida al turco y los metadatos y la licencia originales preservados.

La arquitectura es un transformer wav2vec2 de aproximadamente 300 millones de parámetros que opera directamente sobre audio PCM de 16 kHz y produce transcripciones de texto. Su relevancia radica en que ofrece una línea base abierta y ligera para ASR en turco, un idioma con menos recursos que el inglés, con resultados publicados de WER del 10,61 % en el conjunto de test de Common Voice 8 TR y del 36,46 % en los datos de desarrollo del evento Robust Speech.

El repositorio ocupa 1,8 GB e incluye pesos en formato PyTorch, etiquetas de pipeline `automatic-speech-recognition` y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio), basado en `facebook/wav2vec2-xls-r-300m` |
| Parametros totales | ~300 millones (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; el script de evaluación usa `chunk_length_s 5.0` y `stride_length_s 1.0`) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en fp32; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xls-r-300m`, un encoder wav2vec2 preentrenado de forma autosupervisada sobre audio multilingüe (XLS-R). Sobre esa base se realizó un ajuste fino supervisado para transcripción en turco usando Common Voice 8.0 TR, empleando todos los conjuntos `validated` excepto el de `test`. El preprocesado y la carga de datos se apoyan en el repositorio `mpoyraz/wav2vec2-turkish`.

Los hiperparámetros documentados son: `learning_rate 2.5e-4`, `num_train_epochs 20`, `warmup_steps 500`, `freeze_feature_extractor`, `mask_time_prob 0.1`, `mask_feature_prob 0.1`, `feat_proj_dropout 0.05`, `attention_dropout 0.05`, `final_dropout 0.1`, `activation_dropout 0.05`, `per_device_train_batch_size 8`, `per_device_eval_batch_size 8` y `gradient_accumulation_steps 8`. El entrenamiento se realizó con Transformers 4.17.0.dev0, PyTorch 1.10.1, Datasets 1.17.0 y Tokenizers 0.10.3.

Además, se entrenó un modelo de lenguaje n-grama con KenLM sobre artículos de Wikipedia en turco (repositorio `mpoyraz/ngram-lm-wiki`), pensado para decodificación con haz de búsqueda y mejora del WER. La evaluación requiere el paquete `unicode_tr` para el procesamiento de texto turco.

## Capacidades

- Reconocimiento automático del habla en turco a partir de audio de 16 kHz.
- Transcripción de audio de duración variable mediante segmentación con solapamiento (`chunk_length_s` y `stride_length_s`).
- Decodificación con modelo de lenguaje n-grama (KenLM) opcional para reducir errores.
- Integración con el pipeline `automatic-speech-recognition` de Hugging Face Transformers.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni modo de pensamiento.
- Soporte multilingüe limitado al turco; no se documentan otros idiomas.

## Casos de uso

- Transcripción de reuniones y llamadas en turco: el modelo puede procesar audio segmentado en bloques de 5 segundos con solapamiento de 1 segundo, adecuado para generar actas o resúmenes posteriores en un pipeline de ASR.
- Subtitulado automático de vídeo en turco: integrado en un pipeline de Transformers, permite generar pistas de subtítulos a partir de la pista de audio de contenido grabado.
- Atención al cliente con voz en turco: como componente ASR de un sistema de IVR o call center, transcribe la intervención del usuario para alimentar un motor de intenciones o un chatbot.
- Indexación y búsqueda de archivos de audio: permite convertir grabaciones históricas o podcasts en turco a texto para su búsqueda semántica o por palabras clave.
- Evaluación comparativa de ASR en turco: al estar publicado en el leaderboard de Hugging Face para ASR, sirve como línea base reproducible frente a otros modelos turcos.
- Prototipado de asistentes de voz en turco: por su tamaño de 300 millones de parámetros, es viable en GPU de consumo para pruebas de concepto y desarrollo local.
- Generación de datasets etiquetados: puede usarse para pretranscribir audio turco y acelerar la anotación humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | WER | CER |
|---|---|---|
| Common Voice 8 TR (test) | 10,61 | 2,67 |
| Robust Speech Event - Dev Data (tr) | 36,46 | 12,38 |
| Robust Speech Event - Test Data (tr) | 40,91 | no disponible |

El WER del 10,61 % en Common Voice 8 TR test es el dato principal de referencia; el rendimiento cae notablemente en los datos del evento Robust Speech, lo que indica menor robustez ante condiciones acústicas más difíciles o dominios distintos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2-2 GB para los pesos de 300 millones de parámetros, más el overhead de activaciones y audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 o incluso en CPU para uso puntual.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Transformers, servidores de inferencia compatibles con Transformers (por ejemplo, TGI o endpoints de Hugging Face). No se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER CV8 TR (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `veripazari/wav2vec2-xls-r-300m-cv8-turkish` | ~300 M | audio variable | 10,61 | Apache 2.0 | Hugging Face |
| `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish` (original) | ~300 M | audio variable | 10,61 | Apache 2.0 | Hugging Face |
| `facebook/wav2vec2-xls-r-300m` (base sin ajuste) | ~300 M | audio variable | no disponible | Apache 2.0 | Hugging Face |

La réplica de VeriPazarı es funcionalmente idéntica al modelo original de `mpoyraz`; la diferencia es de mantenimiento y documentación, no de pesos ni resultados. El modelo base de Facebook no está ajustado al turco y no ofrece transcripciones directas sin un ajuste adicional.

## Limitaciones y advertencias

- Solo soporta turco; no se ha validado para otros idiomas.
- El WER empeora de forma significativa fuera de Common Voice (36,46 % en Robust Speech dev, 40,91 % en test), por lo que no es fiable en dominios ruidosos o con acentos no representados en el corpus de entrenamiento.
- Riesgo de errores en nombres propios, siglas y terminología técnica poco frecuente en Common Voice.
- El modelo de lenguaje n-grama (KenLM) mejora el WER pero puede introducir sesgos hacia el vocabulario de Wikipedia en turco.
- La model card indica que los resultados no están verificados (`verified: false`).
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se distribuye sin garantías y no se documentan evaluaciones de sesgo ni de robustez en producción.
- Al ser una réplica archivada por un tercero, conviene verificar la integridad de los pesos frente al repositorio original `mpoyraz/wav2vec2-xls-r-300m-cv8-turkish`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/wav2vec2-xls-r-300m-cv8-turkish
- Modelo original: https://huggingface.co/mpoyraz/wav2vec2-xls-r-300m-cv8-turkish
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset Common Voice 8.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_8_0
- Repositorio de entrenamiento: https://github.com/mpoyraz/wav2vec2-turkish
- Repositorio del modelo de lenguaje n-grama: https://github.com/mpoyraz/ngram-lm-wiki
- Paquete `unicode_tr`: https://pypi.org/project/unicode_tr/
- Plataforma VeriPazarı: https://veripazari.com.tr
