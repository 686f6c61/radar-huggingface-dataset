# Saystroke/whisper-tiny.en-gguf

## Resumen
Saystroke/whisper-tiny.en-gguf es una redistribución en formato GGUF del modelo de reconocimiento automático del habla openai/whisper-tiny.en, convertido por terceros (Handy) y empaquetado por Saystroke para su uso en la aplicación homónima mediante el runtime transcribe.cpp. Se trata de una variante cuantizada a Q8_0 del modelo Whisper Tiny orientado exclusivamente al inglés, con 37.776.736 parámetros (aproximadamente 38M) y un tamaño de descarga de 45,9 MB.

El modelo resuelve la tarea de transcripción de voz a texto en inglés y está pensado para inferencia local en el ordenador del usuario, con soporte de marcas de tiempo. Su relevancia radica en permitir transcripción offline sin GPU dedicada gracias a su tamaño reducido y a la cuantización INT8, aunque su precisión y cobertura idiomática son limitadas al ser la variante más pequeña de la familia Whisper y solo entrenada para inglés.

El pipeline declarado en el Hub es automatic-speech-recognition y el idioma soportado es únicamente en. La licencia es Apache-2.0, heredada del modelo base de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, variante tiny), segun el modelo base openai/whisper-tiny.en |
| Parametros totales | 37.776.736 (aproximadamente 38M) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio de 30 segundos en la arquitectura Whisper original) |
| Tipos de cuantizacion | Q8_0 (INT8), formato GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero whisper-tiny.en-Q8_0.gguf) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion GGUF del checkpoint openai/whisper-tiny.en de OpenAI, que emplea la arquitectura Whisper: un transformer encoder-decoder diseñado para tareas de reconocimiento automático del habla, con procesamiento de audio en ventanas de 30 segundos y salida de tokens de texto. La variante tiny es la de menor tamaño de la familia Whisper, con 38M de parametros, y la sufijacion `.en` indica que fue entrenada especificamente para transcripcion en ingles en lugar de multilingue.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas como RLHF o DPO. La conversion a GGUF la realizo Handy y el repositorio Saystroke la redistribuye sin cambios; el runtime objetivo es transcribe.cpp, orientado a inferencia local. Los pesos estan cuantizados a Q8_0, lo que reduce el tamano en disco a 45,9 MB respecto al modelo original.

## Capacidades
- Transcripcion de voz a texto en ingles (automatic-speech-recognition).
- Generacion de marcas de tiempo (feature "timestamps" declarada en la model card).
- Inferencia local en el ordenador del usuario mediante transcribe.cpp, sin dependencia de servicios en la nube.
- Tratamiento de audio en ventanas de 30 segundos propio de la arquitectura Whisper (caracteristica heredada del modelo base).
- No dispone de modo de razonamiento, vision, tool calling ni capacidad de agente; es un modelo estrictamente de ASR.
- No hay soporte multilingue: solo ingles.

## Casos de uso
- Dictado por voz en aplicaciones de escritorio: el usuario graba voz y obtiene la transcripcion al detener la grabacion gracias a la integracion nativa con la aplicacion Saystroke y al runtime transcribe.cpp.
- Subtitulado rapido de grabaciones en ingles: la funcionalidad de timestamps permite generar marcas temporales para alinear el texto con el audio en herramientas de edicion o notas.
- Notas de reunion locales y privadas en ingles: al ejecutarse en local con 45,9 MB, el audio no sale del equipo, lo que encaja en entornos con requisitos de privacidad.
- Transcripcion de comandos o mensajes cortos en pipelines embebidos: el bajo consumo de memoria permite integrarlo en scripts o utilidades CLI que procesen grabaciones breves.
- Prototipado de sistemas ASR: su tamano reducido y la facilidad de despliegue con formatos GGUF lo hacen adecuado para validar flujos de voz a texto antes de invertir en modelos mayores.
- Accesibilidad en aplicaciones: conversion de voz a texto en tiempo diferido para personas con dificultades de escritura en interfaces en ingles.

## Benchmarks y rendimiento
Datos publicados por el autor (heredados de la medicion upstream de Handy, no reproducidos de forma independiente por Saystroke):

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 5,72 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo exclusivamente ASR.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: aproximadamente 46 MB para los pesos en Q8_0, mas memoria adicional para el motor transcribe.cpp y los buffers de audio segun la model card.
- GPU recomendadas: no se especifican; al tratarse de un modelo de 38M de parametros y cuantizacion INT8, es apto para inferencia en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GPU integradas) e incluso en CPU; no requiere acelerador dedicado.
- Opciones de despliegue: transcribe.cpp (runtime objetivo declarado) y la aplicacion Saystroke; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/whisper-tiny.en-gguf (Q8_0) | 37,8M | No disponible | WER 5,72 % en LibriSpeech test-clean | Apache-2.0 | Hugging Face (GGUF) |
| openai/whisper-tiny.en | 38M | No disponible | No disponible en la informacion | Apache-2.0 | Hugging Face (checkpoint original) |
| handy-computer/whisper-tiny.en-gguf | 38M | No disponible | WER 5,72 % en LibriSpeech test-clean (medicion upstream) | Apache-2.0 | Hugging Face (GGUF) |

El modelo es una copia sin cambios de la conversion de Handy, por lo que se comporta de forma equivalente a ambos en calidad y requisitos. No se dispone de datos comparativos frente a otros tamanos de Whisper (base, small, medium) en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta ingles; no es adecuado para transcripcion en castellano ni en otros idiomas.
- La variante tiny es la menos precisa de la familia Whisper; el WER de 5,72 % en LibriSpeech test-clean corresponde a audio limpio de lectura, y el rendimiento empeorara con ruido, acentos o audio espontaneo.
- Riesgo de alucinacion de texto en pasajes de silencio o audio ininteligible, comportamiento tipico de Whisper en modelos pequenos.
- Saystroke no ha reproducido de forma independiente las metricas de calidad; los datos provienen de mediciones upstream de Handy.
- La licencia Apache-2.0 aplica al modelo, es distinta de la licencia MIT de la aplicacion Saystroke; conviene conservar los avisos de atribucion (fichero NOTICE) y verificar el SHA-256 publicado si se integra en produccion.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado por el Hub es 0,0 GB pese a que la model card indica 45,9 MB de descarga, lo que sugiere que el almacenamiento de artefactos puede no estar reflejado en las estadisticas del Hub.
- No hay informacion disponible sobre latencia, throughput ni requisitos de version del runtime transcribe.cpp.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Saystroke/whisper-tiny.en-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/whisper-tiny.en-gguf/resolve/main/whisper-tiny.en-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/whisper-tiny.en-gguf/blob/main/LICENSE
- Creditos/atribucion: https://huggingface.co/Saystroke/whisper-tiny.en-gguf/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz del autor: https://huggingface.co/Saystroke/speech-models
- Modelo base original: https://huggingface.co/openai/whisper-tiny.en
- Mediciones upstream (Handy): https://huggingface.co/handy-computer/whisper-tiny.en-gguf/blob/becb8bcb804405dc97b380a523d9975888820986/README.md
