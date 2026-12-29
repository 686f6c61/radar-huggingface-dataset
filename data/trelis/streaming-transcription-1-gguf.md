# Trelis/streaming-transcription-1-GGUF

## Resumen

Trelis Streaming Transcription 1 (GGUF) es la conversión oficial a formato GGUF del modelo de reconocimiento automático del habla `Trelis/streaming-transcription-1`, desarrollado por Trelis. Se trata de un modelo multimodal de tipo `Qwen3ASRForConditionalGeneration`, con un codificador de audio `qwen3a` acoplado mediante un proyector a un decodificador de texto basado en `qwen3vl`. El modelo completo tiene aproximadamente 2.031 millones de parámetros y está diseñado para transcripción multilingüe con soporte específico de modo limpio (clean), modo literal (verbatim) y transcripción romanizada de habla Hinglish.

El modelo resuelve el problema de la transcripción local de audio sin depender de servicios en la nube ni de GPU dedicadas: los pesos GGUF permiten ejecutar inferencia en CPU o GPU mediante `llama.cpp` y `llama-mtmd-cli`. Es relevante ahora porque cubre 20 idiomas, incluye controles de estilo de transcripción (suprimir o conservar muletillas del habla espontánea) y ofrece cuantizaciones compactas (desde 1,19 GiB para el decodificador en Q4_K_M) que caben en portátiles y dispositivos de borde.

