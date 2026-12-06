# uctnlp/omniASR-CTC-300M-v2-Zulu-All-v2

## Resumen

omniASR-CTC-300M-v2-Zulu-All-v2 es un modelo de reconocimiento automático del habla (ASR) especializado en isiZulu, una de las lenguas bantúes de Sudáfrica. Lo publica el grupo uctnlp, vinculado a la Universidad de Ciudad del Cabo, y se distribuye como un ajuste fino del checkpoint multilingüe facebook/omniASR-CTC-300M, perteneciente a la familia OmniLingual ASR de Meta. El modelo parte de un checkpoint original entrenado en fairseq2 y se ha convertido a formato Hugging Face `transformers` manteniendo paridad numérica con el original (tolerancia `atol=1e-4`).

Técnicamente es un wav2vec2 con 24 capas de encoder, dimensión oculta 1024, 16 cabezas de atención y un vocabulario SentencePiece de 10 288 tokens, lo que suma aproximadamente 326 millones de parámetros. La cabeza de salida es CTC, de modo que el modelo emite logits por fotograma que se decodifican con `argmax` y el decodificador del procesador, sin necesidad de un decoder autorregresivo.

Su relevancia está en cubrir una lengua con escasa representación en ASR de código abierto con un modelo de tamaño medio (300M), desplegable en hardware modesto y con licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. El autor reporta un WER de validación de 17,75 en el paso 685 000 del ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 con cabeza CTC (`Wav2Vec2ForCTC`), 24 capas de encoder, hidden size 1024, 16 cabezas de atencion, FFN 4096 |
| Parametros totales | 325.983.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio en muestras; entrada a 16 kHz) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, cuantificable a int8/fp16 con herramientas estandar) |
| Idiomas soportados | isiZulu (`zu`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder wav2vec2 de 24 capas transformer sobre representaciones convolucionales de la forma de onda, con atención multi-cabeza de 16 cabezas y dimensión oculta 1024. La salida es una proyección lineal a un vocabulario SentencePiece de 10 288 tokens con función de pérdida CTC, lo que permite alineamiento monotónico y decodificación sin modelo de lenguaje externo. El checkpoint procede de fairseq2 (`omniASR_CTC_300M_v2`) y ha sido convertido a `transformers`, con verificación de paridad numérica frente al original.

El ajuste fino se realizó sobre "todos los datos de entrenamiento de ASR en isiZulu" disponibles en la mezcla del autor, partiendo de facebook/omniASR-CTC-300M. La model card no detalla el número de horas de audio, la composición del dataset, ni si se aplicaron técnicas de aumento de datos o regularización específicas. El mejor WER de validación reportado es 17,75 en el paso 685 000. No se documentan fases de RLHF ni DPO, algo esperable en un modelo CTC supervisado.

## Capacidades

- Reconocimiento de voz en isiZulu a partir de audio mono a 16 kHz.
- Salida CTC con vocabulario SentencePiece de 10 288 tokens; requiere decodificación con `argmax` y el procesador asociado.
- Transcripción de audio de duración variable, segmentable en ventanas para audios largos.
- No soporta tool calling ni function calling: es un modelo puramente acústico.
- No dispone de modo de razonamiento, visión ni audio generativo; solo ASR.
- Capacidad multilingüe limitada al isiZulu (el checkpoint base es multilingüe, pero este ajuste está especializado).
- Integrable en pipelines `transformers` y en servidores de inferencia compatibles con `Wav2Vec2ForCTC`.

## Casos de uso

- Subtitulado automático de contenido audiovisual en isiZulu: el modelo transcribe audio a 16 kHz y puede segmentarse en ventanas para vídeos largos, reduciendo el coste de subtitulado manual en medios sudafricanos.
- Transcripción de reuniones y actas en entornos corporativos sudafricanos: con 326M de parámetros puede ejecutarse en servidores modestos y procesar grabaciones por lotes.
- Atención al cliente por voz: integrado en un pipeline ASR + NLU, permite transcribir llamadas en isiZulu para su análisis y enrutado.
- Archivado y búsqueda de fondos de audio etnográficos o de radiodifusión: la transcripción habilita indexación y búsqueda textual sobre archivos históricos.
- Investigación lingüística y creación de corpus: útil para generar transcripciones anotadas de isiZulu en estudios fonéticos y de variación dialectal.
- Accesibilidad: generación de subtítulos en tiempo casi real para personas con discapacidad auditiva en contextos donde se habla isiZulu.
- Evaluación comparativa de ASR de bajos recursos: sirve como línea base de 300M parámetros frente a modelos multilingües mayores en benchmarks de lenguas sudafricanas.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER de validación | 17,75 | Mejor checkpoint, paso 685 000 |
| Paridad numérica vs. fairseq2 | `atol=1e-4` | Verificada sobre una muestra de audio retenida |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con otros modelos ASR en isiZulu.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB de pesos más activaciones; en fp16 alrededor de 0,7 GB.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y superiores, así como en GPUs integradas con suficiente memoria compartida para audios cortos.
- GPU recomendadas para producción: A10, L4, A100 o H100 para procesamiento por lotes de alto throughput.
- Despliegue: `transformers` con `Wav2Vec2ForCTC`, exportación a ONNX, o servidores compatibles con modelos de audio (TGI no soporta ASR de forma nativa en todas sus versiones; vLLM no está orientado a wav2vec2). Para CPU, es viable con cuantización dinámica int8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uctnlp/omniASR-CTC-300M-v2-Zulu-All-v2 | 326M | audio 16 kHz | isiZulu | Apache 2.0 | Hugging Face |
| facebook/omniASR-CTC-300M (base) | ~300M | audio 16 kHz | multilingüe | no disponible en la información | Hugging Face |
| Whisper small (referencia) | 244M | audio 16 kHz, ventanas de 30 s | multilingüe (incluye zu con cobertura limitada) | MIT | OpenAI / Hugging Face |
| wav2vec2-base-960h | 95M | audio 16 kHz | inglés | Apache 2.0 | Hugging Face |

La comparación con Whisper small es orientativa: no se dispone de cifras de WER comparables en isiZulu dentro de la información proporcionada, por lo que no se puede afirmar superioridad o inferioridad numérica.

## Limitaciones y advertencias

- Especializado exclusivamente en isiZulu; su rendimiento en otras lenguas sudafricanas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación limitado por la decodificación CTC, pero pueden aparecer errores sistemáticos en nombres propios, números y términos técnicos.
- WER de validación de 17,75 implica que aproximadamente una de cada seis palabras se transcribe incorrectamente en el conjunto de validación; en dominios distintos puede degradarse.
- No se documenta el dataset de entrenamiento ni su composición, lo que dificulta evaluar sesgos de dominio, género o acento.
- Sensible a la calidad del audio: ruido de fondo, solapamiento de hablantes o grabaciones telefónicas pueden aumentar el WER.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el dominio objetivo antes de producción.
- Requiere audio a 16 kHz; el remuestreo incorrecto degrada la transcripción.
- No incluye modelo de lenguaje para decodificación, por lo que la puntuación y el formato del texto son básicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uctnlp/omniASR-CTC-300M-v2-Zulu-All-v2
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
- Repositorio OmniLingual ASR: https://github.com/facebookresearch/omnilingual-asr
- Documentación de `Wav2Vec2ForCTC`: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Perfil del autor: https://huggingface.co/uctnlp
