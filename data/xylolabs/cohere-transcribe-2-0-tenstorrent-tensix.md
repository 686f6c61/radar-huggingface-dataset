# Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix

## Resumen

Cohere-Transcribe-2.0-Tenstorrent-Tensix es una preparación de pesos, publicada por Xylolabs, del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, adaptada para ejecutarse en los NPU Tensix de Tenstorrent. No es un modelo entrenado desde cero: es un paquete de componentes y operandos preconvertidos (frontend, subsampling, 48 capas de encoder, 8 capas de decoder, cabeza de salida, alineamiento y 9 buckets de frames) listos para cargar con el runner `tensix-runner`.

La relevancia práctica está en que permite inferencia de ASR sobre hardware alternativo a GPU (concretamente un chip Tenstorrent Blackhole p300c) con cuantización BFP8 y decodificación en buckets de longitud variable. Sobre 40 enunciados de LibriSpeech test-clean (362,0 s de audio) reporta un RTF de 0,0304 (32,89x en tiempo real), WER del 1,69 % y 38,56 W de consumo, con 0,78 s de carga del modelo.

El modelo cubre 14 idiomas (ko, en, ja, zh, de, es, fr, it, pt, ar, nl, pl, vi, el) bajo licencia Apache 2.0. El repositorio ocupa 4,3 GB y se distribuye en formato safetensors con operandos en BFP8, BF16 y FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer para ASR (48 capas de encoder y 8 de decoder según la model card); frontend, subsampling, cabeza de salida y alineamiento incluidos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible; la variante soporta 9 buckets de frames en el encoder |
| Tipos de cuantizacion | BFP8 (546 operandos), BF16 nativo (942), FP32 estático (44) |
| Idiomas soportados | ko, en, ja, zh, de, es, fr, it, pt, ar, nl, pl, vi, el |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `components-bfp8/`), más script `load_components.py` |

## Arquitectura y entrenamiento

La model card describe un modelo base CohereLabs/cohere-transcribe-2.0 de tipo ASR encoder-decoder, con 48 capas de encoder, 8 capas de decoder, frontend de audio, módulo de subsampling, cabeza de proyección, módulo de alineamiento y 9 buckets de frames para el encoder. Xylolabs no entrena: convierte y empaqueta los pesos del modelo base en operandos específicos para Tensix, separando los que van en BFP8 (546), los que permanecen en BF16 nativo (942) y los estáticos en FP32 (44), lo que suma 4,34 GB de ficheros en `components-bfp8/`.

No se dispone de datos sobre el corpus de entrenamiento del modelo base, número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovación de decodificación especulativa o atención lineal en la información proporcionada. La adaptación a Tensix sí incorpora una técnica concreta: la compilación de un grafo de operadores por bucket de frames para amortizar el coste de compilación y permitir inferencia en streaming con warmup por bucket.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas: coreano, inglés, japonés, chino, alemán, español, francés, italiano, portugués, árabe, neerlandés, polaco, vietnamita y griego.
- Transcripción con marcas de tiempo y alineamiento (la model card menciona módulo de alignment como componente del paquete).
- Ejecución en hardware Tenstorrent Tensix (Blackhole p300c, QuietBox 2) vía `tensix-runner`.
- Carga en streaming de componentes mediante `load_components.py` para no mantener todos los tensores en memoria a la vez.
- Gestión de audios de distinta duración mediante 9 buckets de frames.
- No consta soporte de tool calling, function calling, agentes, vision, audio input adicional ni modo de razonamiento explícito; la información disponible no los menciona.

## Casos de uso

- Transcripción de reuniones en directo: con RTF de 0,0304 (32,89x tiempo real) sobre Blackhole p300c, un servidor local puede ingerir audio de reuniones en tiempo real y transcribir 14 idiomas simultáneamente sin depender de GPUs, útil para entornos con requisitos de privacidad o de consumo energético (38,56 W medidos).
- Generación de subtítulos para vídeo bajo demanda: el pipeline de ASR con alineamiento y 9 buckets de frames permite procesar archivos de duración variable y emitir sRT o VTT; la velocidad 32,89x hace viable procesar horas de vídeo en minutos por unidad de NPU.
- Atención al cliente con transcripción de llamadas: el modelo puede transcribir grabaciones de call-center en seis idiomas europeos (es, fr, de, it, pt, nl) para análisis de calidad o búsqueda semántica posterior, en equipos con NPU Tenstorrent ya instalados.
- Investigación sobre ASR en sustratos no CUDA: el paquete permite reproducir benchmarks de LibriSpeech y medir WER, RTF y consumo sobre Blackhole p300c en el marco del proyecto `tensix-runner`, ofreciendo un baseline público para estudios de eficiencia energética.
- Transcripción de contenido audiovisual multilingüe: con 14 idiomas y detección automática (si el pipeline la expone; no disponible en la información), puede alimentar pipelines de traducción o indización para EPG, podcasts o catálogos de streaming.
- Despliegue en entornos con restricciones térmicas o eléctricas: 38,56 W por chip permiten integrar transcripción en dispositivos edge o racks densos donde una GPU no es viable; el consumo medido de 1,172 J por segundo de audio es una cifra útil para dimensionar.
- Evaluación comparativa como componente de un stack de datos: la transcripción alineada se puede usar para etiquetar datasets de voz con marcas de tiempo antes de entrenar otros sistemas.

