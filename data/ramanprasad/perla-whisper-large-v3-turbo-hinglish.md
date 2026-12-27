# ramanprasad/perla-whisper-large-v3-turbo-hinglish

## Resumen

Perla Ears es un ajuste fino mediante LoRA fusionado del modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo`, desarrollado por el usuario `ramanprasad` para el asistente personal de codigo abierto Perla. El modelo esta especializado en transcripcion de voz en tiempo real de romanizado hinglish (mezcla de hindi y ingles escrita en alfabeto latino) y de ingles con acento indio, orientado a vocabulario tecnico de desarrolladores y comandos de asistente.

El fine-tuning se realizo con LoRA de rango 32 y alpha 64 sobre las capas de atencion y MLP del encoder y del decoder, con un total de 4.286 enunciados de entrenamiento extraidos de dos datasets publicos mas un conjunto propio de comandos de voz y vocabulario de ingenieria de software. El resultado principal reportado es una reduccion del WER en el conjunto de test de `MUCS-Hinglish` desde el 86,40 por ciento del modelo base hasta el 42,15 por ciento, una mejora de 44,25 puntos.

Su relevancia actual radica en que el reconocimiento de habla code-switched hindi-ingles sigue siendo un punto debil de Whisper en entornos reales de desarrollo, y este adaptador ofrece una mejora documentada sobre un modelo base muy extendido, publicado con licencia MIT y en formato MLX y safetensors para ejecucion local en hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con adaptador LoRA fusionado sobre `openai/whisper-large-v3-turbo` |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; tamano del repo: 1,6 GB) |
| Parametros activos | no aplicable (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio nativa de Whisper-large-v3-turbo, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (`hi`), ingles (`en`), con enfasis en hinglish romanizado e ingles con acento indio |
| Licencia | MIT |
| Formato de pesos | safetensors y MLX |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para ASR, y aplica un ajuste fino con LoRA de rango 32 y alpha 64 sobre las capas de atencion y MLP tanto del encoder como del decoder. Segun la model card, el adaptador se ha fusionado con los pesos base. El entrenamiento se llevo a cabo durante 3 epocas en `bfloat16` nativo sobre una NVIDIA L4, con gradient checkpointing y una tasa de aprendizaje cosenoidal de 1,5e-4.

Los datos de entrenamiento suman 4.286 enunciados: 3.200 enunciados tecnicos reales de desarrolladores indios en hinglish procedentes de `dianavdavidson/MUCS-Hinglish` (IIT Bombay Spoken Tutorials), 680 enunciados de ingles conversacional limpio y ruidoso de `addyo07/noisy-hinglish-asr`, y 406 comandos de voz multihablante (voces masculinas y femeninas indias) con vocabulario de Perla y de ingenieria de software, entre ellos `Hey Perla`, `Colab`, `VRAM`, `LoRA`, `Docker`, `git push`, `agy` y `Claude Code`. Se aplico un 15 por ciento de aumento estocastico con ruido de sala entre 12 y 22 dB de SNR. No se menciona el uso de RLHF ni de DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR/STT) en tiempo real para hinglish romanizado e ingles con acento indio.
- Transcripcion de vocabulario tecnico de desarrollador: terminos de ML, contenedores, control de versiones y herramientas de asistente.
- Deteccion de comandos de activacion del asistente (`Hey Perla`).
- Soporte multilingue limitado a hindi e ingles en un mismo enunciado (code-switching).
- Robustez frente a ruido de sala en un rango de 12 a 22 dB de SNR gracias al aumento aplicado en entrenamiento.
- Orientado a ejecucion local mediante la libreria MLX.
- No se documenta soporte de tool calling, agentes, vision, audio multimodal ni modo de razonamiento.

## Casos de uso

- Dictado de codigo y notas tecnicas: el modelo transcribe enunciados de desarrolladores indios en hinglish con terminologia de programacion, lo que permite dictar nombres de variables, comandos de shell y conceptos de ML sin cambiar de idioma.
- Interfaz de voz para asistentes personales: la inclusion de 406 comandos de activacion y de vocabulario especifico de Perla lo hace adecuado para la escucha de palabras clave en un asistente local.
- Documentacion de reuniones de ingenieria en equipos indios: la reduccion del WER sobre habla code-switched (de 86,40 a 42,15 por ciento en MUCS-Hinglish) mejora la calidad de las transcripciones de reuniones mixtas hindi-ingles.
- Subtitulacion de tutoriales educativos: los datos de IIT Bombay Spoken Tutorials del conjunto de entrenamiento cubren el dominio de videos educativos tecnicos en hinglish, escenario natural para este adaptador.
- Transcripcion en entornos con ruido: el aumento con ruido de sala de 12 a 22 dB de SNR esta pensado para oficinas, laboratorios o puestos de trabajo con ruido ambiental.
- Inferencia local en Mac: el formato MLX y la licencia MIT permiten desplegar un pipeline de dictado local en Apple Silicon sin enviar audio a servicios externos.
- Generacion de subtitulos para contenido de formacion tecnica: su orientacion a vocabulario SWE reduce errores en terminos como `Docker`, `LoRA` o `VRAM`.

## Benchmarks y rendimiento

| Modelo | Conjunto | WER |
|---|---|---|
| `openai/whisper-large-v3-turbo` (base) | MUCS-Hinglish, test, 60 clips | 86,40 % |
| Perla Whisper-large-v3-turbo Hinglish (este modelo) | MUCS-Hinglish, test, 60 clips | 42,15 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 1,6 GB y el recuento de parametros no esta verificado, por lo que no debe inferirse el consumo de memoria a partir de esos datos.
- GPU recomendadas: no disponibles; el autor indica que el entrenamiento se realizo en una NVIDIA L4.
- Ejecucion en GPU de consumo: no disponible.
- Opciones de despliegue: MLX (libreria declarada del repositorio) y safetensors como formato de pesos; no se documentan otros motores como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles, aunque la model card describe el modelo como orientado a reconocimiento en tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Perla Whisper-large-v3-turbo Hinglish | Fine-tune LoRA de Whisper-large-v3-turbo | hi, en (hinglish) | MIT | Safetensors, MLX |
| `openai/whisper-large-v3-turbo` | Modelo base ASR | Multilingue | MIT | Safetensors, varias librerias |
| `openai/whisper-large-v3` | Modelo ASR de mayor tamano | Multilingue | MIT | Safetensors, varias librerias |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto o rendimiento con otras alternativas especializadas en hinglish distintas del modelo base.

## Limitaciones y advertencias

- El ajuste se ha limitado a 3.200, 680 y 406 enunciados respectivamente; el volumen de datos por dominio es reducido y puede no generalizar fuera de vocabulario tecnico y comandos del asistente.
- La evaluacion publicada se basa en un unico conjunto de 60 clips de `MUCS-Hinglish`; no hay evaluacion independiente en otros corpus.
- Idiomas restringidos a hindi e ingles; no se ha validado el rendimiento en otras lenguas aunque el modelo base sea multilingue.
- No se documentan sesgos especificos, pero los datos de entrenamiento proceden mayoritariamente de hablantes indios en dominios tecnicos.
- Riesgo de alucinacion propio de Whisper en audio ruidoso o en segmentos con musica o silencios; no se documentan mitigaciones especificas.
- El recuento de parametros no esta verificado y el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria.
- La model card no detalla la ventana de contexto de audio efectiva, los tipos de cuantizacion disponibles ni requisitos de memoria; estas cifras no deben suponerse.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero debe conservarse el aviso de copyright de la licencia.

## Enlaces

- Modelo en Hugging Face: [ramanprasad/perla-whisper-large-v3-turbo-hinglish](https://huggingface.co/ramanprasad/perla-whisper-large-v3-turbo-hinglish)
- Modelo base: [openai/whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo)
- Dataset de entrenamiento 1: `dianavdavidson/MUCS-Hinglish` (IIT Bombay Spoken Tutorials)
- Dataset de entrenamiento 2: `addyo07/noisy-hinglish-asr`
- Libreria declarada: MLX
