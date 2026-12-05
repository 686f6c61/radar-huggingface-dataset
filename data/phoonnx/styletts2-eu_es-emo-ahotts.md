# Phoonnx/styletts2-eu_es-emo-ahotts

## Resumen

styletts2-eu_es-emo-ahotts es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por el centro HiTZ (Universidad del Pais Vasco) y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en euskera (variante eu-ES) en audio, partiendo de una representacion fonemica en alfabeto IPA generada por el fonemizador AhoTTS.

El modelo se distribuye como un paquete ONNX ligero (0,3 GB de repositorio) que incluye seis voces predefinidas organizadas en tres estados emocionales (happy, neutral, sad) para dos hablantes (antton y maider). Su proposito es ofrecer sintesis de voz expresiva y controlable en euskera dentro del ecosistema OVOS/phoonnx, un entorno de asistentes de voz open source.

Su relevancia radica en cubrir una lengua de bajos recursos como el euskera con un modelo TTS neuronal de calidad y licencia Apache-2.0, permitiendo su integracion tanto en aplicaciones Python como en asistentes de voz basados en Mycroft/OVOS mediante el plugin ovos-tts-plugin-phoonnx. El modelo esta etiquetado como text-to-speech y su idioma declarado es unicamente `eu`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (sintesis de voz neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | euskera (`eu`, variante `eu-ES`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas AhoTTS en alfabeto IPA |
| Tamano del repositorio | 0,3 GB |
| Voces incluidas | 6 (antton/maider x happy/neutral/sad) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura StyleTTS2, un sistema de sintesis de voz neuronal que combina un codificador de estilo y un decodificador basado en difusion para generar audio expresivo. StyleTTS2 se caracteriza por separar el contenido linguistico del estilo prosodico, lo que permite controlar la emocion y el timbre de la voz de forma independiente. En este caso, el modelo upstream es HiTZ/StyleTTS2-eu_emo, entrenado por el centro HiTZ para euskera con control emocional.

El empaquetado de Phoonnx convierte el modelo original a formato ONNX para su ejecucion con la libreria phoonnx. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados por el fonemizador AhoTTS (AhoTTSPhonemizer de scriptconv_copyleft.phonemizers.eu). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning por preferencias.

## Capacidades

- Sintesis de voz en euskera (eu-ES) a partir de texto normalizado y convertido a fonemas IPA.
- Control emocional mediante seleccion de voz: estados happy, neutral y sad para dos hablantes (antton y maider).
- Generacion de audio en formato WAV mediante la API de phoonnx (`voice.synthesize_wav`).
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto a fonemas mediante la libreria scriptconv.
- Ejecucion en formato ONNX, lo que facilita el despliegue en entornos Python sin dependencias de frameworks de deep learning pesados.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en euskera: integracion en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz en `mycroft.conf` para que el asistente responda en euskera con la emocion deseada.
- Lectura de noticias o articulos: conversion de texto escrito a audio para aplicaciones de accesibilidad o podcasts automatizados en euskera, eligiendo la voz neutral para un tono informativo.
- Sistemas de navegacion o avisos hablados: generacion de mensajes cortos y dinamicos en euskera con la voz adecuada al contexto (por ejemplo, happy para confirmaciones, neutral para instrucciones).
- Audiolibros y contenido educativo: sintesis de textos largos con control de emocion para narrativas, usando las voces antton o maider segun el personaje.
- Prototipado de interfaces conversacionales: uso de la API Python de phoonnx para generar respuestas de voz en pruebas de usabilidad o demos de producto en euskera.
- Investigacion en TTS para lenguas de bajos recursos: base para experimentos de sintesis expresiva en euskera, con licencia Apache-2.0 que permite modificacion y redistribucion.
- Generacion de contenido multimedia: creacion de locuciones para videos, anuncios o juegos con distintos estados emocionales sin necesidad de grabacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,3 GB, por lo que el modelo en ONNX es ligero y probablemente quepa en GPU consumer con pocos GB de VRAM, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible. Al ser un modelo ONNX de 0,3 GB, es plausible su ejecucion en CPU y en GPUs de gama media, pero no se especifica.
- Cabe en consumer GPU: probablemente si, dado el tamano reducido del repositorio, aunque no se confirma.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Voces / emociones | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| styletts2-eu_es-emo-ahotts (este) | StyleTTS2 | eu | 6 (2 hablantes x 3 emociones) | Apache-2.0 | ONNX | Hugging Face, phoonnx |
| HiTZ/StyleTTS2-eu_emo | StyleTTS2 | eu | no disponible en detalle | Apache-2.0 | no disponible | Hugging Face |
| Otros modelos StyleTTS2 de la coleccion Phoonnx | StyleTTS2 | varios | variable | variable | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta euskera (eu-ES); no es multilingue y no debe usarse con texto en otros idiomas.
- La entrada debe ser fonemas IPA generados por el fonemizador AhoTTS; un texto mal normalizado o fuera del dominio fonetico del euskera puede producir audio incorrecto.
- No se dispone de informacion sobre sesgos, calidad subjetiva (MOS) ni robustez ante textos complejos, numeros o siglas.
- Riesgo de alucinacion acustica o pronunciacion erronea en palabras desconocidas o prestamos no cubiertos por el fonemizador.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream HiTZ/StyleTTS2-eu_emo y de las dependencias (scriptconv, AhoTTS) antes de desplegar en produccion.
- El modelo esta empaquetado para phoonnx; su uso fuera de esta libreria requiere adaptar el grafo ONNX y el front-end de texto.
- El numero de descargas (152) y likes (0) es bajo, lo que sugiere poca validacion comunitaria; conviene realizar pruebas propias antes de adoptarlo.
- No se han publicado benchmarks objetivos de calidad de sintesis en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-eu_es-emo-ahotts
- Modelo upstream: https://huggingface.co/HiTZ/StyleTTS2-eu_emo
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
