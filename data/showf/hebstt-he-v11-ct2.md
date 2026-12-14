# showf/hebstt-he-v11-ct2

## Resumen

HebSTT Hebrew telephone model (v11, CTranslate2) es un modelo de reconocimiento automatico del habla (ASR) en hebreo, especializado en audio telefonico real de 8 kHz. Lo desarrolla el autor independiente showf y parte de un ajuste fino sobre `ivrit-ai/whisper-large-v3-turbo`, el modelo Whisper large-v3-turbo adaptado al hebreo por ivrit.ai. El modelo resuelve un problema concreto: el rendimiento degradado de los sistemas ASR genericos cuando la senal procede de llamadas telefonicas, con ancho de banda limitado, ruido de linea y locuciones cortas.

La relevancia actual del modelo radica en su orientacion a produccion: se distribuye en formato CTranslate2 float16 (~1,6 GB), esta pensado para faster-whisper y funciona en una GPU consumer de 12 GB como la RTX 3060. Segun el autor, esta en servicio diario en un sistema de buzón de voz telefonico desde el 12 de diciembre de 2026. La arquitectura subyacente es la de Whisper large-v3-turbo (transformer encoder-decoder con aproximadamente 809 millones de parametros), reentrenada con unas 75 horas de audio telefonico hebreo.

El modelo esta publicado bajo licencia Apache-2.0, igual que su modelo base, y solo soporta hebreo. Su interes para desarrolladores es doble: por un lado, demuestra una mejora medible en CER sobre audio telefonico real (de 7,33 % a 5,31 % global); por otro, ofrece un ejemplo de empaquetado listo para despliegue con faster-whisper y una heuristica practica para detectar transcripciones poco fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), exportado a CTranslate2 |
| Parametros totales | ~809 millones (heredados del modelo base Whisper large-v3-turbo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s tipica de Whisper; no explicitada en la model card) |
| Tipos de cuantizacion | float16 (unico formato publicado, ~1,6 GB) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `ivrit-ai/whisper-large-v3-turbo`, que a su vez deriva de la arquitectura Whisper large-v3-turbo de OpenAI: un transformer encoder-decoder con atencion estandar, disenado originalmente para transcripcion multilingue y traduccion. La innovacion de la variante turbo es la reduccion del numero de capas del decoder, lo que baja el coste de inferencia manteniendo calidad cercana a large-v3. El autor no detalla hiperparametros de entrenamiento (learning rate, epochs, estrategia de congelacion de capas) ni si hubo etapas de RLHF o DPO; en ASR supervisado estos pasos no son habituales.

Los datos de entrenamiento son unas 75 horas de audio telefonico hebreo: 14.669 dictados y 7.500 comandos de voz, con transcripciones verificadas dos veces, mas 1.173 muestras de silencio para que el modelo aprenda a no alucinar texto sobre ruido de linea. El audio y las transcripciones son privados y no se han publicado; solo se distribuye el modelo. La evaluacion reportada se hizo con `beam_size=5` y `vad_filter=True`, y el autor documenta una heuristica de produccion: si la log-probabilidad media del resultado cae por debajo de -0,30, la transcripcion debe tratarse como incierta.

## Capacidades

- Transcripcion de voz a texto en hebreo sobre audio telefonico de 8 kHz (buzon de voz, dictados, comandos de voz).
- Manejo de dictados cortos (menos de 5 s) con mejora notable de CER (de 4,96 % a 2,18 %).
- Reconocimiento de comandos de voz en menus telefonicos (10 menus evaluados).
- Robustez frente a ruido de linea: cero inserciones inventadas en 200 clips de ruido puro sin habla.
- Deteccion de silencio efectiva gracias a las 1.173 muestras de silencio incluidas en el entrenamiento.
- Integracion con faster-whisper y filtro VAD (`vad_filter=True`).
- Senal de confianza mediante log-probabilidad media para derivar transcripciones dudosas a un segundo motor.
- No soporta otros idiomas, vision, audio de alta fidelidad, tool calling ni razonamiento multi-paso.

## Casos de uso

- Buzon de voz telefonico automatizado: el modelo transcribe dictados de llamadas reales de 8 kHz con un CER del 5,31 %, adecuado para generar resumenes o tickets a partir de mensajes de voz.
- Comandos de voz en IVR: con un CER del 5,37 % en menus telefonicos, permite enrutar llamadas por voz ("facturacion", "soporte") sin depender de DTMF.
- Transcripcion de dictados cortos: la mejora del 56 % en clips de menos de 5 s lo hace apto para notas rapidas y confirmaciones habladas.
- Servicio self-hosted con HebSTT: despliegue en un solo clic sobre GPU alquilada (Vast.ai) para equipos que necesitan ASR hebreo sin enviar audio a terceros.
- Filtrado de calidad en pipelines: usando el umbral de log-probabilidad -0,30, se pueden marcar transcripciones inciertas y derivarlas a revision humana o a un segundo motor ASR.
- Preprocesado para analitica de call centers: transcripcion masiva de grabaciones telefonicas hebreas para busqueda, clasificacion y cumplimiento normativo.
- Accesibilidad telefonica: subtitulado en tiempo casi real de llamadas para personas con discapacidad auditiva en entornos de habla hebrea.

