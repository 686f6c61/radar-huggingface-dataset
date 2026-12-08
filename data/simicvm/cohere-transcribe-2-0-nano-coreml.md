# simicvm/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por CohereLabs, disenado para transcripcion multilingue en 14 idiomas. Esta ficha describe la conversion realizada por el usuario simicvm a formato Core ML, optimizada especificamente para ejecutarse en la Apple Neural Engine (ANE) de los chips Apple Silicon, con cuantizacion de pesos a 8 bits mediante paletizacion k-means.

La relevancia de esta version radica en su eficiencia en hardware Apple: alcanza un 100% de colocacion de operaciones en la ANE, un WER medio del 5,10% en el conjunto de evaluacion `open_asr_avg7` (69.985 clips) y un throughput de hasta 184,8x RTFx en un M4 Max, lo que supone 2,8x mas rapido que la implementacion en PyTorch con MPS en bf16. El modelo base es una arquitectura FastConformer con decodificador Transformer GQA de 4 capas.

El repositorio incluye tanto bundles `.mlmodelc` precompilados como paquetes `.mlpackage` fuente, con un footprint de runtime de aproximadamente 588 MB. Requiere macOS 15+ o iOS 18+ sobre Apple Silicon para aprovechar el estado KV nativo de `MLState` y los modelos multifuncion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + Transformer decoder GQA de 4 capas (decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 35 s por bucket de encoder (448 frames); buckets de 512 a 3584 frames |
| Tipos de cuantizacion | 8-bit k-means palettization (LUT); encoder `group_size=16` solo en ops lineales, decoder `group_size=64`; convs en FP16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc`, `.mlpackage`), `embed_tokens.bin` (FP16), `mel_filters.bin`, `vocab.json` |

## Arquitectura y entrenamiento

El modelo base emplea un encoder FastConformer exportado como modelo Core ML multifuncion con 7 buckets de longitud (`encode_512` a `encode_3584`), que comparten un unico blob de pesos deduplicado. Las capas `BatchNorm1d` se plegaron en las convoluciones depthwise del Conformer en FP64 antes de la exportacion. La paletizacion 8-bit k-means se aplico unicamente a operaciones lineales, manteniendo las convoluciones en FP16, ya que la paletizacion global degradaba la paridad de la atencion cruzada por la varianza de escala inter-canal.

El decodificador es un Transformer GQA de 4 capas exportado con caches KV empaquetadas en estado `MLState` de macOS 15 (`self_kv` y `cross_kv`), eliminando copias de KV por paso entre CPU y ANE. Se ofrecen dos variantes: `Decoder` (batch 1, 7 funciones) y `DecoderB2` (batch 2, 5 funciones) para decodificacion por lotes de audio superior a 35 s. La cuantizacion del decoder alcanza 0 discrepancias de argmax no empatadas frente a PyTorch FP32 (coseno minimo >= 0,9998).

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Transcripcion de audio de hasta 35 s por bucket, con decodificacion por lotes para audio mas largo mediante `DecoderB2`.
- Dos modos de transcripcion: `verbatim` y `clean`.
- Procesamiento de audio a 16 kHz con frontend log-mel de 128 bins (`n_fft=512`, `win_length=400`, `hop_length=160`).
- Tokenizer SentencePiece de 16.384 tokens con soporte de byte-fallback.
- Ejecucion nativa en Apple Neural Engine con caches KV con estado (`MLState`).
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio generativo en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones en tiempo real en macOS/iOS: el modelo procesa audio de hasta 35 s por bucket con latencias p50 de 19,6 a 120,7 ms segun el conjunto de evaluacion, adecuado para subtitulado casi en directo en aplicaciones nativas Apple.
- Dictado por voz en aplicaciones iOS 18+: la colocacion al 100% en ANE y el footprint de 588 MB permiten integrar el modelo en apps moviles sin recargar la GPU ni la CPU.
- Generacion de subtitulos para contenido audiovisual multilingue: los 14 idiomas soportados cubren la mayoria de mercados europeos y asiaticos, con modos `verbatim` y `clean` para distintos estilos de subtitulo.
- Analisis de llamadas de atencion al cliente: el throughput de 154-194x RTFx en M4 Max permite transcribir grandes volumenes de grabaciones en minutos para su posterior analisis.
- Investigacion en ASR: la disponibilidad de `.mlpackage` fuente y `metadata.json` con IDs de tokens permite recompilar y experimentar con `coremltools`.
- Transcripcion offline en dispositivos sin conectividad: al ejecutarse localmente en Apple Silicon, no requiere envio de audio a servidores externos, lo que facilita el cumplimiento de privacidad.
- Procesamiento por lotes de corpus de audio (164,3 horas en 53,4 minutos en M4 Max) para entrenamiento de modelos downstream o generacion de datasets etiquetados.

## Benchmarks y rendimiento

Evaluado en Apple M4 Max con las configuraciones de Open ASR Leaderboard v1.18.0.

| Dataset | Clips | Metrica | Referencia oficial Cohere | Core ML + ANE (8-bit) | RTFx | Latencia p50 |
|---|---:|---|---:|---:|---:|---:|
| AMI (`ami_cleaned`) | 7.805 | WER % | 7,70% | 7,85% | 154,0x | 19,6 ms |
| Earnings-22 (`earnings22_cleaned_aa`) | 341 | WER % | 5,05% | 5,08% | 194,3x | 120,7 ms |
| GigaSpeech (`gigaspeech_cleaned`) | 18.768 | WER % | 7,33% | 7,32% | 157,8x | 39,9 ms |
| SPGISpeech (`spgispeech`) | 39.341 | WER % | 2,18% | 2,18% | 189,9x | 43,8 ms |
| URGENT24 (`urgent2024`) | 1.000 | WER % | 9,82% | 8,78% | 180,0x | 38,7 ms |

- WER medio en `open_asr_avg7` (69.985 clips): 5,10%, frente al 5,22% publicado por Cohere.
- RTFx agrupado en los 71.056 clips del benchmark completo (164,3 horas de audio): 184,8x.
- RTFx en la suite de sanidad: 256,2x, frente a 91,8x de PyTorch MPS en bf16 (2,8x mas rapido).
- La tabla de benchmarks de la model card queda truncada en el dataset Voice Arena Monsoon, por lo que no se dispone del resto de filas del conjunto de 9 datasets.

## Requisitos de hardware

- Hardware obligatorio: Apple Silicon (M1 o posterior) con macOS 15+ o iOS 18+. No funciona en Intel ni en GPUs NVIDIA/AMD.
- Footprint de runtime: aproximadamente 588 MB (encoder 409 MB, decoders 74 MB + 73 MB, embeddings 32 MB, assets auxiliares).
- VRAM/RAM unificada estimada: no disponible de forma explicita; el footprint sugiere menos de 1 GB de memoria unificada para los pesos, mas el estado KV y buffers de activacion.
- GPU recomendadas: no aplica; el modelo se ejecuta en la Apple Neural Engine, no en GPU discreta.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos de gama de entrada; el benchmark de referencia usa M4 Max.
- Opciones de despliegue: Core ML nativo (`.mlmodelc`), `coremltools` para recompilacion desde `.mlpackage`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a Core ML).
- Throughput: 184,8x RTFx agrupado en M4 Max; latencias p50 entre 19,6 y 120,7 ms segun dataset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core ML + ANE, esta version) | no disponible | audio hasta 35 s/bucket | 5,10% (`open_asr_avg7`) | apache-2.0 | Hugging Face, Core ML |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | 5,22% (referencia oficial) | apache-2.0 | Hugging Face |
| PyTorch MPS bf16 (misma arquitectura base) | no disponible | no disponible | no disponible | apache-2.0 | Implementacion de referencia |

No se dispone de datos de otros modelos ASR comparables (p. ej. Whisper, Parakeet) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de Apple Silicon y macOS 15+/iOS 18+: no es desplegable en Linux, Windows, GPUs NVIDIA ni entornos cloud convencionales.
- El audio se procesa en ventanas de hasta 35 s por bucket; el audio mas largo requiere la logica de decodificacion por lotes con `DecoderB2`.
- La paletizacion 8-bit introduce ligeras diferencias de WER respecto al modelo base (p. ej. AMI 7,85% frente a 7,70%), aunque en URGENT24 mejora (8,78% frente a 9,82%).
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni robustez ante acentos o ruido fuera de los conjuntos evaluados.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base CohereLabs/cohere-transcribe-2.0-nano para confirmar compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- La model card esta truncada en la seccion de benchmarks, lo que impide verificar el rendimiento en los datasets restantes del conjunto de 9.
- No se mencionan capacidades de diarizacion de hablantes, traduccion ni puntuacion automatica.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/simicvm/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Open ASR Leaderboard: no disponible en la informacion proporcionada
- Repositorio coremltools: no disponible en la informacion proporcionada
- Paper o blog de CohereLabs: no disponible en la informacion proporcionada
