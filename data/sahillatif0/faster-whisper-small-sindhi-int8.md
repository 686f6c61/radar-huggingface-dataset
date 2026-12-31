# sahillatif0/faster-whisper-small-sindhi-int8

## Resumen

Faster Whisper Small - Sindhi INT8 es una versión cuantizada a INT8 del modelo de reconocimiento automático del habla `sahillatif0/whisper-small-sindhi`, desarrollada por el usuario sahillatif0. Se trata de un modelo Whisper Small convertido al formato CTranslate2 (faster-whisper) para inferencia local rápida y con bajo consumo de memoria, orientado específicamente a la transcripción de voz en sindhi en escritura perso-arábiga (سنڌي). El repositorio ocupa 0,2 GB y el binario cuantizado se anuncia en la model card con 249,6 MB.

El modelo resuelve la transcripción de voz (speech-to-text) en un idioma de bajos recursos con relativamente poca infraestructura: al ser una versión INT8 de un modelo Whisper Small (unos 244 millones de parámetros en el Whisper Small original), puede ejecutarse en CPU y en equipos sin GPU dedicada. Es relevante para desarrolladores que quieran construir aplicaciones de ASR en sindhi con un modelo ligero, y se acompaña de variantes complementarias del mismo autor: el modelo FP16 completo, una variante Medium INT8 de 738 MB y un modelo TTS de sindhi.

La model card proporciona métricas de WER y CER sobre el conjunto de test `FLEURS sd_in` (n=980), medidas sobre el modelo padre en FP16, no sobre la versión INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) convertido a CTranslate2 para faster-whisper |
| Parametros totales | no disponible de forma explicita (corresponde a un Whisper Small, ~244M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos estandar de Whisper) |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Sindhi (sd), escritura perso-arabiga |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (formato de faster-whisper) |

## Arquitectura y entrenamiento

El modelo es una conversión a CTranslate2 de `sahillatif0/whisper-small-sindhi`, un fine-tuning de Whisper Small. Whisper es una arquitectura transformer encoder-decoder orientada a tareas de voz (transcripción, traducción y detección de idioma), que procesa entradas de audio en ventanas de 30 segundos y genera texto autoregresivamente. La conversión a CTranslate2 mediante faster-whisper y la cuantización a INT8 reducen el tamaño y la memoria necesarios para la inferencia, a costa de una posible pérdida de precisión que la model card no cuantifica.

No se proporcionan en la información disponible detalles sobre el número de tokens de audio de entrenamiento, la composición del dataset más allá de la referencia a `google/fleurs`, ni si se aplicó RLHF, DPO u otro tipo de ajuste por preferencias. Los tags confirman el uso del dataset `google/fleurs` y las métricas WER y CER.

## Capacidades

- Transcripción de voz en sindhi (escritura perso-arábiga), con la opción de forzar el idioma mediante `language="sd"`.
- Decodificación con parámetros configurables de beam search (`beam_size`), penalización de repetición (`repetition_penalty`) y prevención de n-gramas repetidos (`no_repeat_ngram_size`).
- Ejecución en CPU con `device="cpu"` y `compute_type="int8"`, además de opciones de GPU si están disponibles en faster-whisper.
- Salida por segmentos con texto transcrito (objeto `segments` iterable).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada más allá de la transcripción, modo de razonamiento ni traducción multilingüe.

## Casos de uso

- Transcripción de reuniones y entrevistas en sindhi en portátiles o servidores modestos: el modelo puede transcribir archivos de audio en CPU gracias a la cuantización INT8 y a su tamaño de 249,6 MB, sin necesitar GPU dedicada.
- Subtitulado en tiempo diferido de contenidos audiovisuales en sindhi: los segmentos generados facilitan la creación de archivos de subtítulos para vídeos o podcasts en este idioma.
- Aplicaciones de accesibilidad para hablantes de sindhi: transcripción de notas de voz o dictados a texto en dispositivos con recursos limitados, aprovechando la ejecución local y sin conexión.
- Sistema de búsqueda sobre audio archivado: transcripción por lotes de grabaciones históricas o periodísticas en sindhi para indexar el contenido textual y hacerlo consultable.
- Asistente de documentación clínica o administrativa en regiones donde se habla sindhi: dictado de notas y transformación a texto en entornos con hardware básico, siempre con revisión humana por el riesgo de errores de reconocimiento.
- Investigación en ASR para idiomas de bajos recursos: uso como base ligera y comparable para experimentos de reconocimiento de voz en sindhi, ya que la model card documenta métricas sobre FLEURS y enlaza con variantes de mayor tamaño (Medium INT8) y con el modelo FP16 original.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo padre FP16 sobre el test `FLEURS sd_in` (n=980). La model card no presenta métricas propias de esta versión INT8 ni comparativas con otros modelos.

