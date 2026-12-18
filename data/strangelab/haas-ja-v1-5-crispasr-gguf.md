# strangelab/Haas-ja-v1.5-CrispASR-GGUF

## Resumen

Haas-ja-v1.5-CrispASR-GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático de voz (ASR) Haas-ja v1.5, desarrollado originalmente por third-intelligence y convertido por strangelab para su uso con el runtime CrispASR. El modelo está especializado en transcripción de voz en japonés (código de idioma `ja`) y funciona de forma completamente offline, lo que lo hace adecuado para entornos sin conexión o con requisitos de privacidad.

El modelo cuenta con aproximadamente 615,9 millones de parámetros en sus pesos completos y se distribuye en dos variantes cuantizadas: Q4_K (386 MB) y Q3 mixed (295 MB), esta última aplicando Q2_K a 48 matrices feed-forward en las capas 4 a 15. La conversión está adaptada al layout de tensores de CrispASR y omite los pesos de los modos de voz alternativa, selección de hablante y vocabulario personalizado presentes en el modelo original.

Su relevancia radica en que ofrece transcripción offline de japonés en hardware modesto, incluyendo Apple Silicon, con un tamaño de descarga inferior a 400 MB y licencia Apache 2.0, lo que facilita su integración en aplicaciones locales de transcripción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; detalles de arquitectura del modelo base no especificados en la información disponible) |
| Parámetros totales | 615.896.096 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K y Q3 mixed (Q2_K en 48 matrices feed-forward de capas 4-15) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería ggml) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Haas-ja v1.5 en la documentación proporcionada. Se trata de un modelo de reconocimiento automático de voz con 615,9 millones de parámetros, orientado a transcripción literal de voz en japonés. La model card indica que el modelo original de third-intelligence incluye modos de selección de hablante, streaming, habla intencionada y vocabulario personalizado, pero que esta exportación a CrispASR omite los pesos correspondientes a esos modos y solo soporta el modo por defecto de transcripción.

La conversión a GGUF fue realizada por strangelab adaptando el layout de tensores al formato que espera CrispASR. La variante Q3 mixed utiliza cuantización Q2_K para 48 matrices feed-forward en las capas 4 a 15, manteniendo otras precisiones donde el cuantizador lo requiere. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Transcripción automática de voz en japonés en modo offline.
- Funcionamiento con archivos WAV mono a 16 kHz.
- Transcripción literal (verbatim) de conversaciones y lecturas.
- Ejecución en CPU, con pruebas realizadas en Apple M4 CPU con cuatro hilos.
- No soporta selección de hablante.
- No soporta streaming.
- No soporta habla intencionada (intended speech).
- No soporta vocabulario personalizado.
- No soporta temporización de subtítulos (no probado según la model card).
- No soporta llamadas en vivo (no probado según la model card).

## Casos de uso

- Transcripción offline de conversaciones en japonés: el modelo procesa archivos WAV mono de 16 kHz y genera transcripciones en texto plano, adecuado para entornos sin conexión donde no se puede enviar audio a servicios en la nube.
- Archivado de audiolibros en japonés: en las pruebas con lecturas de LibriVox (2 lecturas, 1.109 caracteres de referencia), el modelo Q4_K obtuvo 179 ediciones de caracteres, lo que lo hace viable para digitalizar grabaciones de lectura.
- Subtitulado y documentación de reuniones grabadas: aunque no se probó la temporización de subtítulos, el modelo puede transcribir excerpts de aproximadamente un minuto (6 excerpts largos, 2.568 caracteres de referencia) con 833 ediciones en Q4_K.
- Integración en aplicaciones de escritorio para Apple Silicon: el modelo está etiquetado para `apple-silicon` y se ejecuta en CPU con cuatro hilos, lo que permite incorporar transcripción japonesa en apps nativas de macOS sin GPU dedicada.
- Procesamiento por lotes de grabaciones cortas: con 27 clips cortos de diálogo (1.741 caracteres de referencia) y 503 ediciones en Q4_K, es adecuado para pipelines de transcripción de clips breves.
- Transcripción en entornos con restricciones de privacidad: al ser completamente offline y con licencia Apache 2.0, puede desplegarse en sistemas aislados donde el audio no puede salir de la organización.
- Prototipado y evaluación de ASR en japonés: al ser un modelo pequeño (295-386 MB), permite iterar rápidamente en experimentos de reconocimiento de voz sin infraestructura de GPU.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) corresponden a pruebas en Apple M4 CPU con cuatro hilos, usando el runtime CrispASR. Las métricas son ediciones de caracteres (inserciones, borrados y sustituciones); menor valor es mejor.

