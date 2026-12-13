# sakasegawa/reazonspeech-nemo-v2-GGUF

## Resumen

reazonspeech-nemo-v2-GGUF es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) reazon-research/reazonspeech-nemo-v2, desarrollado originalmente por Reazon Research y empaquetado por el usuario sakasegawa para su uso con speech.cpp. Se trata de un reconocedor de japonés basado en una arquitectura FastConformer con atención local, que transcribe audio con puntuación y es capaz de procesar grabaciones completas de varios minutos sin segmentación previa.

El modelo resuelve el problema de la transcripción de japonés de forma local y ligera: con 619 millones de parámetros y ficheros que van desde 0,36 GB (Q4_K) hasta 1,24 GB (F16), puede ejecutarse en hardware de consumo sin necesidad de GPU dedicada de gama alta. La conversión a GGUF permite su despliegue mediante speech.cpp, una herramienta específica para modelos de voz, con soporte de decodificación beam search (por defecto) o greedy, y detección de actividad de voz (VAD) integrada mediante silero-vad.

La relevancia actual radica en la combinación de un modelo ASR japonés de calidad contrastada con un formato de cuantización eficiente y una herramienta de inferencia ligera, lo que facilita el despliegue en entornos con recursos limitados. No obstante, es importante señalar que estos ficheros GGUF son específicos de speech.cpp y no son compatibles con llama.cpp, LM Studio, Ollama ni otras herramientas que leen GGUF genérico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder Conformer con atención local) + red de predicción LSTM + joint (RNN-T) |
| Parametros totales | 619.190.169 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (acepta grabaciones de muchos minutos, p. ej. 311 s en las pruebas) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato propio de speech.cpp) |

## Arquitectura y entrenamiento

El modelo es un reconocedor RNN-T (transducer) construido sobre un encoder FastConformer con atención local. La arquitectura completa incluye un frontend de audio, el encoder, una red de predicción basada en LSTM, la red joint y el vocabulario. En los ficheros cuantizados, las matrices de las capas lineales, la LSTM y el embedding de tokens se almacenan en el tipo de cuantización indicado; en los ficheros Q6_K, Q5_K y Q4_K, las matrices de la red de predicción y del joint, cuyas filas de 640 valores no forman bloques completos de 256, se guardan en Q8_0.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo base fue entrenado por Reazon Research; esta ficha cubre únicamente la conversión a GGUF. La innovación técnica destacable es la integración de todo el pipeline ASR en un único fichero GGUF ejecutable con speech.cpp, con soporte de beam search tipo NeMo y decodificación greedy, además de la posibilidad de aplicar VAD (silero-vad) para procesar reuniones o audio largo.

## Capacidades

- Transcripción de voz a texto en japonés con puntuación.
- Procesamiento de grabaciones completas de varios minutos sin segmentación manual (probado con entradas de 65 s y 311 s).
- Decodificación beam search (por defecto, equivalente a la de NeMo) o greedy decoding.
- Detección de actividad de voz (VAD) mediante silero-vad para flujos de audio largos.
- Modo servidor HTTP (`speech serve`) para integración en aplicaciones.
- Manejo del silencio de medio segundo a cada lado que añade el paquete `reazonspeech` de Reazon Research, tal como se ejecuta el modelo en su model card.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción; es un modelo ASR puro.

## Casos de uso

- Transcripción de reuniones y conferencias: con `--vad silero-vad`, el modelo puede procesar grabaciones largas detectando segmentos de voz, lo que lo hace adecuado para actas automáticas de reuniones en japonés.
- Subtitulado de vídeo y audio: la salida con puntuación y la capacidad de procesar audio completo permiten generar subtítulos para contenido en japonés con un pipeline ligero.
- Asistentes de voz locales: al caber en 0,36-0,66 GB, puede integrarse en aplicaciones de escritorio o dispositivos edge que necesiten reconocimiento de japonés sin conexión a la nube.
- Servicio HTTP de transcripción: el modo `speech serve` permite exponer el modelo como API para que otras aplicaciones envíen audio y reciban texto.
- Archivado y búsqueda de audio: transcribir grandes volúmenes de grabaciones japonesas para hacerlas indexables y buscables, con un coste de cómputo bajo gracias a las cuantizaciones Q4_K y Q5_K.
- Investigación en ASR japonés: sirve como referencia reproducible y ligera para comparar resultados con NeMo, ya que el autor verifica que la salida coincide con la de NeMo en las pruebas realizadas.
- Integración en herramientas de accesibilidad: transcripción en tiempo casi real de conversaciones para personas con dificultades auditivas en entornos japoneses.

