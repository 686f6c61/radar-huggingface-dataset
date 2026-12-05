# Phoonnx/f5tts-ar_eg-habibi_egy-graphemes

## Resumen

f5tts-ar_eg-habibi_egy-graphemes es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura F5-TTS, desarrollado originalmente por SWivid como parte del proyecto Habibi-TTS y empaquetado por Phoonnx en formato ONNX para su uso con la libreria `phoonnx`. El modelo esta especializado en arabe egipcio (`ar-EG`) y convierte caracteres de texto directamente en audio, sin necesidad de un fonemizador externo, gracias a su front end basado en graphemes.

El modelo resuelve el problema de la sintesis de voz en un dialecto arabe especifico (egipcio) que suele estar infrarrepresentado en los sistemas TTS genericos, que tienden a cubrir solo arabe estandar moderno (MSA). Al estar empaquetado en ONNX con versiones fp32 e int8, es apto para despliegue en CPU sin GPU, lo que lo hace util para asistentes de voz locales, sistemas embebidos y aplicaciones de OVOS (Open Voice OS).

La relevancia actual radica en su licencia Apache-2.0 (pese a que el repositorio upstream tiene metadatos mas restrictivos por contener otros modelos), su formato ONNX optimizado para inferencia en CPU y su integracion directa con el ecosistema phoonnx/OVOS. El repositorio ocupa 1,9 GB e incluye los grafos de preprocesado, sintesis y decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS (transformer no autorregresivo con flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, int8 (cuantizacion dinamica de onnxruntime sobre nodos MatMul y Gemm) |
| Idiomas soportados | arabe egipcio (ar-EG) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, `F5_Preprocess.onnx`, `F5_Decode.onnx`; variantes `_int8`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura F5-TTS, un sistema de sintesis de voz no autorregresivo basado en flow matching que genera mel-espectrogramas a partir de texto y los convierte a audio mediante un vocoder. F5-TTS emplea un transformer con atencion completa y un esquema de difusion por flujo (flow matching) para la generacion de audio, lo que permite sintesis rapida y de alta calidad sin decodificacion autorregresiva paso a paso. El modelo original fue entrenado por SWivid dentro del proyecto Habibi-TTS, especializado en dialectos arabes.

El empaquetado de Phoonnx divide el grafo en tres componentes ONNX: preprocesado (`F5_Preprocess`), modelo principal (`model`) y decodificacion (`F5_Decode`). La version int8 se genero mediante cuantizacion dinamica de onnxruntime aplicada unicamente a los nodos MatMul y Gemm, y fue validada contra la version fp32: en 5 frases de comprobacion, la distancia mel-cepstral del audio int8 respecto al fp32 es 1,11 veces la distancia entre dos ejecuciones fp32, lo que indica una degradacion minima. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en arabe egipcio a partir de texto en caracteres (entrada por graphemes, sin fonemizacion externa).
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Inferencia en CPU sin GPU, con versiones fp32 e int8.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto mediante la libreria `scriptconv` (front end `GraphemePhonemizer`).
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS (`ovos-tts-plugin-phoonnx`) y permite sintetizar respuestas en arabe egipcio en dispositivos sin GPU, gracias a su version int8 de 483,5 MB y 1.117 MiB de memoria pico.
- Sistemas embebidos y Raspberry Pi: con un factor de tiempo real de 7,684 en int8 sobre CPU AMD Ryzen 5 7600 (4 hilos), es viable para respuestas de voz en tiempo casi real en hardware de gama media.
- Audiolibros y narracion en dialecto egipcio: el modelo esta especializado en `ar-EG`, lo que permite generar narraciones con pronunciacion dialectal en lugar de arabe estandar, adecuado para contenido local.
- Accesibilidad: lectura en voz alta de texto para usuarios con discapacidad visual que necesiten interfaz en arabe egipcio, desplegable en servidor CPU sin dependencias de GPU.
- Pruebas automatizadas de pipelines de voz: al ser ONNX y determinista en su grafo, se puede usar para generar audio de referencia en tests de integracion de sistemas de voz.
- Prototipado de aplicaciones de voz multilingues: combinado con otros modelos de la coleccion F5-TTS de Phoonnx, permite construir un sistema TTS multi-dialecto con una unica libreria de inferencia.

## Benchmarks y rendimiento

| Precision | Tamano | Memoria pico | Factor de tiempo real (RTF) |
|---|---|---|---|
| fp32 | 1.453,6 MB | 2.746 MiB | 16,737 |
| int8 | 483,5 MB | 1.117 MiB | 7,684 |

Medido en CPU AMD Ryzen 5 7600 con 4 hilos; RTF es la mediana de 3 ejecuciones (menor es mas rapido). No se han publicado resultados de benchmarks de calidad (MOS, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU mediante onnxruntime.
- Memoria RAM: aproximadamente 2.746 MiB en fp32 y 1.117 MiB en int8 (memoria residente pico de un proceso que carga la voz y sintetiza una frase).
- GPU: no requerida; no se documenta soporte GPU en la informacion disponible.
- CPU: funciona en CPU de consumo; las mediciones se hicieron en un AMD Ryzen 5 7600 con 4 hilos.
- Despliegue: libreria `phoonnx` (Python) y plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS ONNX).
- Latencia y throughput: RTF de 16,737 en fp32 y 7,684 en int8 sobre la CPU de referencia; el int8 es aproximadamente 2,2 veces mas rapido.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Despliegue CPU |
|---|---|---|---|---|---|
| f5tts-ar_eg-habibi_egy-graphemes | F5-TTS | ar-EG | ONNX (fp32/int8) | Apache-2.0 | Si (onnxruntime) |
| Otros modelos F5-TTS de la coleccion Phoonnx | F5-TTS | varios | ONNX | segun modelo | Si |
| Habibi-TTS upstream (SWivid) | F5-TTS | varios dialectos arabes | safetensors/PyTorch | Apache-2.0 (modelos especializados) | No documentado en ONNX |

No se dispone de datos de benchmarks comparativos de calidad con otros modelos TTS en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta arabe egipcio (`ar-EG`); no es multilingue.
- No se han publicado datos sobre sesgos, calidad en hablantes concretos ni robustez ante texto ruidoso.
- Riesgo de alucinacion o artefactos de audio en entradas fuera de dominio (texto muy largo, caracteres no arabes, numeros o simbolos no normalizados por `scriptconv`).
- La licencia del modelo empaquetado es Apache-2.0, pero el repositorio upstream tiene metadatos `cc-by-nc-sa-4.0` porque incluye otros modelos (Unified, SAU, UAE) bajo esa licencia; conviene verificar el uso comercial del modelo concreto `Specialized/EGY`.
- La cuantizacion int8 introduce una pequena degradacion de calidad (distancia mel-cepstral 1,11 veces la variabilidad entre ejecuciones fp32); para produccion con maxima fidelidad, usar fp32.
- El RTF en CPU es superior a 1 (16,7 en fp32), por lo que la sintesis es mas lenta que el audio generado en el hardware de referencia; no es apto para tiempo real estricto en CPU de gama baja.
- No se documenta soporte GPU, por lo que el rendimiento depende exclusivamente de la CPU y del numero de hilos configurado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/f5tts-ar_eg-habibi_egy-graphemes
- Upstream (SWivid/Habibi-TTS, Specialized/EGY): https://huggingface.co/SWivid/Habibi-TTS/tree/main/Specialized/EGY
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion F5-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/f5-tts-6af8ea7f407234f6f1f08b30
