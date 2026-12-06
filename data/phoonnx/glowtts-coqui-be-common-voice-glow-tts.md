# Phoonnx/glowtts-coqui-be-common-voice-glow-tts

## Resumen

Glow-TTS belorruso es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS original de Coqui, empaquetado en formato ONNX por Phoonnx para su uso con su libreria de inferencia TTS. El modelo convierte texto en belorruso (`be-BY`) en espectrogramas mel, que posteriormente son transformados en audio por el vocoder HiFi-GAN `hifigan-be_by-common`, descargado automaticamente junto con la voz. El repositorio ocupa aproximadamente 0,1 GB y esta pensado para despliegue ligero en entornos Python y en el asistente de voz OVOS.

El modelo no es un transformer autorregresivo ni un LLM: es un sistema TTS de dos etapas (acustica + vocoder) con arquitectura Glow-TTS, un modelo normalizador de flujo basado en acoplamientos afines y alineamiento monotono. El front-end de texto utiliza el fonemizador `GraphemePhonemizer` de la libreria scriptconv, es decir, trabaja directamente sobre grafemas sin conversion fonetica explicita.

Su relevancia es limitada pero concreta: cubre una lengua de bajos recursos (belorruso) con un modelo de Coqui ya entrenado sobre Common Voice, ahora redistribuido en ONNX para inferencia sin dependencia del framework original de Coqui TTS. Es una pieza util para integraciones de voz multilingue en asistentes open source, no para tareas de razonamiento o generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico de flujo normalizador) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, sin ventana definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | belorruso (`be-BY`) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo de flujo normalizador que aprende una transformacion invertible entre la distribucion del espectrograma mel y una distribucion latente gaussiana, guiada por un alineamiento monotono aprendido (Monotonic Alignment Search). A diferencia de los TTS autorregresivos tipo Tacotron, permite sintesis paralela y por tanto inferencia rapida. El modelo original fue entrenado por Coqui sobre el corpus Common Voice en belorruso, tal como indica el nombre del checkpoint upstream (`tts_models--be--common-voice--glow-tts`).

El pipeline completo consta de dos componentes: el modelo Glow-TTS genera el espectrograma mel a partir de la secuencia de grafemas, y el vocoder HiFi-GAN `hifigan-be_by-common` lo convierte en forma de onda de audio. Phoonnx ha exportado el modelo a ONNX y lo ha empaquetado con su propia libreria de inferencia, eliminando la dependencia del framework Coqui TTS en tiempo de ejecucion. No se dispone de informacion sobre el numero exacto de horas de entrenamiento, composicion del dataset ni si hubo ajuste fino adicional.

## Capacidades

- Sintesis de voz a partir de texto en belorruso (`be-BY`), con salida en formato WAV.
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a audio mediante HiFi-GAN.
- Entrada basada en grafemas: normalizacion y conversion de texto a traves de scriptconv (`GraphemePhonemizer`).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en ONNX, sin necesidad del framework Coqui TTS.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No soporta vision ni audio de entrada (es un modelo unidireccional texto a voz).
- Capacidad multilingue limitada al belorruso; no se documentan otras lenguas.

## Casos de uso

- Asistentes de voz en belorruso: integracion como motor TTS en OVOS o en cualquier aplicacion Python que necesite leer texto en `be-BY`, con salida WAV directa.
- Lectura de contenido web o documentos: conversion de articulos, noticias o textos administrativos en belorruso a audio para accesibilidad o consumo pasivo.
- Sistemas de anuncios y avisos automatizados: generacion de locuciones para transporte publico, aeropuertos o comercios en regiones belorrusas, con inferencia rapida al ser un modelo de flujo paralelo.
- Prototipado de interfaces conversacionales: su tamano reducido (0,1 GB) y formato ONNX permiten desplegarlo en entornos con recursos limitados para pruebas de voz.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla en belorruso en aplicaciones de escritorio o moviles con backend ONNX.
- Investigacion en TTS de bajos recursos: punto de partida o baseline para comparar con modelos neuronales mas modernos en belorruso, o para experimentar con el front-end de grafemas de scriptconv.
- Integracion en pipelines de audio por lotes: generacion masiva de ficheros WAV a partir de guiones de texto, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio completo ocupa 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050 o superior, RTX 3060, RTX 4090) acelera la inferencia pero no es necesaria.
- Cabe en GPU consumer: si, en cualquier modelo actual e incluso en hardware integrado.
- Opciones de despliegue: phoonnx (libreria Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime como backend subyacente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la arquitectura Glow-TTS (sintesis paralela) se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx glowtts-coqui-be-common-voice | Glow-TTS + HiFi-GAN | be-BY | no aplica | CC-BY-SA 4.0 | ONNX | Hugging Face (Phoonnx) |
| Coqui TTS `tts_models--be--common-voice--glow-tts` | Glow-TTS + HiFi-GAN | be-BY | no aplica | CC-BY-SA 4.0 | PyTorch (checkpoint Coqui) | GitHub Releases de Coqui |
| Otros TTS multilingues (p. ej. modelos VITS o Piper) | VITS / otros | variable | no aplica | variable | ONNX / otros | variable |

La comparativa directa con alternativas de la misma categoria es limitada: el modelo es esencialmente una reempaquetado ONNX del checkpoint original de Coqui, por lo que su principal diferencia frente al upstream es el formato de despliegue y la integracion con phoonnx/OVOS, no la calidad acustica. No se dispone de datos de benchmarks para comparar rendimiento objetivo con otros TTS en belorruso.

## Limitaciones y advertencias

- Modelo unicamente de sintesis de voz: no genera texto, no razona y no responde a prompts; no debe evaluarse como un LLM.
- Idioma restringido al belorruso (`be-BY`); el texto en otros idiomas producira una pronunciacion incorrecta o ininteligible.
- Entrada basada en grafemas: la calidad depende de la normalizacion de scriptconv y puede fallar con abreviaturas, numeros, siglas o caracteres especiales no contemplados.
- Riesgo de artefactos acusticos y prosodia limitada, habitual en modelos Glow-TTS entrenados sobre corpus de voz no profesional como Common Voice.
- Licencia CC-BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- No se documentan sesgos especificos, pero al entrenarse sobre Common Voice puede heredar desequilibrios de hablantes, acentos y genero del corpus.
- Sin datos publicados de benchmarks, latencia ni calidad subjetiva (MOS); cualquier evaluacion en produccion debe hacerse con pruebas propias.
- Dependencia del vocoder externo `hifigan-be_by-common`, descargado por phoonnx; sin el, el modelo solo produce espectrogramas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-coqui-be-common-voice-glow-tts
- Checkpoint upstream de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.16.6/tts_models--be--common-voice--glow-tts.zip
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-be_by-common
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
