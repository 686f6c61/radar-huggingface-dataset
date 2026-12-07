# oluwagbotty/w2vbert-ky-ft

## Resumen

w2vbert-ky-ft es un modelo de reconocimiento automático del habla (ASR) para kinyarwanda, desarrollado por el usuario oluwagbotty a partir del modelo badrex/w2v-bert-2.0-kinyarwanda-asr. Se trata de un ajuste fino de una sola época sobre el conjunto de datos CDLI Rwandan Kinyarwanda non-standard speech v1.0, compuesto principalmente por hablantes jóvenes adultos con tartamudeo. El modelo emplea una arquitectura w2v-BERT 2.0 con cabeza CTC y cuenta con aproximadamente 580 millones de parámetros.

La relevancia de este modelo radica en su enfoque sobre habla no estándar, un ámbito poco cubierto por los sistemas ASR comerciales. Al ser un modelo CTC, no puede entrar en bucles de repetición durante la decodificación, lo que lo hace robusto para transcripciones de audio con disfluencias. El autor indica explícitamente que esta es una versión temprana de una época y recomienda usar la variante de tres épocas (oluwagbotty/w2vbert-ky-ft-3ep) para producción.

El modelo escribe kinyarwanda en minúsculas, con espacios y apóstrofos, sin puntuación. Está publicado bajo licencia CC-BY-4.0 y su uso está sujeto a las condiciones del dataset CDLI, que prohíben la reidentificación de hablantes y cualquier aplicación clínica o de vigilancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 con cabeza CTC (Wav2Vec2BertForCTC) |
| Parametros totales | 580.525.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; las grabaciones del dataset llegan a unos 25 segundos por límite de la app) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kinyarwanda (rw) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de badrex/w2v-bert-2.0-kinyarwanda-asr, un w2v-BERT 2.0 con cabeza CTC de unos 600 millones de parámetros entrenado con aproximadamente 1.000 horas de kinyarwanda. Sobre esa base se realizó un ajuste fino supervisado con CTC sobre el split de entrenamiento del dataset CDLI (11.536 grabaciones de 46 hablantes, 47,7 horas). El split de desarrollo (6 hablantes) se usó únicamente para seleccionar el checkpoint y el de test (9 hablantes) se evaluó una sola vez tras el entrenamiento.

El entrenamiento empleó AdamW con tasa de aprendizaje 2e-5, schedule lineal con 10% de warm-up, batch efectivo de 16 (2 por GPU, 2 GPUs, 4 pasos de acumulación), precisión mixta y una época completa (721 pasos). Los objetivos se normalizaron a minúsculas y al conjunto de caracteres del modelo, conservando las repeticiones propias del tartamudeo. La elección de una cabeza CTC evita los bucles de repetición típicos de los modelos autorregresivos en audio disfluente.

## Capacidades

- Transcripción de voz a texto en kinyarwanda para habla no estándar, incluyendo tartamudeo y otras diferencias del habla.
- Salida en minúsculas con espacios y apóstrofos, sin puntuación ni mayúsculas.
- Transcripción verbatim: reproduce repeticiones tal como se pronunciaron (por ejemplo, "mu mu mu mwaka").
- Robusto frente a bucles de repetición gracias a la decodificación CTC.
- Procesa audio mono a 16 kHz.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo.
- Capacidad multilingüe limitada al kinyarwanda.

## Casos de uso

- Transcripción de entrevistas y testimonios con hablantes que tartamudean: el modelo conserva las repeticiones verbatim, lo que resulta útil para investigación lingüística y logopédica descriptiva (sin fines diagnósticos).
- Subtitulado y documentación de audio en kinyarwanda para proyectos de preservación lingüística, aprovechando que el modelo parte de una base entrenada con unas 1.000 horas de kinyarwanda.
- Generación de transcripciones preliminares en flujos de trabajo asistidos por humanos: el texto se muestra al hablante para su revisión antes de cualquier uso, tal como recomienda el autor.
- Investigación sobre ASR para habla no estándar: sirve como línea base reproducible (WER 42,8% en test) para comparar futuros ajustes finos.
- Prototipado de aplicaciones de accesibilidad para hablantes con disfluencias en Ruanda, siempre con revisión humana y sin decisiones automatizadas.
- Análisis de corpus de habla espontánea grabada en interiores con bajo ruido, el dominio para el que se recogieron los datos.
- Evaluación comparativa de modelos CTC frente a modelos autorregresivos en condiciones de audio disfluente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test del dataset CDLI (1.169 grabaciones de 9 hablantes, decodificación greedy, normalizador de texto básico de Whisper):

