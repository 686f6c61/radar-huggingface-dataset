# strangelab/Haas-ja-v1.5-CrispASR-GGUF

## Resumen

Haas-ja-v1.5-CrispASR-GGUF es una exportación en formato GGUF del modelo de reconocimiento automático del habla (ASR) japonés Haas-ja v1.5, desarrollado originalmente por third-intelligence y convertido por el usuario strangelab para su uso con el motor CrispASR. El modelo está orientado a la transcripción offline de audio en japonés, con un tamaño de pesos de aproximadamente 616 millones de parámetros y un repositorio de 0,7 GB que incluye dos cuantizaciones: Q4_K (386 MB) y Q3 mixed (295 MB).

La relevancia de esta ficha radica en que ofrece una alternativa ligera y ejecutable localmente en CPU, especialmente en Apple Silicon (los benchmarks se realizaron en un Apple M4), sin necesidad de conexión a internet ni de GPU dedicada. La conversión a CrispASR omite los pesos de modos alternativos (selección de hablante, streaming, vocabulario personalizado), por lo que el modelo resultante está especializado en transcripción literal de archivos WAV mono a 16 kHz.

La licencia Apache 2.0 permite uso comercial y modificación, lo que lo hace interesante para integraciones en pipelines de transcripción de bajo coste, aunque la muestra de evaluación es pequeña y el propio autor advierte de que no permite establecer un ranking general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR; la model card no detalla la arquitectura interna) |
| Parametros totales | 615.896.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (386.398.304 bytes) y Q3 mixed (Q2_K para 48 matrices feed-forward en capas 4-15; 295.117.920 bytes) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería ggml) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Haas-ja v1.5 en la documentación proporcionada. Se trata de un modelo de reconocimiento automático del habla con 615.896.096 parámetros, del que no se especifica si emplea un transformer estándar, un encoder-decoder o una arquitectura híbrida. Tampoco se detallan los datos de entrenamiento (número de tokens, composición del dataset) ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La información disponible se centra en el proceso de conversión: el modelo original de third-intelligence fue convertido al layout de tensores de CrispASR para su modo por defecto. La cuantización Q3 mixed utiliza Q2_K para 48 matrices feed-forward en las capas 4 a 15, mientras que el resto de pesos mantienen las precisiones que exige el cuantizador. El archivo Q4_K resultante tiene 386.398.304 bytes, distinto del GGUF del publicador original (360.813.344 bytes) que usa un layout diferente y que la versión probada de CrispASR rechazó.

## Capacidades

- Transcripción automática de voz en japonés a texto, en modo offline.
- Procesamiento de archivos WAV mono a 16 kHz.
- Transcripción literal (verbatim) de conversaciones y lecturas de audiolibros.
- Ejecución en CPU, con pruebas realizadas en Apple M4 usando cuatro hilos.
- No soporta selección de hablante ni streaming (los pesos de esos modos fueron omitidos en la exportación).
- No soporta vocabulario personalizado ni la función de "intended speech" del publicador.
- No se han documentado capacidades de traducción, resumen ni otras tareas distintas de ASR.

## Casos de uso

- Transcripción offline de reuniones y conversaciones en japonés: el modelo procesa archivos WAV mono a 16 kHz sin conexión, lo que resulta adecuado para entornos con requisitos de privacidad o sin acceso a internet. La cuantización Q4_K ofrece el menor número de errores en las pruebas del autor (503 ediciones sobre 1.741 caracteres en clips cortos).
- Digitalización de audiolibros y lecturas de dominio público: los benchmarks con lecturas de LibriVox muestran 179 ediciones sobre 1.109 caracteres con Q4_K, lo que lo hace viable para transcribir grabaciones de voz clara y sin solapamientos.
- Integración en pipelines de procesamiento por lotes en CPU: al ejecutarse en Apple M4 con cuatro hilos y ocupar menos de 400 MB, puede incorporarse a flujos automatizados de transcripción en equipos sin GPU dedicada.
- Aplicaciones de accesibilidad para contenido en japonés: permite generar subtítulos o transcripciones de material audiovisual de forma local, aunque el autor advierte de que no se probó la sincronización de subtítulos.
- Prototipado y evaluación de sistemas ASR: al ser un modelo pequeño y de licencia Apache 2.0, sirve como base para experimentos de cuantización o para comparar el rendimiento de CrispASR frente a otras alternativas.
- Transcripción de entrevistas o diálogos con hablantes únicos: el modelo funciona mejor en audio sin voces solapadas; en las pruebas, los solapamientos, muletillas y nombres propios contribuyeron a los errores.
- Uso en dispositivos con recursos limitados: la variante Q3 mixed (295 MB) reduce el espacio de descarga en 91 MB respecto a Q4_K, a costa de un mayor número de errores en conversaciones largas (871 frente a 833 ediciones sobre 2.568 caracteres).

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) se obtuvieron en un Apple M4 con CPU y cuatro hilos, usando CrispASR. Las métricas cuentan ediciones de caracteres (inserciones, borrados y sustituciones); menor es mejor.

