# Phoonnx/vits-fi_fi-css10

## Resumen

vits-fi_fi-css10 es un modelo de sintesis de voz (text-to-speech) en finlandes, empaquetado en formato ONNX por Phoonnx a partir de un modelo VITS original de Coqui. El modelo subyacente procede del release v0.8.0 de Coqui TTS, concretamente del checkpoint `tts_models--fi--css10--vits`, entrenado sobre el corpus CSS10. Su funcion es convertir texto en finlandes (`fi-FI`) en audio inteligible, con una interfaz de inferencia ligera basada en ONNX Runtime.

La relevancia de este repositorio no esta en la innovacion arquitectonica (VITS es una arquitectura consolidada desde 2021), sino en el empaquetado: Phoonnx convierte el checkpoint original de PyTorch de Coqui en un grafo ONNX ejecutable sin depender del framework completo de Coqui TTS. Esto reduce la huella de dependencias y facilita el despliegue en entornos embebidos, asistentes de voz (OVOS) y pipelines ligeros. El repositorio ocupa aproximadamente 0,1 GB.

Se trata de un modelo pequeno y especializado, con un unico idioma y una unica voz, orientado a sintesis de texto a audio de proposito general en finlandes. No es un modelo de lenguaje ni soporta razonamiento, tool calling ni generacion de codigo; su ambito es exclusivamente TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de texto por caracteres) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | finlandes (`fi`, `fi-FI`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (repositorio de 0,1 GB) |
| Entrada de texto | caracteres (graphemes) mediante `GraphemePhonemizer` de scriptconv |
| Autor original | Coqui |
| Empaquetado | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un codificador de texto, un prior variacional, un decodificador generativo basado en HiFi-GAN y un discriminador adversarial entrenado de forma conjunta. El modelo aprende directamente la distribucion del audio condicionada al texto, sin necesidad de un modelo acustico y un vocoder separados, lo que permite sintesis de alta calidad con una sola pasada. La entrada de texto se procesa a nivel de caracteres (graphemes), sin fonemizacion basada en diccionario, segun indica la model card.

El entrenamiento original lo realizo Coqui sobre el corpus CSS10 (Finnish), un dataset de audio de dominio publico con habla leida en finlandes. No se dispone en la informacion proporcionada del numero de tokens, horas de audio, composicion exacta del dataset ni de si se aplicaron tecnicas de RLHF o fine-tuning adicional. El repositorio de Phoonnx no reentrena el modelo: exporta el checkpoint de Coqui a ONNX y lo integra en su libreria de inferencia, con normalizacion de texto delegada a `scriptconv`.

## Capacidades

- Sintesis de voz (text-to-speech) en finlandes a partir de texto plano.
- Conversion de grafemas a audio mediante `GraphemePhonemizer`; no requiere diccionario fonetico externo.
- Normalizacion de texto previa a la sintesis, gestionada por `scriptconv`.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia via ONNX Runtime, sin dependencia del framework completo de Coqui TTS.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking.
- No es multilingue: unicamente finlandes.

## Casos de uso

- Asistentes de voz en finlandes: el modelo puede integrarse en OVOS como modulo TTS para leer respuestas del asistente, gracias al plugin `ovos-tts-plugin-phoonnx` y a la configuracion en `mycroft.conf`.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en aplicaciones de escritorio o moviles en finlandes, con un grafo ONNX ligero que no requiere GPU.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de accesibilidad en finlandes, con un modelo de 0,1 GB que cabe en dispositivos de bajos recursos.
- Generacion de audio para contenido educativo: produccion de narraciones en finlandes para cursos, audiolibros o material didactico, dado que el corpus CSS10 es de habla leida.
- Prototipado de interfaces conversacionales: validacion rapida de flujos de voz en finlandes antes de invertir en modelos TTS comerciales o de mayor calidad.
- Pipelines de localizacion: generacion automatizada de locuciones en finlandes para videos, tutoriales o demos, integrando el modelo en un script Python con `phoonnx` y `wave`.
- Pruebas de integracion en CI: verificacion de que el pipeline de TTS funciona en entornos sin GPU, al ser un modelo ONNX pequeno y con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que quepa en CPU y en GPUs de gama baja, pero no se documentan cifras.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0,1 GB), pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime a traves de `phoonnx` (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-fi_fi-css10 (este) | VITS | finlandes | no aplica | BSD-3-Clause | Hugging Face (Phoonnx) |
| Coqui TTS fi-css10-vits (original) | VITS | finlandes | no aplica | BSD-3-Clause | GitHub Coqui TTS v0.8.0 |
| Otros VITS de la coleccion Phoonnx | VITS | varios | no aplica | segun modelo | Hugging Face (Phoonnx) |

La comparativa se limita al modelo original de Coqui, del que este repositorio es un empaquetado ONNX, y a otros modelos VITS empaquetados por Phoonnx. No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un unico idioma (finlandes) y una unica voz; no soporta cambio de hablante ni multilingue.
- Entrada basada en grafemas: la calidad puede degradarse con abreviaturas, numeros o texto no normalizado si `scriptconv` no los resuelve correctamente.
- Riesgo de pronunciacion incorrecta en palabras extranjeras o nombres propios, al no usar diccionario fonetico.
- No se documentan sesgos especificos, pero al entrenarse sobre CSS10 (habla leida de dominio publico) puede presentar un registro formal y poca variabilidad prosodica.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endorsement; conviene revisar los terminos del corpus CSS10 y del checkpoint original de Coqui.
- No se documentan cifras de calidad (MOS) ni latencia; para produccion conviene evaluar la inteligibilidad con muestras reales.
- El repositorio tiene muy pocas descargas (76) y ningun like, lo que sugiere poca validacion por parte de la comunidad.
- No apto para tareas de lenguaje, razonamiento, codigo o agentes; su ambito es exclusivamente TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-fi_fi-css10
- Checkpoint original de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--fi--css10--vits.zip
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
