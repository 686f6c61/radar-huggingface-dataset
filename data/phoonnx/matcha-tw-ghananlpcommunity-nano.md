# Phoonnx/matcha-tw-ghananlpcommunity-nano

## Resumen

matcha-tw-ghananlpcommunity-nano es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Matcha-TTS, desarrollado originalmente por GhanaNLP a partir del modelo upstream ghananlpcommunity/nano-twi. El modelo ha sido empaquetado por Phoonnx para su uso con la libreria ONNX del mismo nombre, lo que permite su ejecucion en Python y en el ecosistema OVOS. Su proposito es generar voz sintetica en idioma twi (codigo ISO `tw`), una lengua hablada principalmente en Ghana.

El modelo se distribuye en formato ONNX dentro de la libreria phoonnx, con un tamano de repositorio de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos ligeros "nano". La entrada de texto se realiza mediante fonemas espeak en alfabeto IPA, lo que requiere la instalacion de espeak-ng para el front-end de texto. La licencia es MIT, lo que facilita su uso tanto en investigacion como en produccion.

Su relevancia actual radica en la escasez de modelos TTS de calidad para lenguas minoritarias africanas como el twi, y en la facilidad de despliegue que ofrece el empaquetado ONNX con integracion directa en asistentes de voz basados en OVOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (basada en flow matching y transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion ONNX) |
| Idiomas soportados | tw (twi) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Matcha-TTS es una arquitectura de sintesis de voz que combina modelos de flow matching con un encoder-decoder de tipo transformer para generar espectrogramas mel a partir de fonemas. A diferencia de los modelos TTS autorregresivos, Matcha-TTS emplea un enfoque de generacion no autoregresivo basado en ODE (ordinary differential equations) para el modelado acustico, lo que permite una sintesis rapida y determinista. El modelo concreto aqui descrito es la version "nano" del proyecto nano-twi de GhanaNLP, optimizada para un tamano reducido.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no proporciona estos datos. El modelo se distribuye como un artefacto ONNX ya entrenado, empaquetado por Phoonnx junto con el front-end de texto basado en scriptconv y el fonemizador espeak. La innovacion principal del empaquetado es la integracion del pipeline completo (normalizacion de texto, fonemizacion y sintesis) en una libreria unica que funciona tanto en Python como en OVOS.

## Capacidades

- Sintesis de voz a partir de texto en idioma twi (twi), con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Generacion de audio mediante la arquitectura Matcha-TTS con decodificacion no autoregresiva.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Uso programatico en Python mediante `TTSModelManager` y la API `voice.synthesize_wav(text, wav_file)`.
- Soporte de multiples voces dentro de phoonnx, con esta voz identificada como `ghananlpcommunity/nano-twi`.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento, al tratarse de un modelo TTS puro.

## Casos de uso

- Asistentes de voz en twi: el modelo puede integrarse en asistentes domesticos basados en OVOS para responder en twi, usando el plugin `ovos-tts-plugin-phoonnx` y seleccionando la voz en `mycroft.conf`.
- Lectura de noticias y contenidos en twi: dado su reducido tamano (0,1 GB) y su licencia MIT, es adecuado para servicios de lectura automatica de articulos o boletines en esta lengua.
- Accesibilidad para hablantes de twi: conversion de texto a voz para personas con discapacidad visual o dificultades de lectura, con despliegue local sin dependencia de servicios en la nube.
- Sistemas de anuncios publicos o kioscos: sintesis de mensajes pregrabados o dinamicos en twi para entornos con conectividad limitada, gracias a la ejecucion ONNX local.
- Investigacion en TTS para lenguas minoritarias: sirve como punto de partida o baseline para experimentos de sintesis en twi y otras lenguas ghanesas, con la posibilidad de comparar con el modelo upstream nano-twi.
- Prototipado rapido de aplicaciones de voz: la instalacion via `pip install --pre phoonnx` y la API sencilla permiten integrar TTS en twi en prototipos en pocos minutos.
- Educacion y aprendizaje de la lengua: generacion de audio para materiales didacticos de twi, con la advertencia de que la calidad depende del front-end espeak y puede presentar errores de pronunciacion con espyak.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,1 GB, por lo que la huella de memoria es reducida y probablemente inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: no se especifican; por el tamano del modelo, es probable que funcione en CPU y en GPU de gama baja, aunque no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada explicitamente, pero el reducido tamano sugiere que cabria en GPUs de consumo como RTX 3060 o superiores; no obstante, no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| matcha-tw-ghananlpcommunity-nano | no disponible | no disponible | tw | MIT | ONNX | Hugging Face (Phoonnx) |
| ghananlpcommunity/nano-twi (upstream) | no disponible | no disponible | tw | MIT | no disponible | Hugging Face |
| Otros modelos Matcha-TTS de la coleccion Phoonnx | no disponible | no disponible | varias | MIT (segun coleccion) | ONNX | Hugging Face (coleccion Matcha-TTS) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta el idioma twi (`tw`); no es multilingue y no se debe esperar calidad en otras lenguas.
- La calidad de la sintesis depende del front-end espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Es necesario instalar espeak-ng por separado (`apt install espeak-ng`) o el extra `phoonnx[espeak]` para el correcto funcionamiento.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre el riesgo de alucinacion en la sintesis (aunque en TTS el riesgo se manifiesta como pronunciacion incorrecta o artefactos).
- No se documentan limitaciones de contexto ni de longitud de texto de entrada; se desconoce el maximo de caracteres por sintesis.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo upstream nano-twi y de las dependencias (espeak-ng, scriptconv) para produccion.
- El modelo esta marcado como "nano", lo que implica un compromiso entre tamano y calidad; no se han publicado metricas objetivas de calidad (MOS, WER) en la informacion disponible.
- La fecha de creacion indicada (2026-11-14) es futura respecto a la fecha actual, lo que puede indicar un error en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/matcha-tw-ghananlpcommunity-nano
- Modelo upstream: https://huggingface.co/ghananlpcommunity/nano-twi
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
