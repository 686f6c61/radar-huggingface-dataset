# Trelis/streaming-transcription-1-GGUF

## Resumen

Trelis Streaming Transcription 1 (GGUF) es la conversión cuantizada en formato GGUF del modelo `Trelis/streaming-transcription-1`, un sistema de reconocimiento automático del habla (ASR) multilingüe desarrollado por Trelis. El modelo base emplea la arquitectura `Qwen3ASRForConditionalGeneration`, que combina un codificador de audio `qwen3a` con un decodificador de texto `qwen3vl`, y está pensado para transcripción incremental con chunks causales de 480 ms (48 frames) y decodificación intercalada audio-texto con Wait-k = 1.

Esta publicación GGUF permite ejecutar la transcripción localmente en CPU y GPU mediante `llama-mtmd-cli` de `llama.cpp`, con pares de ficheros (decodificador de texto + proyector de audio) que van desde ~1,52 GiB hasta ~4,4 GiB según la cuantización. Incluye modos de prompt para transcripción limpia (`mode=clean`), literal con muletillas (`mode=verbatim`) y Hinglish romanizado. Es relevante porque ofrece una alternativa ligera y ejecutable en hardware de consumo para transcripción multilingüe en 20 idiomas, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ASRForConditionalGeneration` (decodificador de texto `qwen3vl` + codificador de audio `qwen3a` con proyector) |
| Parametros totales | 2.031.739.904 (~2,03 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens (el ejemplo de la model card recomienda `-c 2048` para reducir memoria de KV-cache) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (decodificador); F16 y Q8_0 (proyector de audio) |
| Idiomas soportados | 20 idiomas: ar, de, el, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pares: decodificador `-m` + proyector `--mmproj`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3ASRForConditionalGeneration`, que integra un codificador de audio `qwen3a` con un proyector multimodal y un decodificador de texto `qwen3vl`. El modelo base fue entrenado para streaming causal por chunks de 480 ms (48 frames) con decodificación intercalada audio-texto y `Wait-k = 1`, lo que permite emitir texto de forma incremental mientras llega el audio. La conversión a GGUF se realizó con `ggml-org/llama.cpp` en el commit `0980447e53de96698b19db261baba9a21d6a3707`, usando `convert_hf_to_gguf.py` y `llama-quantize`.

Una advertencia técnica importante: el proyector de audio `qwen3a` en `llama.cpp` actualmente opera en modo offline, con chunks mel de 100 frames (1,0 s) y atención bidireccional en el codificador de audio, envuelto en un único bloque `<|audio_start|>...<|audio_end|>` por utterance. Por tanto, esta versión GGUF no reproduce el streaming causal real de 480 ms del checkpoint BF16 original; para streaming incremental por WebSocket y paridad completa con los benchmarks hay que usar la API alojada o el checkpoint canónico. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 20 idiomas, incluyendo español, inglés, árabe, chino, hindi, japonés, coreano, alemán, francés, italiano, portugués, ruso, turco, vietnamita, tailandés, sueco, polaco, neerlandés, griego e indonesio.
- Modos de transcripción configurables mediante prompt de sistema:
  - `mode=clean`: prosa limpia, suprime muletillas como "um" y "uh".
  - `mode=verbatim`: transcripción literal que preserva las muletillas del habla espontánea.
  - `mode=clean;script=hinglish`: Hinglish romanizado para habla con code-switching hindi-inglés.
