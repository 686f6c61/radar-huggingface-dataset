# Sonascript/sonascript-v1

## Resumen

Sonascript V1 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Sonascript como base de su aplicación gratuita de dictado para Mac. Se trata de un ajuste fino de GigaAM Multilingual v2 de SaluteDevices, con 776 millones de parámetros, orientado a transcripción multilingüe con puntuación y mayúsculas. Su propósito principal es transcribir correctamente la marca «Sonascript» y términos homófonos en seis idiomas, sin degradar el rendimiento general del modelo original.

El modelo cubre 21 idiomas, entre ellos ruso, inglés, español, francés, alemán y varias lenguas de Asia Central y el Cáucaso, y se distribuye como un único archivo GGUF en cuantización Q8_0 de 828 MB, compatible con transcribe.cpp. Es relevante para desarrolladores que necesitan un motor de dictado local, ligero y con licencia MIT, ya que el ajuste se centra en un caso de uso muy concreto (nombres propios y jerga técnica) manteniendo la precisión global en torno al 94 % de palabras correctas.

La ficha se elabora a partir de los metadatos del Hub y de la model card publicada; no se dispone de información adicional sobre hiperparámetros de entrenamiento, latencia ni benchmarks estandarizados como WER o MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (transductor recurrente); detalles internos no disponibles |
| Parametros totales | 776.083.099 (776 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única publicada en el repo) |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo único, 828 MB) |

## Arquitectura y entrenamiento

Sonascript V1 hereda la arquitectura de GigaAM Multilingual v2, un modelo de reconocimiento del habla de tipo RNNT (recurrent neural network transducer), con encoder, predictor y red conjunta (joint network). El ajuste fino modificó el encoder superior y la red conjunta, y los pesos publicados corresponden a los del modelo original más el 60 % de esa modificación, exportados en GGUF Q8_0.

El entrenamiento empleó tres fuentes de audio, todas con licencia permisiva: AMI Meeting Corpus (8,4 horas de reuniones en inglés, CC BY 4.0), SOVA RuDevices (8,4 horas de voz rusa, CC BY 4.0) y 1 hora de audio sintético generado con Qwen3-TTS VoiceDesign a partir de frases propias con voces inventadas (Apache 2.0). Las grabaciones reales mantienen al modelo alineado con el original, mientras que las sintéticas enseñan el nombre «Sonascript» y los términos próximos. No se utilizó voz ni texto de usuarios de la aplicación. Respecto a la medición de calidad, las cifras publicadas de palabras erróneas se obtuvieron con los pesos antes de redondear a Q8_0, sobre habla mayoritariamente leída (solo el inglés contiene conversaciones) y con conjuntos de desarrollo de los mismos idiomas usados para elegir la mezcla final, por lo que la comparativa no es un test ciego. No se especifica si hubo RLHF, DPO ni número total de tokens de entrenamiento.

## Capacidades

- Transcripción de voz a texto multilingüe en 21 idiomas, con puntuación y mayúsculas.
- Reconocimiento de habla leída y conversacional (las grabaciones de evaluación en inglés son conversaciones de AMI).
- Escritura correcta del nombre «Sonascript» en seis idiomas y de términos homófonos como «transcript» o «JavaScript».
- Manejo de audio de 16 kHz mono en WAV como entrada.
- Ejecución local mediante transcribe.cpp con un único archivo GGUF.
- Capacidad de streaming: no. Traducción: no.
- Tool calling, agentes, visión y modo de razonamiento: no disponibles (no es un modelo de lenguaje conversacional).

## Casos de uso

- Aplicación de dictado en escritorio: integrado en Sonascript para Mac, el modelo se descarga automáticamente en el primer arranque y transcribe voz a texto con puntuación sin requerir conexión, gracias a su tamaño de 828 MB en GGUF Q8_0.
- Registro de reuniones en inglés: el modelo se ajustó con AMI Meeting Corpus y muestra un rendimiento estable en habla conversacional (6.327 palabras erróneas frente a 6.346 del original en 82.645 palabras), lo que lo hace adecuado para transcribir grabaciones de reuniones en local.
- Dictado técnico en desarrollo: al reconocer correctamente términos homófonos como «JavaScript» o «transcript» en 578 de 624 grabaciones de prueba, resulta útil para dictar código y documentación a desarrolladores.
- Transcripción de voz en ruso y lenguas de Asia Central: con variantes como kazajo, kirguís, uzbeko o tártaro, permite transcribir audios de usuarios en regiones donde los motores ASR comerciales tienen menor cobertura.
- Pipelines de audio offline con transcribe.cpp: la CLI de transcribe.cpp permite encadenar transcripciones en scripts o servicios sin dependencias de nube, tras convertir el audio a 16 kHz mono con ffmpeg.
- Subtitulado y actas en español, francés o alemán: en FLEURS el modelo mantiene 256 palabras erróneas en español frente a 263 del original, por lo que sirve como base para transcripción de contenido audiovisual en esos idiomas.

## Benchmarks y rendimiento

