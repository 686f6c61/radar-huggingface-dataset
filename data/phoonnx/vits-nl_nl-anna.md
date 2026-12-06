# Phoonnx/vits-nl_nl-anna

## Resumen

vits-nl_nl-anna es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rikels a partir del proyecto piper-dutch y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en neerlandes (nl-NL) a audio inteligible utilizando fonemas generados por espeak-ng como representacion intermedia de entrada, con salida en formato de onda de audio.

El modelo resuelve el problema de la sintesis de voz offline y ligera para neerlandes: al estar empaquetado en ONNX y disenado para la libreria phoonnx, puede ejecutarse sin dependencias de infraestructura pesada, integrarse en asistentes de voz como OVOS y desplegarse en entornos con recursos limitados. Su licencia MIT facilita el uso comercial sin restricciones.

Es relevante ahora porque forma parte del ecosistema phoonnx, que estandariza voces VITS de la comunidad piper para su uso en Python y en el navegador (phoonnx.js), y porque cubre un idioma con relativamente pocos recursos TTS abiertos de calidad como es el neerlandes. El repositorio ocupa 0,1 GB, lo que indica un modelo compacto orientado a inferencia en CPU o GPU modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | neerlandes (nl-NL) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Libreria de inferencia | phoonnx |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. Permite generar audio de forma directa desde fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

El modelo se distribuye como pesos ONNX empaquetados para la libreria phoonnx. La entrada de texto se procesa mediante scriptconv, que normaliza el texto y lo convierte en fonemas espeak (IPA) mediante el fonemizador `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. El autor original del modelo es Rikels, a partir del proyecto piper-dutch.

## Capacidades

- Sintesis de voz en neerlandes (nl-NL) a partir de texto escrito.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Entrada basada en fonemas espeak (IPA), lo que permite control fonetico preciso.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al neerlandes.

## Casos de uso

- Asistentes de voz para el hogar: integrado en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, el modelo permite dotar de voz neerlandesa a asistentes domesticos sin depender de servicios en la nube, gracias a su formato ONNX ligero y su licencia MIT.
- Lectura de notificaciones y alertas: en aplicaciones de monitorizacion o domotica, el modelo puede sintetizar mensajes cortos en neerlandes con baja latencia al ejecutarse en CPU, sin necesidad de GPU dedicada.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en neerlandes para lectores de pantalla o aplicaciones de lectura de documentos, con la ventaja de ser un modelo offline y de codigo abierto.
- Generacion de audio para contenido educativo: sintesis de lecciones o materiales de aprendizaje en neerlandes para plataformas de e-learning, donde la licencia MIT permite uso comercial sin restricciones.
- Prototipado de interfaces conversacionales: desarrolladores que construyen chatbots de voz en neerlandes pueden usar el modelo para pruebas rapidas de flujo conversacional antes de invertir en voces comerciales.
- Aplicaciones web con TTS en el navegador: mediante phoonnx.js, el modelo puede ejecutarse directamente en el navegador para sintetizar voz neerlandesa sin enviar texto a un servidor, lo que mejora la privacidad.
- Sistemas de anuncios publicos automatizados: generacion de avisos hablados en neerlandes en estaciones, aeropuertos o comercios, con despliegue en hardware de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un modelo VITS compacto (repositorio de 0,1 GB), es probable que quepa en menos de 1 GB de memoria, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tamano del modelo, es esperable que funcione en GPU consumer como RTX 3060 o superiores, e incluso en CPU, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0,1 GB), aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS VITS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-nl_nl-anna (Phoonnx) | VITS | nl-NL | MIT | ONNX | no aplica | Hugging Face |
| Rikels/piper-dutch | VITS (Piper) | nl-NL | no disponible en la informacion | Piper/ONNX | no aplica | Hugging Face |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | MIT (segun coleccion) | ONNX | no aplica | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo solo soporta neerlandes (nl-NL); no es multilingue.
- La calidad de sintesis depende de la correccion de los fonemas espeak; si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, segun advierte la model card.
- Requiere la instalacion de espeak-ng o del extra `phoonnx[espeak]` para el fonemizado; sin ello, el modelo no funciona correctamente.
- No se dispone de informacion sobre sesgos en el dataset de entrenamiento ni sobre tasas de alucinacion o errores de pronunciacion medidos.
- Al ser un modelo TTS, no genera texto ni razona; no debe evaluarse con benchmarks de LLM.
- La licencia MIT permite uso comercial, pero la model card indica que el release upstream establece sus propios terminos, por lo que conviene revisar la licencia del modelo original Rikels/piper-dutch antes de un despliegue comercial.
- No hay datos publicados de latencia, throughput ni calidad subjetiva (MOS) que permitan garantizar un rendimiento en produccion.
- El modelo fue creado y actualizado en fechas futuras segun los metadatos (2026), lo que puede indicar inconsistencias en el registro; verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-nl_nl-anna
- Modelo upstream: https://huggingface.co/Rikels/piper-dutch
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