- Transcripción de audio mono a 16 kHz en formato WAV mediante `llama-mtmd-cli`.
- Capacidad de procesar utterances con contexto de hasta 65.536 tokens, aunque en la práctica se recomienda `-c 2048` para uso local.
- Verificación de integridad mediante fichero `SHA256SUMS.txt` con checksums SHA-256 de todos los `.gguf`.
- No dispone de tool calling, function calling, modo agente ni capacidades de visión o generación de audio; es un modelo específico de ASR.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo puede procesar clips de audio mono a 16 kHz en CPU con `llama-mtmd-cli` usando el par `Q4_K_M` + `mmproj-Q8_0` (~1,52 GiB), lo que permite transcribir grabaciones en portátiles sin GPU dedicada. El modo `verbatim` resulta útil para actas que deban reflejar el habla literal, y `clean` para resúmenes posteriores.
- Subtitulado y transcripción de contenido audiovisual multilingüe: con 20 idiomas soportados, se puede usar como primer paso de un pipeline de subtitulado automático, extrayendo el audio a 16 kHz mono y generando texto por utterance antes de aplicar traducción o formateo.
- Aplicaciones de accesibilidad en tiempo casi real: aunque el GGUF es offline, el procesamiento por utterances de 1,0 s permite integrarlo en aplicaciones de transcripción por bloques para personas con discapacidad auditiva, con latencia controlada y sin depender de servicios en la nube.
- Procesamiento de habla espontánea en investigación: el toggle `clean`/`verbatim` y el modo Hinglish permiten estudiar fenómenos de habla natural (muletillas, code-switching) en corpus de reuniones como AMI, comparando transcripciones literales frente a normalizadas.
- Transcripción de atención al cliente y call centers: para auditar llamadas o generar transcripciones de conversaciones grabadas, el modelo puede ejecutarse en servidores modestos con `Q8_0` + `mmproj-Q8_0` (~2,34 GiB) y ofrecer WER bajo en inglés (5,41% estricto en la suite de smoke-test).
- Integración en pipelines de datos para entrenamiento de modelos: transcripción masiva de corpus de audio en 20 idiomas para generar datasets etiquetados, aprovechando la licencia Apache 2.0 y la ejecución local sin coste por token.
- Transcripción de contenido en hindi-inglés para mercados del sur de Asia: el modo `script=hinglish` está específicamente diseñado para habla con code-switching hindi-inglés, un caso poco cubierto por modelos ASR genéricos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los resultados de smoke-test con `llama-mtmd-cli` en CPU (`-c 2048 --temp 0 -t 4`) sobre una suite de 3 clips de audio en inglés a 16 kHz (37 palabras de referencia):

| Par decodificador + proyector | WER normalizado estricto | WER normalizado con dígitos (`42` = `forty two`) | Estado |
|---|---:|---:|---|
| `F16` + `mmproj-F16` | 8,11% (3/37) | 2,78% (1/36) | Verificado |
| `Q8_0` + `mmproj-F16` | 8,11% (3/37) | 2,78% (1/36) | Verificado |
| `Q8_0` + `mmproj-Q8_0` | 5,41% (2/37) | 0,00% (0/36) | Verificado |
| `Q4_K_M` + `mmproj-F16` | 8,11% (3/37) | 2,78% (1/36) | Verificado |
| `Q4_K_M` + `mmproj-Q8_0` | 8,11% (3/37) | 2,78% (1/36) | Verificado |

También se verificó el toggle de muletillas sobre audio espontáneo de reunión AMI (9,5 s) con `Q8_0` + `mmproj-Q8_0`:
- `mode=clean`: "All right, my method is I'm interested in what the competition is doing and want to see how we can make ourselves different from the competition."
- `mode=verbatim`: "Um, all right, my method is, uh, I'm interested in what the competition is doing and want to see how we can make ourselves different from the competition."

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech, Common Voice, FLEURS) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según el par elegido:
  - `Q4_K_M` + `mmproj-Q8_0`: ~1,52 GiB de pesos (1,19 GiB decodificador + 332,2 MiB proyector).
  - `Q8_0` + `mmproj-Q8_0`: ~2,34 GiB de pesos (2,02 GiB decodificador + 332,2 MiB proyector).
  - `F16` + `mmproj-F16`: ~4,40 GiB de pesos (3,79 GiB decodificador + 612,0 MiB proyector).
  - Añadir memoria para KV-cache: con `-c 2048` es reducida; con `-c 65536` puede ser considerable.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. El modelo está verificado en CPU con `-t 4`; por tamaño, cualquier GPU con 2-4 GB de VRAM libre debería poder ejecutar las cuantizaciones Q4_K_M y Q8_0, y una GPU de 6-8 GB es suficiente para F16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con 4 GB o más de VRAM para Q8_0 + mmproj-Q8_0, y con 2 GB para Q4_K_M + mmproj-Q8_0.
