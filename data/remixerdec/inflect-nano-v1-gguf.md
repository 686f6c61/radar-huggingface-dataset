# remixerdec/Inflect-Nano-v1-GGUF

## Resumen

Inflect-Nano-v1-GGUF es la version cuantizada en formato GGUF del modelo de sintesis de voz Inflect-Nano-v1, desarrollado originalmente por owensong y portado a GGML por el usuario remixerdec. Se trata de un sistema de text-to-speech (TTS) en ingles pensado para dispositivos de muy bajos recursos, con un peso total de aproximadamente 3,46 millones de parametros, lo que lo situa en la categoria de modelos ultraligeros para edge computing.

El repositorio distribuye dos componentes separados: un modelo acustico y un vocoder, ambos en multiples niveles de cuantizacion (f16 hasta q2_k), junto con un diccionario de pronunciacion binario derivado de CMU Pronouncing Dictionary. El objetivo declarado del port es ejecutar TTS completo en un ESP32 con 8 MB de PSRAM, hito que el autor indica haber alcanzado mediante cuantizaciones experimentales q4_0_E.

Su relevancia actual radica en que demuestra que la sintesis neuronal de voz puede llevarse a microcontroladores sin conexion, con tiempos de arranque en frio de aproximadamente 26 segundos con vocoder neuronal completo y unos 6 segundos en modo Griffin-Lim, suficiente para frases cortas en aplicaciones embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo acustico + vocoder, runtime GGML/NanoVoice.cpp) |
| Parametros totales | 3.465.125 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | f16, q8_0, q6_k, q5_k, q5_0, q4_k, q4_0, q4_0_E (experimental), q3_k, q3_k_dynamic, q2_k |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (acoustic y vocoder por separado) + cmudict.bin/cmudict.idx |

## Arquitectura y entrenamiento

Inflect-Nano-v1 es un sistema TTS compuesto por dos redes neuronales: un modelo acustico que convierte fonemas en representaciones mel y un vocoder que transforma esas representaciones en audio. El pipeline completo, segun la documentacion del port, es: texto de entrada, normalizacion y tokenizacion, busqueda en diccionario de pronunciacion (cmudict), conversion a IDs de fonema/tono/idioma, inferencia del modelo acustico, generacion de mel y finalmente sintesis de audio mediante el vocoder.

El frontend de texto emplea un diccionario derivado de CMU Pronouncing Dictionary, convertido a formato binario (cmudict.bin con indice cmudict.idx) para evitar parsear el diccionario de texto completo en el arranque. El repositorio original referencia `tiny_tts_frontend`, lo que sugiere que el frontend esta basado en la libreria tiny-tts. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna exacta (tipo de capas, atencion, dimensiones) del modelo acustico ni del vocoder.