## Benchmarks y rendimiento

El autor reporta el CER (character error rate) medido con speech-bench el 2026-12-12 sobre el conjunto asr-ja-bench v1.1, compuesto por 18.318 enunciados (23,4 horas) de cinco conjuntos de test públicos japoneses (JSUT, JVNV, TEDxJP-10K, FLEURS y SpeechBSD), puntuado con jacer 1.2.0. La información proporcionada se interrumpe antes de mostrar la tabla completa de CER por tipo de cuantización; solo se indica que con decodificación greedy el fichero Q8_0 obtiene un 9,83 % (5,55 %).

| Metrica | Valor |
|---|---|
| CER Q8_0 (beam search) | no disponible (tabla truncada en la información) |
| CER Q8_0 (greedy) | 9,83 % (5,55 %) |
| CER F16 / Q6_K / Q5_K / Q4_K | no disponible |
| Verificación vs. NeMo | Coincidencia exacta de texto y tiempos en 10 entradas (8 enunciados ja_jp + 2 entradas unidas de 65 s y 311 s) en CPU F32; en F16/Metal, greedy coincide en las 10 y beam search puede variar una coma en las entradas unidas |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los ficheros da una cota inferior: 0,36 GB (Q4_K), 0,43 GB (Q5_K), 0,51 GB (Q6_K), 0,66 GB (Q8_0) y 1,24 GB (F16).
- Memoria medida: el autor reporta el pico de memoria del proceso en un Apple M5 con Metal el 2026-12-12, pero el valor concreto no aparece en la información proporcionada.
- GPU recomendadas: no se especifican modelos concretos; las pruebas de precisión se hicieron en una L40S con Vulkan y en un Apple M5 con Metal.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1,3 GB en F16), aunque no se detallan modelos concretos.
- Opciones de despliegue: exclusivamente speech.cpp 0.7.0 o superior (Q8_0, Q6_K, Q5_K y Q4_K requieren 0.8.0 o superior). No es compatible con llama.cpp, LM Studio, Ollama ni otros lectores de GGUF genéricos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| reazonspeech-nemo-v2-GGUF (este) | 619 M | no disponible (audio de varios minutos) | ja | Apache 2.0 | GGUF propio de speech.cpp |
| reazon-research/reazonspeech-nemo-v2 (base) | 619 M | no disponible | ja | Apache 2.0 | NeMo (.nemo), requiere NeMo |
| Whisper large-v3 | no disponible en la información | no disponible | multilingüe | MIT (según información pública, no verificada aquí) | múltiples formatos |
| Otros ASR japoneses | no disponible | no disponible | ja | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; solo se puede afirmar que este modelo es una conversión del base y que su salida coincide con la de NeMo en las pruebas del autor.

## Limitaciones y advertencias

- Solo reconoce japonés; el campo `language` de la petición únicamente se valida contra `ja`.
- Los ficheros GGUF son específicos de speech.cpp y no funcionan en llama.cpp, LM Studio, Ollama ni otras herramientas que lean GGUF genérico.
- Requiere speech.cpp 0.7.0 o superior; las cuantizaciones Q8_0, Q6_K, Q5_K y Q4_K requieren 0.8.0 o superior.
- En F16 con Metal, la decodificación beam search puede diferir de NeMo en una coma en entradas largas unidas.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones de contexto más allá de lo indicado; al ser un modelo ASR, el riesgo principal es la transcripción errónea en audio ruidoso o con acentos no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El rendimiento en producción depende del backend (CPU, Metal, Vulkan); las pruebas de precisión se limitan a plataformas concretas (Apple M5, L40S).

## Enlaces

- Hugging Face: https://huggingface.co/sakasegawa/reazonspeech-nemo-v2-GGUF
- Modelo base: https://huggingface.co/reazon-research/reazonspeech-nemo-v2
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación FastConformer en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/fastconformer.md
- Documentación CLI: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Dataset de benchmark asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
