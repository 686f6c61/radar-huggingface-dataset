# SanookAi/drama-3-thai-anygpu

## Resumen

Drama-3 Thai Any GPU es una cuantizacion extrema del modelo de sintesis de voz `fishaudio/drama-3`, publicada por SanookAi. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 35.9B parametros orientado a text-to-speech expresivo, clonacion de voz zero-shot y narracion dramatica multihablante. Esta edicion comprime los pesos de 22.97 GiB a 3.05 GiB (-86.7%) mediante poda de expertos y cuantizacion agresiva (w2a16, q2-lf, iq1-s, iq2-xxs), con el objetivo de que el modelo quepa integramente en VRAM de tarjetas graficas de 4 GB.

El problema que resuelve es el acceso a TTS de gran escala en hardware antiguo o de gama baja: el autor reporta ejecucion 100% en VRAM en una GTX 1050 Ti (Pascal, sm_61, sin Tensor Cores) con un pico de 3.17 GiB. El modelo esta especializado en tailandes e ingles, e incluye capacidades de clonacion de voz y etiquetas de emocion/actuacion para narracion.

La relevancia actual reside en la combinacion de un modelo MoE grande con una tecnica de compresion que preserva calidad: el autor reporta un CER del 0.413% en tailandes (mejor que la referencia de ElevenLabs citada, 0.530%) y velocidad superior al tiempo real en RTX 3070 Ti. El repositorio incluye pesos GGUF, runtime CUDA multiarquitectura para Windows y scripts de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con poda de expertos; base `fishaudio/drama-3` |
| Parametros totales | 35.9B (modelo base); numero de expertos tras poda no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w2a16, q2-lf, iq1-s, iq2-xxs (GGUF); pesos de 2 bits con activaciones de 16 bits |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | fish-audio-community-license-1.0 (licencia `other`) |
| Formato de pesos | GGUF (`drama3-thai-anygpu-4gb.gguf`, 3.052 GiB) |
| Tamano del repositorio | 3.4 GB |
| Runtime | audio.cpp v0.9.7 (binario Windows `audio-v0.9.7-v4-anygpu-win-x64-sm61-sm89ptx.zip`, 77.75 MiB) |
| Arquitecturas GPU soportadas | sm_61 (GTX 10) hasta sm_89/sm_90 PTX (RTX 40/50) |
| SHA-256 del GGUF | `39e1737ff88b94686d64cedb5acf3002c355a381f0c51b373c3fbd0ec9bede43` |

## Arquitectura y entrenamiento

El modelo base `fishaudio/drama-3` es un transformer de mezcla de expertos (MoE) de 35.9B parametros disenado para sintesis de voz expresiva. Esta edicion no reentrena el modelo: aplica poda de expertos y cuantizacion de pesos a 2 bits (w2a16) para reducir el tamano en 7.5 veces, manteniendo las activaciones en 16 bits. El autor menciona parches `0001–0007` incluidos en el repositorio, aunque su contenido detallado no esta disponible en la informacion proporcionada.

Los datos de entrenamiento del modelo original no se detallan en la informacion disponible. El autor lista los datasets empleados en la evaluacion y calibracion: `fsicoli/common_voice_22_0`, `google/fleurs`, `Chalermdej/yodas2_sidon_th_tts` y `typhoon-ai/thai-dialect-isan-dataset`. El autor indica que la calibracion se realizo con datos abiertos al 100%, sin usar ElevenLabs ni presupuesto de GPU en la nube. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en tailandes e ingles con prosodia expresiva.
- Clonacion de voz zero-shot a partir de audio de referencia.
- Etiquetas de emocion y actuacion para narracion dramatica.
- Dialogo multihablante de 1 a 16 hablantes.
- Generacion de audio mas rapida que el tiempo real en GPU (hasta 4.60x RT en RTX 3070 Ti con micro-batching B=4).
- Ejecucion 100% en VRAM en tarjetas de 4 GB (pico de 3,248 MiB).
- Soporte de micro-batching para aumentar el throughput.
- No se documentan capacidades de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Narracion de audiolibros en tailandes: el modelo soporta etiquetas de emocion y actuacion, lo que permite generar narracion dramatica con cambios de tono por parrafo; su CER del 0.413% en tailandes reduce las correcciones manuales posteriores.
- Doblaje de contenido en ingles a tailandes: con clonacion de voz zero-shot se puede mantener la identidad vocal del hablante original y generar la pista doblada en una sola pasada.
- Produccion de podcasts multihablante: el soporte de 1 a 16 hablantes y el micro-batching permiten generar dialogos completos con voces diferenciadas; el autor reporta separacion de voces 10/10 en dialogos de dos personas.
- Asistentes de voz en tailandes para dispositivos con GPU modesta: al caber en 4 GB de VRAM (GTX 1050 Ti), puede desplegarse en equipos de escritorio antiguos o portatiles sin GPU dedicada de gama alta.
- Prototipado rapido de voces para videojuegos: la clonacion zero-shot permite generar lineas de dialogo con distintas voces sin entrenamiento adicional, acelerando la iteracion de diseno sonoro.
- Accesibilidad: conversion de texto a voz en tailandes para lectores de pantalla o sistemas de asistencia, ejecutable localmente sin dependencia de servicios en la nube.
- Generacion de contenido para redes sociales: la velocidad superior al tiempo real (1 minuto de audio en ~13 segundos en RTX 3070 Ti) permite producir lotes de locuciones en ciclos cortos.