La innovacion tecnica destacable es la cuantizacion experimental q4_0_E, que mantiene los sesgos en fp16 y cuantiza tambien la ultima capa a q4_0, reduciendo el par acustico+vocoder lo suficiente para caber en los 8 MB de PSRAM de un ESP32. Ademas, el port ofrece un modo Griffin-Lim que sustituye al vocoder neuronal para reducir el tiempo de sintesis.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de texto plano.
- Generacion de audio en formato WAV mediante el runtime NanoVoice.cpp.
- Ejecucion en dispositivos embebidos ultraligeros (ESP32 con 8 MB de PSRAM) y en plataformas de escritorio (Linux ARM64, macOS ARM64).
- Dos modos de sintesis: vocoder neuronal completo o Griffin-Lim (mas rapido, calidad inferior).
- Multiples niveles de cuantizacion para ajustar calidad y memoria.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Sintesis de voz en microcontroladores ESP32: el modelo, en cuantizacion q4_0_E, cabe en 8 MB de PSRAM y permite generar avisos hablados en ingles sin conexion, con tiempos de arranque en frio de unos 26 segundos con vocoder neuronal o 6 segundos en modo Griffin-Lim.
- Dispositivos IoT con feedback verbal: altavoces inteligentes, electrodomesticos o wearables que necesitan pronunciar frases cortas en ingles sin depender de la nube, usando la cuantizacion q4_0 o q5_k para equilibrar calidad y memoria.
- Juguetes interactivos y prototipos de robotica: integracion del runtime NanoVoice.cpp en sistemas con recursos limitados para emitir respuestas habladas en tiempo casi real con frases breves.
- Aplicaciones de accesibilidad en hardware barato: dispositivos de lectura de texto en ingles para personas con discapacidad visual, ejecutandose en placas de bajo coste.
- Sistemas de megafonia o anuncios automatizados en entornos sin conectividad: generacion local de mensajes pregrabados dinamicamente en ingles.
- Pruebas de concepto de TTS embebido para investigadores: evaluacion de calidad frente a cuantizacion en un modelo de 3,46 M de parametros, util como referencia para estudiar el impacto de q2_k a q8_0 en calidad de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son tiempos de arranque en frio en ESP32: aproximadamente 26 segundos hasta pronunciar una sola palabra con el vocoder neuronal completo, y aproximadamente 6 segundos en modo Griffin-Lim, descrito como suficiente para frases cortas. No se ofrecen metricas objetivas de calidad (MOS, WER, etc.) ni comparativas numericas.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo completo tiene 3.465.125 parametros; en f16 ocuparia aproximadamente 7 MB solo en pesos, y las cuantizaciones q4_0_E estan disenadas para caber en 8 MB de PSRAM de un ESP32 junto con el vocoder.
- GPU recomendadas: no se requieren GPU; el runtime NanoVoice.cpp esta orientado a CPU y a microcontroladores. En escritorio funciona en CPU (Linux ARM64, macOS ARM64).
- Cabe en consumer GPU: si, aunque no es su objetivo; cualquier GPU moderna puede ejecutarlo, pero el modelo esta pensado para CPU y edge.
- Opciones de despliegue: runtime NanoVoice.cpp (C++/GGML), compilado con `./tools/build.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: en ESP32, unos 26 s en frio con vocoder neuronal y unos 6 s con Griffin-Lim para una palabra o frase corta. No se proporcionan cifras de latencia en escritorio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de TTS ultraligero para edge, donde alternativas habituales serian sistemas como Piper o modelos TTS embebidos basados en VITS, pero no se aportan numeros que permitan una comparacion rigurosa de parametros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inflect-Nano-v1-GGUF | 3.465.125 | No aplica (TTS) | Apache-2.0 | GGUF en Hugging Face |
| Alternativas TTS edge | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- La calidad cae de forma significativa por debajo de q3_k; las cuantizaciones q2_k y q3_k no son recomendables para produccion.
- Las cuantizaciones q4_0_E son experimentales y estan orientadas especificamente a ESP32; su calidad no esta documentada con metricas.
- El modo Griffin-Lim es mas rapido pero de menor calidad, adecuado solo para frases cortas.
- No se han publicado benchmarks objetivos de calidad (MOS, inteligibilidad), por lo que la evaluacion en produccion requiere pruebas propias.
- Los tiempos de arranque en frio en ESP32 (26 s con vocoder neuronal) limitan su uso a aplicaciones que toleren latencia alta o precalienten el modelo.
- Riesgo de errores de pronunciacion en palabras fuera del diccionario CMU (nombres propios, extranjerismos, siglas).
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base owensong/Inflect-Nano-v1 y de las dependencias del frontend (tiny_tts_frontend, CMUdict).
- El repo figura con tamano 0.0 GB en los metadatos del Hub, lo que puede indicar un problema de contabilizacion o de subida de archivos; conviene verificar la integridad de los GGUF antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/remixerdec/Inflect-Nano-v1-GGUF
- Modelo base: https://huggingface.co/owensong/Inflect-Nano-v1
- Runtime NanoVoice.cpp: https://github.com/remixer-dec/NanoVoice.cpp
- Proyecto PocketInkOS (integracion TTS en ESP32): https://github.com/remixer-dec/PocketInkOS/tree/master/src/tts/
- Script de conversion de cmudict: https://github.com/remixer-dec/NanoVoice.cpp/blob/master/tools/compile_cmudict.py
- Diccionario original cmudict.rep: https://huggingface.co/owensong/Inflect-Nano-v1/blob/main/third_party/tiny_tts_frontend/tiny_tts/text/cmudict.rep
- Banner del modelo: https://huggingface.co/owensong/Inflect-Nano-v1/resolve/main/assets/inflect-nano-banner.png
