# sorika-labs/vaani-1-asr

## Resumen

Vaani-1 ASR es un modelo de reconocimiento automático del habla (ASR) publicado por Sorika Labs, un laboratorio del que no se dispone de más información en los datos proporcionados. Se trata de un ajuste fino de `openai/whisper-large-v3-turbo`, un modelo sequence-to-sequence de arquitectura transformer encoder-decoder con 808.878.080 parámetros (aproximadamente 809M), orientado específicamente a la transcripción de hindi, inglés con acento indio e inglés general. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

El problema que aborda es la degradación de precisión que sufren los modelos ASR genéricos ante variantes dialectales y acentos regionales del subcontinente indio. Según la model card, el ajuste se realizó sobre aproximadamente 165 horas de audio y, sobre 19 subconjuntos de evaluación no vistos (9.312 enunciados), mejora a `whisper-large-v3-turbo` en 16 de esos 19 subconjuntos, con los mejores valores de WER entre los tres modelos evaluados en Svarah (6,88 %) y MonsoonASR en-IN (4,67 %).

Es relevante ahora porque combina un tamaño contenido (809M parámetros, 2,2 GB de repositorio) con licencia permisiva y un enfoque explícito en inglés indio e hindi, un nicho con relativamente pocas alternativas abiertas de calidad. La longitud de contexto en tokens no está indicada en la información disponible; Whisper opera sobre ventanas de audio de 30 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 (aprox. 809M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en float16 segun la model card) |
| Idiomas soportados | en, hi (hindi e ingles, incluido ingles con acento indio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper large-v3-turbo: un transformer encoder-decoder con atención estándar, diseñado para mapear espectrogramas de audio a secuencias de tokens de texto. El ajuste fino parte de los pesos de `openai/whisper-large-v3-turbo` y se realizó sobre aproximadamente 165 horas de audio según la model card. Los conjuntos de datos citados en las etiquetas y en la model card incluyen `sorika-labs/All-in-One-Speech`, `ai4bharat/IndicVoices`, `ai4bharat/Svarah`, `VoiceArena/MonsoonASR-Open-ASR-leaderboard-en-IN`, `edinburghcstr/ami`, `openslr/librispeech_asr` y `fixie-ai/gigaspeech`, lo que sugiere una mezcla de datos en hindi, inglés indio e inglés general.

No se detalla en la información disponible la composición exacta del dataset de ajuste, el número de tokens de audio, ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones posteriores al entrenamiento supervisado. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el modelo se presenta como un ajuste fino convencional orientado a dominio y acento.

## Capacidades

- Transcripción de voz a texto en hindi e inglés, con especial énfasis en inglés con acento indio.
- Reconocimiento de habla conversacional, incluyendo audio de reuniones (evaluado en AMI) y audio financiero (evaluado en Earnings22).
- Robustez ante hablantes no vistos, según los resultados declarados en Svarah y MonsoonASR en-IN.
- Conservación de la calidad general en inglés estándar (WER de 2,02 % en LibriSpeech Clean).
- Compatible con la librería `transformers` y con el pipeline `automatic-speech-recognition`.
- Soporte de marcas de tiempo y tareas propias de Whisper (transcripción y traducción al inglés) heredadas del modelo base, aunque no se documenta explícitamente en la información disponible.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones corporativas en India: el modelo rinde con un WER de 8,57 % en AMI, lo que lo hace adecuado para generar actas automáticas de reuniones con participantes de acento indio.
- Subtitulado de contenido audiovisual en hindi e inglés indio: permite generar subtítulos para plataformas de streaming o vídeo corporativo donde los modelos genéricos fallan con acentos regionales.
- Atención al cliente telefónica: transcripción de llamadas en centros de soporte en India, donde la mezcla de hindi e inglés indio es habitual, con la ventaja de la licencia Apache 2.0 para despliegue comercial.
- Análisis de llamadas de resultados financieros: el WER de 9,40 % en Earnings22 permite transcribir earnings calls con terminología financiera en inglés.
- Accesibilidad y documentación clínica: dictado de notas en hindi para profesionales sanitarios, aprovechando el tamaño contenido del modelo para despliegue en infraestructura propia.
- Investigación lingüística y sociolingüística: análisis de corpus de habla hindi y english indio con un modelo abierto y reproducible, sin restricciones de licencia para publicar resultados.
- Pipelines de datos para entrenamiento de otros modelos: generación de transcripciones a escala sobre audio en hindi o inglés indio, con la ventaja de poder ejecutarse en GPUs de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Split | WER (%) | CER (%) |
|---|---|---|---|
| Svarah (unseen, en-IN) | test | 6,88 | 3,06 |
| MonsoonASR en-IN (hablantes no vistos) | test | 4,67 | 2,37 |
| Lahaja (hindi) | test | 23,14 | 8,44 |
| IndicVoices (hindi) | valid | 25,29 | 13,63 |
| Kathbath (hindi) | valid | 20,62 | 6,50 |
| FLEURS (hindi) | test | 24,84 | 9,72 |
| LibriSpeech Clean | test.clean | 2,02 | 0,63 |
| AMI | test | 8,57 | 4,90 |
| Earnings22 | test | 9,40 | 5,69 |

La model card indica que, sobre 19 subconjuntos no vistos (9.312 enunciados), el modelo mejora a `whisper-large-v3-turbo` en 16 de 19 y obtiene el mejor WER entre los tres modelos evaluados en Svarah y MonsoonASR en-IN. Los otros dos modelos de comparación son `whisper-large-v3-turbo` y Qwen3-0.6B, según las imágenes de benchmark referenciadas, aunque no se proporcionan sus cifras numéricas en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 1,6-2 GB solo para pesos, más memoria para activaciones y buffers de audio; en la práctica, entre 3 y 4 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits, alrededor de 0,5 GB (aunque no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 4060, RTX 4090, A100 o H100. El modelo cabe holgadamente en GPUs de consumo.
- Despliegue: compatible con `transformers`, y por extensión con servidores como TGI o vLLM si soportan la arquitectura Whisper; también puede convertirse a GGUF para `llama.cpp` u Ollama, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | WER Svarah en-IN | WER LibriSpeech Clean |
|---|---|---|---|---|---|---|
| vaani-1-asr | 809M | ventana de 30 s | en, hi | Apache 2.0 | 6,88 % | 2,02 % |
| whisper-large-v3-turbo | 809M | ventana de 30 s | multilingue (99 idiomas) | MIT | no disponible en la informacion | no disponible en la informacion |
| Qwen3-0.6B | 0,6B | no disponible | multilingue | Apache 2.0 | no disponible en la informacion | no disponible en la informacion |

La model card sitúa a vaani-1-asr por delante de `whisper-large-v3-turbo` y de Qwen3-0.6B en los benchmarks de inglés indio, pero no se aportan las cifras concretas de los competidores en el texto disponible. Como referencia de categoría, otros ASR abiertos comparables serían `whisper-large-v3` (1.550M parámetros, MIT) y `distil-whisper` (versiones destiladas de menor tamaño), aunque no se han evaluado en esta ficha.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento en hindi es notablemente peor que en inglés: WER de 23-25 % en Lahaja, IndicVoices y FLEURS, frente a 2-9 % en los conjuntos en inglés. No es adecuado para producción en hindi sin revisión humana.
- Solo soporta dos idiomas (en, hi); no es un modelo multilingüe general pese a derivar de Whisper.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido, silencios largos o habla solapada.
- Ventana de audio de 30 segundos por segmento; para audio más largo requiere fragmentación y posible pérdida de contexto entre segmentos.
- Sesgos potenciales hacia las variedades de hindi e inglés indio presentes en los datos de ajuste; otras variedades dialectales pueden degradarse.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento citados, algunos de ellos con posibles restricciones de uso.
- No se documentan cuantizaciones oficiales ni conversiones a GGUF, lo que puede requerir trabajo adicional para despliegue en `llama.cpp` u Ollama.
- El modelo tiene muy poca tracción en Hugging Face (31 descargas, 0 likes en el momento de la consulta), por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sorika-labs/vaani-1-asr
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset All-in-One-Speech: https://huggingface.co/datasets/sorika-labs/All-in-One-Speech
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Svarah: https://huggingface.co/datasets/ai4bharat/Svarah
- Leaderboard MonsoonASR en-IN: https://huggingface.co/datasets/VoiceArena/MonsoonASR-Open-ASR-leaderboard-en-IN
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset GigaSpeech: https://huggingface.co/datasets/fixie-ai/gigaspeech
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
