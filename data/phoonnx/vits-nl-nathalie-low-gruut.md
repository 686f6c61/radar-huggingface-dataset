# Phoonnx/vits-nl-nathalie-low-gruut

## Resumen

vits-nl-nathalie-low-gruut es un modelo de sintesis de voz (text-to-speech) en neerlandes empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original es un VITS desarrollado por Mycroft AI, procedente del repositorio mimic3-voices, en su variante `nathalie_low`. Phoonnx lo redistribuye en formato ONNX listo para ejecucion, con un front-end de texto basado en gruut para la fonemizacion.

El modelo resuelve la conversion de texto a audio en neerlandes con una arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), que combina un encoder de texto, un decoder acustico y un vocoder en un unico modelo condicional de extremo a extremo. La variante `low` indica una configuracion de menor calidad o menor coste computacional respecto a otras voces del mismo autor.

Es relevante para desarrolladores que necesitan sintesis de voz neerlandesa ligera, ejecutable en CPU mediante ONNX Runtime, integrable en asistentes de voz OVOS/Mycroft o en pipelines propios con Python. El repositorio ocupa aproximadamente 0,1 GB y la licencia es CC-BY-SA-4.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con aprendizaje adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; variante `low` del autor) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Autor original | Mycroft AI |
| Empaquetado por | Phoonnx |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que integra en un solo modelo el encoder de texto, el predictor de duracion, el flujo normalizador, el decoder y el vocoder basado en HiFi-GAN. El entrenamiento combina perdidas de reconstruccion, perdida adversarial y modelado variacional, lo que permite generar audio de forma directa a partir de fonemas sin un vocoder separado.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o ajuste fino especifico en la informacion proporcionada. La model card solo indica el origen (Mycroft AI, mimic3-voices) y el front-end de texto: fonemizacion con `GruutPhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte a fonemas IPA antes de la inferencia.

## Capacidades

- Sintesis de voz en neerlandes a partir de texto plano.
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemizacion automatica con gruut (normalizacion de texto y conversion a IPA).
- Ejecucion en ONNX Runtime, con soporte para CPU y GPU segun el proveedor de ejecucion configurado.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`) y en el ecosistema Mycroft.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en neerlandes: el modelo se integra como plugin de OVOS y permite respuestas habladas en un asistente domestico o de escritorio, con una voz preentrenada lista para usar.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en sistemas de monitorizacion o domotica, donde el coste computacional bajo de la variante `low` permite ejecucion en dispositivos modestos.
- Audiolibros y contenido accesible: conversion de texto a audio en neerlandes para articulos, documentacion o material educativo, con salida WAV integrable en pipelines de postproduccion.
- Pruebas de integracion en CI/CD de aplicaciones de voz: al ser un modelo ONNX ligero (~0,1 GB), se puede incluir en tests automatizados para validar pipelines de TTS sin dependencias pesadas.
- Prototipado de interfaces conversacionales: desarrollo rapido de demos de voz en neerlandes antes de invertir en un modelo comercial de mayor calidad.
- Investigacion en TTS: base reproducible para experimentos de fonemizacion, comparacion de voces VITS o evaluacion de calidad en neerlandes con licencia abierta.
- Generacion de avisos en transporte publico o comercio: mensajes pregrabados dinamicamente en neerlandes para sistemas de megafonia o terminales de autoservicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa ~0,1 GB, por lo que el modelo es muy ligero.
- GPU recomendadas: no se especifican; al ejecutarse en ONNX Runtime puede usar CPU o GPU compatibles con los execution providers de ONNX (CUDA, DirectML, etc.).
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo moderna, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-nl-nathalie-low-gruut | VITS | nl | ~0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | variable | segun origen | ONNX |
| Piper (voces nl) | VITS | nl | variable | MIT (segun modelo) | ONNX |
| Coqui TTS (modelos nl) | VITS / otros | nl | variable | MPL-2.0 / segun modelo | varios |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; revisar implicaciones antes de uso comercial.
- La variante `low` implica menor calidad de audio que variantes de mayor resolucion del mismo autor.
- Solo soporta neerlandes; el texto en otros idiomas puede producir una pronunciacion incorrecta.
- Depende de la fonemizacion gruut: errores en la normalizacion del texto afectan directamente a la calidad del audio.
- Riesgo de artefactos acusticos en frases largas, numeros, siglas o nombres propios no cubiertos por el fonemizador.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre la calidad de la voz en distintos registros.
- El modelo original es de Mycroft AI; Phoonnx solo lo empaqueta, por lo que el mantenimiento del modelo base no depende de Phoonnx.
- No apto para clonacion de voz ni para control de estilo o emocion; es una voz fija.

## Enlaces

- [Hugging Face: Phoonnx/vits-nl-nathalie-low-gruut](https://huggingface.co/Phoonnx/vits-nl-nathalie-low-gruut)
- [Repositorio original: MycroftAI/mimic3-voices (nathalie_low)](https://github.com/MycroftAI/mimic3-voices/tree/master/voices/nl/nathalie_low)
- [Phoonnx (libreria TTS ONNX)](https://github.com/TigreGotico/phoonnx)
- [scriptconv (normalizacion y fonemizadores)](https://github.com/TigreGotico/scriptconv)
- [Coleccion VITS de Phoonnx en Hugging Face](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
