# Phoonnx/pockettts-fr-kyutai-24l-unicode

## Resumen

pockettts-fr-kyutai-24l-unicode es un modelo de sintesis de voz (text-to-speech) en frances, desarrollado originalmente por Kyutai bajo la arquitectura Pocket TTS y empaquetado en formato ONNX por Phoonnx para su uso con la libreria `phoonnx`. El modelo parte del checkpoint upstream `kyutai/pocket-tts/languages/french_24l` y ha sido convertido a ONNX por KevinAHM antes de su integracion en el ecosistema phoonnx.

La relevancia de este modelo reside en su ligereza y eficiencia: el paquete completo en fp32 ocupa 1.347,2 MB y en int8 apenas 393,9 MB, con un factor de tiempo real (RTF) de 0,862 en fp32 y 0,556 en int8 sobre una CPU AMD Ryzen 5 7600 con 4 hilos. Esto lo hace apto para despliegue en entornos sin GPU, como asistentes de voz locales o sistemas embebidos dentro del stack OVOS.

El modelo acepta texto codificado como puntos de codigo Unicode y ofrece 26 voces predefinidas en frances (alba, anna, azelma, bill_boerst, entre otras), lo que facilita la integracion en aplicaciones de sintesis multi-voz. Su licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (Kyutai) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, int8 |
| Idiomas soportados | frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`flow_lm_main.onnx`, `text_conditioner.onnx`, `flow_lm_flow.onnx`, `mimi_decoder.onnx`, `mimi_encoder.onnx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Pocket TTS de Kyutai, un sistema de sintesis de voz que combina un modelo de lenguaje de flujo (`flow_lm_main`, `flow_lm_flow`) con un codificador de texto (`text_conditioner`) y un codec neuronal Mimi (`mimi_encoder`, `mimi_decoder`). El pipeline se distribuye en cinco ficheros ONNX que deben cargarse conjuntamente para la inferencia. La entrada de texto se realiza como puntos de codigo Unicode, procesados por el fonemizador `UnicodeCodepointPhonemizer` de la libreria `scriptconv`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La conversion a ONNX fue realizada por KevinAHM y el empaquetado para phoonnx por Phoonnx, manteniendo los ficheros int8 del release upstream y conservando `text_conditioner.onnx` y `mimi_encoder.onnx` en fp32 dentro de la variante int8, tal como hace la voz phoonnx.

## Capacidades

- Sintesis de voz en frances a partir de texto Unicode.
- 26 voces predefinidas en frances dentro del ecosistema phoonnx.
- Inferencia en CPU sin necesidad de GPU, con RTF inferior a 1 en ambas precisiones.
- Cuantizacion int8 con calidad verificada: la voz int8 obtuvo una tasa de error de palabra (WER) de 0,167 frente a 0,167 y 0,125 de dos ejecuciones fp32 sobre 5 frases de comprobacion.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto y conversion de script a traves de `scriptconv`.
- No se documentan capacidades de clonacion de voz, control de emocion ni multilingueismo.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra mediante el plugin `ovos-tts-plugin-phoonnx` y permite sintetizar respuestas en frances sin conexion a servicios en la nube, gracias a su bajo consumo de memoria (1.603 MiB en int8).
- Lectura de notificaciones y alertas en dispositivos embebidos: con un paquete int8 de 393,9 MB y RTF de 0,556 en CPU, puede ejecutarse en hardware modesto para anuncios de sistema en frances.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en frances para lectores de pantalla o aplicaciones de lectura, seleccionando entre las 26 voces disponibles para adaptarse al usuario.
- Sistemas de megafonia o anuncios automatizados en entornos franceses: sintesis de mensajes pregrabados o dinamicos con latencia controlada en CPU.
- Prototipado de interfaces conversacionales en frances: al no requerir GPU, permite iterar rapidamente en entornos de desarrollo y pruebas sin infraestructura especializada.
- Educacion de idiomas: generacion de audio en frances con multiples voces para ejercicios de escucha y pronunciacion, usando distintas voces para variar el input.
- Integracion en pipelines de CI/CD para pruebas de audio: la verificacion mediante reconocedor de voz con WER de 0,167 permite automatizar tests de regresion de sintesis.

## Benchmarks y rendimiento

| Precision | Tamano | Memoria pico | RTF (menor es mejor) | WER (5 frases) |
|---|---|---|---|---|
| fp32 | 1.347,2 MB | 2.453 MiB | 0,862 | 0,167 / 0,125 (dos ejecuciones) |
| int8 | 393,9 MB | 1.603 MiB | 0,556 | 0,167 |

Mediciones realizadas en una CPU AMD Ryzen 5 7600 con 4 hilos. El RTF es la mediana de 3 ejecuciones. La memoria pico corresponde al maximo residente de un proceso nuevo que carga la voz y sintetiza una frase.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU.
- Memoria RAM: aproximadamente 2.453 MiB en fp32 y 1.603 MiB en int8 para cargar la voz y sintetizar una frase.
- GPU recomendadas: no disponibles; el modelo se distribuye en ONNX y el benchmark se realizo exclusivamente en CPU.
- Cabe en cualquier equipo consumer con al menos 2,5 GB de RAM libre en fp32 o 1,6 GB en int8.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: RTF de 0,862 (fp32) y 0,556 (int8) en AMD Ryzen 5 7600 con 4 hilos, es decir, sintesis mas rapida que tiempo real en ambos casos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada. La coleccion Pocket TTS de Phoonnx incluye otras voces e idiomas del mismo modelo base, pero no se aportan metricas cruzadas. No disponible.

## Limitaciones y advertencias

- Solo soporta frances; no es multilingue.
- No se documentan sesgos conocidos, pero al ser un modelo de sintesis de voz puede reflejar sesgos de prosodia o timbre derivados de sus datos de entrenamiento.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero puede producir pronunciaciones incorrectas en palabras fuera del dominio o en texto no normalizado correctamente.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar a Kyutai y Phoonnx segun los terminos de la licencia.
- El modelo depende de la libreria `phoonnx` en version preliminar (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.
- La cuantizacion int8 conserva `text_conditioner.onnx` y `mimi_encoder.onnx` en fp32, por lo que el ahorro de memoria es parcial.
- No se documentan capacidades de clonacion de voz ni control fino de prosodia.
- El rendimiento medido corresponde a una CPU concreta; en hardware inferior el RTF podria superar 1.

## Enlaces

- [Hugging Face: Phoonnx/pockettts-fr-kyutai-24l-unicode](https://huggingface.co/Phoonnx/pockettts-fr-kyutai-24l-unicode)
- [Upstream: kyutai/pocket-tts/languages/french_24l](https://huggingface.co/kyutai/pocket-tts/tree/main/languages/french_24l)
- [Conversion ONNX: KevinAHM/pocket-tts-onnx/onnx/french_24l](https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/french_24l)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion Pocket TTS de Phoonnx](https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91)
