# smdesai/cohere-transcribe-metal

## Resumen

Cohere Transcribe Metal es un paquete de pesos optimizado para GPU Metal 4 de Apple Silicon, publicado por el usuario smdesai, que reempaqueta los modelos de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano (456M parametros) y CohereLabs/cohere-transcribe-2.0 (2.15B parametros) de Cohere Labs. El objetivo es permitir la carga zero-copy mediante mmap de pesos alineados a paginas de 16 KiB directamente en buffers de GPU Metal, algo que los formatos estandar de Hugging Face no ofrecen de forma nativa.

El paquete resuelve un problema de despliegue concreto: ejecutar transcripcion de voz de alta calidad en dispositivos iOS 27+ y macOS 27+ sin necesidad de conversiones en tiempo de ejecucion ni frameworks intermedios. Incluye dos variantes (una en FP16+Q4 y otra completamente cuantizada a 4 bits con group-32) y cubre los 14 idiomas del modelo original, ademas de deteccion automatica de idioma, modos de transcripcion clean y verbatim, y cabezas de alineacion temporal a nivel de palabra.

La relevancia actual reside en la combinacion de un modelo ASR multilingue con un formato de despliegue especifico para el ecosistema Apple, lo que facilita aplicaciones de transcripcion local en Mac e iPhone con latencia baja y sin dependencia de servicios en la nube. El repositorio ocupa 2.3 GB e incluye tokenizadores, vocabulario y metadatos de configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (variantes de 24 enc / 4 dec y 48 enc / 8 dec) con cabezas de alineacion CTC y convolucional dilatada |
| Parametros totales | 456M (nano) y 2.15B (2.0) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (encoder nano), Q4 group-32 preempaquetado (.q4/.s4), FP32 para normas y sesgos |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) mas deteccion automatica |
| Licencia | Apache 2.0 |
| Formato de pesos | weights.bin alineado a 16 KiB con index.json, vocab.json, tokenizer.json (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Los modelos subyacentes son sistemas de reconocimiento automatico del habla de tipo encoder-decoder transformer. La variante nano emplea 24 capas de encoder y 4 de decoder con 456M parametros; la variante 2.0 emplea 48 capas de encoder y 8 de decoder con 2.15B parametros. Ambos incorporan dos cabezas de alineacion temporal: una CTC en la capa 8 y una cabeza de frontera de palabra basada en convolucion dilatada en las capas 18/24, lo que permite generar marcas de tiempo a nivel de palabra ademas de la transcripcion.

El repositorio no documenta el proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion corresponde a las model cards upstream de CohereLabs, no incluidas en la informacion disponible. La innovacion tecnica de este paquete es el reempaquetado: pesos alineados a paginas de 16 KiB, cuantizacion Q4 preempaquetada en formato group-32 y carga zero-copy mediante mmap en buffers Metal 4, lo que elimina copias intermedias y conversiones en el dispositivo.

## Capacidades

- Transcripcion de voz multilingue en 14 idiomas con deteccion automatica de idioma.
- Dos modos de transcripcion: clean (texto normalizado) y verbatim (transcripcion literal).
- Marcas de tiempo a nivel de palabra mediante dos cabezas de alineacion (CTC y convolucional dilatada).
- Alineacion forzada (forced alignment) para sincronizar texto con audio.
- Ejecucion local en GPU de Apple Silicon (iOS 27+ y macOS 27+) mediante Metal 4.
- Carga zero-copy de pesos desde disco a GPU mediante mmap alineado.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la propia transcripcion.

## Casos de uso

- Transcripcion de reuniones en macOS: el bundle de 2.15B en Q4 (1.364,8 MiB) cabe en memoria unificada de un Mac con chip M-series y permite transcribir conversaciones largas localmente con marcas de tiempo por palabra para generar actas sincronizadas.
- Subtitulado automatico en iOS: la variante nano (803,8 MiB) puede integrarse en una app de iPhone para generar subtitulos con timestamps precisos (diferencia media de 0,22 ms frente a la referencia) sin conexion a red.
- Dictado por voz multilingue: con deteccion automatica de idioma y 14 idiomas soportados, el modelo sirve para apps de dictado que cambian de idioma sin configuracion manual.
- Indexacion y busqueda de archivos de audio: la alineacion forzada permite segmentar audio por palabra y construir indices buscables sobre grabaciones de podcasts o clases.
- Analisis de llamadas de atencion al cliente: el modo verbatim preserva muletillas y repeticiones, util para auditoria de calidad y analisis de sentimiento sobre transcripciones literales.
- Herramientas de accesibilidad: transcripcion en tiempo real de conversaciones presenciales en el dispositivo, sin enviar audio a servidores, lo que reduce riesgos de privacidad.
- Preprocesado de datasets de voz: generacion de transcripciones y alineaciones para corpus multilingues en pipelines de investigacion ejecutados en hardware Apple.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las pruebas de paridad del autor frente a las salidas de referencia de Hugging Face, sobre un conjunto de 28 clips multilingues de FLEURS en modo clean:

| Variante | Exact match vs referencia (28 clips) | Coincidencia de numero de palabras | Diferencia de timestamp (media / P95) |
|---|---:|---:|---:|
| cohere-transcribe-2.0-nano_metal | 22 / 28 (78,6%) | 27 / 28 | 0,22 ms / 0,00 ms |
| cohere-transcribe-2.0_metal_q4 | 21 / 28 (75,0%); 24 / 28 exactas a nivel de palabra (99,2% de paridad) | 27 / 28 | 3,52 ms / 10,00 ms |

No se han publicado resultados de benchmarks estandar (WER en LibriSpeech, Common Voice, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU Apple Silicon con soporte Metal 4: obligatorio iOS 27+ o macOS 27+.
- VRAM/memoria unificada estimada: aproximadamente 0,8 GiB para la variante nano y 1,37 GiB para la variante 2.0 Q4, segun el tamano de los bundles.
- Cabe en cualquier Mac o dispositivo iOS reciente con chip M-series o A-series compatible con Metal 4; no aplica a GPU NVIDIA, AMD ni Intel.
- Despliegue: carga directa de weights.bin mediante mmap en buffers Metal; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles mas alla de las diferencias de timestamp reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/plataforma |
|---|---:|---|---|---|---|
| Cohere Transcribe Metal (este) | 456M / 2.15B | no disponible | 14 | Apache 2.0 | Metal 4, Apple Silicon |
| CohereLabs/cohere-transcribe-2.0 (upstream) | 2.15B | no disponible | 14 | Apache 2.0 | Pesos Hugging Face estandar |
| CohereLabs/cohere-transcribe-2.0-nano (upstream) | 456M | no disponible | 14 | Apache 2.0 | Pesos Hugging Face estandar |
| Whisper large-v3 (referencia de la categoria) | 1.55B | 30 s de audio | ~99 | MIT | Multiplataforma (incluye GGUF, CTranslate2) |

No se dispone de datos de rendimiento comparativo (WER) entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de Metal 4 y de iOS 27+ / macOS 27+, lo que excluye hardware no Apple y versiones anteriores del sistema.
- El formato propietario (weights.bin + index.json) no es compatible con ecosistemas estandar como transformers, llama.cpp o vLLM; requiere un runtime especifico que no se documenta en el repositorio.
- La variante Q4 presenta una paridad de palabra del 99,2% y diferencias de timestamp de hasta 10 ms en el percentil 95, por lo que no es adecuada para aplicaciones que exijan alineacion exacta al milisegundo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- No se documentan sesgos del modelo base ni tasas de alucinacion; al ser un modelo ASR, el riesgo principal es la transcripcion erronea de audio ruidoso o con acentos no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los modelos upstream de CohereLabs, ya que el paquete es un derivado no oficial.
- El autor no publica informacion sobre el proceso de conversion ni scripts de reproduccion, lo que dificulta auditar la integridad de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/cohere-transcribe-metal
- Modelo base nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo base 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
