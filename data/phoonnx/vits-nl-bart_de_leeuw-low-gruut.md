# Phoonnx/vits-nl-bart_de_leeuw-low-gruut

## Resumen

vits-nl-bart_de_leeuw-low-gruut es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces Mimic 3 y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo genera audio a partir de texto en neerlandes (nl) y constituye una voz concreta, bart-de-leeuw_low, dentro del catalogo de voces de Mimic 3.

La relevancia de este artefacto no reside en una innovacion arquitectonica propia, sino en su formato de distribucion: los pesos se ofrecen en ONNX y se integran con el ecosistema phoonnx/scriptconv, lo que permite ejecutar TTS local sin dependencias de frameworks de deep learning pesados. Esto lo hace adecuado para asistentes de voz embebidos, en particular dentro de OVOS (Open Voice OS), donde se instala como plugin de TTS.

El modelo es de tipo "low", lo que en la nomenclatura de Mimic 3 indica una variante de calidad reducida orientada a un menor coste computacional. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma un modelo compacto pensado para despliegue ligero. La licencia es CC-BY-SA-4.0 y el idioma soportado es exclusivamente neerlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada de texto por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut (alfabeto IPA) |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial en entrenamiento, junto con un decodificador de audio tipo HiFi-GAN. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder externo en inferencia.

En este caso concreto, la entrada no es texto crudo sino fonemas gruut en alfabeto IPA, que phoonnx produce mediante scriptconv con el fonemizador GruutPhonemizer. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de RLHF o DPO; la model card no documenta el proceso de entrenamiento, solo el origen (Mycroft AI, repositorio mimic3-voices) y la variante de calidad "low".

## Capacidades

- Sintesis de voz a partir de texto en neerlandes, con salida en fichero WAV.
- Conversion de texto a fonemas IPA mediante gruut, integrada en el pipeline de phoonnx.
- Generacion de audio local sin dependencias de servicios en la nube.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Variante "low" orientada a bajo coste computacional, adecuada para hardware modesto.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No es un modelo multilingue: solo neerlandes.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se instala como plugin de TTS y se selecciona en `mycroft.conf`, permitiendo respuestas habladas en neerlandes en dispositivos de bajos recursos gracias a su tamano de ~0,1 GB.
- Lectura de notificaciones y alertas en sistemas domoticos: la sintesis local y ligera permite generar mensajes de voz dinamicos sin latencia de red ni coste por peticion.
- Accesibilidad para usuarios neerlandoparlantes: conversion de texto a voz en aplicaciones de lectura de pantalla o interfaces para personas con discapacidad visual.
- Prototipado rapido de interfaces de voz: al distribuirse en ONNX y con una API Python sencilla (`synthesize_wav`), permite integrar TTS en demos y pruebas de concepto en pocas lineas.
- Generacion de avisos pregrabados en aplicaciones de transporte o comercio: sintesis por lotes de mensajes cortos en neerlandes con un modelo de bajo coste.
- Investigacion en TTS de bajo recursos: sirve como referencia de una voz VITS "low" para comparar calidad y coste frente a variantes de mayor tamano dentro del catalogo Mimic 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB) y la variante "low", se espera un consumo muy reducido, apto para CPU.
- GPU recomendadas: no se documentan; el modelo esta pensado para inferencia ONNX, probablemente en CPU.
- GPU de consumo: no se especifica compatibilidad, pero el reducido tamano sugiere que cabe en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-nl-bart_de_leeuw-low-gruut | VITS | nl | ~0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic 3 nl (p. ej. variantes medium/high) | VITS | nl | no disponible | CC-BY-SA-4.0 (upstream) | ONNX |
| Otras voces del catalogo Phoonnx VITS | VITS | varios | variable | variable | ONNX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta neerlandes; no es util para otros idiomas.
- Variante "low": la calidad de sintesis es presumiblemente inferior a las variantes de mayor tamano del catalogo Mimic 3.
- No se documentan sesgos especificos, pero al ser una voz concreta puede presentar sesgos de prosodia o registro limitados al corpus de entrenamiento original.
- Riesgo de pronunciacion incorrecta en palabras fuera de dominio, nombres propios o terminos tecnicos, al depender de fonemizacion gruut.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- No hay informacion sobre el proceso de entrenamiento, lo que dificulta evaluar la cobertura y calidad del dataset original.
- El modelo esta empaquetado por un tercero (Phoonnx); la responsabilidad de la licencia upstream recae en MycroftAI/mimic3-voices.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-nl-bart_de_leeuw-low-gruut
- Repositorio upstream (Mimic 3 voices, nl/bart-de-leeuw_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/nl/bart-de-leeuw_low
- phoonnx (libreria de inferencia): https://github.com/TigreGotico/phoonnx
- scriptconv (normalizacion y fonemizadores): https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
