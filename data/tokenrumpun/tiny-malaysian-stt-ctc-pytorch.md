# tokenrumpun/Tiny-Malaysian-STT-CTC-PyTorch

## Resumen

Tiny Malaysian STT CTC es un modelo de reconocimiento automático del habla (ASR) de tipo zipformer con cabecera CTC, empaquetado en formato PyTorch con pesos safetensors. Es una conversión directa del checkpoint original de Scicom International (Scicom-intl/Tiny-Malaysian-STT-CTC), publicada por el usuario tokenrumpun. El modelo resuelve la transcripción de audio en malayo con salida en minúsculas/mayúsculas y con puntuación, y añade cobertura para inglés, chino y tamil, los cuatro idiomas del ecosistema malasio.

Con 36,8 millones de parámetros y un tamaño de repositorio de 0,1 GB, se trata de un modelo deliberadamente compacto orientado a despliegue en entornos con recursos limitados (edge, CPU, dispositivos móviles) y a inferencia de baja latencia. La ventana de audio práctica es de hasta unos 30 segundos por clip a 16 kHz, con decodificación CTC voraz.

Su relevancia actual radica en que ofrece una alternativa en PyTorch nativo (sin depender del runtime ONNX de sherpa-onnx) manteniendo prácticamente idéntico rendimiento: 14,62 % de WER y 5,66 % de CER frente a 14,60 % y 5,65 % del checkpoint int8 original, sobre un benchmark malasio de 820 clips. La licencia Apache 2.0 facilita su uso comercial e integración en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 con cabecera CTC (zipformer2_ctc) |
| Parametros totales | 36.822.179 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de hasta ~30 s por clip a 16 kHz (no es contexto de texto) |
| Tipos de cuantizacion | fp32 en este paquete; el checkpoint original upstream se distribuye en int8 ONNX |
| Idiomas soportados | malayo (ms), ingles (en), chino (zh), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32); el original upstream en ONNX int8 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer2, una variante de conformer/transformer con downsampling por etapas que reduce la longitud de la secuencia a lo largo del codificador y aplica atención con ventanas de contexto variables en cada etapa. La salida del codificador se proyecta mediante una capa lineal sobre un vocabulario de 6877 unidades BPE y se decodifica con CTC (Connectionist Temporal Classification) de forma voraz. El paquete incluye los módulos `zipformer.py`, `scaling.py`, `subsampling.py` y `encoder_interface.py` necesarios para reconstruir el grafo en PyTorch.

No se dispone en la información proporcionada de detalles sobre el número de horas de audio, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de aumento de datos, especaugment o regularización tipo dropout. Tampoco se documenta el uso de RLHF/DPO (no aplica a un modelo ASR). La innovación destacable es el empaquetado en safetensors fp32 con scripts de inferencia autocontenidos, que permite ejecutar el modelo sin depender de sherpa-onnx y manteniendo una precisión equivalente al formato int8 original.

## Capacidades

- Transcripción de voz a texto en malayo, inglés, chino y tamil.
- Salida con mayúsculas, minúsculas y puntuación (cased and punctuated).
- Decodificación CTC voraz sobre clips de hasta ~30 s a 16 kHz.
- Vocabulario de 6877 unidades BPE que cubre los cuatro idiomas.
- Manejo de etiquetas no verbales como `[laugh]` (se eliminan en la evaluación del benchmark).
- Lectura de dígitos como palabras en malayo ("1" → "satu").
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Subtitulado automático de vídeo y audio en malayo: el modelo transcribe clips de hasta 30 s con puntuación, adecuado para generar subtítulos SRT en pipelines de postproducción.
- Transcripción de reuniones y llamadas en centros de contacto malasios: con 36,8 M de parámetros puede ejecutarse en CPU y procesar flujos por segmentos, reduciendo costes frente a APIs en la nube.
- Asistentes de voz embebidos en dispositivos móviles o IoT: el tamaño de 0,1 GB y la inferencia en fp32/int8 permiten desplegarlo en hardware con poca memoria.
- Indexación y búsqueda de archivos de audio: transcripción masiva de grabaciones para alimentar motores de búsqueda o sistemas de gestión documental.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos multilingües (ms/en/zh/ta).
- Análisis de contenido audiovisual para moderación o clasificación: la transcripción permite aplicar NLP posterior sobre el texto extraído.
- Investigación lingüística y evaluación de ASR de bajo recurso: el benchmark público de 820 clips permite reproducir y comparar resultados de forma estandarizada.

