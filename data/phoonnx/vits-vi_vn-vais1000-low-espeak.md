# Phoonnx/vits-vi_vn-vais1000-low-espeak

## Resumen

vits-vi_vn-vais1000-low-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI como parte del catalogo de voces de Mimic 3 y empaquetado posteriormente por Phoonnx para su uso con la libreria ONNX phoonnx. El modelo convierte texto en vietnamita (vi-VN) a audio inteligible, tomando como entrada fonemas en alfabeto IPA generados mediante espeak-ng.

La relevancia de este modelo radica en su formato de despliegue: se distribuye como pesos ONNX dentro de un repositorio de apenas 0,1 GB, lo que lo hace adecuado para entornos con recursos limitados, como asistentes de voz embebidos, sistemas OVOS/Mycroft o aplicaciones de navegador mediante phoonnx.js. No es un modelo de lenguaje generativo ni un sistema multimodal, sino un componente especializado de sintesis acustica.

Se trata de una voz "low" (calidad reducida) del conjunto vais1000, orientada a inferencia rapida y ligera. El modelo solo soporta vietnamita, se publica bajo licencia CC-BY-SA-4.0 y no dispone de datos publicos sobre tamano de parametros, contexto ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados; no se documentan variantes) |
| Idiomas soportados | vietnamita (vi-VN) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador acustico basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. Genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder externo separado en tiempo de inferencia. El modelo aqui empaquetado corresponde a la variante "low" del conjunto de voces vais1000 de Mycroft AI, lo que habitualmente implica menor resolucion acustica y menor coste computacional que las variantes de mayor calidad.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset vais1000, el uso de RLHF/DPO (no aplica a TTS) ni innovaciones tecnicas adicionales. El front-end de texto utiliza scriptconv con el fonemizador EspeakPhonemizer (scriptconv_copyleft.phonemizers.mul), que normaliza el texto y lo convierte a fonemas IPA mediante espeak-ng; el autor advierte que el port espyak puede producir fonemas distintos y provocar errores de pronunciacion en algunas palabras.

## Capacidades

- Sintesis de voz en vietnamita (vi-VN) a partir de texto plano.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Conversion de texto a fonemas IPA mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion en navegador a traves de phoonnx.js (entrada espeak o unicode).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision; es exclusivamente un modelo TTS.
- No dispone de modo thinking ni capacidades multimodales mas alla del audio de salida.

## Casos de uso

- Asistentes de voz embebidos en OVOS/Mycroft: el modelo se integra como plugin TTS y permite respuestas habladas en vietnamita en dispositivos de bajos recursos gracias a su tamano de 0,1 GB y su formato ONNX.
- Lectura de notificaciones y alertas en vietnamita: en sistemas de monitorizacion o domotica, el modelo puede sintetizar mensajes cortos de estado con baja latencia, adecuado por su variante "low".
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aplicaciones de lectura de pantalla en vietnamita, donde el coste computacional reducido permite ejecucion local sin GPU dedicada.
- Prototipado rapido de interfaces de voz: desarrolladores que necesitan una voz vietnamita funcional para pruebas de concepto pueden cargarla con `TTSModelManager` en pocas lineas de Python.
- Aplicaciones web de sintesis en el navegador: mediante phoonnx.js y la demo de TigreGotico, se puede ofrecer TTS vietnamita del lado del cliente sin envio de texto a servidores externos.
- Generacion de audio para contenido educativo o de aprendizaje de idiomas: sintesis de frases en vietnamita para materiales de pronunciacion, con la advertencia de revisar la calidad de los fonemas generados por espeak-ng.
- Integracion en pipelines de CI/CD de pruebas de audio: verificacion automatizada de que el modelo produce WAV validos y de duracion esperada en entornos de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) y el formato ONNX, es probable que quepa en CPU y en GPUs de gama baja, pero no se documentan cifras oficiales.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion ligera y no requiere GPU dedicada segun la documentacion.
- Cabe en GPU consumer: no se especifica, pero el tamano reducido sugiere que si en la mayoria de GPUs consumer modernas.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponibles.
- Dependencia externa: requiere espeak-ng instalado (`apt install espeak-ng`) o el extra `phoonnx[espeak]` con el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-vi_vn-vais1000-low-espeak (este) | VITS | vi-VN | 0,1 GB (repo) | CC-BY-SA-4.0 | ONNX |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | variable | variable | ONNX |
| Voces Mimic 3 upstream (vi_VN/vais1000_low) | VITS | vi-VN | no disponible | CC-BY-SA-4.0 | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de parametros de modelos comparables alternativos; la comparativa se limita a la coleccion VITS de Phoonnx y al repositorio upstream de Mycroft AI.

## Limitaciones y advertencias

- Solo soporta vietnamita (vi-VN); no es multilingue.
- Calidad "low": la variante vais1000_low prioriza ligereza sobre fidelidad acustica, por lo que la naturalidad puede ser inferior a voces de mayor calidad.
- Dependencia de espeak-ng: la pronunciacion depende del fonemizador; el port espyak puede generar fonemas distintos y provocar errores en algunas palabras, segun advierte el autor.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir obras derivadas bajo la misma licencia; revisar implicaciones antes de integrar en productos propietarios.
- Sin datos publicados de sesgos, tasas de alucinacion (no aplica a TTS de la misma forma que a LLM) ni evaluaciones de calidad objetivas.
- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; cualquier expectativa en ese sentido es incorrecta.
- Riesgo de artefactos acusticos y prosodia limitada en frases largas o con puntuacion compleja, comun en voces VITS de baja calidad.
- Sin garantias de soporte a largo plazo: el repositorio tiene 66 descargas y 0 likes, lo que sugiere baja adopcion y mantenimiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-vi_vn-vais1000-low-espeak
- Upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/vi_VN/vais1000_low
- phoonnx (libreria): https://github.com/TigreGotico/phoonnx
- scriptconv (front-end de texto): https://github.com/TigreGotico/scriptconv
- phoonnx.js (navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
