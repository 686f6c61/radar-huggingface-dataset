# rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-female-en

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-female-en es un ajuste fino (fine-tune) de un solo hablante del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-Base de Qwen, publicado por el usuario rohitdiwane en Hugging Face. Su proposito es generar voz femenina en ingles a partir de texto, especializada en la voz de Linda Johnson (corpus LJSpeech). El modelo parte de una base de aproximadamente 906 millones de parametros en formato safetensors y se distribuye bajo licencia Apache 2.0.

El ajuste se realizo sobre 600 fragmentos aleatorios (alrededor de una hora de audio) del corpus LJSpeech 1.1, remuestreados de 22,05 kHz a 24 kHz, con 570 clips de entrenamiento y 30 de validacion. Es un modelo de nicho, con 79 descargas y 1 like en el momento de la consulta, pensado para probar la personalizacion de voz sobre la arquitectura Qwen3-TTS mas que para produccion a gran escala.

Su relevancia radica en que demuestra el flujo de trabajo de fine-tuning de un TTS open source de tamano compacto (0,6B) para clonar o fijar una voz concreta, algo util para desarrolladores que quieran evaluar la adaptacion de modelos de voz con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (text-to-speech), etiqueta `qwen3_tts`; detalles internos no disponibles |
| Parametros totales | 905.788.672 (~0,6B segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 24 kHz (el dataset se remuestreo de 22,05 a 24 kHz) |
| Tamano del repositorio | 2,5 GB |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-Base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-TTS-12Hz-0.6B-Base, un sistema de sintesis de voz de Qwen. La informacion disponible no detalla la arquitectura interna (tipo de decoder, mecanismo de atencion, representacion acustica), por lo que esos datos figuran como no disponibles. El identificador "12Hz" sugiere una tasa de frames o tokens acusticos de 12 Hz, pero no se confirma en la documentacion proporcionada.

El entrenamiento consistio en un fine-tune supervisado sobre el corpus LJSpeech 1.1 (dominio publico), que contiene una unica hablante en ingles, Linda Johnson, leyendo textos de no ficcion de LibriVox. Se usaron 600 clips aleatorios de los 13.100 disponibles (aproximadamente una hora de audio), divididos en 570 de entrenamiento y 30 de validacion, remuestreados a 24 kHz. Los hiperparametros fueron: batch size 4, acumulacion de gradiente 4, learning rate 1e-5 y 5 epocas. El checkpoint publicado corresponde a la epoca 4 (contando desde 0), con perdida de entrenamiento de 1,346 y perdida de validacion de 2,375. La seleccion del checkpoint se hizo "escuchando" las muestras, sin evaluacion formal. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de texto.
- Generacion de voz femenina de un unico hablante (voz de Linda Johnson / LJSpeech).
- API de generacion con voz personalizada mediante `generate_custom_voice(text=..., speaker=..., language=...)`.
- Salida de audio en formato WAV a 24 kHz (segun el ejemplo de uso con `soundfile`).
- No se documentan capacidades de vision, audio de entrada, tool calling, agentes, razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- Capacidad multilingue limitada al ingles (`language: en`).

## Casos de uso

- Audiolibros y narracion de textos: el modelo esta ajustado sobre lecturas de no ficcion de LibriVox, por lo que es adecuado para narrar articulos, capitulos o documentacion en ingles con una voz femenina consistente.
- Prototipado de asistentes de voz: integrado mediante la libreria `qwen_tts`, permite generar respuestas habladas en ingles para validar interfaces conversacionales antes de invertir en un TTS comercial.
- Generacion de avisos y locuciones: frases cortas como avisos de horarios o indicaciones ("The meeting starts at nine thirty...") pueden sintetizarse rapidamente para sistemas de megafonia o notificaciones.
- Accesibilidad: conversion de contenido textual a audio para personas con discapacidad visual o para consumo en movilidad, siempre que el contenido este en ingles.
- Evaluacion de fine-tuning de TTS: sirve como referencia para desarrolladores que quieran replicar el proceso de adaptar Qwen3-TTS a una voz concreta con un dataset pequeno (una hora de audio).
- Pruebas de calidad de voz en pipelines de datos: permite generar muestras controladas para comparar metricas subjetivas o entrenar clasificadores de audio con voz sintetica.
- Educacion e investigacion: ejemplo reproducible de ajuste fino de un modelo de 0,6B con hiperparametros documentados, util en cursos o experimentos de sintesis de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento (1,346) y validacion (2,375) en la epoca 4, y no incluye metricas formales como MOS, WER ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~906 millones de parametros en bfloat16, el peso del modelo ronda los 1,8 GB; el repositorio completo ocupa 2,5 GB. A modo orientativo, la inferencia en bfloat16 requeriria del orden de 2-4 GB de VRAM, aunque el dato no esta confirmado en la documentacion.
- GPU recomendadas: el ejemplo de la model card usa `device_map="cuda:0"` con `dtype=torch.bfloat16`, sin especificar modelo de GPU. No se indican GPU recomendadas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: por el tamano del modelo es probable que quepa en GPU de consumo con suficiente VRAM, pero no se documenta ni se confirma.
- Opciones de despliegue: la unica via documentada es la libreria `qwen_tts` (`Qwen3TTSModel.from_pretrained`) con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparaciones publicadas en la informacion proporcionada. La siguiente tabla recoge unicamente los datos estructurales conocidos frente a la base de la que deriva; el resto de alternativas de TTS open source no se han evaluado en esta ficha por falta de datos.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-female-en | ~906M | no disponible | en | Apache 2.0 | safetensors |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | ~0,6B (segun nombre) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Un solo hablante: el modelo solo genera la voz femenina de Linda Johnson; no soporta cambio de hablante ni voces multiples.
- Dataset de entrenamiento muy pequeno (600 clips, ~1 hora), lo que limita la cobertura de estilos, emociones y prosodia.
- Sobreajuste probable: la perdida de validacion aumento durante el entrenamiento (2,375 en la epoca 4), segun reconoce el autor.
- Sin evaluacion formal: no se realizo una evaluacion de escucha estructurada (MOS u otras metricas); la seleccion del checkpoint fue subjetiva.
- Idioma unico: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion acustica o artefactos en textos fuera de dominio (numeros, siglas, nombres propios) no evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la calidad ni sobre derechos de la voz clonada; el dataset LJSpeech es de dominio publico, lo que reduce el riesgo legal, aunque conviene verificar el uso de la voz sintetizada en contextos comerciales.
- Advertencia de produccion: al ser un fine-tune de nicho con 79 descargas y 1 like, no hay evidencia de robustez en produccion; se recomienda validar con muestras propias antes de desplegarlo.
- No se documentan cuantizaciones ni formatos alternativos, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-female-en
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Dataset LJSpeech 1.1: https://keithito.com/LJ-Speech-Dataset/
- Muestras de audio: https://huggingface.co/rohitdiwane/Qwen3-TTS-12Hz-0.6B-Base-female-en/resolve/main/samples/sample0.wav (y sample1.wav, sample2.wav en la misma ruta)