| Metrica | Antes del ajuste fino | Tras 1 época (checkpoint elegido) |
|---|---|---|
| WER | 49,7% | 42,8% |
| CER | 15,2% | 12,8% |
| WER por enunciado | no disponible | 44,6% |

Datos adicionales aportados por el autor: una segunda ejecución de una época con los mismos ajustes dio WER 42,3% y CER 12,5%. En el split de validación (6 hablantes), el WER fue 44,05% en el checkpoint elegido (paso 500, época 0,69) y 45,3% al final de la época completa. El model-index oficial no contiene resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 580 millones de parámetros, en fp32 ocuparía aproximadamente 2,3 GB de pesos, y en fp16 alrededor de 1,2 GB, más memoria para activaciones y audio.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100 y H100 para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en fp16.
- Opciones de despliegue: transformers (Wav2Vec2BertForCTC y AutoProcessor), con posibilidad de exportación a otros runtimes; el autor solo documenta el uso con transformers.
- Latencia y throughput: no disponibles.
- El autor entrenó con 2 GPUs y batch de 2 por GPU, lo que sugiere que el ajuste fino es viable en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos | WER (test CDLI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oluwagbotty/w2vbert-ky-ft | 580,5 M | 1 época, 47,7 h de ajuste fino | 42,8% | CC-BY-4.0 | Hugging Face |
| oluwagbotty/w2vbert-ky-ft-3ep | no disponible | 3 épocas, mismo dataset | no disponible (el autor lo recomienda por mejores resultados) | no disponible | Hugging Face |
| badrex/w2v-bert-2.0-kinyarwanda-asr | ~600 M | ~1.000 h de kinyarwanda | 49,7% (antes del ajuste) | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos ASR para kinyarwanda en la información proporcionada.

## Limitaciones y advertencias

- El split de test tiene solo 9 hablantes; diferencias inferiores a unos 3 puntos de WER no pueden confirmarse estadísticamente.
- Salida verbatim: el modelo reproduce repeticiones y disfluencias tal como se pronunciaron; si se necesita la frase fluida, hay que limpiar el texto tras la decodificación.
- Convenciones ortográficas y de espaciado inconsistentes en las transcripciones (por ejemplo, "uyumunsi" frente a "uyu munsi"); cerca de dos tercios de los errores de palabra son variantes de escritura o espaciado, por lo que el WER sobreestima la dificultad y el CER es la métrica más justa.
- Los hablantes son mayoritariamente jóvenes adultos (18 a 30 años) y hombres (44 de 61 en el dataset completo), grabados en interiores con bajo ruido; el rendimiento en niños, personas mayores, otros dialectos, entornos ruidosos o audio telefónico es desconocido. No cubre habla susurrada.
- Alrededor de un cuarto de las grabaciones se cortan a unos 25 segundos por un límite de la app, por lo que puede haber habla truncada en los datos.
- Las frases leídas en las pruebas de texto aparecen también en las transcripciones de entrenamiento, por lo que los resultados con prompts de texto son más fáciles que los de habla libre; los resultados con prompts de imagen son mejor guía para habla abierta.
- Prohibido su uso para diagnosticar o evaluar condiciones del habla, así como en decisiones legales, policiales o clínicas, o para identificar, perfilar o monitorizar personas. Las condiciones CDLI prohíben la reidentificación de hablantes, la creación de voces que imiten a un hablante y el entrenamiento de modelos que promuevan exclusión o daño.
- Un error de transcripción puede cambiar el significado de lo dicho; se recomienda mostrar el texto al hablante para su verificación y no actuar automáticamente sobre él.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el acceso al dataset está restringido y sujeto a las condiciones CDLI.
- El propio autor desaconseja esta versión de una época y recomienda la de tres épocas para cualquier uso real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oluwagbotty/w2vbert-ky-ft
- Versión de tres épocas: https://huggingface.co/oluwagbotty/w2vbert-ky-ft-3ep
- Modelo base: https://huggingface.co/badrex/w2v-bert-2.0-kinyarwanda-asr
- Dataset CDLI Rwandan Kinyarwanda non-standard speech v1.0: https://huggingface.co/datasets/cdli/rwandan_kinyarwanda_nonstandard_speech_v1.0
