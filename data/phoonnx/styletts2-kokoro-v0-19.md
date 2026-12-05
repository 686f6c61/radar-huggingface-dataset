# Phoonnx/styletts2-kokoro-v0.19

## Resumen

styletts2-kokoro-v0.19 es un paquete ONNX del modelo de sintesis de voz Kokoro-82M (arquitectura StyleTTS2), desarrollado originalmente por hexgrad y empaquetado por Phoonnx para su uso con la libreria de TTS ONNX `phoonnx`. El modelo convierte texto en ingles (fonemas IPA generados por el fonemizador misaki_en) en audio de habla, y esta pensado para integrarse en pipelines de sintesis de voz ligeros, tanto en Python como en el asistente de voz OVOS.

El modelo resuelve el problema de desplegar TTS neuronal de calidad con un consumo de recursos reducido: el repositorio ocupa aproximadamente 0,1 GB, lo que facilita su ejecucion en CPU y en entornos con poca VRAM. Es relevante para desarrolladores que necesitan sintesis de voz local, sin dependencias de servicios en la nube, con una licencia permisiva Apache 2.0.

La ficha cubre la version v0.19 del modelo Kokoro empaquetada por Phoonnx, con once voces predefinidas en variantes en-GB y en-US. No se dispone de informacion detallada sobre el entrenamiento original en la documentacion proporcionada; los datos tecnicos se limitan a la arquitectura StyleTTS2 y al proceso de conversion a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (sintesis de voz neuronal) |
| Parametros totales | no disponible (el nombre del modelo upstream sugiere 82M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | ingles: en-GB y en-US |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura StyleTTS2, un sistema de sintesis de voz neuronal que combina un modelo acustico con control de estilo y un vocoder para generar formas de onda. La version empaquetada por Phoonnx es una conversion a ONNX del modelo Kokoro-82M de hexgrad (upstream `hexgrad/kLegacy/v0.19`), realizada a partir de la conversion publicada por onnx-community. El texto de entrada no se procesa de forma directa: se convierte primero a fonemas IPA mediante el fonemizador `misaki_en` de la libreria `scriptconv`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la documentacion proporcionada. La innovacion practica de este empaquetado es la conversion a ONNX, que permite ejecutar el modelo con el runtime de ONNX en lugar de requerir PyTorch, reduciendo el peso del despliegue y facilitando su integracion en el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles, con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante el fonemizador misaki_en.
- Once voces predefinidas: cinco femeninas en-US (af, af_bella, af_nicole, af_sarah, af_sky), dos masculinas en-US (am_adam, am_michael), dos femeninas en-GB (bf_emma, bf_isabella) y dos masculinas en-GB (bm_george, bm_lewis).
- Soporte de dos variantes de ingles: en-GB y en-US.
- Integracion con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion mediante runtime ONNX, sin dependencia de PyTorch.
- No se documentan capacidades de clonacion de voz, control emocional, multilingue mas alla del ingles ni tool calling.

## Casos de uso

- Asistente de voz local en OVOS: el modelo se instala como plugin de TTS (`ovos-tts-plugin-phoonnx`) y se selecciona la voz en `mycroft.conf`, permitiendo respuestas habladas sin conexion a servicios externos.
- Lectura de contenido en aplicaciones Python: mediante `TTSModelManager` y `voice.synthesize_wav`, se puede generar audio de articulos, notificaciones o mensajes para su reproduccion o almacenamiento.
- Sistemas de accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de asistencia, aprovechando el bajo peso del modelo (0,1 GB) para desplegarlo en equipos modestos.
- Automatizacion de avisos y alertas: generacion de mensajes de voz en ingles para sistemas de monitorizacion o domotica, con voces en-GB o en-US segun la region del usuario.
- Prototipado de interfaces conversacionales: pruebas rapidas de flujos de voz en ingles con multiples voces sin necesidad de infraestructura GPU.
- Generacion de audio para contenido educativo o podcasts en ingles: sintesis por lotes de guiones con seleccion de voz segun el locutor deseado.
- Integracion en pipelines de CI para pruebas de audio: validacion automatizada de la salida de TTS en ingles dentro de un flujo de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (0,1 GB) sugiere que el modelo cabe holgadamente en memoria de sistemas consumer.
- GPU recomendadas: no disponibles en la documentacion; al ejecutarse en ONNX, puede funcionar en CPU y en GPU compatibles con el runtime de ONNX.
- Cabe en GPU consumer: previsiblemente si, dado el reducido tamano del repositorio, aunque no se confirma en la informacion.
- Opciones de despliegue: runtime ONNX a traves de `phoonnx`; plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| styletts2-kokoro-v0.19 (este) | no disponible (upstream Kokoro-82M) | no disponible | en-GB, en-US | apache-2.0 | ONNX |
| Kokoro-82M (hexgrad, original) | 82M | no disponible | en y otros (no detallado) | apache-2.0 | PyTorch |
| onnx-community/Kokoro-82M-ONNX | 82M | no disponible | no disponible | no disponible | ONNX |

La comparativa se limita a las variantes del mismo modelo upstream, ya que la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de TTS comparables.

## Limitaciones y advertencias

- Solo soporta ingles (en-GB y en-US); no es un modelo multilingue.
- La calidad y naturalidad de la voz depende del fonemizador misaki_en; errores en la conversion a fonemas afectan a la sintesis.
- No se dispone de informacion sobre sesgos de voz, acentos o demografia en la documentacion.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir pronunciaciones erroneas en palabras fuera de dominio o nombres propios.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream (`hexgrad/kLegacy`) y de los componentes de terceros (ONNX conversion, scriptconv).
- El paquete depende de la libreria `phoonnx` y del extra `scriptconv[misaki]`, lo que limita su portabilidad a otros frameworks sin conversion adicional.
- El modelo se encuentra en version v0.19 y el repositorio se actualizo en noviembre de 2026; conviene fijar la version en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-kokoro-v0.19
- Modelo upstream: https://huggingface.co/hexgrad/kLegacy/tree/main/v0.19
- Conversion ONNX: https://huggingface.co/onnx-community/Kokoro-82M-ONNX
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
