# StargateAfrica/Hleba-0.24B

## Resumen

Hleba-0.24B es un modelo de reconocimiento automático del habla (ASR) desarrollado por StargateAfrica, un ajuste fino de OpenAI Whisper Small orientado a tres lenguas bantúes de Sudáfrica: sesotho (sot), northern sotho o sepedi (nso) y tswana o setswana (tn). El modelo se presenta como la variante lingüística de la entrada de gama de la familia Hleba de Stargate Africa, cuyo objetivo declarado es ampliar el acceso a tecnología del habla para lenguas sudafricanas poco representadas.

Técnicamente es un transformer encoder-decoder de tipo Whisper con aproximadamente 244 millones de parámetros (de ahí la denominación 0.24B), heredado de la arquitectura de `openai/whisper-small`, y se distribuye principalmente en formato GGML/whisper.cpp, con un tamaño de repositorio de 1,5 GB. Su relevancia actual radica en que cubre un hueco evidente: las lenguas bantúes de Sudáfrica tienen muy poca cobertura en los sistemas ASR comerciales, y este modelo ofrece una línea base reproducible y evaluada con conjuntos de datos propios del autor.

La licencia es Apache 2.0, aunque la model card matiza que el uso previsto es investigación y ámbito académico, y que el uso comercial requiere autorización separada por contacto directo con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 0,24 B (aproximadamente 244 millones, derivado de Whisper Small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estándar de Whisper de 30 segundos por segmento) |
| Tipos de cuantizacion | No disponible de forma explícita; se distribuye un archivo GGML (`ggml-Hleba-0.24B.bin`) |
| Idiomas soportados | Sesotho (sot), northern sotho/sepedi (nso), tswana/setswana (tn); etiquetado como multilingüe |
| Licencia | Apache 2.0 (con restricción declarada de uso comercial sujeta a autorización) |
| Formato de pesos | GGML / whisper.cpp (`ggml-Hleba-0.24B.bin`) |
| Modelo base | openai/whisper-small |
| Tarea | Automatic speech recognition (ASR) |
| Región principal | Sudáfrica |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con atención estándar y procesamiento de audio en ventanas de 30 segundos convertidas a espectrogramas Mel. StargateAfrica ha realizado un ajuste fino supervisado sobre datos de habla en sesotho, sepedi y setwana, con especial énfasis en acentos y patrones de habla sudafricanos. No se detalla en la información disponible el número de horas de audio empleado, la composición exacta del corpus ni si se aplicaron técnicas de alineación forzada, aumento de datos o decodificación especulativa.

Tampoco se documenta el uso de RLHF, DPO u otras técnicas de optimización por preferencias, algo esperable en un modelo ASR. La innovación principal no es arquitectónica sino de dominio: el ajuste específico a tres lenguas bantúes con evaluación propia mediante los conjuntos Mzansi Voice 100 y Mzansi Lekker Voice 100, que permiten comparar directamente contra el modelo base Whisper Small.

## Capacidades

- Transcripción de voz a texto en sesotho, sepedi y setwana.
- Reconocimiento de habla con acentos y variantes regionales de Sudáfrica.
- Compatibilidad con el ecosistema whisper.cpp a través de GGML, lo que permite inferencia en CPU.
- Soporte de códigos de idioma ISO 639-1 (`sot`, `nso`, `tn`) en la API de PyWhisperCPP.
- Uso en modo de segmento único o multi-segmento con marcas de tiempo (configurable en la API).
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de ASR.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación académica en ASR para lenguas bantúes: sirve como línea base reproducible para comparar técnicas de ajuste fino y aumento de datos en sesotho, sepedi y setwana.
- Evaluación comparativa de sistemas ASR: los conjuntos Mzansi Voice 100 y Mzansi Lekker Voice 100 permiten medir WER de forma controlada frente a Whisper Small y otros modelos.
- Desarrollo de tecnologías lingüísticas para comunidades subrepresentadas: integración en proyectos de transcripción de contenido comunitario, radio local o archivos orales en estas lenguas.
- Estudio de variación dialectal y de acentos regionales: el modelo permite analizar errores de reconocimiento según región y hablante.
- Prototipado de subtitulado para medios sudafricanos en lenguas minoritarias, siempre en contexto de investigación y con revisión humana.
- Sistemas de transcripción en entornos con recursos limitados: al ser GGML y ejecutable en CPU con whisper.cpp, puede desplegarse en servidores modestos o equipos locales sin GPU.
- Análisis de code-switching y vocabulario específico de dominio en estudios lingüísticos, con la advertencia de que el rendimiento puede degradarse en esos escenarios.