## Benchmarks y rendimiento

Resultados publicados por el autor (CER, menor es mejor; `beam_size=5`, `vad_filter=True`, mismo audio para ambos modelos):

| Conjunto de prueba | Clips | ivrit.ai turbo oficial | HebSTT v11 | Cambio |
|---|---:|---:|---:|---:|
| Dictados telefonicos reales, todos | 1.374 | 7,33 % | 5,31 % | -28 % |
| Dictados cortos (< 5 s) | 63 | 4,96 % | 2,18 % | -56 % |
| Dictados largos (>= 5 s) | 558 | 7,51 % | 5,37 % | -28 % |
| Comandos de voz (10 menus) | 753 | 6,80 % | 5,37 % | -21 % |
| Eval humana de ivrit.ai, 8 kHz | 71 | 3,53 % | 3,46 % | aproximadamente igual |
| Ruido de linea puro (sin habla) | 200 | 0 inventados | 0 inventados | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR. No hay datos de WER sobre LibriSpeech ni sobre otros corpus publicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2-3 GB en float16 para los pesos (~1,6 GB) mas overhead de runtime; el autor indica que funciona en una tarjeta de 12 GB (RTX 3060) "con espacio de sobra".
- GPU recomendadas: RTX 3060 12 GB como minimo practico segun el autor; RTX 4090, A100 o H100 para mayor throughput o despliegues concurrentes.
- Cabe en GPU consumer: si, al menos en RTX 3060 12 GB; previsiblemente tambien en tarjetas de 8 GB, aunque el autor no lo confirma.
- Opciones de despliegue: faster-whisper (recomendado), CTranslate2 directamente, servidor HebSTT (un clic en Vast.ai). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| HebSTT v11 (este) | ~809 M | 30 s (tipico Whisper) | he | Apache-2.0 | CTranslate2 | Especializado en telefono 8 kHz; CER 5,31 % en su test set |
| ivrit-ai/whisper-large-v3-turbo | ~809 M | 30 s (tipico Whisper) | he | Apache-2.0 | safetensors / CT2 | Modelo base; CER 7,33 % en el mismo test set telefonico |
| Whisper large-v3-turbo (OpenAI) | ~809 M | 30 s | multilingue | MIT | safetensors / CT2 | Generico; sin ajuste especifico a hebreo ni a telefono |
| faster-whisper (runtime) | - | - | - | MIT | CTranslate2 | No es un modelo, es el motor de inferencia recomendado |

La comparativa directa solo es posible con el modelo base, ya que el autor no publica comparaciones con otros ASR hebreos (por ejemplo, modelos de ivrit.ai de mayor tamano o soluciones comerciales). Los datos de CER de la tabla de benchmarks son del propio autor y no han sido replicados de forma independiente.

## Limitaciones y advertencias

- Solo soporta hebreo; no transcribe otros idiomas ni cambia de idioma dinamicamente.
- Entrenado especificamente para audio telefonico de 8 kHz; su rendimiento en audio de alta fidelidad (16 kHz o superior) no esta documentado y podria ser inferior al del modelo base.
- El conjunto de evaluacion es propio del autor y no ha sido validado por terceros; los CER reportados deben tomarse como indicativos.
- Riesgo de alucinacion en audio con ruido o habla solapada; el autor mitiga con muestras de silencio y con el umbral de log-probabilidad -0,30, pero no elimina el riesgo.
- Sesgos desconocidos: no se documenta composicion demografica de los hablantes del corpus de entrenamiento (acentos, edades, genero), por lo que el sesgo por subgrupo es no disponible.
- Los datos de entrenamiento son privados y no reproducibles; no es posible auditar el corpus ni replicar el ajuste fino.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Whisper conviene revisar las condiciones del modelo base y de ivrit.ai.
- El modelo se publico en diciembre de 2026 y tiene 0 descargas y 1 like en Hugging Face; no hay evidencia de adopcion amplia ni de mantenimiento a largo plazo.
- No se documentan hiperparametros de entrenamiento ni versiones intermedias, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/showf/hebstt-he-v11-ct2
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Repositorio HebSTT: https://github.com/showf68/hebstt
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- ivrit.ai: https://ivrit.ai
