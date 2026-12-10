# Reubencf/konkani-whisper-stt

## Resumen

Konkani Whisper STT es un adaptador LoRA de rango 64 entrenado sobre el checkpoint base `unsloth/whisper-large-v3` para reconocimiento automatico del habla (ASR) en konkani goano escrito en alfabeto romano (Romi). Lo desarrolla el usuario Reubencf y resuelve un problema de cobertura linguistica: el konkani es una lengua indoaria con unos dos millones de hablantes y presencia marginal en los corpus de entrenamiento de los sistemas ASR comerciales. El adaptador anade capacidad de transcripcion sin duplicar los pesos del modelo base, que se carga por separado.

El modelo se entreno durante una epoca sobre 18.825 clips de voz sintetica generada con una unica voz y transcripciones corregidas por maquina, a partir del dataset `Reubencf/goan-konkani-fola-tts`. La validacion final reporta un WER del 40,95 % y un CER del 9,53 % sobre 128 clips sinteticos reservados, metricas que el propio autor advierte que no corresponden a hablantes naturales. El adaptador ocupa 0,1 GB y se distribuye en formato safetensors mediante la libreria PEFT.

Su relevancia es doble: por un lado, documenta un caso de adaptacion de bajo coste de Whisper large-v3 a una lengua de bajos recursos; por otro, expone con transparencia las limitaciones de entrenar exclusivamente con voz sintetica, lo que lo convierte en un punto de partida reproducible mas que en un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre Whisper large-v3 (transformer encoder-decoder) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; los pesos base no se incluyen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper large-v3 usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Konkani (gom, Romi); el autor indica uso del token de idioma marathi como proxy |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Whisper large-v3, un transformer encoder-decoder disenado para transcripcion de audio con ventanas de 30 segundos. El entrenamiento emplea LoRA de rango 64, lo que congela los pesos base y solo actualiza las matrices de baja dimension insertadas en las capas de atencion y proyeccion. Se realizo una unica epoca sobre 18.825 clips, con 4.707 pasos de optimizador completados, usando la libreria Unsloth para acelerar el ajuste.

Los datos proceden integramente de sintesis de voz con una sola voz y transcripciones corregidas automaticamente, sin etiquetas vocales. El autor indica explicitamente que los ejemplos de validacion y test no se incluyeron en el entrenamiento. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion principal es metodologica: demostrar que un adaptador de rango 64 puede desplazar el comportamiento de Whisper hacia una lengua ausente de su entrenamiento original, a costa de depender de datos sinteticos y de un token de idioma aproximado.

## Capacidades

- Transcripcion de voz a texto en konkani goano escrito en alfabeto romano.
- Reconocimiento de audio de hasta 30 segundos por ventana, con posibilidad de concatenar ventanas para audios mas largos.
- Salida de transcripciones en texto plano, sin etiquetas vocales ni puntuacion especial.
- Uso del token de idioma marathi como aproximacion para forzar la decodificacion en konkani.
- Capacidad multilingue heredada del modelo base (Whisper large-v3), aunque el adaptador esta especializado en konkani.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de entrevistas y testimonios en konkani goano: util para proyectos de documentacion linguistica donde se necesita texto plano de grabaciones de campo, aceptando revision humana posterior por el WER elevado.
- Subtitulado de contenido audiovisual en Romi: el adaptador puede generar subtitulos preliminares para videos en konkani que luego un hablante nativo corrige, reduciendo el tiempo de transcripcion manual.
- Archivado de patrimonio oral: digitalizacion de canciones, cuentos y tradiciones orales con una primera pasada automatica sobre la que se construye un corpus anotado.
- Prototipado de asistentes de voz para la comunidad konkani: integracion en demos de Speech-to-Text + TTS como el Space publicado por el autor, para validar viabilidad antes de invertir en datos reales.
- Investigacion en ASR de bajos recursos: punto de partida reproducible para experimentar con aumentacion de datos, fine-tuning con hablantes reales o comparacion de estrategias de adaptacion LoRA.
- Evaluacion de pipelines de sintesis a transcripcion: el modelo sirve para medir la calidad de voces TTS en konkani mediante transcripcion automatica de la salida sintetica, ya que fue entrenado en ese dominio.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| WER | 40,95 % | 128 clips sinteticos de una sola voz, reservados |
| CER | 9,53 % | 128 clips sinteticos de una sola voz, reservados |

No se han publicado resultados sobre hablantes naturales ni comparaciones con otros sistemas ASR en la informacion disponible. El autor advierte que estas metricas no son representativas de voz humana real.

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero requiere cargar Whisper large-v3 completo (aproximadamente 1.550 millones de parametros, unos 3 GB en fp16).
- VRAM estimada: 6-8 GB en fp16 para inferencia con el modelo base; 3-4 GB con cuantizacion de 8 bits; 2-3 GB en 4 bits.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para fp16; A100 o H100 solo necesarias para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, con el modelo base en fp16 o cuantizado.
- Opciones de despliegue: transformers con PEFT, vLLM (soporte de adaptadores LoRA), TGI, o exportacion a GGUF para llama.cpp/Ollama si se fusiona el adaptador con el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Konkani Whisper STT (este) | Adaptador sobre 1.550 M | 30 s por ventana | Konkani (Romi) | No disponible | Hugging Face |
| Whisper large-v3 | 1.550 M | 30 s por ventana | 99 idiomas (sin konkani explicito) | MIT | OpenAI, Hugging Face |
| Whisper small | 244 M | 30 s por ventana | 99 idiomas | MIT | OpenAI, Hugging Face |
| MMS (Meta) | 1.000 M (segun variante) | Variable | Mas de 1.100 idiomas | CC-BY-NC | Hugging Face |

La comparativa es aproximada: no se dispone de resultados de benchmarks de este adaptador frente a alternativas sobre voz natural. Whisper large-v3 sin adaptar no cubre konkani de forma fiable, y MMS incluye konkani pero con licencia no comercial en algunas variantes.

## Limitaciones y advertencias

- Entrenado exclusivamente con voz sintetica de una sola voz: el rendimiento sobre hablantes naturales es desconocido y probablemente muy inferior al reportado.
- WER del 40,95 % incluso en el dominio sintetico: no apto para transcripcion sin revision humana.
- Uso del token de idioma marathi como proxy: puede inducir sesgos hacia el marathi en la decodificacion.
- Transcripciones corregidas por maquina: posibles errores sistematicos heredados del proceso de correccion.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Sin datos sobre sesgos demograficos, acentos regionales ni variedades del konkani distintas de la goana.
- Riesgo de alucinacion en pasajes de silencio o ruido, comun en modelos Whisper.
- Dependencia del modelo base `unsloth/whisper-large-v3`: hay que cargar ambos y respetar la licencia del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reubencf/konkani-whisper-stt
- Dataset de entrenamiento: https://huggingface.co/datasets/Reubencf/goan-konkani-fola-tts
- Demo (STT y TTS): https://huggingface.co/spaces/Reubencf/konkani-speech-stt-tts
- Modelo base: https://huggingface.co/unsloth/whisper-large-v3
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Paper de LoRA: https://arxiv.org/abs/2106.09685
