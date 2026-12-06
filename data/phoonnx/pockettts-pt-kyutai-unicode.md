# Phoonnx/pockettts-pt-kyutai-unicode

## Resumen

pockettts-pt-kyutai-unicode es un modelo de sintesis de voz (text-to-speech) en portugues, desarrollado originalmente por Kyutai como parte de su familia Pocket TTS y empaquetado por Phoonnx para su biblioteca de inferencia ONNX homonima. El modelo convierte texto en portugues en audio inteligible mediante una arquitectura Pocket TTS, que combina un modelo de flujo (flow matching) para la generacion acustica con un decodificador y codificador neuronal Mimi para la representacion y sintesis de audio. El repositorio pesa 0,8 GB y contiene los pesos en formato ONNX.

La relevancia de esta ficha radica en su enfoque practico: no es un modelo de investigacion, sino un artefacto listo para produccion empaquetado para phoonnx, una biblioteca Python y plugin de OVOS (Open Voice OS). Incluye dos variantes de precision (fp32 e int8) con metricas de memoria pico y factor de tiempo real medidas en CPU, lo que facilita su despliegue en entornos sin GPU. El modelo trabaja exclusivamente con portugues y acepta texto como puntos de codigo Unicode, sin fonemizacion linguistica compleja.

Con 97 descargas y sin likes en el momento de la consulta, se trata de un artefacto de nicho orientado a desarrolladores que necesitan TTS en portugues dentro del ecosistema phoonnx/OVOS, con un consumo de memoria modesto (627-900 MiB) y velocidades superiores al tiempo real en CPU de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (flow matching + codec neuronal Mimi) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 (ONNX) |
| Idiomas soportados | portugues (pt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (flow_lm_main, text_conditioner, flow_lm_flow, mimi_decoder, mimi_encoder) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, que se compone de cinco modulos ONNX: `flow_lm_main.onnx` (modelo de lenguaje de flujo principal), `text_conditioner.onnx` (acondicionamiento del texto), `flow_lm_flow.onnx` (cabecera de flow matching para generar latentes acusticos), `mimi_decoder.onnx` y `mimi_encoder.onnx` (codec neuronal Mimi para decodificar latentes a forma de onda y codificar audio de referencia, respectivamente). La sintesis se basa en flow matching sobre representaciones latentes del codec Mimi, un enfoque habitual en TTS neuronales modernos que permite generar audio de forma iterativa y controlada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo original fue entrenado por Kyutai y posteriormente convertido a ONNX por KevinAHM; Phoonnx lo empaqueta junto con su front-end de texto. La innovacion practica destacable es el uso de puntos de codigo Unicode como entrada de texto (mediante `UnicodeCodepointPhonemizer` de scriptconv), lo que evita la necesidad de un fonemizador especifico del idioma y simplifica el pipeline. La variante int8 mantiene `text_conditioner.onnx` y `mimi_encoder.onnx` en fp32 para preservar calidad, y fue validada contra la variante fp32 mediante reconocimiento automatico del habla.

## Capacidades

- Sintesis de voz (text-to-speech) en portugues a partir de texto plano.
- Entrada de texto basada en puntos de codigo Unicode, sin fonemizacion dependiente del idioma.
- Multiples voces predefinidas (26 voces empaquetadas: alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera).
- Inferencia en CPU con factores de tiempo real inferiores a 1 (mas rapido que el tiempo real).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, agentes, vision, audio de entrada (salvo referencia para el encoder Mimi) ni razonamiento multi-paso; es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al portugues.

## Casos de uso

- Asistentes de voz en portugues sobre OVOS: el modelo se integra como plugin TTS nativo y permite respuestas habladas en asistentes domesticos o de escritorio sin GPU, gracias a su memoria pico de 627 MiB en int8.
- Lectura de articulos o notificaciones en aplicaciones portuguesas: con un factor de tiempo real de 0,202 en int8 sobre CPU Ryzen 5 7600, puede sintetizar texto mas rapido de lo que se reproduce, habilitando streaming fluido.
- Generacion de audiolibros o contenido accesible: las 26 voces permiten asignar timbres distintos a narradores o personajes, y el pipeline Unicode simplifica la ingestion de texto sin preprocesado linguistico.
- Sistemas de megafonia o anuncios automatizados en entornos con hardware modesto: el consumo de 627-900 MiB permite ejecutarlo en mini-PC o Raspberry Pi de gama alta junto con otros servicios.
- Prototipado de interfaces conversacionales en portugues: la instalacion via `pip install --pre phoonnx` y la API `TTSModelManager` reducen el tiempo de integracion a unas pocas lineas de codigo.
- Investigacion en TTS de bajo recursos: al ser un artefacto ONNX con variantes fp32 e int8 y metricas de WER publicadas, sirve como linea base reproducible para comparar tecnicas de cuantizacion en sintesis de voz.
- Localizacion de contenido: conversion de textos portugueses a audio para doblaje o subtitulado asistido en flujos de produccion.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano en disco | 439,5 MB | 165,1 MB |
| Memoria pico (RSS) | 900 MiB | 627 MiB |
| Factor de tiempo real (RTF) | 0,314 | 0,202 |
| WER (reconocedor sobre 5 frases) | 0,255 y 0,055 (dos ejecuciones) | 0,236 |

Las mediciones se realizaron en una CPU AMD Ryzen 5 7600 con 4 hilos; el RTF es la mediana de 3 ejecuciones y la memoria pico corresponde al RSS de un proceso nuevo que carga la voz y sintetiza una frase. No se han publicado resultados de benchmarks estandar (MOS, MCD, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. Memoria RAM pico de 900 MiB (fp32) o 627 MiB (int8).
- GPU recomendadas: no disponibles ni necesarias; el artefacto esta optimizado para CPU via ONNX Runtime.
- Cabe en cualquier equipo consumer con al menos 1 GB de RAM libre; probado en AMD Ryzen 5 7600.
- Opciones de despliegue: biblioteca phoonnx (Python) y plugin OVOS `ovos-tts-plugin-phoonnx`; al ser ONNX, puede ejecutarse con ONNX Runtime directamente.
- Latencia y throughput: RTF de 0,314 (fp32) y 0,202 (int8) en la CPU de referencia, es decir, entre 3 y 5 veces mas rapido que el tiempo real con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|---|
| pockettts-pt-kyutai-unicode (este) | no disponible | no disponible | pt | CC-BY-4.0 | ONNX | CPU (phoonnx/OVOS) |
| kyutai/pocket-tts (upstream) | no disponible | no disponible | multi (incluye pt) | CC-BY-4.0 | safetensors/original | GPU/CPU (stack Kyutai) |
| KevinAHM/pocket-tts-onnx | no disponible | no disponible | multi | CC-BY-4.0 | ONNX | CPU (ONNX Runtime) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de alternativas TTS en portugues dentro de la informacion proporcionada. Para una comparacion rigurosa con modelos como VITS, XTTS o Piper seria necesario consultar sus fichas respectivas.

## Limitaciones y advertencias

- Solo soporta portugues; no es multilingue ni acepta otros idiomas sin un modelo especifico.
- La entrada de texto se basa en puntos de codigo Unicode, lo que puede producir pronunciaciones incorrectas en palabras con grafias ambiguas o prestamos linguisticos.
- El WER reportado (0,236-0,255) indica una calidad de sintesis moderada; no se han publicado metricas perceptuales (MOS) que permitan evaluar naturalidad.
- Riesgo de alucinacion acustica o artefactos en frases largas o con caracteres especiales no contemplados por el fonemizador Unicode.
- La licencia CC-BY-4.0 exige atribucion al autor original (Kyutai) y permite uso comercial con esa condicion; conviene revisar los terminos exactos del upstream.
- El modelo esta empaquetado para phoonnx y OVOS; fuera de ese ecosistema requiere integracion manual con ONNX Runtime y el front-end scriptconv.
- No se dispone de informacion sobre sesgos de generacion (acentos, genero, variedades del portugues) ni sobre la composicion del dataset de entrenamiento.
- El artefacto tiene muy baja adopcion (97 descargas, 0 likes), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pockettts-pt-kyutai-unicode
- Modelo upstream (Kyutai): https://huggingface.co/kyutai/pocket-tts/tree/main/languages/portuguese
- Conversion ONNX: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/portuguese
- Biblioteca phoonnx: https://github.com/TigreGotico/phoonnx
- Biblioteca scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Pocket TTS empaquetada: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
