# sakasegawa/parakeet-tdt_ctc-0.6b-ja-GGUF

## Resumen

`parakeet-tdt_ctc-0.6b-ja-GGUF` es una conversión al formato GGUF del modelo de reconocimiento automático del habla `nvidia/parakeet-tdt_ctc-0.6b-ja`, un FastConformer de NVIDIA especializado en japonés. La conversión la publica el usuario sakasegawa y está pensada exclusivamente para el motor de inferencia speech.cpp, una implementación propia de GGUF para modelos de audio que no es compatible con llama.cpp, Ollama ni LM Studio.

El modelo resuelve el problema de transcribir audio en japonés con un único fichero autocontenido que incluye frontend de audio, encoder, red de predicción, joint y vocabulario. Frente al checkpoint original de NeMo, esta versión permite desplegar ASR en CPU y GPU con requisitos de memoria muy bajos: desde 0,46 GB en cuantización Q4_K hasta 1,35 GB en F16.

Es relevante ahora porque demuestra que el ecosistema GGUF se extiende más allá de los LLM hacia modelos de voz, manteniendo una precisión prácticamente idéntica a la del original (CER del 7,23 % en F16 y Q8_0, 7,50 % en Q4_K) con una fracción del peso. El modelo tiene 619.285.606 parámetros y decodifica con la cabeza TDT (Token-and-Duration Transducer) igual que NeMo por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeza TDT (Token-and-Duration Transducer) |
| Parametros totales | 619.285.606 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de texto) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japones (ja) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (layout propio de speech.cpp, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un FastConformer, variante de Conformer con atención submuestreada que reduce la longitud de la secuencia de entrada antes del encoder. Sobre el encoder se sitúa una red de predicción tipo LSTM y un módulo joint que implementa la decodificación TDT, la misma que NeMo usa por defecto: en cada paso emite un token y una duración, lo que acelera la decodificación frente a CTC puro. El fichero GGUF contiene el frontend de extracción de características, el encoder, la red de predicción, el joint y el vocabulario.

La model card de esta conversión no documenta el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o fine-tuning). Lo que sí detalla es el proceso de conversión y validación: cada etapa se comprobó contra los tensores de NeMo sobre utterances del split de test de FLEURS, y en tres utterances de ja_jp de entre 6 y 26 segundos la CPU en F32 y F16 y Metal reproducen exactamente el texto de NeMo, incluidos los tiempos de tokens y segmentos. En las cuantizaciones Q6_K, Q5_K y Q4_K, las matrices de la red de predicción y del joint, cuyas filas de 640 valores no son bloques completos de 256, se mantienen en Q8_0.

## Capacidades

- Reconocimiento automático del habla en japonés, con salida de texto plano.
- Marcas de tiempo a nivel de token y de segmento, idénticas a las de NeMo (opción `--timestamps`).
- Decodificación TDT con emisión conjunta de token y duración.
- Ejecución en CPU (F32 y F16) y GPU vía Metal y Vulkan.
- Servidor HTTP integrado mediante `speech serve`, con API documentada.
- Selección de cuantización en tiempo de carga (`:q8_0`, `:q4_k`, etc.).
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés: el modelo procesa utterances completas con marcas de tiempo, lo que permite generar actas con segmentos alineados y atribuir intervenciones por intervalo temporal.
- Subtitulado automático de vídeo: la salida con timestamps a nivel de token y segmento encaja directamente en pipelines de generación de ficheros SRT o VTT para contenido en japonés.
- Atención al cliente por voz: con `speech serve` se expone un endpoint HTTP que transcribe llamadas o mensajes de voz en tiempo real; el consumo de 0,46 a 0,77 GB permite ejecutarlo junto a otros servicios en la misma máquina.
- Investigación lingüística y corpus: la CER del 7,23 % sobre 23,4 horas de cinco test sets públicos (JSUT, JVNV, TEDxJP-10K, FLEURS y SpeechBSD) lo hace adecuado para anotar grandes volúmenes de audio japonés con revisión humana posterior.
- Despliegue en dispositivos sin GPU dedicada: la variante Q4_K ocupa 0,36 GB y requiere 0,46 GB de memoria pico, por lo que cabe en portátiles y mini-PC con CPU moderna; en un Apple M5 con Metal la mediana por petición es de 0,052 s.
- Procesamiento por lotes en servidores con GPU modesta: en una RTX 2080 con Vulkan la mediana es de 0,040 s por utterance, suficiente para transcribir archivos de audio en cola sin necesidad de hardware de gama alta.
- Integración en herramientas de accesibilidad: dictado y transcripción en vivo de audio japonés en aplicaciones de escritorio, gracias a la API local de speech.cpp y al bajo coste de memoria.

