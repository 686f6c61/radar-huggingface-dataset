# quickasr/cohere-transcribe-2.0-nano-GGUF

## Resumen

Cohere Transcribe 2.0 Nano GGUF es la version cuantizada a formato GGUF Q8_0 del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario quickasr el 25 de diciembre de 2026. Se trata de un paquete de dos ficheros (decoder y encoder de audio con cabeza CTC) pensado para transcripcion offline y en streaming sobre hardware de consumo, tanto en CPU como en GPU.

El modelo base es un sistema ASR conversacional de aproximadamente 83,9 millones de parametros con soporte para 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi y zh). La cuantizacion Q8_0 reduce el uso de memoria de 1,3 GB a 0,9 GB en CPU (1,0 GB a 0,7 GB en GPU) manteniendo tasas de error equivalentes a los pesos originales en BF16.

Su relevancia actual reside en que permite desplegar un ASR multilingue de calidad cercana a modelos en precision completa en un portatil, con decodificacion en streaming acelerada y tiempos por palabra calculados mediante la cabeza CTC, todo bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con decoder y encoder de audio con cabeza CTC) |
| Parametros totales | 83.901.440 (metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits, una escala por cada 32 pesos) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (layout llama.cpp), dos ficheros: decoder 105 MB y mmproj 411 MB |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base. Se conoce que el paquete GGUF separa el modelo en dos componentes: un decoder de 105 MB cuantizado en Q8_0 y un fichero mmproj de 411 MB que contiene el encoder de audio junto con la cabeza CTC, tambien en Q8_0. La cabeza CTC la conserva el conversor de quickasr (llama.cpp la omite en su conversion), lo que permite obtener marcas temporales por palabra durante el streaming; llama.cpp ignora esa cabeza y por tanto no devuelve tiempos por palabra.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO). La model card indica que los pesos fueron modificados mediante cuantizacion con revision `d99838e261282b5198596c33d7a106ca66230ff0` del modelo base y que, en sus pruebas, las transcripciones mantienen la precision del modelo original con menor huella de memoria.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 14 idiomas: arabigo, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Transcripcion offline de ficheros de audio (m4a, WAV, etc.) y en streaming por entrada estandar a 16 kHz mono s16le.
- Decodificacion en streaming con salida JSON por lineas que distingue texto commitido y provisional.
- Tiempos por palabra mediante la cabeza CTC al usar el runtime quickasr (no disponibles en llama.cpp).
- Ejecucion en CPU y GPU (Metal en macOS, Vulkan en el resto de plataformas).
- Integracion con llama.cpp mediante `llama-mtmd-cli` con `--mmproj` y `--audio`.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Subtitulado en directo de retransmisiones, videos y llamadas: el modelo alimenta livesub (proyecto de quickasr) para generar subtitulos bilingues en tiempo real con bloques de streaming de 2 s y latencia mediana inferior a 1,2 s.
- Servicio de transcripcion multilingue en servidor modesto: con 0,9 GB de memoria en CPU y velocidades de 63x offline en un M1 Pro, se pueden procesar horas de audio por noche en una instancia sin GPU.
- Transcripcion de reuniones y entrevistas con marcas temporales: el fichero mmproj con cabeza CTC permite asignar tiempo de inicio por palabra, util para alinear transcripciones con notas o resaltar intervenciones.
- Dictado por voz en aplicaciones de escritorio: al ocupar 0,7 GB en GPU y ejecutar en Metal o Vulkan, es viable integrar un dictado multilingue en portatiles sin dedicar un proceso pesado.
- Busqueda y archivado de audio: la transcripcion offline en 14 idiomas permite indexar bibliotecas de podcasts, clases grabadas o archivos de atencion al cliente para posteriorde busqueda textual.
- Investigacion sobre ASR en hardware de consumo: permite medir errores y latencias de un modelo conversacional de 83,9 M de parametros en configuraciones limitadas sin necesidad de GPU dedicada.
- Evaluacion comparativa de cuantizaciones: al publicarse tasas de error del original BF16 frente a Q8_0, sirve como caso de referencia sobre el impacto real de la cuantizacion en tareas de reconocimiento del habla.

## Benchmarks y rendimiento

Rendimiento en Apple M1 Pro (16 GB) con quickasr, sobre una grabacion de 119 s (velocidad en segundos de audio por segundo; latencia desde el fin de la palabra hasta su primera aparicion en chino/ingles; memoria pico incluyendo el modelo):

