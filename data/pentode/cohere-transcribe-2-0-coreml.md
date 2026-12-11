# Pentode/cohere-transcribe-2.0-coreml

## Resumen

Cohere Transcribe 2 es una familia de modelos de reconocimiento automatico del habla (ASR) desarrollada por Cohere y Cohere Labs, disponible en dos tamanos: 2B parametros y una variante Nano de 456M. Este repositorio concreto, `Pentode/cohere-transcribe-2.0-coreml`, es una conversion no oficial de ambos modelos al formato Core ML de Apple, realizada por un tercero (Pentode) sin reentrenamiento, para ejecucion on-device en Macs con Apple Silicon a traves del paquete Swift TranscribeKit.

La conversion preserva los pesos originales y ofrece cuatro variantes compiladas (nano-fp16, nano-fp32, 2b-fp16, 2b-fp32), cada una con el tokenizer y un fichero de configuracion. El objetivo es permitir transcripcion de voz local en hardware Apple, sin dependencia de la nube, manteniendo una paridad casi exacta con la referencia en PyTorch (mismos tokens en 57 de 57 casos en las variantes fp32).

Los modelos cubren 14 idiomas (arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita) y soportan transcripcion literal o limpia, ademas de deteccion opcional de idioma. El repositorio tiene 15,4 GB en total y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (arquitectura exacta no disponible; se infiere transformer con encoder, CrossKV y decoder) |
| Parametros totales | 2B (variante 2B) y 456M (variante Nano) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de encoder de 35 s por chunk; audio largo mediante chunking (probado hasta 84 s) |
| Tipos de cuantizacion | fp16 y fp32 (Core ML); pesos originales en PyTorch float32 |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlmodelc` compilado de Core ML, con tokenizer y fichero de configuracion |

## Arquitectura y entrenamiento

La conversion mantiene la arquitectura original de Cohere Transcribe 2, que segun la model card se descompone en encoder, CrossKV y decoder, con un front end de audio y decodificacion greedy. El encoder procesa ventanas de 35 segundos y el modelo aplica chunking para audio mas largo, como demuestra el caso de prueba de 84 segundos. No se ha reentrenado ni ajustado: los pesos son los de Cohere, unicamente convertidos a Core ML.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en los modelos originales. La model card de esta conversion se limita a documentar el proceso de conversion, la paridad numerica con la referencia en PyTorch (transformers 5.27.0, float32, CPU, greedy) y las mediciones de velocidad y memoria en un Mac M5 Pro.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas, con salida literal (verbatim) o limpia (clean).
- Deteccion opcional de idioma.
- Procesamiento on-device en Apple Silicon mediante Core ML, sin conexion a red.
- Manejo de audio largo mediante chunking (validado con una grabacion de 84 s).
- Decodificacion greedy determinista, con paridad verificada frente a la referencia PyTorch.
- Dos tamanos (2B y Nano) para equilibrios distintos de precision y velocidad.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion local de reuniones en Mac: el modelo 2B en fp16 procesa audio en tiempo real (42-44x tiempo real) y mantiene los datos en el dispositivo, adecuado para entornos con requisitos de privacidad.
- Subtitulado de videos en 14 idiomas: la variante Nano fp16 (888 MB) permite generar subtitulos con bajo consumo de memoria (0,3 GB de pico) en portatiles Apple Silicon.
- Dictado por voz en aplicaciones macOS: integrable via TranscribeKit con decodificacion greedy y deteccion de idioma, sin latencia de red.
- Analisis de llamadas de atencion al cliente: el modo verbatim preserva fielmente el habla para auditoria, mientras que el modo clean facilita la lectura.
- Investigacion en ASR multilingue: las variantes fp32 ofrecen paridad exacta con la referencia PyTorch (mismos tokens en 57/57 casos), util para reproducir experimentos.
- Prototipado rapido en Swift: el paquete TranscribeKit reproduce el front end de audio y el prompt originales, lo que simplifica la integracion en apps nativas.
- Procesamiento por lotes de archivos de audio en un Mac de sobremesa: el modelo 2B fp32 prioriza fidelidad (23x tiempo real) sobre velocidad.

## Benchmarks y rendimiento

Resultados de word error rate (WER, en porcentaje) reportados en la model card de la conversion:

| Benchmark | Nano original | nano-fp32 | nano-fp16 | 2B original | 2b-fp32 | 2b-fp16 |
|---|---:|---:|---:|---:|---:|---:|
| LibriSpeech test-clean (250) | 1,09 | 1,09 | 1,09 | 0,99 | 0,99 | 0,99 |
| LibriSpeech test-other (250) | 2,55 | 2,55 | 2,55 | 2,13 | 2,13 | 2,13 |
| AMI, Earnings-22, Monsoon, VoxPopuli (media) | 6,75* | 4,62 | 4,61 | 3,63 | 3,63 | 3,62 |
| FLEURS, 14 idiomas (50 cada uno) | 4,25 | 4,25 | 4,26 | 2,96 | 2,96 | 2,96 |
| Mismos tokens que el original | — | 1.815 de 1.817 | 1.806 de 1.817 | — | 1.817 de 1.817 | 1.813 de 1.817 |

(*) El valor de la referencia Nano en el conjunto agregado aparece marcado en la model card; no se detalla la causa.

Rendimiento medido en un Mac Apple M5 Pro (48 GB, macOS 27.2.1) el 2026-12-10:

| Variante | Tamano | Velocidad | Paso de decoder | Memoria pico |
|---|---:|---:|---:|---:|
| nano-fp16 | 888 MB | 84x tiempo real | 2,2-2,3 ms | 0,3 GB |
| nano-fp32 | 1,77 GB | 54x tiempo real | 3,2 ms | 0,5-0,6 GB |
| 2b-fp16 | 4,26 GB | 42-44x tiempo real | 3,8-4,0 ms; 91 ms por ventana de encoder de 35 s | 2,2 GB |
| 2b-fp32 | 8,51 GB | 23x tiempo real | 5,9 ms | 0,6-0,7 GB |

## Requisitos de hardware

- Ejecucion exclusiva en Macs con Apple Silicon (no se ha medido en iPhone ni iPad; el encoder de 3,7 GB del 2B no corre en Neural Engine, por lo que no es apto para iPhone).
- Memoria: planificar aproximadamente el tamano de la variante en RAM adicional, ya que los pesos son ficheros mapeados en memoria y el pico medido no los contabiliza.
- Variante mas ligera: nano-fp16 (888 MB), recomendada para Macs con recursos limitados; encoder en GPU, CrossKV y decoder en Neural Engine.
- Variante de mayor fidelidad: 2b-fp32 (8,51 GB), con encoder y CrossKV en GPU y decoder en CPU.
- Despliegue mediante el paquete Swift TranscribeKit (reproduce front end de audio, prompt y decodificacion greedy); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a Core ML.
- Latencia: entre 2,2 ms y 5,9 ms por paso de decoder segun variante; throughput de 23x a 84x tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2 (original, PyTorch) | 2B / 456M | 14 | Apache 2.0 | safetensors (no confirmado) | Referencia de paridad; requiere PyTorch |
| Este repositorio (Core ML) | 2B / 456M | 14 | Apache 2.0 | `.mlmodelc` | Conversion no oficial, on-device Apple Silicon |
| Whisper large-v3 (referencia de la categoria) | 1,55B | ~99 | MIT | safetensors, GGUF, etc. | Datos no disponibles en la informacion proporcionada para comparacion directa |

No se dispone en la informacion proporcionada de comparaciones directas con otros modelos ASR en los mismos benchmarks, por lo que la comparativa con alternativas como Whisper queda limitada a datos generales de la categoria.

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha, respaldada ni revisada por Cohere ni Cohere Labs; "Cohere" es marca registrada de Cohere Inc.
- Solo funciona en Macs con Apple Silicon; no validado en iPhone, iPad ni en Macs distintos al M5 Pro usado en las mediciones.
- Audio muy superior a 84 segundos no ha sido probado; el comportamiento del chunking en grabaciones largas es incierto.
- Las variantes fp16 pueden diferir del original en empates cercanos de logits (casos documentados con diferencias de 0,00059 y 0,034 en el gap top-2).
- El pico de memoria reportado no incluye los pesos mapeados; hay que sumar el tamano de la variante al planificar RAM.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en dominios especificos (medico, legal, ruido extremo).
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversion de terceros conviene verificar la licencia de los modelos base originales antes de produccion.
- Dependencia del paquete TranscribeKit para reproducir el front end y la decodificacion; cambios en dicho paquete pueden afectar la paridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentode/cohere-transcribe-2.0-coreml
- Modelo base 2B: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Paquete Swift TranscribeKit: https://github.com/zlichtman/TranscribeKit
