# Phoonnx/kitten-tts-nano-0.1

## Resumen

Kitten TTS Nano 0.1 es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por KittenML y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense (en-US) en audio, tomando como entrada fonemas en alfabeto IPA generados mediante espeak-ng, lo que lo hace adecuado para pipelines de sintesis ligeros y desplegables en entornos Python y sistemas de asistente como OVOS.

El empaquetado de Phoonnx anade una capa de integracion practica: gestion de voces multiples (ocho voces predefinidas con variantes femeninas y masculinas), normalizacion de texto mediante la libreria scriptconv y un plugin para OVOS (`ovos-tts-plugin-phoonnx`). El modelo upstream se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, aunque la ficha no proporciona el numero de parametros, la longitud de contexto ni los datos de entrenamiento.

La relevancia de esta ficha radica en que se trata de un modelo "nano", pensado para inferencia ligera y despliegue en entornos con recursos limitados, pero la informacion publicada es escasa: no hay benchmarks, no se detalla el tamano del modelo y el repositorio aparece con 0.0 GB, lo que sugiere que los pesos pueden no estar alojados directamente en este repositorio o que la metadata esta incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, un sistema de sintesis de voz neuronal que combina un generador acustico con un discriminador de estilo para producir habla expresiva. La entrada no es texto directo, sino fonemas en alfabeto IPA obtenidos mediante espeak-ng (o su port espyak), lo que implica que el front-end de texto debe realizar la fonemizacion antes de la inferencia. El empaquetado de Phoonnx utiliza la libreria scriptconv para la normalizacion y conversion de texto a fonemas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en TTS de la misma forma que en LLM). Tampoco se detalla si el modelo incorpora innovaciones como decodificacion especulativa o atencion lineal. La model card unicamente indica el origen upstream (KittenML/kitten-tts-nano-0.1) y el pipeline de empaquetado.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US), con salida en formato WAV.
- Ocho voces predefinidas: `kittentts/nano-0.1-expr-voice-2-f`, `-2-m`, `-3-f`, `-3-m`, `-4-f`, `-4-m`, `-5-f`, `-5-m` (variantes femeninas y masculinas).
- Entrada basada en fonemas IPA, lo que permite control preciso de la pronunciacion si se genera la transcripcion fonetica manualmente.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Uso programatico en Python a traves de `TTSModelManager` y el metodo `synthesize_wav`.
- Soporte de normalizacion de texto mediante scriptconv (numeros, abreviaturas, conversion de script).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS como modulo TTS para leer respuestas del asistente en tiempo real, gracias a su naturaleza ligera y a la integracion directa mediante `mycroft.conf`.
- Lectura de notificaciones y alertas: en sistemas de monitorizacion o domotica, el modelo puede sintetizar mensajes cortos en ingles con una de las ocho voces disponibles, seleccionando la variante mas adecuada al contexto.
- Generacion de audiolibros o podcasts automatizados: para contenido en ingles, se puede procesar texto por lotes y generar WAV por parrafo, usando distintas voces para diferenciar narradores.
- Pruebas de accesibilidad: conversion de texto a voz para aplicaciones que necesitan leer contenido en pantalla a usuarios con discapacidad visual, con la ventaja de que el modelo es pequeno y puede ejecutarse en local.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan un TTS rapido para validar un flujo de voz antes de invertir en un modelo mayor, usando la API de phoonnx y las voces predefinidas.
- Generacion de avisos en entornos embebidos: al estar empaquetado en ONNX y ser un modelo "nano", puede desplegarse en dispositivos con recursos limitados para anuncios de voz en ingles, siempre que se instale espeak-ng para la fonemizacion.
- Investigacion en sintesis de voz: como punto de partida para experimentos con StyleTTS2, ya que el empaquetado facilita la carga y la sintesis sin necesidad de reconstruir el pipeline completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo "nano" en ONNX, se espera que sea ligero, pero no se proporcionan cifras.
- GPU recomendadas: no disponible; no se especifican modelos de GPU compatibles.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX permite ejecucion en CPU, pero no se detalla el rendimiento.
- Opciones de despliegue: phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`), y potencialmente ONNX Runtime al ser un modelo ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos TTS comparables (parametros, contexto, rendimiento o licencia) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no se documentan otros idiomas.
- La entrada debe ser fonemas IPA generados con espeak-ng; si se usa espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (en TTS se traduce en pronunciacion incorrecta o prosodia anomalа) ni limitaciones de contexto.
- El repositorio indica un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar incluidos o que la metadata esta incompleta; verificar antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se debe confirmar que el modelo upstream (KittenML) mantiene la misma licencia y que no hay restricciones adicionales.
- Requiere instalar espeak-ng o el extra `phoonnx[espeak]`; sin ello, el front-end de fonemizacion no funciona.
- No hay benchmarks publicados que permitan evaluar la calidad objetiva frente a alternativas.

## Enlaces

- [Hugging Face: Phoonnx/kitten-tts-nano-0.1](https://huggingface.co/Phoonnx/kitten-tts-nano-0.1)
- [Modelo upstream: KittenML/kitten-tts-nano-0.1](https://huggingface.co/KittenML/kitten-tts-nano-0.1)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion StyleTTS2 en Hugging Face](https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7)
