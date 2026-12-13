# typealias/cohere-transcribe-2.0-nano-CoreML

## Resumen

Cohere Transcribe 2.0 Nano CoreML es una conversión cuantizada del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario `typealias`. El modelo original lo desarrolla Cohere Labs y esta conversión lo reempaqueta como modelos Core ML optimizados para ejecutarse íntegramente en la Neural Engine (ANE) de los chips Apple Silicon, sin intervención de CPU ni GPU. El objetivo es ofrecer transcripción de voz totalmente offline y sin dependencias de Python en macOS 15+ e iOS 18+.

La conversión incluye tres variantes cuantizadas autocontenidas (int8, mixta hclip6 y compacta lin6), cada una con los modelos `.mlmodelc` precompilados, el tokenizador, los extractores de features y un paquete Swift listo para compilar. El modelo soporta las 14 lenguas entrenadas del modelo base, detección automática de idioma y marcas de tiempo a nivel de frase y de palabra con resolución de 10 ms.

La relevancia actual reside en su eficiencia: la variante int8 alcanza un 95,74 % de coincidencia exacta frente al modelo PyTorch BF16 en habla estándar, con un tamaño de 442 MB (2,06 veces más pequeña que BF16) y un rendimiento de 82,1 veces tiempo real en un Apple M4 Pro. Es una opción práctica para integrar ASR en aplicaciones nativas de Apple sin coste de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con decodificador con estado y cabeza CTC para timestamps (conversion Core ML del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio evaluado desde 0,37 s hasta 62,5 s por clip) |
| Tipos de cuantizacion | int8 (variante `int8_pure_ane`), mixta hclip6 (`hclip6_mixed_ane`), compacta lin6 (`lin6_compact_ane`); referencia BF16 y FP16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 lenguas) mas deteccion automatica de idioma |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc` precompilados); paquete Swift incluido en `swift/` |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla de tipo encoder-decoder transformer. La conversión Core ML mantiene tres componentes ejecutados íntegramente en la Neural Engine: el encoder, un decodificador con estado (stateful) y una cabeza CTC dedicada a la generación de marcas de tiempo. La variante int8 aplica cuantización de 8 bits sobre los pesos, mientras que las variantes hclip6 y lin6 emplean esquemas de cuantización mixta y compacta respectivamente, con el objetivo de reducir el tamaño a costa de una pequeña pérdida de fidelidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card de la conversión no detalla el proceso de entrenamiento del modelo original. La innovación principal de esta publicación es la conversión completa a ANE: el encoder, el decodificador con estado y la cabeza CTC se ejecutan sin fallback a CPU ni GPU (0 % de cómputo en GPU, 0 % en CPU), lo que reduce el consumo energético y la latencia de arranque (TTFT de 7,1 ms en las variantes más rápidas).

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita.
- Deteccion automatica del idioma de entrada.
- Marcas de tiempo a nivel de frase y a nivel de palabra con resolucion de 10 ms, incluidas lenguas sin espacios como japones y chino.
- Modos de salida `verbatim` y `clean` para controlar el estilo de transcripcion.
- Salida en texto con marcas de tiempo, JSON y subtitulos SRT mediante la CLI Swift incluida.
- Modo rapido `--no-timestamps` para priorizar velocidad cuando no se necesitan marcas temporales.
- Ejecucion totalmente offline y sin Python en macOS 15+ e iOS 18+.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; el modelo es exclusivamente de transcripcion.

## Casos de uso

- Transcripcion de reuniones en macOS: la CLI Swift puede procesar grabaciones largas (clips evaluados de hasta 62,5 s) y generar SRT con marcas de tiempo por palabra, lo que facilita la revision y la busqueda dentro del texto transcrito.
- Subtitulado automatico de video en aplicaciones iOS: la salida SRT nativa y el modo `clean` permiten generar subtitulos listos para publicar sin pasar por servicios en la nube, manteniendo el audio en el dispositivo.
- Notas de voz en apps de productividad: con 7,1 ms de TTFT y 82 veces tiempo real, la transcripcion se percibe como instantanea incluso en fragmentos cortos de menos de 2 s.
- Asistentes de voz offline: la ejecucion 100 % en Neural Engine y el bajo consumo (26,2 a 48,3 mJ por segundo de audio) lo hacen adecuado para dispositivos con bateria limitada y para escenarios sin conectividad.
- Indexacion y busqueda de archivos de audio: las marcas de tiempo por palabra permiten alinear transcripcion y audio para construir indices navegables en aplicaciones de archivo o gestores documentales.
- Transcripcion multilingue en atencion al cliente: la deteccion automatica de idioma y el soporte de 14 lenguas permiten procesar conversaciones de usuarios en distintos idiomas sin configuracion manual.
- Accesibilidad: generacion de subtitulos en tiempo real para personas con discapacidad auditiva en aplicaciones nativas de Apple, con la ventaja de que todo el procesamiento ocurre en el dispositivo.
- Procesamiento por lotes en Mac: la variante `lin6_compact_ane` (365 MB con alineador) permite transcribir grandes volumenes de audio en un Mac con M4 Pro con un rendimiento de 83,5 veces tiempo real.

## Benchmarks y rendimiento

Los resultados se obtuvieron sobre un benchmark multilingue retenido de 131 clips (1.412,0 s de audio en 14 idiomas, desde enunciados de 0,37 s hasta audio de 62,5 s, con habla conversacional, ruido a +10 dB, silencio a -30 dB y modos `verbatim`/`clean`) en un Apple M4 Pro.

| Modelo | Tamano ASR | Total con alineador | Compresion vs BF16 | Coincidencia exacta habla estandar (n=94) | Delta CER | RTFx global |
|---|---:|---:|---:|---:|---:|---:|
| PyTorch BF16 (MPS GPU) | ~912 MB | ~912 MB | 1,00x | 100,0 % (ref) | 0,000 % | 60,4x |
| Core ML FP16 (symphonics) | 899,6 MB | 907,0 MB | 1,01x | 91,49 % | 0,113 % | 49,1x |
| `int8_pure_ane` | 441,9 MB | 462 MB | 2,06x | 95,74 % | 0,032 % | 82,1x |
| `hclip6_mixed_ane` | 381,7 MB | 402 MB | 2,39x | 92,56 % | 0,177 % | 82,1x |
| `lin6_compact_ane` | 344,4 MB | 365 MB | 2,65x | 88,30 % | 0,298 % | 83,5x |

| Modelo | TTFT <= 2 s | TTFT 2-6 s | TTFT 6-16 s | TTFT 16-35 s | Decodificacion (2-6 s / 16-35 s) | Tiempo total 131 clips |
|---|---:|---:|---:|---:|---:|---:|
| PyTorch BF16 (MPS GPU) | 47,4 ms | 56,3 ms | 73,7 ms | 130,1 ms | 459 / 394 tok/s | 23,36 s |
| Core ML FP16 (symphonics) | 62,6 ms | 65,7 ms | 67,6 ms | 70,2 ms | 305 / 304 tok/s | 28,75 s |
| `int8_pure_ane` | 7,6 ms | 13,9 ms | 26,1 ms | 60,6 ms | 455 / 434 tok/s | 17,19 s |
| `hclip6_mixed_ane` | 7,1 ms | 14,0 ms | 25,0 ms | 57,9 ms | 444 / 424 tok/s | 17,19 s |
| `lin6_compact_ane` | 7,1 ms | 13,3 ms | 24,8 ms | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Ejecucion exclusiva en Apple Silicon con macOS 15+ o iOS 18+; requiere Neural Engine (no funciona en Macs Intel).
- VRAM equivalente: no aplica; el modelo reside en memoria unificada y se ejecuta en ANE. Huella de pesos de 365 a 462 MB segun variante.
- GPU recomendadas: no requiere GPU; el 100 % del computo va a la Neural Engine (0 % GPU, 0 % CPU fallback).
- Cabe en cualquier dispositivo Apple Silicon con Neural Engine; el benchmark se realizo en un Apple M4 Pro.
- Despliegue: Core ML con modelos `.mlmodelc` precompilados y paquete Swift nativo en `swift/`; no requiere Python ni frameworks de servidor como vLLM, llama.cpp, Ollama o TGI.
- Latencia: TTFT de 7,1 a 7,6 ms en clips de hasta 2 s; decodificacion de 424 a 455 tok/s; rendimiento global de 82,1 a 83,5 veces tiempo real.
- Consumo energetico: 26,2 mJ por segundo de audio en `lin6_compact_ane` (4,31 veces menos energia de acelerador que PyTorch MPS GPU) y 48,3 mJ por segundo de audio en `int8_pure_ane`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Coincidencia exacta habla estandar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `int8_pure_ane` (esta publicacion) | no disponible | no disponible | 95,74 % | apache-2.0 | Hugging Face (Core ML) |
| `hclip6_mixed_ane` (esta publicacion) | no disponible | no disponible | 92,56 % | apache-2.0 | Hugging Face (Core ML) |
| `lin6_compact_ane` (esta publicacion) | no disponible | no disponible | 88,30 % | apache-2.0 | Hugging Face (Core ML) |
| Core ML FP16 (symphonics) | no disponible | no disponible | 91,49 % | no disponible | Hugging Face (Core ML) |
| PyTorch BF16 (modelo base) | no disponible | no disponible | 100,0 % (referencia) | apache-2.0 | Hugging Face |

La comparacion directa con otros modelos ASR de la misma categoria (por ejemplo, Whisper large-v3 o Parakeet) no esta disponible en la informacion proporcionada. Las unicas alternativas documentadas son las variantes de la propia publicacion, la conversion FP16 de `symphonics` y el modelo base en PyTorch BF16.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS 15+ o iOS 18+; no es desplegable en Linux, Windows ni en GPUs NVIDIA.
- Las variantes mas comprimidas pierden fidelidad: `lin6_compact_ane` baja al 88,30 % de coincidencia exacta frente al 95,74 % de `int8_pure_ane`.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion; no hay informacion sobre sesgos de idioma, acento o genero.
- Riesgo de alucinacion en audio ruidoso o silencioso: la evaluacion incluye condiciones de ruido a +10 dB y silencio a -30 dB, pero no se detallan las tasas de error en esos escenarios por separado.
- La cobertura linguistica se limita a las 14 lenguas entrenadas; no se garantiza un comportamiento correcto fuera de ellas.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano` antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad ni soporte documentado mas alla de la model card.
- No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los datos de entrenamiento, lo que limita la evaluacion independiente del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/typealias/cohere-transcribe-2.0-nano-CoreML
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversion Core ML FP16 de referencia: https://huggingface.co/symphonics/cohere-transcribe-2.0-nano-CoreML
- Paquete Swift incluido en el repositorio: `swift/` (ruta relativa dentro del repo de Hugging Face)