## Benchmarks y rendimiento

Precisión medida con speech-bench el 2026-12-02 sobre asr-ja-bench v1.1: 18.318 utterances (23,4 horas) de cinco test sets públicos, puntuadas con jacer 1.2.0 y CER ponderada por horas de cada conjunto.

| Tipo | Tamano | Memoria pico | CER | CER con variantes ortograficas |
|---|---|---|---|---|
| F16 | 1,24 GB | 1,35 GB | 7,23 % | 3,93 % |
| Q8_0 | 0,66 GB | 0,77 GB | 7,23 % | 3,93 % |
| Q6_K | 0,51 GB | 0,62 GB | 7,23 % | 3,94 % |
| Q5_K | 0,43 GB | 0,53 GB | 7,20 % | 3,92 % |
| Q4_K | 0,36 GB | 0,46 GB | 7,50 % | 4,01 % |

Velocidad medida con speech-bench el 2026-10-10 sobre las primeras 100 utterances del test de japonés de Common Voice 8.0, en F16 y con una petición en caliente cada vez:

| Dispositivo | Mediana | p90 |
|---|---|---|
| Apple M5, Metal | 0,052 s | 0,073 s |
| RTX 2080, Vulkan | 0,040 s | 0,066 s |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 1,35 GB en F16, 0,77 GB en Q8_0, 0,62 GB en Q6_K, 0,53 GB en Q5_K y 0,46 GB en Q4_K (memoria pico de una petición medida en Apple M5 con Metal).
- GPU recomendadas: cualquier GPU con soporte Vulkan o Metal; se han validado RTX 2080 (Vulkan) y Apple M5 (Metal). No se documentan requisitos para A100 o H100, aunque por tamaño caben holgadamente.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs con 2 GB o más de memoria; incluso Q4_K funciona en CPU.
- Opciones de despliegue: exclusivamente speech.cpp 0.7.0 o superior (Q8_0, Q6_K, Q5_K y Q4_K requieren 0.8.0 o superior). No funciona en llama.cpp, LM Studio, Ollama ni otros lectores de GGUF genéricos.
- Latencia y throughput: mediana de 0,040 s por utterance en RTX 2080 con Vulkan y 0,052 s en Apple M5 con Metal, sobre utterances de Common Voice 8.0; el throughput agregado no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-tdt_ctc-0.6b-ja-GGUF (este) | 619 M | no disponible | CER 7,23 % (F16/Q8_0) | cc-by-4.0 | Hugging Face, solo speech.cpp |
| nvidia/parakeet-tdt_ctc-0.6b-ja | 619 M | no disponible | referencia de la conversión; texto idéntico a NeMo en las pruebas | no disponible en la información | Hugging Face, formato NeMo |
| Haas-ja-v1.0 | no disponible | no disponible | usado como referencia de puntuación CER en la model card | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas como Whisper large-v3 o modelos ASR japoneses de otros autores.

## Limitaciones y advertencias

- Solo reconoce japonés; el campo `language` de la petición únicamente se valida contra `ja`.
- El formato GGUF es propio de speech.cpp: no se puede cargar en llama.cpp, Ollama, LM Studio ni en herramientas GGUF genéricas.
- Requiere speech.cpp 0.7.0 o superior, y las cuantizaciones Q8_0, Q6_K, Q5_K y Q4_K exigen 0.8.0 o superior.
- La validación de exactitud frente a NeMo se hizo sobre tres utterances de FLEURS; el resto de la evaluación es CER agregada, no una comparación utterance a utterance.
- Riesgo de alucinación inherente a los modelos ASR: en audio con ruido, solapamiento de voces o vocabulario especializado puede generar texto plausible pero incorrecto.
- La CER con variantes ortográficas aceptadas sube al 3,93-4,01 %, lo que indica sensibilidad a la normalización del texto de referencia.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base de NVIDIA antes de desplegarlo en producción.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento del modelo original.
- El repositorio tiene 4,4 GB e incluye cinco cuantizaciones y ficheros JSON de metadatos; la descarga por defecto es Q8_0 (F16 en speech.cpp 0.8.3 y anteriores).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sakasegawa/parakeet-tdt_ctc-0.6b-ja-GGUF
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Repositorio speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación FastConformer en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/fastconformer.md
- Documentación de la línea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Dataset de evaluación asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