| Metrica | Q3 mixed | Q4_K | Referencia de comparacion |
|---|---:|---:|---|
| Conversaciones cortas (27 clips, 1.741 caracteres) | 515 | 503 | v1.0 Q4_K: 539; v1.0 Q3 mixed: 551; v1.5 Q4_K app publicador: 517 |
| Conversaciones largas (6 extractos, 2.568 caracteres) | 871 | 833 | v1.0 Q4_K: 890; v1.0 Q3 mixed: 887; v1.5 Q4_K app publicador: 860 |
| Audiolibros (2 lecturas LibriVox, 1.109 caracteres) | 187 | 179 | v1.0 Q4_K: 187; v1.0 Q3 mixed: 188; v1.5 Q4_K app publicador: 185 |
| Tamano en bytes | 295.117.920 | 386.398.304 | v1.0 Q4_K: 386 MB; v1.5 app publicador: 361 MB |

El autor advierte de que la muestra es pequeña y no permite establecer un ranking general; en particular, el modelo más pequeño (Q3 mixed) cometió más errores en habla larga que el Q4_K del publicador (871 frente a 860).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo se ejecuta en CPU y ocupa 295 MB (Q3 mixed) o 386 MB (Q4_K) en disco.
- GPU recomendadas: no se especifican; las pruebas se realizaron en CPU de Apple M4 con cuatro hilos.
- Compatibilidad con GPU de consumo: no se documenta; el modelo está etiquetado para Apple Silicon y ejecución offline en CPU.
- Opciones de despliegue: CrispASR 0.8.61 (CLI para macOS arm64), con backend `haas`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que se procesaron 27 clips cortos, 6 extractos largos y 2 lecturas de audiolibro, pero no publica tiempos por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ediciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.5-CrispASR-GGUF (este) | 615.896.096 | No disponible | Q4_K: 503 / 833 / 179; Q3 mixed: 515 / 871 / 187 | Apache 2.0 | Hugging Face (strangelab) |
| Haas-ja v1.0 Q4_K (cstr) | No disponible | No disponible | 539 / 890 / 187 | No disponible | Hugging Face (cstr) |
| Haas-ja v1.0 Q3 mixed (strangelab) | No disponible | No disponible | 551 / 887 / 188 | No disponible | Hugging Face (strangelab) |
| Haas-ja v1.5 Q4_K (app del publicador) | No disponible | No disponible | 517 / 860 / 185 | No disponible | Hugging Face (third-intelligence) |

Las métricas corresponden a conversaciones cortas, conversaciones largas y audiolibros, respectivamente. No se dispone de comparativas con otros modelos ASR japoneses (por ejemplo, Whisper) en la información proporcionada.

## Limitaciones y advertencias

- La muestra de evaluación es pequeña (27 clips cortos, 6 extractos largos y 2 lecturas) y el propio autor advierte de que no permite establecer un ranking general.
- Los solapamientos de voces, las muletillas, los nombres propios y las diferencias de ortografía contribuyeron a los errores; ningún clip corto de prueba fue perfecto.
- CrispASR advierte de repeticiones con pesos japoneses de baja precisión; ambos archivos repitieron una palabra extra en un extracto largo.
- No soporta selección de hablante, streaming, vocabulario personalizado ni la función de "intended speech" del publicador; esos pesos fueron omitidos en la exportación.
- No se probaron llamadas en vivo ni la sincronización de subtítulos.
- Existe riesgo de confusión entre archivos con el mismo nombre: el Q4_K de este repositorio (386.398.304 bytes) y el del publicador (360.813.344 bytes) usan layouts distintos; si CrispASR indica "failed to load", hay que verificar qué archivo se descargó.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base third-intelligence/Haas-ja-v1.5.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento con acentos o variantes dialectales del japonés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Haas-ja-v1.5-CrispASR-GGUF
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- GGUF del publicador: https://huggingface.co/third-intelligence/Haas-ja-v1.5-GGUF
- Software del publicador (Haas-ASR): https://github.com/third-intelligence/Haas-ASR
- CrispASR 0.8.61: https://github.com/CrispStrobe/CrispASR/releases/tag/v0.8.61
- Haas-ja v1.0 Q4_K: https://huggingface.co/cstr/Haas-ja-v1.0-GGUF
- Haas-ja v1.0 Q3 mixed: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed
- Dataset IngCrowd de diálogos japoneses: https://huggingface.co/datasets/IngCrowd/japanese-themed-dialogue
- Lectura de ごん狐 en LibriVox: https://archive.org/details/gongitsune_um_librivox