| Modelo | Tamaño (MB) | Conversaciones cortas (1.741 car.) | Conversaciones largas (2.568 car.) | Audiolibros (1.109 car.) |
|---|---:|---:|---:|---:|
| v1.0 Q4_K | 386 | 539 | 890 | 187 |
| v1.0 Q3 mixed | 295 | 551 | 887 | 188 |
| v1.5 Q4_K (app del publicador) | 361 | 517 | 860 | 185 |
| v1.5 Q4_K (esta conversión) | 386 | 503 | 833 | 179 |
| v1.5 Q3 mixed (esta conversión) | 295 | 515 | 871 | 187 |

Datos adicionales de la model-index:

| Métrica | Valor |
|---|---:|
| Q3 mixed · bytes | 295.117.920 |
| Q4_K · bytes | 386.398.304 |
| Q3 mixed · 27 clips cortos · ediciones por 1.741 caracteres | 515 |
| Q4_K · 27 clips cortos · ediciones por 1.741 caracteres | 503 |
| Q3 mixed · 6 excerpts largos · ediciones por 2.568 caracteres | 871 |
| Q4_K · 6 excerpts largos · ediciones por 2.568 caracteres | 833 |
| Q3 mixed · 2 lecturas LibriVox · ediciones por 1.109 caracteres | 187 |
| Q4_K · 2 lecturas LibriVox · ediciones por 1.109 caracteres | 179 |

El autor advierte que la muestra es pequeña y no permite establecer una clasificación general. En particular, el modelo más pequeño (Q3 mixed) cometió más errores en habla larga que el Q4 del publicador.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en las pruebas realizadas, que se ejecutaron en CPU (Apple M4 con cuatro hilos). El tamaño en disco es de 386 MB (Q4_K) o 295 MB (Q3 mixed).
- GPU recomendadas: no disponible; las pruebas documentadas son en CPU.
- Cabe en GPU consumer: no disponible (no se documentan pruebas en GPU).
- Opciones de despliegue: CrispASR 0.8.61 (CLI para macOS arm64 probado), backend `haas`. El modelo original de third-intelligence se despliega con su propio software (Haas-ASR).
- Latencia y throughput estimados: no disponibles. La model card no reporta tiempos de inferencia, solo métricas de calidad (ediciones de caracteres).
- Almacenamiento: el repositorio ocupa 0,7 GB en total.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Runtime | Notas |
|---|---:|---|---|---|---|
| Haas-ja-v1.5-CrispASR-GGUF (este) | 295-386 MB | ja | Apache 2.0 | CrispASR | Conversión para CrispASR; sin modos de hablante ni streaming |
| Haas-ja v1.5 (publicador) | 361 MB (Q4_K) | ja | Apache 2.0 | Haas-ASR | Incluye selección de hablante, streaming y vocabulario personalizado |
| Haas-ja v1.0 Q4_K | 386 MB | ja | no disponible | CrispASR | Versión anterior; 539/890/187 ediciones |
| Haas-ja v1.0 Q3 mixed | 295 MB | ja | no disponible | CrispASR | Versión anterior; 551/887/188 ediciones |

No se dispone de información sobre otros modelos ASR comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La muestra de evaluación es pequeña (27 clips cortos, 6 excerpts largos y 2 lecturas), por lo que no permite establecer una clasificación general de rendimiento.
- El modelo Q3 mixed cometió más errores en habla larga que el Q4 del publicador (871 frente a 860 ediciones).
- CrispASR advierte de repeticiones con pesos japoneses de baja precisión; ambos archivos repitieron una palabra extra en un excerpt largo.
- Las voces superpuestas, muletillas, nombres y diferencias ortográficas contribuyeron a los errores.
- Ningún clip corto de prueba fue perfecto.
- Esta exportación omite los pesos de los modos de voz alternativa, selección de hablante, streaming, habla intencionada y vocabulario personalizado.
- No soporta temporización de subtítulos ni llamadas en vivo (no probado).
- El GGUF del publicador usa un layout diferente que la versión probada de CrispASR rechazó; para otros modos debe usarse el software del publicador.
- El modelo solo soporta japonés.
- Riesgo de alucinación y errores de transcripción: la model card recomienda revisar la transcripción generada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Haas-ja-v1.5-CrispASR-GGUF
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- GGUF del publicador: https://huggingface.co/third-intelligence/Haas-ja-v1.5-GGUF
- Software del publicador (Haas-ASR): https://github.com/third-intelligence/Haas-ASR
- CrispASR 0.8.61: https://github.com/CrispStrobe/CrispASR/releases/tag/v0.8.61
- Versión v1.0 Q4_K: https://huggingface.co/cstr/Haas-ja-v1.0-GGUF
- Versión v1.0 Q3 mixed: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed
- Dataset IngCrowd de diálogos en japonés: https://huggingface.co/datasets/IngCrowd/japanese-themed-dialogue
- Lectura de ごん狐 en LibriVox: https://archive.org/details/gongitsune_um_librivox