La versión GGUF distribuida en este repositorio está pensada para transcripción offline de enunciados completos. El entrenamiento original del modelo base contempla streaming causal por fragmentos de 480 ms, pero la implementación actual de `qwen3a` en `llama.cpp` realiza codificación offline de 1,0 s por bloque, por lo que la paridad completa con el streaming incremental requiere la API alojada de Trelis o el checkpoint BF16 canónico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ASRForConditionalGeneration` (decodificador de texto `qwen3vl` + codificador de audio `qwen3a` con proyector) |
| Parametros totales | 2.031.739.904 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 65.536 tokens máximo en `llama.cpp` (recomendado usar `-c 2048` para reducir la memoria de la caché KV) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M para el decodificador; F16 y Q8_0 para el proyector de audio |
| Idiomas soportados | ar, de, el, en, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, vi, zh (20 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (decodificador + `mmproj` para el codificador de audio) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de tipo reconocedor de voz con decodificación autoregresiva. El componente de audio (`qwen3a`) procesa la señal y un proyector la inyecta en el decodificador de texto (`qwen3vl`), de modo que la transcripción se genera como secuencia de texto condicionada por el audio. El modelo base fue entrenado para streaming causal por fragmentos de 480 ms (48 frames) con decodificación intercalada audio-texto `Wait-k = 1`, lo que permite transcripción incremental con latencia baja.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La model card sí documenta que el modelo fue entrenado con soporte explícito de tres modos de transcripción controlados por prompt de sistema: `mode=clean` (suprime muletillas como "um" y "uh"), `mode=verbatim` (las conserva) y `mode=clean;script=hinglish` (transcripción romanizada de habla code-switched hindi-inglés). La conversión a GGUF se realizó con el toolchain `ggml-org/llama.cpp` (commit `0980447e53de96698b19db261baba9a21d6a3707`) y se publican sumas SHA-256 de todos los ficheros en `SHA256SUMS.txt`.

## Capacidades

- Reconocimiento automático del habla multilingüe en 20 idiomas.
- Transcripción en modo limpio (`mode=clean`) que elimina muletillas del habla espontánea.
- Transcripción literal (`mode=verbatim`) que preserva pausas y muletillas ("um", "uh").
- Transcripción romanizada de habla Hinglish (`script=hinglish`) para discurso code-switched hindi-inglés.
- Procesamiento de audio PCM de 16 kHz mono (WAV).
- Inferencia local en CPU o GPU vía `llama.cpp` (`llama-mtmd-cli`).
- Soporte de contexto amplio (hasta 65.536 tokens, configurable).
- Generación determinista con `--temp 0` para transcripción reproducible.
- Integración con endpoints compatibles según los metadatos del repositorio (`endpoints_compatible`).
- Detección de fin de turno semántico y streaming incremental real de 480 ms: solo disponible en la API alojada, no en esta conversión GGUF.

## Casos de uso

- Transcripción local de reuniones y notas de voz: el modelo permite procesar audio de 16 kHz sin enviar datos a la nube, útil para entornos con requisitos de privacidad; el modo `verbatim` conserva las muletillas para análisis de habla espontánea y el modo `clean` produce actas legibles.
- Subtitulado offline de vídeo y podcasts: con cuantizaciones Q4_K_M + mmproj-Q8_0 (~1,52 GiB) puede ejecutarse en portátiles y máquinas sin GPU, generando transcripciones en cualquiera de los 20 idiomas soportados.
- Análisis de llamadas de atención al cliente: la longitud de contexto configurable (hasta 2048 tokens recomendados por fragmento) permite transcribir conversaciones multi-turno y comparar el habla real (`verbatim`) con la normalizada (`clean`) para evaluar calidad del agente.
- Investigación lingüística sobre habla code-switched: el modo `script=hinglish` está específicamente diseñado para discurso hindi-inglés romanizado, un caso poco cubierto por modelos ASR genéricos.
- Pipelines de datos para entrenamiento de modelos: transcripción masiva en CPU de corpus de audio multilingües con verificación de integridad vía `SHA256SUMS.txt`.
- Sistemas embebidos y edge computing: la combinación del decodificador Q4_K_M y el proyector Q8_0 ocupa ~1,52 GiB, viables en dispositivos con memoria RAM limitada y sin aceleración GPU.
- Procesamiento de audio en entornos aislados (air-gapped): `llama.cpp` no requiere conexión de red una vez descargados los pesos, adecuado para instituciones con restricciones de salida de datos.
- Evaluación de calidad ASR en producción: el par F16 + mmproj-F16 sirve como referencia sin cuantizar (WER normalizado estricto del 8,11% y WER normalizado de dígitos del 2,78% en la suite de smoke-test publicada).

## Benchmarks y rendimiento

La model card publica una verificación de humo (`smoke-test`) con `llama-mtmd-cli` en CPU (`-c 2048 --temp 0 -t 4`) sobre una suite de 3 clips de 16 kHz mono en inglés (37 palabras de referencia):

| Combinacion decodificador + proyector | WER normalizado estricto | WER con digitos normalizados | Estado |
|---|---:|---:|---|
| F16 + mmproj-F16 | 8,11% (3/37) | 2,78% (1/36) | Verificado |
| Q8_0 + mmproj-F16 | 8,11% (3/37) | 2,78% (1/36) | Verificado |
| Q8_0 + mmproj-Q8_0 | 5,41% (2/37) | 0,00% (0/36) | Verificado |
| Q4_K_M + mmproj-F16 | 8,11% (3/37) | 2,78% (1/36) | Verificado |
| Q4_K_M + mmproj-Q8_0 | 8,11% (3/37) | 2,78% (1/36) | Verificado |

Prueba adicional con audio real de reunión AMI (9,5 s) usando `Q8_0` + `mmproj-Q8_0`:
- `mode=clean`: "All right, my method is I'm interested in what the competition is doing and want to see how we can make ourselves different from the competition."
- `mode=verbatim`: "Um, all right, my method is, uh, I'm interested in what the competition is doing and want to see how we can make ourselves different from the competition."

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es de reconocimiento del habla, por lo que esos benchmarks no son aplicables.

## Requisitos de hardware

- VRAM/RAM estimada para el decodificador + proyector (mezcla recomendada Q8_0 + mmproj-Q8_0): ~2,34 GiB de memoria para los pesos; añadir la caché KV, que con `-c 2048` es compacta.
- Combinación mínima recomendada: Q4_K_M + mmproj-Q8_0, ~1,52 GiB de memoria, ejecutable en CPU.
- Combinación de máxima calidad: F16 + mmproj-F16, ~4,40 GiB de memoria.
- Cabe en GPU de consumo: sí, incluso en GPUs con 4 GB de VRAM; mediante `llama.cpp` puede ejecutarse íntegramente en CPU sin GPU.
- GPU recomendadas: no se especifican en la documentación; cualquier GPU compatible con `llama.cpp` es válida, y la CPU es suficiente para inferencia de 4 hilos (`-t 4`).
- Opciones de despliegue: `llama.cpp` (`llama-mtmd-cli`, `convert_hf_to_gguf.py`), API alojada de Trelis (`trelis.com/api/streaming-asr`) para streaming 480 ms y detección de fin de turno semántico.
- Latencia y throughput: no se han publicado cifras de latencia ni throughput; la verificación de humo se realizó en CPU con 4 hilos y `--no-warmup` sobre clips de 16 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trelis Streaming Transcription 1 (GGUF) | ~2,03 mil millones | 65.536 (max. en llama.cpp; 2048 recomendado) | 20 | Apache-2.0 | Hugging Face + API alojada |
| Whisper large-v3 (OpenAI) | 1,55 mil millones | Ventana fija por segmento (no causal) | ~99 | MIT | Hugging Face, amplio ecosistema |
| Qwen3-ASR (referencia `qwen3_asr`) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos ASR GGUF (p. ej. whisper.cpp) | 0,07–1,55 mil millones | Ventana por segmento | Según modelo base | Diversas | Hugging Face, GitHub |

La comparación detallada con Whisper large-v3 y Qwen3-ASR no está disponible en la información proporcionada; los datos mostrados para Whisper y otros modelos son de conocimiento general y deben contrastarse con la documentación oficial de cada proyecto.

## Limitaciones y advertencias

- La conversión GGUF ejecuta codificación offline de audio (`qwen3a`, bloques mel de 100 frames / 1,0 s con atención bidireccional), no el streaming causal real de 480 ms con `Wait-k = 1` para el que fue entrenado el modelo original. Para streaming incremental con paridad completa es necesario la API alojada o el checkpoint BF16 canónico.
- No incluye detección semántica de fin de turno en la versión GGUF.
- Los benchmarks publicados son una suite de humo pequeña (37 palabras, 3 clips en inglés); no representan el rendimiento en los 20 idiomas ni en condiciones acústicas adversas.
- No se dispone de información sobre sesgos conocidos del modelo ni sobre su rendimiento en speakers con acento, ruido o canales telefónicos.
- La licencia Apache-2.0 permite uso comercial y redistribución con atribución, pero el modelo base y las dependencias (`llama.cpp`) tienen sus propias licencias, que deben cumplirse.
- El uso en producción requiere gestionar la memoria de la caché KV; con `-c 2048` se reduce, pero contextos mayores consumen más memoria.
- Las sumas SHA-256 deben verificarse para evitar ficheros corruptos, especialmente al combinar decodificador y proyector de distintas cuantizaciones.
- No se dispone de datos de fiabilidad en entornos con latencia estricta ni de consumo energético.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Trelis/streaming-transcription-1-GGUF
- Modelo base canónico BF16: https://huggingface.co/Trelis/streaming-transcription-1
- API alojada de streaming ASR: https://trelis.com/api/streaming-asr/
- Sitio de Trelis: https://trelis.com
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Verificación de integridad: `SHA256SUMS.txt` en el repositorio (ruta relativa al repo)
- Commit canónico del modelo base: `5877b44b1217f7ec982df4780bd64cd96a9dbead`
- Commit del toolchain `llama.cpp`: `0980447e53de96698b19db261baba9a21d6a3707`
