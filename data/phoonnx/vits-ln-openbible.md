# Phoonnx/vits-ln-openbible

## Resumen

vits-ln-openbible es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en lingala (codigo de idioma `ln`) en audio inteligible, tomando como entrada caracteres (graphemes) del texto sin necesidad de un fonemizador complejo.

El modelo resuelve la necesidad de sintesis de voz para el lingala, un idioma bantu con recursos limitados en tecnologias del habla. Su origen esta en el modelo `tts_models--lin--openbible--vits` publicado por Coqui en la version 0.6.2 de su toolkit TTS, entrenado presumiblemente con datos del corpus OpenBible. Phoonnx lo ha convertido a ONNX y lo ha integrado en su ecosistema de voces, lo que permite su despliegue en Python y en el asistente OVOS.

Se trata de un modelo ligero (repositorio de 0,1 GB) orientado a inferencia eficiente en CPU o GPU modesta, adecuado para aplicaciones de lectura de texto, asistentes de voz y accesibilidad en lingala. No es un modelo de lenguaje generativo ni de razonamiento: su unica funcion es la sintesis de voz a partir de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, Coqui) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase; sin ventana de contexto definida) |
| Tipos de cuantizacion | ONNX (formato empaquetado); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Lingala (`ln`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. Genera formas de onda directamente a partir de texto, sin necesidad de un vocoder separado ni de alineaciones explicitas, gracias a un mecanismo de alineacion monotona por busqueda (MAS).

El modelo original fue entrenado por Coqui y publicado en su release v0.6.2 de modelos TTS. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o ajuste fino; el nombre `openbible` sugiere que los datos de entrenamiento provienen del corpus OpenBible en lingala. La entrada de texto se realiza a nivel de caracteres (graphemes) mediante el `GraphemePhonemizer` de scriptconv, sin conversion fonemica explicita.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en lingala.
- Entrada basada en graphemes: no requiere fonemizacion manual ni diccionario de pronunciacion.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integracion con el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto y conversion de script delegadas a la libreria scriptconv.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Lectura de textos religiosos en lingala: el modelo permite convertir pasajes biblicos o literatura devocional a audio para comunidades con baja alfabetizacion o preferencia por el formato oral, aprovechando su origen en el corpus OpenBible.
- Asistentes de voz en OVOS: se integra como plugin TTS para dar respuestas habladas en lingala en asistentes domesticos, configurandose mediante `mycroft.conf` con la voz `coqui/lin-openbible-vits`.
- Accesibilidad para personas con discapacidad visual: conversion de contenido web o documentos en lingala a audio para lectores de pantalla que no dispongan de voces nativas para este idioma.
- Aplicaciones educativas: generacion de material audio para aprendizaje del lingala o para alfabetizacion, con frases cortas sintetizadas bajo demanda.
- Locucion automatizada de noticias o avisos: sintesis de boletines breves en lingala para radios comunitarias o servicios de mensajeria, dada la ligereza del modelo (0,1 GB) y su inferencia rapida.
- Prototipado de interfaces de voz: desarrolladores que necesiten una voz en lingala para pruebas de concepto pueden desplegar el modelo en CPU sin infraestructura GPU dedicada.
- Investigacion en TTS de bajos recursos: sirve como linea base para comparar o mejorar sintesis en idiomas bantu con pocos datos, al ser un modelo abierto y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) se estima un consumo muy bajo, apto para CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, GTX 1060 o superior) aceleraria la inferencia, aunque no se han publicado cifras.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; al estar en ONNX, puede ejecutarse con ONNX Runtime. No se documenta soporte para vLLM, llama.cpp o TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-ln-openbible (este) | VITS | Lingala | CC-BY-SA-4.0 | ONNX | Hugging Face (Phoonnx) |
| Coqui VITS lin-openbible (upstream) | VITS | Lingala | CC-BY-SA-4.0 | Coqui TTS (.zip) | GitHub Coqui TTS |
| Otras voces VITS de Phoonnx | VITS | Multiples idiomas | Segun modelo | ONNX | Coleccion VITS en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo mono-idioma: solo sintetiza lingala; el texto en otros idiomas producira audio incorrecto o ininteligible.
- Entrada por graphemes: la calidad de pronunciacion depende de la correspondencia grafema-fonema del lingala; palabras extranjeras o siglas pueden pronunciarse mal.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos, ruidos o prosodia incorrecta en frases largas o con puntuacion atipica.
- Sesgos: el corpus OpenBible puede introducir un sesgo de dominio (registro religioso) y de hablantes; la voz resultante podria no representar la diversidad dialectal del lingala.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y compartir igual; las obras derivadas deben distribuirse bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Sin datos de benchmarks ni evaluaciones de calidad (MOS) publicadas: la calidad subjetiva no esta cuantificada.
- No apto para clonacion de voz ni control de estilo: es un modelo de sintesis fija, sin capacidades de voice cloning ni emociones.
- Fecha de creacion del repositorio inusualmente futura (2026) segun los metadatos; conviene verificar la vigencia y el mantenimiento del paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ln-openbible
- Modelo upstream (Coqui TTS v0.6.2): https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--lin--openbible--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
