# Phoonnx/vits-ar_jo-kareem-low

## Resumen

vits-ar_jo-kareem-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy como parte del proyecto Piper y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en arabe jordano (ar-JO) a audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Su relevancia radica en que ofrece sintesis de voz ligera y ejecutable en local para una variante dialectal arabe concreta, algo poco comun en el ecosistema TTS abierto.

El modelo se distribuye como pesos ONNX dentro de un repositorio de apenas 0,1 GB, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados, asistentes de voz embebidos y aplicaciones de OVOS (Open Voice OS). No es un modelo de lenguaje generativo: es un sistema TTS condicionado a texto, sin capacidades de razonamiento, codigo ni vision.

La ficha se basa unicamente en la informacion publicada en Hugging Face y en la model card del autor; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference TTS, extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; variante "low" del checkpoint original) |
| Idiomas soportados | arabe jordano (ar-JO) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz extremo a extremo que combina un codificador de texto, un predictor de duracion, un flujo normalizador y un decodificador generativo basado en HiFi-GAN, entrenado con perdidas adversariales y de reconstruccion. El modelo toma fonemas en alfabeto IPA como entrada, no texto crudo: la conversion de texto a fonemas la realiza espeak-ng a traves de la libreria scriptconv, que normaliza el texto y lo transforma en la secuencia de fonemas esperada por el modelo.

El checkpoint procede de rhasspy/piper-voices/ar/ar_JO/kareem/low, la variante "low" del voice de Piper para arabe jordano, lo que implica un tamano reducido orientado a inferencia rapida en CPU. No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional; estos datos no estan publicados en la informacion disponible. El empaquetado de Phoonnx no modifica los pesos, solo los adapta al formato ONNX y a la API de su libreria.

## Capacidades

- Sintesis de voz a partir de texto en arabe jordano (ar-JO).
- Entrada basada en fonemas IPA generados por espeak-ng (no acepta texto crudo sin el front-end de fonemizacion).
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js (segun la model card).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No es multilingue: esta limitado al arabe jordano.
- No dispone de modo thinking ni capacidades especiales de razonamiento.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en OVOS o en sistemas domoticos para leer respuestas en arabe jordano, gracias a su tamano reducido (0,1 GB) y a su inferencia ONNX ligera.
- Lectura de notificaciones y alertas: aplicaciones moviles o de escritorio pueden sintetizar mensajes cortos en arabe jordano de forma local, sin depender de servicios en la nube.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual que necesiten contenido en dialecto jordano, ejecutandose en hardware modesto.
- Sistemas de navegacion o transporte: anuncios de voz en arabe jordano para rutas, paradas o incidencias, con latencia baja al no requerir red.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz arabe-jordana para pruebas de UX pueden usar el modelo con `pip install --pre phoonnx` y espeak-ng instalado.
- Educacion y aprendizaje de idiomas: generacion de audio de pronunciacion para materiales de arabe jordano, aunque con la advertencia de que es una voz "low" y puede presentar artefactos.
- Kioscos o terminales de atencion: respuestas habladas en arabe jordano en entornos con conectividad limitada, al ejecutarse completamente en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un modelo ONNX de 0,1 GB, la huella de memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no se especifican; el modelo esta disenado para inferencia en CPU y no requiere GPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es necesario; tambien funciona en CPU.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, y phoonnx.js en navegador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la variante "low" sugiere inferencia rapida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-ar_jo-kareem-low (este) | VITS | ar-JO | MIT | ONNX | 0,1 GB |
| Piper ar_JO kareem (upstream) | VITS | ar-JO | MIT | ONNX (Piper) | no disponible |
| Otros voices Piper para arabe | VITS | arabe (variantes) | MIT | ONNX | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros estructurales y licencia.

## Limitaciones y advertencias

- Modelo TTS, no un modelo de lenguaje: no genera texto, codigo ni razonamiento; cualquier expectativa en ese sentido es incorrecta.
- Limitado al arabe jordano (ar-JO); no soporta otros dialectos arabes ni otros idiomas.
- Requiere espeak-ng instalado para la fonemizacion; sin el, la entrada no se procesa correctamente. La model card advierte que la alternativa espyak puede pronunciar mal algunas palabras por diferencias en los fonemas.
- La variante "low" prioriza velocidad y tamano sobre calidad de audio; puede presentar artefactos y menor naturalidad que variantes "medium" o "high".
- Riesgo de alucinacion acustica: como todo TTS, puede generar pronunciaciones incorrectas ante texto no visto o fuera de dominio.
- Sesgos: no se documentan sesgos especificos, pero al derivar de un dataset de voz concreto puede reflejar caracteristicas del hablante original (voz "kareem").
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribucion a Rhasspy y Phoonnx.
- Para produccion, conviene validar la calidad de audio en el dominio concreto y monitorizar errores de pronunciacion en nombres propios y terminos tecnicos.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-ar_jo-kareem-low
- Upstream Piper voices: https://huggingface.co/rhasspy/piper-voices/tree/main/ar/ar_JO/kareem/low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
