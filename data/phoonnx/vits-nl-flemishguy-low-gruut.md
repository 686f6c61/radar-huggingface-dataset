# Phoonnx/vits-nl-flemishguy-low-gruut

## Resumen

vits-nl-flemishguy-low-gruut es un modelo de sintesis de voz (text-to-speech) de la familia VITS, desarrollado originalmente por Mycroft AI para su proyecto Mimic3 y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en neerlandes (flamenco) a audio, tomando como entrada fonemas IPA generados por el fonemizador gruut a traves de la libreria scriptconv. Se trata de una voz "low" (de baja calidad o tamano reducido) dentro del catalogo de voces de Mimic3.

El modelo resuelve el problema de la sintesis de voz offline en neerlandes para asistentes de voz y aplicaciones embebidas. Su empaquetado como ONNX y su integracion con phoonnx y el ecosistema OVOS lo hacen adecuado para despliegues ligeros en entornos con recursos limitados, sin necesidad de GPUs dedicadas. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma su orientacion a inferencia en CPU.

Es relevante para desarrolladores que necesiten una voz neerlandesa de codigo abierto con licencia CC-BY-SA-4.0, integrable en pipelines de TTS dentro de asistentes de voz open source como OVOS/Mycroft. No se dispone de informacion sobre el numero de parametros ni la longitud de contexto (no aplica en TTS), ya que la model card no proporciona esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. VITS genera audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia.

La entrada del modelo son fonemas en alfabeto IPA generados por el fonemizador gruut (a traves de `GruutPhonemizer` de `scriptconv.phonemizers.mul`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning. El modelo original fue entrenado por Mycroft AI y posteriormente empaquetado por Phoonnx como ONNX para su distribucion.

## Capacidades

- Sintesis de voz (text-to-speech) en neerlandes a partir de texto escrito.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut.
- Generacion de audio en formato WAV a traves de la API de phoonnx (`synthesize_wav`).
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia offline sin dependencia de servicios en la nube.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo puramente TTS).
- Capacidad multilingue limitada exclusivamente al neerlandes.

## Casos de uso

- Asistentes de voz offline en neerlandes: el modelo se integra en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en dispositivos sin conexion a internet.
- Lectura de notificaciones y alertas en sistemas embebidos: al ser un modelo ONNX ligero (repo de 0,1 GB), puede ejecutarse en Raspberry Pi u otros dispositivos de bajos recursos para leer mensajes en voz alta.
- Accesibilidad para personas con discapacidad visual: conversion de texto de interfaz o documentos a audio en neerlandes dentro de aplicaciones de escritorio.
- Generacion de avisos en transporte publico o sistemas de megafonia: sintesis de anuncios dinamicos en flamenco/neerlandes para su reproduccion automatica.
- Prototipado rapido de aplicaciones TTS: la instalacion via `pip install --pre phoonnx "scriptconv[gruut]"` permite integrar la voz en pocos minutos para pruebas de concepto.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de referencia en neerlandes para herramientas de aprendizaje, usando la conversion a fonemas IPA como paso intermedio verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de ~0,1 GB, se espera que funcione en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; no se requiere GPU para su uso tipico.
- Cabe en GPU consumer: si, aunque su diseno esta orientado a CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; al ser ONNX, puede ejecutarse con el runtime de ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-nl-flemishguy-low-gruut | VITS | nl | CC-BY-SA-4.0 | ONNX | Hugging Face (Phoonnx) |
| Otras voces Mimic3 nl | VITS | nl | CC-BY-SA-4.0 | ONNX | GitHub MycroftAI/mimic3-voices |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | variable | ONNX | Hugging Face (coleccion Phoonnx) |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de voz "low": la variante flemishguy_low esta pensada para recursos reducidos, por lo que la naturalidad del audio sera inferior a la de voces de mayor calidad.
- Solo soporta neerlandes; no es multilingue.
- Requiere texto de entrada en neerlandes y el fonemizador gruut instalado con el extra `scriptconv[gruut]`.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o nombres propios, al depender de la conversion a fonemas.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre tasas de alucinacion o artefactos de audio.
- La fecha de creacion del repositorio (2026) y la ausencia de likes y descargas limitadas (66) sugieren un modelo poco validado por la comunidad; conviene evaluar la calidad del audio antes de usarlo en produccion.
- No hay informacion sobre el numero de parametros ni sobre el proceso de entrenamiento, lo que dificulta estimar su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-nl-flemishguy-low-gruut
- Repositorio upstream (MycroftAI/mimic3-voices, voz nl/flemishguy_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/nl/flemishguy_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
