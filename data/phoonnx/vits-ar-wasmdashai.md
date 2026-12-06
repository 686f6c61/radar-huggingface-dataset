# Phoonnx/vits-ar-wasmdashai

## Resumen

vits-ar-wasmdashai es un modelo de sintesis de voz (text-to-speech) en arabe basado en la arquitectura VITS, desarrollado originalmente por wasmdashai bajo el identificador wasmdashai/vits-ar y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo convierte texto en arabe escrito en caracteres directamente a audio, sin necesidad de un fonemizador intermedio, ya que utiliza un front end basado en grafemas (GraphemePhonemizer de scriptconv).

La relevancia de este modelo radica en su formato de distribucion: los pesos estan exportados a ONNX y empaquetados para phoonnx, una libreria Python de TTS que se integra en el ecosistema OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx. Esto permite desplegar sintesis de voz en arabe en entornos de asistente de voz domestico y sistemas embebidos sin depender de frameworks de deep learning pesados.

El repositorio ocupa aproximadamente 0,1 GB y esta etiquetado como text-to-speech con licencia "other" en Hugging Face, mientras que la model card del modelo original declara la licencia AFL-3.0. Se trata de un modelo de un solo idioma (arabe) y de un unico hablante o voz empaquetada bajo el identificador hf_community/wasmdashai/vits-ar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; entrada limitada por la frase a sintetizar) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | arabe (ar) |
| Licencia | "other" en Hugging Face; el modelo original declara AFL-3.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior normalizador de flujo, un decoder generativo basado en VAE y un discriminador adversarial entrenado con perdidas GAN, junto con alineamiento monotonico aprendido (MAS). El modelo genera formas de onda directamente a partir de la secuencia de texto, sin vocoder separado. La model card no detalla el numero de parametros, las horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial.

El empaquetado realizado por Phoonnx convierte el modelo original al formato ONNX y lo integra con la libreria scriptconv para la normalizacion de texto y la conversion a la entrada del modelo. En concreto, el front end utiliza GraphemePhonemizer de scriptconv.phonemizers.base, lo que implica que el modelo consume caracteres del texto arabe en lugar de una representacion fonetica explicita. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) en arabe a partir de texto escrito en caracteres.
- Generacion de audio en formato WAV mediante la API synthesize_wav de phoonnx.
- Integracion como voz del sistema en OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Normalizacion y conversion de texto gestionadas por scriptconv antes de la sintesis.
- Ejecucion sobre runtime ONNX, lo que facilita el despliegue en CPU y en entornos sin GPU.
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.

## Casos de uso

- Asistente de voz domestico en OVOS: el modelo se selecciona como voz en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx y permite respuestas habladas en arabe en un asistente local, sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en arabe: integrado en un sistema de monitorizacion, el modelo sintetiza mensajes cortos a WAV para su reproduccion en altavoces o sistemas de megafonia.
- Accesibilidad para personas con discapacidad visual: conversion de texto en arabe (articulos, correos, interfaces) a audio para lectores de pantalla que requieran una voz local en ese idioma.
- Automatizacion de locuciones para contenidos: generacion de pistas de audio en arabe para videos, tutoriales o avisos pregrabados a partir de guiones de texto, con la ventaja de que el modelo corre en ONNX sobre CPU.
- Prototipado de interfaces conversacionales en arabe: uso del modelo como capa TTS en un pipeline de dialogo para validar la experiencia de voz antes de invertir en un modelo de produccion de mayor calidad.
- Sistemas embebidos y edge computing: al distribuirse en ONNX y ocupar aproximadamente 0,1 GB, el modelo puede desplegarse en dispositivos con recursos limitados donde no es viable ejecutar frameworks de deep learning completos.
- Pruebas de regresion de pipelines TTS: su integracion con phoonnx y scriptconv permite incluirlo en tests automatizados de sintesis para verificar el correcto funcionamiento del front end de grafemas en arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo VITS empaquetado en ONNX de aproximadamente 0,1 GB, la huella de memoria es reducida y compatible con ejecucion en CPU.
- GPU recomendadas: no se especifican; el runtime ONNX permite ejecucion en CPU y, opcionalmente, en GPU con soporte de ONNX Runtime.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido del repositorio, aunque no se documentan requisitos minimos concretos.
- Opciones de despliegue: phoonnx (Python) y el plugin ovos-tts-plugin-phoonnx para OVOS; el formato ONNX permite usar ONNX Runtime directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto / entrada |
|---|---|---|---|---|---|
| vits-ar-wasmdashai (este modelo) | VITS | arabe | ONNX | "other" (original AFL-3.0) | Caracteres (grafemas) |
| wasmdashai/vits-ar (upstream) | VITS | arabe | no disponible en la informacion | AFL-3.0 | Caracteres (grafemas) |
| Otros modelos VITS empaquetados en la coleccion Phoonnx | VITS | varios | ONNX | variable | variable |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un solo idioma (arabe); no soporta otros idiomas ni cambio de voz.
- No se documentan sesgos especificos, pero al ser un modelo de voz entrenado con datos no descritos, puede presentar sesgos de pronunciacion, prosodia o registro segun el hablante y el dominio de entrenamiento.
- Riesgo de alucinacion en el sentido de prosodia incorrecta o pronunciacion defectuosa en palabras fuera del dominio de entrenamiento, asi como en texto no normalizado correctamente por scriptconv.
- La licencia en Hugging Face figura como "other", mientras que el modelo original declara AFL-3.0; es necesario verificar los terminos exactos antes de un uso comercial.
- No se documentan los datos de entrenamiento, el numero de parametros ni las condiciones de evaluacion, lo que dificulta estimar su calidad en produccion.
- Depende de la libreria phoonnx en version preliminar (pip install --pre phoonnx) y de scriptconv para el front end, lo que anade dependencias al despliegue.
- No apto para tareas de generacion de texto, razonamiento, codigo o vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ar-wasmdashai
- Modelo original: https://huggingface.co/wasmdashai/vits-ar
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