| Metrica | Valor | Conjunto |
|---|---|---|
| WER (sindhi puro) | 19,44 % | FLEURS sd_in, n=737 |
| CER (sindhi puro) | 6,88 % | FLEURS sd_in, n=737 |
| WER (todos los clips) | 22,48 % | FLEURS sd_in, n=980, 5-beam batch |
| CER (todos los clips) | 9,12 % | FLEURS sd_in, n=980, 5-beam batch |
| WER (todos, 5-beam rapido) | 21,27 % | FLEURS sd_in, n=980 |
| Estabilidad | 1 bucle y 1 truncamiento en 980 clips | FLEURS sd_in, n=980 |

No se han publicado resultados de benchmarks de esta versión INT8 en la información disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; al ser un Whisper Small cuantizado a INT8 con 249,6 MB de pesos, la inferencia en CPU es el escenario documentado por la model card.
- GPU recomendadas: no especificadas. Con GPU, faster-whisper puede ejecutarse en tarjetas consumer, pero la información disponible no indica modelo ni memoria concretos.
- Caben en GPU consumer: no disponible; el enfoque declarado es CPU con `compute_type="int8"`.
- Opciones de despliegue: faster-whisper (CTranslate2) es el método documentado en la model card. No se mencionan Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card no publica mediciones de velocidad.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. La model card enlaza con tres modelos relacionados del mismo autor que pueden servir como alternativas dentro del mismo ecosistema:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| faster-whisper-small-sindhi-int8 | Whisper Small cuantizado INT8 (249,6 MB) | no disponible | no disponible para INT8; padre FP16: 22,48 % WER en FLEURS sd_in | Apache 2.0 | Hugging Face (sahillatif0) |
| whisper-small-sindhi (FP16) | Whisper Small | no disponible | 22,48 % WER / 9,12 % CER en FLEURS sd_in (n=980) | Apache 2.0 | Hugging Face (sahillatif0) |
| faster-whisper-medium-sindhi-int8 | Whisper Medium cuantizado INT8 (738 MB) | no disponible | no disponible | no disponible | Hugging Face (sahillatif0) |
| sindhi-tts | no disponible | no disponible | no disponible | no disponible | Hugging Face (sahillatif0) |

## Limitaciones y advertencias

- Las métricas publicadas corresponden al modelo padre FP16, no a esta versión cuantizada INT8; la degradación de precisión introducida por la cuantización no se documenta.
- El WER del modelo padre en todos los clips es del 22,48 %, lo que implica un riesgo relevante de errores en transcripciones reales, especialmente en dominios distintos al de FLEURS.
- Riesgo de bucles de repetición y truncamientos: la model card reporta 1 bucle y 1 truncamiento en 980 clips, y recomienda usar `no_repeat_ngram_size` y `repetition_penalty`; sin esos parámetros el riesgo de texto repetido aumenta.
- El idioma soportado es únicamente sindhi en escritura perso-arábiga; no se documentan capacidades multilingües ni de traducción.
- La alineación de timestamps y la transcripción de audio largo más allá de la ventana estándar de Whisper no se documentan.
- No se documentan sesgos específicos, aunque la dependencia del dataset FLEURS limita la cobertura a la variedad de habla y dominios presentes en ese corpus.
- No se proporcionan resultados de evaluaciones de robustez frente a ruido, acentos o canales telefónicos.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar las obligaciones de atribución de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahillatif0/faster-whisper-small-sindhi-int8
- Modelo padre FP16: https://huggingface.co/sahillatif0/whisper-small-sindhi
- Variante Medium INT8 (738 MB): https://huggingface.co/sahillatif0/faster-whisper-medium-sindhi-int8
- Modelo TTS de sindhi: https://huggingface.co/sahillatif0/sindhi-tts
- Repositorio GitHub: https://github.com/Sahillatif0/sindhi-asr
- Dataset referenciado: google/fleurs