## Benchmarks y rendimiento

Los datos proceden de las mediciones del autor en la model card; no son resultados de benchmarks estandarizados independientes.

| Metrica | Resultado | Referencia |
|---|---|---|
| Tamano del GGUF | 3.052 GiB (3,277,342,656 B) | -86.7% vs original 22.97 GiB |
| VRAM pico (B=1, GPU-DAC ON) | 3,248 MiB (3.172 GiB) | deja ~848 MiB libres en tarjeta de 4 GB |
| CER tailandes (7-beat RAW) | 0.439% (B=1) / 0.413% (media 3 semillas, B=4) / mejor 0.237% (3/1,340) | ElevenLabs 0.530%; original 1.010% |
| PER tailandes (IPA) | 0.36% (F32+Q4) / 0.27% (UltraTight) / 0.338% (media 3 semillas) | — |
| CER en 10 textos dificiles (CC0, B=4 + FE) | 2.830% CER / 2.723% PER | — |
| Puntuacion de calidad percibida (gemini-3.5-flash) | 9.36/10 media; claridad 10.0/10 en 7/7 clips | — |
| Velocidad en RTX 3070 Ti (8 GB) | 2.95x RT (B=1); 4.39x RT (B=4, 7-beat); 4.60x RT (B=4, 4-beat) | ~20x mas rapido que el original |
| Velocidad estimada en GTX 1050 Ti (4 GB, sm_61) | 1.06x RT (conservador, 43.9 ms/f) a 1.86x RT (optimista, 25.0 ms/f) | GPU-DAC 27x mas rapido que CPU DAC (81.45 ms/f) |

## Requisitos de hardware

- VRAM minima: 4 GB; pico medido de 3,248 MiB en modo 4 GB con GPU-DAC activado (carga de 3,058 MiB, 2.95 GiB en modo UltraTight).
- GPU recomendadas: GTX 1050 Ti (sm_61) como minimo; RTX 3070 Ti para velocidad superior al tiempo real con margen (3.6–3.7 GiB libres).
- Compatibilidad: el binario incluye 576 fatbins que cubren desde GTX 10 (sm_61) hasta RTX 40/50; funciona en Pascal sin Tensor Cores.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas; el autor lo valida en GTX 1050 Ti.
- Despliegue: runtime audio.cpp v0.9.7 incluido en el repositorio (Windows x64); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en RTX 3070 Ti, 1 minuto de audio se genera en ~13 segundos (4.39–4.60x RT); en GTX 1050 Ti, la estimacion calibrada es de 1.06–1.86x RT (las cifras de 1050 Ti son predicciones del autor, no mediciones directas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | VRAM minima | CER tailandes | Licencia |
|---|---|---|---|---|---|---|
| Drama-3 Thai Any GPU (esta ficha) | 35.9B (MoE, podado) | no disponible | 3.05 GiB | 4 GB | 0.413% (media) | fish-audio-community-license-1.0 |
| Drama-3 Thai Pro | 35.9B (MoE, 2,934 expertos) | no disponible | 6.10 GiB | 8 GB | 0.27% (V3 B=4) | fish-audio-community-license-1.0 |
| Drama-3 Thai Turbo | 35.9B (MoE) | no disponible | 5.92 GiB | 8 GB | 0.75% (4b 0.00%) | fish-audio-community-license-1.0 |
| Drama-3 Thai Max | 35.9B (MoE, 9,899 expertos) | no disponible | 11.87 GiB | 12 GB (8 GB paginado) | 0.90% (#1 raw 10-hard) | fish-audio-community-license-1.0 |

Las cuatro variantes comparten el mismo modelo base y licencia; la diferencia principal es el equilibrio entre tamano, VRAM y calidad. No se dispone de comparativas con modelos TTS de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- En el caso `beat_07` (una frase corta de un segundo personaje insertada en la narracion), el modelo puede leerla con la voz del narrador en lugar de con la del personaje; el autor recomienda la variante Pro si este patron es frecuente.
- Las cifras de velocidad en GTX 1050 Ti son predicciones calibradas a partir de mediciones en RTX 3070 Ti, no mediciones directas; el autor recomienda validarlas en hardware real.
- Los resultados de CER y calidad percibida provienen de la evaluacion del propio autor, no de benchmarks independientes; deben tratarse con cautela.
- El modelo solo soporta tailandes e ingles; no se documenta cobertura de otras lenguas.
- La licencia fish-audio-community-license-1.0 impone condiciones de uso comercial que deben revisarse antes de desplegar en produccion; el repositorio la marca como `other`.
- El runtime incluido es exclusivamente para Windows x64; no se documentan binarios para Linux o macOS en la informacion disponible.
- La cuantizacion a 2 bits puede degradar la calidad en voces o dominios no cubiertos por la calibracion; no se han publicado evaluaciones fuera de los datasets del autor.
- No se documentan sesgos especificos del modelo ni tasas de alucinacion en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SanookAi/drama-3-thai-anygpu
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Familia completa Drama-3 Thai: https://huggingface.co/SanookAi/drama-3-thai
- Runtime audio.cpp (referencia en la model card): `0xShug0/audio.cpp v0.9.7`
- Datasets citados: https://huggingface.co/datasets/fsicoli/common_voice_22_0, https://huggingface.co/datasets/google/fleurs, https://huggingface.co/datasets/Chalermdej/yodas2_sidon_th_tts, https://huggingface.co/datasets/typhoon-ai/thai-dialect-isan-dataset