## Benchmarks y rendimiento

Resultados publicados en la model card con 100 enunciados por lengua, WER más bajo es mejor. Modelo de control: `openai/whisper-small`. Modelo de prueba: `ggml-Hleba-0.24B.bin`.

Mzansi Voice 100 (dataset: StargateAfrica/mzansi_voice_100):

| Idioma | Enunciados | WER control | WER test | Delta |
|---|---:|---:|---:|---:|
| nso | 100 | 3,213 | 0,026 | -3,187 |
| st | 100 | 3,585 | 0,688 | -2,897 |
| tn | 100 | 2,941 | 0,623 | -2,319 |

Mzansi Lekker Voice 100 (dataset: StargateAfrica/mzansi_lekker_voice_100):

| Idioma | Enunciados | WER control | WER test | Delta |
|---|---:|---:|---:|---:|
| nso | 100 | 3,104 | 0,589 | -2,515 |
| st | 100 | 3,319 | 0,735 | -2,583 |
| tn | 100 | 2,941 | 0,623 | -2,319 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni otros benchmarks generales, dado que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp16 (244 M de parámetros, aproximadamente 0,5 GB de pesos más activaciones); el archivo GGML ocupa una fracción del repositorio de 1,5 GB.
- Cabe en cualquier GPU consumer, incluso en tarjetas con 4 GB o menos de VRAM (RTX 3050, GTX 1650, etc.), y en GPUs de datacenter como A100, H100 o L40S sin ninguna limitación de memoria.
- Ejecución completa en CPU viable mediante whisper.cpp/PyWhisperCPP; el ejemplo de la model card usa `n_threads=8`.
- Opciones de despliegue: whisper.cpp, PyWhisperCPP (referenciado en la model card), y previsiblemente cualquier runtime compatible con GGML; no se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dependerán del número de hilos, CPU/GPU y duración del audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas objetivo | WER control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StargateAfrica/Hleba-0.24B | 0,24 B | sot, nso, tn | 0,026-0,735 (test) | Apache 2.0 (uso comercial con autorización) | Hugging Face, GGML |
| openai/whisper-small | 0,24 B | Multilingüe (99 idiomas) | 2,941-3,585 (control) | MIT / Apache 2.0 en pesos | Hugging Face, múltiples formatos |
| openai/whisper-base | 0,074 B | Multilingüe | no disponible | MIT / Apache 2.0 | Hugging Face |
| whisper-large-v3 | 1,55 B | Multilingüe | no disponible en esta comparativa | MIT / Apache 2.0 | Hugging Face |

Observación: Hleba-0.24B comparte arquitectura y tamaño con Whisper Small, pero está especializado en tres lenguas bantúes concretas, donde supera ampliamente al modelo base en WER según los datos del autor. Otros modelos ASR específicos para lenguas sudafricanas no se han identificado en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; el rendimiento puede variar con acento, dialecto, velocidad de habla, ruido de fondo, calidad de grabación, code-switching y vocabulario de dominio específico.
- Riesgo de alucinación: inherente a los modelos Whisper en segmentos con silencio o audio ruidoso; el autor recomienda evaluar de forma independiente antes de usar en producción.
- Limitaciones de idioma: solo cubre sesotho, sepedi y setwana; no está destinado a otras lenguas aunque el metadato indique "multilingual".
- Restricción de licencia: aunque la licencia declarada es Apache 2.0, la model card indica que el uso previsto es investigación y ámbito académico y que el uso comercial requiere autorización separada; conviene verificar esta cláusula antes de desplegar en producto.
- El autor indica explícitamente que "this release should not be ass..." (texto truncado en la información proporcionada); se desconoce la advertencia completa.
- Descargas registradas: 0 en el momento de la consulta, lo que sugiere un modelo muy reciente o poco validado por la comunidad.
- No se documentan horas de entrenamiento ni composición del dataset, lo que dificulta evaluar cobertura y posibles sesgos de dominio.
- El modelo se distribuye preferentemente en GGML; la disponibilidad de pesos en safetensors no está confirmada en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/StargateAfrica/Hleba-0.24B
- Dataset de evaluación Mzansi Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_voice_100
- Dataset de evaluación Mzansi Lekker Voice 100: https://huggingface.co/datasets/StargateAfrica/mzansi_lekker_voice_100
- PyWhisperCPP (referencia de inferencia de la model card): https://github.com/absadiki/pywhispercpp
- Modelo base: https://huggingface.co/openai/whisper-small
