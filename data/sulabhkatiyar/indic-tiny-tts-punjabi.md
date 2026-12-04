# sulabhkatiyar/indic-tiny-tts-punjabi

## Resumen

Indic Tiny TTS: Punjabi es un modelo de sintesis de voz (text-to-speech) de tamano muy reducido desarrollado por sulabhkatiyar, disenado especificamente para leer texto en escritura Gurmukhi (idioma punjabi). Con aproximadamente 22,5 millones de parametros segun la model card (aunque el recuento real de safetensors en el repositorio es de 8.933.001 parametros), el modelo ofrece dos voces, femenina y masculina, y esta pensado para ejecutarse en CPU sin necesidad de GPU.

El modelo forma parte de la coleccion INDIC TINY TTS MODELS, compuesta por 12 modelos pequenos, uno por idioma, que cubren 11 idiomas indios y el ingles indio. Resuelve el problema de la sintesis de voz accesible en dispositivos con recursos limitados, ofreciendo una alternativa ligera a modelos mucho mayores como IndicF5 (350,6 M) o indic-parler-tts (937,8 M) con una tasa de error de reconocimiento competitiva.

Su relevancia actual radica en su eficiencia: segun la model card, es unas 38 veces mas rapido que el tiempo real en un solo hilo de CPU Apple M1 y 7 veces en un hilo de CPU x86, con soporte tanto para PyTorch como para ONNX Runtime. Esta publicado bajo licencia CC-BY-4.0, lo que facilita su uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; pesos en safetensors y ONNX) |
| Parametros totales | 8.933.001 (safetensors); la model card indica 22,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Punjabi (pa) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (no se especifica si es un transformer, un VITS, un modelo acustico con vocoder integrado u otra variante). Lo que si se documenta es que el modelo se distribuye en formato safetensors y ONNX, y que funciona tanto con PyTorch como con ONNX Runtime en CPU y GPU.

Los datos de entrenamiento provienen del dataset sulabhkatiyar/indic-tts-mini-24k, que contiene las voces femenina y masculina en punjabi de AI4Bharat Rasa a 24 kHz, derivadas del dataset completo sulabhkatiyar/indic-tts-multilingual-prepared. Tambien se referencia el dataset ai4bharat/Rasa. No se indica el numero de tokens ni el volumen total de horas de audio empleadas, ni si hubo fases de RLHF o DPO (poco habituales en TTS). La innovacion principal es la compresion extrema del modelo manteniendo una calidad competitiva en terminos de tasa de error de caracteres (CER).

## Capacidades