La model card publica una comparativa de palabras erróneas sobre 13.632 clips y 199.829 palabras entre GigaAM Multilingual v2 (original) y Sonascript V1. El total es de 11.883 frente a 11.858, es decir, 5,95 % y 5,93 % de palabras erróneas: rendimiento prácticamente idéntico.

| Idioma | Fuente | Clips | Palabras | Original | V1 |
|---|---|---:|---:|---:|---:|
| Ruso | Common Voice | 300 | 2.519 | 35 | 33 |
| Inglés | AMI | 7.234 | 82.645 | 6.346 | 6.327 |
| Alemán | FLEURS | 357 | 7.189 | 263 | 254 |
| Español | FLEURS | 406 | 10.091 | 263 | 256 |
| Francés | FLEURS | 289 | 6.726 | 284 | 289 |
| Italiano | FLEURS | 384 | 8.444 | 176 | 174 |
| Portugués | FLEURS | 385 | 8.527 | 374 | 367 |
| Neerlandés | FLEURS | 171 | 3.733 | 187 | 191 |
| Polaco | FLEURS | 338 | 5.990 | 213 | 222 |
| Rumano | FLEURS | 387 | 8.909 | 379 | 388 |
| Bielorruso | FLEURS | 401 | 7.926 | 373 | 373 |
| Kazajo | FLEURS | 363 | 5.655 | 287 | 282 |
| Kirguís | FLEURS | 419 | 6.851 | 411 | 411 |
| Uzbeko | FLEURS | 363 | 6.161 | 408 | 404 |
| Tayiko | FLEURS | 234 | 5.016 | 412 | 419 |
| Azerí | FLEURS | 398 | 7.340 | 494 | 501 |
| Georgiano | FLEURS | 392 | 6.317 | 377 | 375 |
| Armenio | FLEURS | 393 | 7.091 | 382 | 379 |
| Turcomano | Common Voice | 131 | 1.015 | 143 | 136 |
| Tártaro | Common Voice | 134 | 787 | 33 | 36 |
| Bashkir | Common Voice | 153 | 897 | 43 | 41 |
| Total | | 13.632 | 199.829 | 11.883 | 11.858 |

Además, sobre 300 grabaciones generadas (50 por idioma) para el nombre propio, el modelo original acertó 105 y V1 282. No se han publicado resultados de benchmarks estándar como WER normalizado, MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 828 MB; la carga completa en memoria ronda 1 GB, cifra aproximada no confirmada en la documentación.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 2 GB o más de VRAM es suficiente.
- GPU de consumo: cabe en tarjetas de gama media y baja (RTX 3060, RTX 4060, incluso GPU integradas modernas), aunque el dato no está publicado.
- Despliegue: transcribe.cpp (CLI `transcribe-cli` y librería), con model card que indica la descarga vía `hf download`; no se mencionan Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Sonascript V1 | 776 M | no disponible | 5,93 % palabras erróneas (199.829 palabras) | MIT | GGUF Q8_0, 828 MB, en transcribe.cpp |
| GigaAM Multilingual v2 | no disponible en esta ficha | no disponible | 5,95 % palabras erróneas en el mismo conjunto | MIT | modelo base en el Hub |
| Whisper (referencia general) | no disponible en esta ficha | no disponible | no disponible | MIT | disponible, pero sin datos de esta ficha |

La única comparación con datos de la información proporcionada es la de Sonascript V1 con GigaAM Multilingual v2; no se dispone de datos de otros modelos ASR para completar la tabla sin inventar cifras.

## Limitaciones y advertencias

- El polaco y el tayiko empeoran ligeramente frente al original: 222 frente a 213 palabras erróneas y 419 frente a 412, respectivamente.
- Términos próximos a la marca: inglés «Sonos» acertó en 5 de 16 casos frente a 8 en el original; ruso «санскрит» en 10 de 16 frente a 13; alemán «Skript» se escribe mayoritariamente como «Script»; «Sonar script» a veces se une en una palabra.
- Entrenamiento con una sola voz: tras entrenar con muy poco audio de una persona, el modelo puede devolver nada para otras voces. La versión publicada V1 no lo hizo en 5.869 grabaciones.
- No traduce y no es un modelo de streaming.
- Las evaluaciones se hicieron sobre habla mayoritariamente leída, con pesos antes del redondeo a Q8_0 y con conjuntos de desarrollo usados para la selección, por lo que no deben leerse como un test ciego.
- Cifras de palabras erróneas obtenidas con un criterio propio del autor, no comparables con las de otras model cards.
- Sin datos de latencia, throughput, consumo energético ni requisitos mínimos oficiales de CPU/GPU.
- Aunque la licencia es MIT, el modelo deriva de GigaAM Multilingual v2; debe conservarse el aviso de copyright de Giga (2026) y la licencia incluida en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sonascript/sonascript-v1
- Modelo base GigaAM Multilingual v2: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Aplicación Sonascript: https://sonascript.com
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Conversión GGUF de referencia: https://huggingface.co/handy-computer/gigaam-multilingual-v2-e2e-rnnt-gguf
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- SOVA RuDevices: https://github.com/sovaai/sova-dataset
- Dataset bond005/sova_rudevices: https://huggingface.co/datasets/bond005/sova_rudevices
- Qwen3-TTS VoiceDesign: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