- Opciones de despliegue: `llama.cpp` mediante `llama-mtmd-cli` (documentado). No se mencionan vLLM, Ollama, TGI ni otros backends para esta versión GGUF. Para streaming causal real, la API alojada en trelis.com o el checkpoint BF16 canónico.
- Latencia y throughput: no disponibles. La model card indica que el proyector `qwen3a` en `llama.cpp` procesa chunks mel de 100 frames (1,0 s) por utterance, lo que implica latencia mínima del orden de un chunk de audio en modo offline.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Streaming causal |
|---|---|---|---|---|---|---|
| Trelis Streaming Transcription 1 (GGUF) | ~2,03 B | Hasta 65.536 tokens | 20 | Apache 2.0 | GGUF | No en GGUF (offline por utterance); sí en BF16/API |
| Trelis Streaming Transcription 1 (BF16) | ~2,03 B | Hasta 65.536 tokens | 20 | Apache 2.0 | Safetensors | Sí (480 ms, Wait-k = 1) |
| Whisper large-v3 | ~1,55 B | 30 s de audio por ventana | ~99 | MIT | Múltiples (incl. GGUF) | No (offline) |
| Whisper large-v3-turbo | ~809 M | 30 s de audio por ventana | ~99 | MIT | Múltiples | No (offline) |

Nota: los datos de Whisper se incluyen como referencia de categoría; no provienen de la información proporcionada en esta búsqueda y deben verificarse en sus respectivas model cards. No se dispone de comparativas publicadas por el autor frente a otros modelos ASR.

## Limitaciones y advertencias

- El proyector de audio `qwen3a` en `llama.cpp` opera en modo offline (chunks mel de 100 frames / 1,0 s con atención bidireccional), por lo que esta versión GGUF no ofrece el streaming causal real de 480 ms del modelo base. Para streaming incremental por WebSocket y paridad completa con benchmarks hay que usar la API alojada o el checkpoint BF16.
- No se han publicado benchmarks estándar (LibriSpeech, Common Voice, FLEURS, etc.) en la información disponible; los únicos datos son smoke-tests con 37 palabras en inglés, insuficientes para evaluar robustez en producción.
- El smoke-test se realizó únicamente en inglés; no hay verificación publicada del rendimiento en los otros 19 idiomas soportados.
- Riesgo de alucinación en audio con ruido, silencios o solapamiento de hablantes: no se documentan mecanismos de mitigación ni tasas de falsos positivos.
- El modelo está entrenado para audio mono a 16 kHz; audio con otras frecuencias de muestreo o canales múltiples requiere preprocesado.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base y la API alojada pueden tener términos de servicio propios que conviene revisar.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-14; se trata de una publicación muy reciente sin validación comunitaria.
- El contexto máximo de 65.536 tokens puede consumir mucha memoria de KV-cache; la model card recomienda `-c 2048` para uso local, lo que limita la duración de audio procesable por utterance.
- No hay soporte de tool calling, agentes ni otras capacidades más allá de ASR.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Trelis/streaming-transcription-1-GGUF
- Modelo base BF16: https://huggingface.co/Trelis/streaming-transcription-1
- API alojada y documentación: https://trelis.com/api/streaming-asr/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Checksums SHA-256: https://huggingface.co/Trelis/streaming-transcription-1-GGUF/blob/main/SHA256SUMS.txt
