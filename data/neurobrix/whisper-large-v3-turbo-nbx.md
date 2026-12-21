# Neurobrix/whisper-large-v3-turbo-nbx

## Resumen

Neurobrix/whisper-large-v3-turbo-nbx es un fine-tune del modelo de reconocimiento automatico del habla Whisper large-v3-turbo de OpenAI, publicado por Neurobrix y empaquetado para su ejecucion con su runtime propio basado en Triton (libreria `neurobrix`). El modelo hereda la arquitectura encoder-decoder transformer de Whisper y el checkpoint de partida de OpenAI, y se distribuye como un artefacto optimizado para inferencia local (STT) con kernels Triton, lo que apunta a reducir dependencias y mejorar el rendimiento en GPU sin salir del ecosistema local.

El checkpoint ocupa 5,1 GB en el repositorio de Hugging Face, lo que es coherente con un modelo de la familia large de Whisper en precision alta (los pesos originales de large-v3-turbo rondan los 809 M de parametros). Se distribuye bajo licencia MIT, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face, y esta etiquetado como tarea `automatic-speech-recognition`.

Su relevancia actual radica en que Whisper large-v3-turbo es el checkpoint de referencia para transcripcion multilingue de alta calidad con coste de decodificacion reducido frente a large-v3, y esta variante ofrece un camino de despliegue alternativo (Neurobrix/Triton) para quienes necesitan inferencia local controlada, sin depender de la pila de PyTorch estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper large-v3-turbo) |
| Parametros totales | No disponible en la informacion proporcionada (checkpoint base Whisper large-v3-turbo, ~809 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper opera sobre ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en la model card (el checkpoint base Whisper large-v3-turbo soporta multilingue) |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de 5,1 GB, libreria `neurobrix`; probablemente safetensors/binarios propios, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un encoder-decoder transformer disenado para reconocimiento automatico del habla. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel, que el encoder transforma en representaciones y el decoder convierte en tokens de texto de forma autoregresiva. La variante `turbo` de large-v3 reduce el numero de capas del decoder respecto a large-v3, lo que disminuye la latencia de decodificacion manteniendo la calidad del encoder.

Sobre el entrenamiento original de OpenAI (datos de audio multilingue a gran escala, con supervision debil y tareas auxiliares como deteccion de idioma y traduccion), Neurobrix aplica un fine-tune y un empaquetado especifico para su runtime `neurobrix`, con kernels Triton para ejecucion local. No se dispone en la informacion proporcionada de detalles sobre el dataset de fine-tune, el numero de tokens de audio utilizados, ni si hubo tecnicas de alineacion o RLHF (en Whisper no es habitual). Tampoco se documentan innovaciones tecnicas adicionales mas alla del empaquetado y la integracion con Triton.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en modo offline/local.
- Transcripcion multilingue y traduccion de audio a texto en ingles (capacidades heredadas del checkpoint base Whisper large-v3-turbo; la model card no detalla la lista de idiomas).
- Deteccion de idioma y segmentacion con marcas de tiempo (capacidades estandar de Whisper, no confirmadas explicitamente en la informacion proporcionada).
- Ejecucion mediante kernels Triton a traves de la libreria `neurobrix`, orientada a inferencia local en GPU.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido (etiquetas think): es un modelo exclusivamente STT.

## Casos de uso

- Transcripcion de reuniones y videollamadas: el modelo convierte grabaciones en texto con marcas de tiempo, adecuado para actas automaticas y busqueda sobre el contenido hablado gracias a la calidad del checkpoint large-v3-turbo.
- Subtitulado automatico de video: generacion de subtitulos en multiples idiomas y traduccion al ingles, util en pipelines de postproduccion donde se requiere inferencia local sin enviar audio a la nube.
- Atencion al cliente con analitica de llamadas: transcripcion masiva de grabaciones de call center para alimentar sistemas de analisis de sentimiento y control de calidad, con la ventaja de que el modelo corre en infraestructura propia.
- Dictado y notas de voz en aplicaciones de productividad: integracion en apps de escritorio o moviles con GPU local para convertir voz en texto sin conexion, reduciendo latencia y coste por uso.
- Documentacion clinica o legal: transcripcion de consultas o vistas orales donde la confidencialidad exige procesamiento local y no se puede depender de APIs externas.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en eventos o clases, desplegando el modelo en una GPU consumer o de servidor cercana.
- Pipeline de datos para entrenamiento de modelos de lenguaje: conversion de corpus de audio (podcasts, entrevistas) a texto para construir datasets, aprovechando la licencia MIT para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, Whisper large-v3-turbo en fp16 requiere del orden de 2-3 GB de VRAM, y en fp32 alrededor de 3-4 GB, mas el overhead de activaciones y del runtime.
- GPU recomendadas: no especificadas por el autor. Por tamano del checkpoint, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de servidor como A100 o H100 para alto throughput.
- Compatibilidad con GPU consumer: previsiblemente si, dado que el modelo base cabe en GPUs de 6-8 GB o superiores; no confirmado por el autor.
- Opciones de despliegue: la libreria `neurobrix` con kernels Triton es el camino documentado por el autor. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (Whisper no es un modelo de texto puro, por lo que vLLM/llama.cpp no aplican directamente; si aplicarian servidores STT como faster-whisper o WhisperX, aunque no estan confirmados para este empaquetado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Notas |
|---|---|---|---|---|
| Neurobrix/whisper-large-v3-turbo-nbx | ~809 M (heredado) | Ventanas de 30 s | MIT | Fine-tune con runtime Triton propio, acceso gated |
| openai/whisper-large-v3-turbo | ~809 M | Ventanas de 30 s | MIT | Checkpoint base oficial, ecosistema PyTorch/Transformers |
| openai/whisper-large-v3 | ~1,55 B | Ventanas de 30 s | MIT | Mayor calidad, mayor coste de decodificacion |
| faster-whisper (CTranslate2) | ~809 M (turbo) | Ventanas de 30 s | MIT (modelo base) | Implementacion optimizada de referencia para produccion |

No se dispone de datos de rendimiento comparativo especificos de esta variante frente a los modelos anteriores.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que anade friccion a pipelines automatizados.
- La model card no documenta el dataset de fine-tune ni los idiomas efectivamente soportados; el comportamiento multilingue se asume heredado del checkpoint base pero no esta verificado.
- Riesgo de alucinacion inherente a Whisper en audio con ruido, silencios largos o dominios muy especializados (terminologia medica, jerga tecnica).
- Dependencia de la libreria `neurobrix` y de kernels Triton: el despliegue esta atado a un runtime poco extendido, con menor comunidad y soporte que Transformers o faster-whisper.
- Licencia MIT favorable al uso comercial, pero conviene revisar las condiciones del acceso gated y los terminos del modelo base de OpenAI.
- No se documentan cuantizaciones disponibles ni formatos alternativos (GGUF, ONNX), lo que limita opciones de despliegue en entornos sin GPU o con VRAM reducida.
- El modelo es exclusivamente STT: no sirve para generacion de texto, razonamiento ni tareas multimodales mas alla del audio.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/whisper-large-v3-turbo-nbx
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper (referencia del checkpoint base): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper de OpenAI: https://github.com/openai/whisper
