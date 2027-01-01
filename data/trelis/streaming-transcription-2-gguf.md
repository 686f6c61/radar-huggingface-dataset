# Trelis/streaming-transcription-2-GGUF

## Resumen

Trelis/streaming-transcription-2-GGUF es la conversion oficial a formato GGUF del modelo de reconocimiento automatico del habla Trelis/streaming-transcription-2, desarrollado por Trelis. El modelo resuelve la transcripcion de audio multilingue con control de estilo de salida (prosa limpia, verbatim o hinglish romanizado) y esta disenado originalmente para transcripcion en streaming con segmentos incrementales de 480 ms.

La arquitectura corresponde a `Qwen3ASRForConditionalGeneration`, que combina un decodificador de texto basado en `qwen3vl` con un proyector de encoder de audio `qwen3a`. El modelo cuenta con aproximadamente 2.031 millones de parametros (2.03 B) y soporta 20 idiomas. Esta version GGUF permite ejecutar inferencia local en CPU y GPU mediante `llama.cpp` (`llama-mtmd-cli`) con distintos niveles de cuantizacion.

Su relevancia actual radica en que ofrece una alternativa de despliegue local ligero (entre 1.52 GiB y 2.34 GiB segun la combinacion decodificador + proyector) con calidad verificada identica a la referencia F16 en las pruebas de paridad publicadas, lo que facilita su uso en portatiles y entornos edge sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ASRForConditionalGeneration (decodificador de texto `qwen3vl` + proyector de encoder de audio `qwen3a`) |
| Parametros totales | 2.031.739.904 (~2.03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (maximo; la model card recomienda `-c 2048` para compactar el KV-cache) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (decodificador); F16, Q8_0 (proyector de audio) |
| Idiomas soportados | ar, de, el, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, vi, zh (20 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3ASRForConditionalGeneration`, formada por un decodificador de texto `qwen3vl` y un proyector de encoder de audio `qwen3a`. El modelo base soporta streaming causal por bloques con chunks incrementales de 480 ms (48 frames) y decodificacion intercalada audio-texto con `wait_k = 1`. La model card no detalla los datos de entrenamiento (numero de tokens, composicion del dataset, ni si hubo RLHF o DPO).

La conversion a GGUF se realizo con `ggml-org/llama.cpp` (commit `0980447e53de96698b19db261baba9a21d6a3707`), usando `convert_hf_to_gguf.py` y `llama-quantize`. Un caveat tecnico importante: el proyector de audio `qwen3a` de `llama.cpp` agrupa la codificacion por utterance en chunks mel de 100 frames (1.0 s) con atencion bidireccional en un unico bloque `<|audio_start|>...<|audio_end|>`. Es decir, esta version GGUF funcione como transcripcion offline por utterance, no como streaming incremental real de 480 ms; para streaming genuino hay que usar los pesos BF16 canonicos o la API de Trelis.

## Capacidades

- Transcripcion automatica del habla multilingue en 20 idiomas.
- Control de modo de salida mediante prompt de sistema: `mode=clean` (prosa limpia, suprime muletillas), `mode=verbatim` (preserva muletillas habladas como "um" y "uh") y `script=hinglish` (hinglish romanizado para habla code-switched hindi-ingles).
- Reconocimiento de habla code-switched (hindi-ingles) con salida romanizada.
- Inferencia local en CPU y GPU via `llama.cpp` / `llama-mtmd-cli`.
- Base para deteccion semantica de fin de turno mediante el modelo complementario `Trelis/streaming-turn-end-2`.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades de vision/audio adicionales: no disponible.

## Casos de uso

- Transcripcion de reuniones en local: procesar grabaciones de 16 kHz mono con `llama-mtmd-cli` en un portatil usando la combinacion `Q4_K_M + mmproj-Q8_0` (~1.52 GiB), sin enviar audio a la nube.
- Subtitulado y actas multilingues: aprovechar los 20 idiomas soportados para generar transcripciones en espanol, ingles, frances, aleman, etc., con `mode=clean` para obtener prosa limpia apta para publicacion.
- Transcripcion de entrevistas o notas de voz con fidelidad literal: usar `mode=verbatim` cuando se necesita conservar las muletillas y el habla literal para analisis linguistico o forense.
- Procesado de habla code-switched hindi-ingles: emplear `script=hinglish` para obtener transcripcion romanizada de conversaciones bilingues, util en atencion al cliente en mercados de India.
- Integracion en pipelines de datos de audio en edge: desplegar el modelo en dispositivos con recursos limitados (laptops, mini-PC, servidores sin GPU) usando `Q4_K_M` para volumen de transcripcion offline.
- Sistemas de turn-taking conversacional: combinar este modelo con `Trelis/streaming-turn-end-2` para construir agentes de voz con deteccion de fin de turno, siempre que se use la API o los pesos BF16 para el comportamiento de streaming real.
- Prototipado de ASR en investigacion: validar rapidamente transcripciones con la referencia F16 o Q8_0 en entornos de investigacion con `llama.cpp` y verificacion de integridad via `SHA256SUMS.txt`.

## Benchmarks y rendimiento

La model card publica una sanity check de cuantizacion sobre 3 clips publicos de habla en ingles a 16 kHz mono (39 palabras de referencia), ejecutada en CPU con `llama-mtmd-cli -sys "mode=clean" -p "<__media__>" -c 2048 --temp 0 -n 256`:

| Combinacion decodificador + proyector | WER normalizado estricto | Paridad vs. F16 + mmproj-F16 | Estado |
|---|---:|---:|---|
| F16 + mmproj-F16 | 7.69% (3/39) | Referencia | Verificado |
| Q8_0 + mmproj-F16 | 7.69% (3/39) | Salida identica (0/39 diff) | Verificado |
| Q8_0 + mmproj-Q8_0 | 7.69% (3/39) | Salida identica (0/39 diff) | Verificado |
| Q4_K_M + mmproj-F16 | 7.69% (3/39) | Salida identica (0/39 diff) | Verificado |
| Q4_K_M + mmproj-Q8_0 | 7.69% (3/39) | Salida identica (0/39 diff) | Verificado |

Las 3 diferencias estrictas (3/39) corresponden a normalizacion de abreviaturas en titulos ("Mr." frente a "Mister"); todas las combinaciones cuantizadas produjeron transcripciones identicas byte a byte a la referencia F16 + mmproj-F16. No se han publicado resultados de benchmarks adicionales (WER por idioma, comparativas con otros modelos ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + KV-cache compacto con `-c 2048`):
  - `F16 + mmproj-F16`: ~4.4 GiB de pesos (3.79 GiB + 612 MiB).
  - `Q8_0 + mmproj-Q8_0` (combinacion recomendada): ~2.34 GiB.
  - `Q4_K_M + mmproj-Q8_0`: ~1.52 GiB.
- GPU recomendadas: no disponible (la model card no detalla GPU concretas; las pruebas publicadas se ejecutaron en CPU con `-t 4`).
- Cabe en GPU consumer: si, por el tamano de pesos (1.52-2.34 GiB en combinaciones cuantizadas), es compatible con GPUs consumer de gama media-alta, aunque no se especifican modelos exactos en la documentacion.
- Opciones de despliegue: `llama.cpp` (`llama-mtmd-cli`) para inferencia offline; API gestionada de Trelis (`trelis.com/api/streaming-asr/`) para streaming real; pesos BF16 canonicos con la libreria nativa para funcionalidades avanzadas.
- Latencia y throughput estimados: no disponible (no se publican datos de latencia ni tokens/segundo).
- Nota de contexto: se recomienda pasar `-c 2048` en lugar de asignar el maximo de 65.536 para mantener compacto el KV-cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Trelis/streaming-transcription-2-GGUF | ~2.03 B | 65.536 | 20 | Apache 2.0 | GGUF | Conversion cuantizada para llama.cpp, transcripcion offline por utterance |
| Trelis/streaming-transcription-2 (BF16) | ~2.03 B | 65.536 | 20 | Apache 2.0 | safetensors/BF16 | Pesos canonicos con streaming causal real de 480 ms |
| Trelis/streaming-turn-end-2 | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo complementario para deteccion de fin de turno semantico |

No se dispone de datos publicados de comparativas con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- El proyector de audio `qwen3a` en `llama.cpp` realiza codificacion offline por utterance (chunks de 1.0 s con atencion bidireccional); no reproduce el streaming causal incremental de 480 ms del modelo base.
- Para streaming real, deteccion de fin de turno semantico o despliegue gestionado es necesario usar la API de Trelis o los pesos BF16 canonicos.
- Requiere emparejar siempre un GGUF de decodificador (`-m`) con uno de proyector (`--mmproj`); no funciona con un unico archivo.
- La validacion de calidad publicada se limita a 3 clips en ingles (39 palabras); no hay datos publicados de WER en los otros 19 idiomas.
- Riesgo de alucinacion en audio ruidoso, silencioso o con solapamiento de voces: no disponible (no documentado en la model card).
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios.
- La model card menciona que la API de Trelis ofrece Zero Data Retention y genera versiones mas nuevas (incluida Streaming Transcription 2.5); la version 2 puede quedar por detras de generaciones posteriores en calidad.
- Verificar la integridad de los archivos descargados con `SHA256SUMS.txt` antes de desplegar en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Trelis/streaming-transcription-2-GGUF
- Pesos BF16 canonicos: https://huggingface.co/Trelis/streaming-transcription-2
- Modelo complementario de fin de turno: https://huggingface.co/Trelis/streaming-turn-end-2
- API de streaming ASR de Trelis: https://trelis.com/api/streaming-asr/
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Sumas de verificacion SHA-256: https://huggingface.co/Trelis/streaming-transcription-2-GGUF/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/Trelis/streaming-transcription-2-GGUF/blob/main/LICENSE