- Sintesis de voz a partir de texto en escritura Gurmukhi (punjabi).
- Dos voces seleccionables: femenina (`voice="female"`) y masculina.
- Generacion de audio a 24 kHz.
- Inferencia en CPU sin GPU, con soporte para PyTorch y ONNX Runtime.
- Ejecucion en dispositivos de bajos recursos (on-device).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No se documentan capacidades multilingues mas alla del punjabi.
- No se documentan modos especiales como thinking, vision o audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones moviles punjabi: el modelo puede integrarse en apps Android o iOS para leer notificaciones, mensajes o articulos en Gurmukhi, ejecutandose en el propio dispositivo gracias a su bajo consumo y a su velocidad de 38x tiempo real en CPU M1.
- Sistemas de accesibilidad para personas con discapacidad visual: conversion de texto punjabi a voz en lectores de pantalla o dispositivos dedicados, sin necesidad de conexion a la nube ni GPU.
- Asistentes de voz embebidos: integracion en dispositivos IoT o de domotica que requieran respuestas habladas en punjabi con latencia baja y sin infraestructura de servidor.
- Audiolibros y contenido educativo: generacion de narraciones en punjabi para materiales didacticos, con seleccion de voz femenina o masculina segun el contexto.
- Anuncios y avisos automatizados: sintesis de avisos en estaciones, aeropuertos o comercios locales donde se requiera locucion en punjabi de forma dinamica.
- Prototipado rapido de interfaces de voz: gracias a su tamano reducido (repositorio de 0,2 GB) y a su licencia permisiva, es adecuado para pruebas de concepto y demos en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados de tasa de error de caracteres (CER, menor es mejor) en frases de noticias FLORES-200 (100 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 2,13 | — |
| ai4bharat/IndicF5 | 350,6 M | 1,90 | mismo |
| ai4bharat/vits_rasa_13 | 31,3 M | 2,66 | este modelo mejor |
| Indic-TTS (pa.zip) | 65,6 M | 3,01 | este modelo mejor |
| facebook/mms-tts-pan | 29,1 M | 3,16 | este modelo mejor |
| ai4bharat/indic-parler-tts | 937,8 M | 3,33 | este modelo mejor |
| VITS-OpenBible-Punjabi | 29,1 M | 5,39 | este modelo mejor |

Resultados en frases de test reservadas (299 frases):

| Modelo | Tamano | CER, % | Resultado frente a este modelo |
|---|---:|---:|---|
| Este modelo | 22,5 M | 6,94 | — |
| Indic-TTS (pa.zip) | 65,6 M | 12,34 | este modelo mejor |
| facebook/mms-tts-pan | 29,1 M | 13,57 | este modelo mejor |
| VITS-OpenBible-Punjabi | 29,1 M | 25,93 | este modelo mejor |
| ai4bharat/vits_rasa_13 | 31,3 M | 6,64 | mismo |

Comparativa con modelos mayores en las mismas frases reservadas: aproximadamente 125x mas rapido que ai4bharat/indic-parler-tts en T4, y misma tasa de error que ai4bharat/IndicF5 con 1/16 del tamano y unas 142x mas rapido en T4.

Velocidad:

| Hardware | Configuracion | Mas rapido que tiempo real | Factor de tiempo real |
|---|---|---:|---:|
| CPU x86 (Intel Xeon @ 2,20 GHz, 4 vCPU) | PyTorch, 1 hilo | 7x | 0,136 |
| Apple M1, CPU | PyTorch, 1 hilo | 38x | 0,026 |
| NVIDIA T4 GPU | PyTorch | 62x | 0,016 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecutarse en CPU y no requiere GPU.
- GPU recomendadas: NVIDIA T4 es suficiente (62x tiempo real); no se requieren GPU de gama alta.
- Cabe en cualquier CPU consumer (x86 o Apple Silicon); no necesita GPU dedicada.
- Opciones de despliegue: PyTorch y ONNX Runtime (documentados); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS de este tipo).
- Latencia y throughput: factor de tiempo real de 0,136 en 1 hilo x86, 0,026 en Apple M1 y 0,016 en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (FLORES-200) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 22,5 M (card) / 8,9 M (safetensors) | no disponible | 2,13 % | CC-BY-4.0 | Hugging Face |
| ai4bharat/IndicF5 | 350,6 M | no disponible | 1,90 % | no disponible | Hugging Face |
| facebook/mms-tts-pan | 29,1 M | no disponible | 3,16 % | no disponible | Hugging Face |
| ai4bharat/indic-parler-tts | 937,8 M | no disponible | 3,33 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta punjabi en escritura Gurmukhi; no se documentan otros idiomas ni transliteraciones.
- El recuento de parametros es inconsistente: la model card indica 22,5 M mientras que los safetensors suman 8.933.001; conviene verificar antes de dimensionar despliegues.
- La CER en frases reservadas (6,94 %) es notablemente superior a la de FLORES-200 (2,13 %), lo que sugiere degradacion con dominios distintos al de entrenamiento.
- No se documentan sesgos especificos, pero al entrenarse con voces de AI4Bharat Rasa puede heredar sesgos de ese corpus.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero puede producir pronunciaciones incorrectas en palabras fuera de dominio.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor y la licencia.
- No se documentan limitaciones de contexto (no aplica a TTS) ni restricciones adicionales de uso.
- La model card marca `inference: false`, lo que puede indicar que el widget de inferencia de Hugging Face no esta habilitado, no que el modelo no sea usable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-tiny-tts-punjabi
- Coleccion INDIC TINY TTS MODELS: https://huggingface.co/collections/sulabhkatiyar/indic-tiny-tts-models-6aeae36f954418631a68676d
- Dataset de entrenamiento: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-mini-24k
- Dataset preparado multilingue: https://huggingface.co/datasets/sulabhkatiyar/indic-tts-multilingual-prepared
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo IndicF5: https://huggingface.co/ai4bharat/IndicF5
- Modelo vits_rasa_13: https://huggingface.co/ai4bharat/vits_rasa_13
- Modelo indic-parler-tts: https://huggingface.co/ai4bharat/indic-parler-tts
- Modelo mms-tts-pan: https://huggingface.co/facebook/mms-tts-pan
- Repositorio Indic-TTS: https://github.com/AI4Bharat/Indic-TTS