## Benchmarks y rendimiento

Resultados publicados por Xylolabs sobre 40 enunciados de LibriSpeech test-clean (362,0 s de audio), en un único chip Tenstorrent Blackhole p300c dentro de un QuietBox 2, con `ttnn 0.83.0` y `tensix-runner` de 2026-12-17, en pasada en caliente tras warmup por bucket:

| Variante | Chips | RTF | Velocidad | WER | Tiempo total (s) | Carga (s) | Potencia (W) | Energía (J/audio-s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `components-bfp8/` | 1 | 0,0304 | 32,89x | 1,69 % | 11,00 | 0,78 | 38,56 | 1,172 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware destino: NPU Tenstorrent Tensix. El benchmark se realizó sobre un chip Blackhole p300c en un QuietBox 2.
- No se dispone de estimación de VRAM para GPU: el paquete está orientado exclusivamente a Tensix (operandos BFP8/BF16/FP32 para `ttnn`). Tamaño del repo: 4,3 GB; `components-bfp8/` ocupa 4,34 GB.
- No cabe en GPU consumer de forma directa con este paquete; no se documenta ejecución con CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: `hf download Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix --include "components-bfp8/*"` y carga con `tensix_runner.models.cohere_transcribe_v2.CohereTranscribeV2` del repositorio `XylolabsInc/tensix-runner`. También es posible inspeccionar tensores con `components-bfp8/load_components.py`.
- Latencia y throughput medidos: 11,00 s de tiempo total para 362,0 s de audio, 0,78 s de carga del modelo y 38,56 W de potencia, con 1,172 J consumidos por segundo de audio.
- Se recomienda soporte de disco de al menos 5 GB libres y memoria suficiente para cargar los buckets activos, ya que el loader opera en streaming.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Hardware | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Tenstorrent-Tensix | Adaptación de pesos para Tensix | 4,34 GB (operandos) | 14 (ko, en, ja, zh, de, es, fr, it, pt, ar, nl, pl, vi, el) | Apache 2.0 | Tenstorrent Blackhole p300c | WER 1,69 %, RTF 0,0304 en LibriSpeech test-clean |
| CohereLabs/cohere-transcribe-2.0 | Modelo base ASR | no disponible | 14 | Apache 2.0 | GPU / genérico | no disponible |
| Whisper (variantes de referencia) | ASR encoder-decoder | 0,76-1,55 B típicos | multilingüe | MIT / Apache (según variante) | GPU y CPU | no disponible en esta ficha |

La comparativa con Whisper y con otros modelos ASR no se puede cerrar con cifras porque la información proporcionada no incluye sus resultados y no se deben inventar. La única comparación directa documentada es con el modelo base CohereLabs/cohere-transcribe-2.0, del que este paquete hereda arquitectura, idiomas y licencia, añadiendo la conversión de operadores a BFP8 y la ejecución sobre Tensix.

## Limitaciones y advertencias

- Benchmark limitado: el WER de 1,69 % y el RTF de 0,0304 provienen de 40 enunciados de LibriSpeech test-clean (362,0 s de audio en inglés, audio leído y limpio). No hay datos publicados sobre audio real con ruido, solapamiento de hablantes, acentos ni sobre los otros 13 idiomas.
- La integración depende de un proyecto comunitario (`tensix-runner`, Xylolabs) y no está afiliada ni respaldada por Tenstorrent; los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Requiere versiones concretas del entorno (`ttnn 0.83.0`) y un proceso de warmup por bucket; mediciones en frío no están documentadas.
- El modelo puede alucinar contenido en segmentos con ruido o silencios, como es habitual en ASR transformer; no hay tasa de alucinación publicada.
- Sesgos por idioma: el modelo está pensado para 14 idiomas, pero la información disponible no detalla el rendimiento por idioma; el árabe y el vietnamita, con características morfológicas y de escritura distintas, pueden tener un rendimiento menor.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los ficheros `NOTICE` y `LICENSE` del paquete, que recogen el snapshot de origen y la preparación de los pesos.
- No se garantiza compatibilidad con otras variantes de Tenstorrent (Wormhole u otras) porque no se documentan.
- El paquete solo incluye pesos y scripts; no se distribuye el modelo en formatos GGUF, safetensors genéricos para GPU ni pipelines de Transformers estándar, por lo que su portabilidad fuera de Tensix es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/cohere-transcribe-2.0-tenstorrent-tensix/
- Repositorio de cuantización BFP/GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Protocolo de benchmarks: fichero `BENCHMARKS.md` dentro del repositorio en Hugging Face (https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Tenstorrent-Tensix/blob/main/BENCHMARKS.md)