| Configuracion | Offline | `--stream` | Latencia en vivo | Memoria |
|---|---|---|---|---|
| Q8_0, CPU | 63x | 9,0x | 0,95 / 1,13 s | 0,9 GB |
| Q8_0, GPU | 88x | 16,7x | 0,89 / 1,06 s | 0,7 GB |
| BF16 original, CPU | aproximadamente igual | no disponible | no disponible | 1,3 GB |
| BF16 original, GPU | aproximadamente igual | no disponible | no disponible | 1,0 GB |

Tasas de error en streaming en GPU con bloques de 2 s y idioma fijado:

| Prueba | Original BF16 | Q8_0 |
|---|---|---|
| Conversaciones en japones, 93 min (CER) | 8,3 % | 8,1 % |
| Chino, AISHELL-1 (CER) | 4,0 % | 4,0 % |
| Ingles, LibriSpeech (WER) | 2,9 % | 2,9 % |
| Aleman / espanol / frances, FLEURS (WER) | 5,0 / 4,6 / 6,5 % | 5,0 / 4,6 / 6,5 % |
| Japones / coreano / chino, FLEURS (CER) | 5,3 / 3,0 / 9,8 % | 5,2 / 3,0 / 9,8 % |

## Requisitos de hardware

- Memoria pico en streaming: 0,9 GB en CPU y 0,7 GB en GPU con Q8_0, frente a 1,3 GB en CPU y 1,0 GB en GPU con los pesos BF16 originales.
- Tamano en disco del repositorio: 0,5 GB (decoder 105 MB + mmproj 411 MB); ambos ficheros son necesarios.
- Aceleracion: Metal en macOS y Vulkan en otras plataformas mediante `--device gpu`; el modo CPU no requiere GPU.
- Probado en Apple M1 Pro de 16 GB; no se han publicado pruebas con A100, H100 ni RTX 4090, pero por tamano (menos de 0,5 GB de pesos y menos de 1 GB de memoria) deberia caber en practicamente cualquier GPU de consumo actual con soporte Vulkan o Metal.
- Motores de despliegue: quickasr 0.8.0 o superior (`npm install -g quickasr`) y llama.cpp (probado en el commit `868803e` con `llama-mtmd-cli`).
- Rendimiento medido en M1 Pro: 63x offline en CPU, 88x offline en GPU, 9,0x/16,7x en streaming con bloques de 2 s; latencia mediana 0,89-1,13 s.
- No se dispone de datos de throughput en GPUs tipo A100 u H100 ni curvas de escalado con lotes concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| quickasr/cohere-transcribe-2.0-nano-GGUF (Q8_0) | 83,9 M | 14 | GGUF | Apache-2.0 | Cuantizado, streaming con tiempos por palabra en quickasr |
| CohereLabs/cohere-transcribe-2.0-nano (BF16) | 83,9 M | 14 | no disponible en la ficha | Apache-2.0 | Modelo base; 1,3 GB en CPU, mismas tasas de error |
| Otros modelos ASR | no disponible | no disponible | no disponible | no disponible | No se ha proporcionado comparativa con Whisper, Parakeet u otros |

## Limitaciones y advertencias

- La cuantizacion Q8_0 no esta documentada en todas las metricas: solo se publican CER/WER en streaming en GPU con bloques de 2 s y idioma fijado; no hay datos de modo offline ni con cambio automatico de idioma.
- llama.cpp no utiliza la cabeza CTC, por lo que en ese runtime se pierden las marcas temporales por palabra; para obtenerlas es necesario usar quickasr.
- No hay informacion sobre el contexto maximo de audio, el comportamiento con audio ruidoso, solapamientos de hablantes ni cambio de idioma dentro de una misma grabacion.
- El modelo basa su licencia Apache-2.0 en la del modelo base; la cuantizacion la conserva, pero un uso comercial deberia verificar tambien las condiciones del proyecto quickasr y de llama.cpp.
- La ficha del autor no incluye evaluaciones sobre sesgos, alucinaciones transcritas o idiomas de baja representacion mas alla de las tasas CER/WER en FLEURS y AISHELL-1.
- El rendimiento solo se ha medido en Apple M1 Pro; no hay datos de CPU x86, ARM no Apple ni GPUs de datacenter.
- La revision reciente (25 de diciembre de 2026) y el bajo numero de descargas (727) implican poca validacion externa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quickasr/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime quickasr: https://github.com/nexustar/quickasr
- Documentacion de rendimiento de quickasr: https://github.com/nexustar/quickasr/blob/main/docs/performance.md
- livesub (subtitulos bilingues en tiempo real): https://github.com/nexustar/livesub