## Benchmarks y rendimiento

Evaluado sobre el benchmark malasio de 820 clips (dataset `Revolab/ASR-Benchmark-Public`), decodificación voraz, puntuación eliminada y dígitos convertidos a palabras en malayo:

| Checkpoint | WER (%) | CER (%) |
|---|---|---|
| int8 ONNX via sherpa-onnx (upstream) | 14,60 | 5,65 |
| Este paquete PyTorch (fp32) | 14,62 | 5,66 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto en la información disponible, ya que el modelo no realiza tareas de lenguaje general.

## Requisitos de hardware

- VRAM estimada: ~150 MB en fp32 (36,8 M parámetros × 4 bytes), ~40 MB en int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para lotes grandes, cualquier GPU con ≥1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas, incluidas integradas.
- Opciones de despliegue: PyTorch nativo con `inference.py`, sherpa-onnx (formato ONNX int8 upstream), torchaudio para carga de audio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a ASR).
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño reducido sugiere latencias de decenas de milisegundos por clip en CPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER (benchmark malasio) | Licencia | Formato |
|---|---|---|---|---|---|
| Tiny Malaysian STT CTC (este) | 36,8 M | ms, en, zh, ta | 14,62 | Apache 2.0 | safetensors fp32 |
| Scicom-intl/Tiny-Malaysian-STT-CTC (upstream) | 36,8 M | ms, en, zh, ta | 14,60 | Apache 2.0 | ONNX int8 |
| Whisper small (referencia) | 244 M | multilingüe | no disponible | MIT | safetensors, GGUF |
| Whisper tiny (referencia) | 39 M | multilingüe | no disponible | MIT | safetensors, GGUF |

No se dispone de resultados de WER de Whisper sobre el mismo benchmark malasio en la información proporcionada; la comparación con Whisper se ofrece solo por tamaño y licencia. El modelo upstream es funcionalmente idéntico y solo difiere en el formato de pesos.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo CTC, puede generar texto plausible en segmentos con ruido o silencio; no hay mecanismo de confianza por token expuesto en la documentación.
- Sesgos: el entrenamiento se centra en malasio y en el benchmark de Scicom/Revolab; el rendimiento en variedades dialectales o acentos no malasios puede degradarse.
- Limitación de contexto: clips de más de ~30 s requieren segmentación previa; no gestiona audio largo de forma nativa.
- Idiomas: aunque declara en, zh y ta, la evaluación solo se reporta en malayo; el rendimiento en los otros idiomas no está verificado.
- Licencia: Apache 2.0 permite uso comercial, pero el crédito del modelo pertenece a Scicom International; conviene revisar los términos del checkpoint original.
- Producción: el paquete es una conversión de terceros (tokenrumpun) con 0 descargas y 0 likes en el momento de la ficha; no hay garantía de mantenimiento ni de soporte.
- El repositorio no incluye datos de entrenamiento ni instrucciones de fine-tuning; solo inferencia.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/tokenrumpun/Tiny-Malaysian-STT-CTC-PyTorch
- Modelo original upstream: https://huggingface.co/Scicom-intl/Tiny-Malaysian-STT-CTC
- Dataset de benchmark: https://huggingface.co/datasets/Revolab/ASR-Benchmark-Public
- sherpa-onnx (runtime alternativo): https://github.com/k2-fsa/sherpa-onnx
- jiwer (métrica WER/CER): https://github.com/jitsi/jiwer
