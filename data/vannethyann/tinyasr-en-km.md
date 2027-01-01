# VannethYann/tinyasr-en-km

## Resumen

`tinyasr-en-km` es un ajuste fino (fine-tune) del modelo de reconocimiento automático del habla TelegramMessenger/TinyASR, especializado en la variante `en-km` (inglés-khmer) y orientado al idioma jemer (khmer). Lo publica el usuario VannethYann en Hugging Face y está pensado para el runtime nativo en Rust dkaraush/tinyasr. El modelo no entrena el codificador acústico: mantiene congelado el backbone Zipformer cuantizado en INT4 (grupo de 64, chunks de streaming de 16 fotogramas) y solo ajusta el decodificador y el joiner de la arquitectura RNN-T, con 2.661.408 parámetros entrenables en float32.

El ajuste se realizó durante una única época sobre 256 clips de entrenamiento extraídos del shard 0 del dataset seanghay/km-speech-corpus, con una tasa de aprendizaje de 1e-4 y semilla 42. Se trata, por tanto, de una línea base inicial: no es un modelo de producción multilingüe consolidado, sino un checkpoint experimental que mejora el CER en jemer respecto al original y sirve como punto de partida para futuras iteraciones.

Su relevancia radica en que combina un footprint muy reducido (28,7 MiB en el paquete cuantizado `tzf.gz` y 10,2 MiB en los pesos float32 del decoder/joiner), velocidades del orden de 15,6× tiempo real en dos hilos de CPU y una licencia Apache-2.0 permisiva, lo que facilita su integración en entornos con recursos limitados para transcripción en jemer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (decoder + joiner) sobre backbone Zipformer (encoder congelado) |
| Parametros totales | No disponible (el paquete completo no desglosa el recuento total); parámetros entrenables del fine-tune: 2.661.408 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Streaming con chunks de 16 fotogramas en el encoder Zipformer (duración máxima exacta no disponible) |
| Tipos de cuantizacion | INT4 grupo 64 para el encoder (`all=4g64`), INT4 grupo 64 para el join (`join=8`), decodificador y embeddings en 8 bits (`dec=8`, `embed=8`) |
| Idiomas soportados | Jemer (`km`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete TinyASR `en-km-finetuned.tzf.gz` (28,7 MiB); `best-head.safetensors` (10,2 MiB) con pesos float32 del decoder y joiner |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de TinyASR: un encoder acústico Zipformer, cuantizado en INT4 con grupos de 64 y configurado para streaming con chunks de 16 fotogramas, junto con un decodificador y un joiner de tipo RNN-T. En este fine-tune solo se entrenan el decodificador y el joiner: 2.661.408 parámetros en float32, almacenados en `best-head.safetensors`. El backbone Zipformer permanece congelado, lo que reduce mucho el coste del ajuste y permite trabajar con datasets pequeños.

El ajuste se realizó con una sola época sobre 256 clips del shard 0 de seanghay/km-speech-corpus (`data/train-00000-of-00005-1bada3bec3702a5e.parquet`, revisión fijada `88709b3a5fffb4323cc560a49688ad67a15405c2`), con `lr = 1e-4` y `seed = 42`. Se utilizaron las divisiones de 32 clips para validación (80,1 s) y 64 clips para test (171,7 s); no se activaron datasets adicionales (`extra_revisions: {}`). La model card no indica el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Reconocimiento automático del habla en tiempo real (pipeline `automatic-speech-recognition`) con streaming por chunks de 16 fotogramas.
- Decodificación en jemer e inglés mediante un decodificador compartido, sujeta a la advertencia de que el ajuste en jemer puede degradar el reconocimiento en inglés.
- Decodificación greedy (Beam 1) y con búsqueda en haz (Beam 4).
- Integración con detección de actividad vocal (VAD) mediante el componente Silero VAD (`silero_vad.onnx.gz`) del repositorio base TelegramMessenger/TinyASR.
- Ejecución en el runtime nativo en Rust dkaraush/tinyasr.
- No se han documentado capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Subtitulado y transcripción de audio jemer en aplicaciones de escritorio: el modelo se ejecuta en dos hilos de CPU a 15,6× tiempo real con latencias medianas de ~154 ms por clip, lo que permite integrarlo en reproductores o editores que generan subtítulos sin GPU.
- Procesamiento por lotes de grabaciones en jemer en servidores modestos: con un paquete de 28,7 MiB y Apache-2.0, se puede desplegar en contenedores pequeños o sin acelerador para transcribir archivos archivados.
- Transcripción en vivo de llamadas o reuniones: el encoder Zipformer procesa chunks de 16 fotogramas junto con Silero VAD, lo que facilita la segmentación de silencios y la emisión incremental de texto.
- Aplicaciones de accesibilidad para hablantes de jemer: la baja latencia (~154 ms de mediana, ~349 ms de P95 con Beam 1) y la ejecución ligera permiten transcripción casi instantánea en portátiles sin GPU dedicada.
- Investigación y línea base para ASR de bajo recurso: el checkpoint sirve como referencia reproducible (revisión fijada del dataset, semilla y SHA-256 del shard) para comparar futuros ajustes multiépoca con más datos.
- Filtrado o etiquetado de audio en pipelines de datos: el modelo puede usarse para generar transcripciones preliminares en jemer antes de una validación humana en corpus como km-speech-corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`) sobre seanghay/km-speech-corpus, split de test de 64 clips (171,7 s), 2 hilos de CPU, entorno Silero VAD:

| Modelo | Decodificación | CER de test | Δ vs. original | Velocidad | RTF | Latencia mediana / P95 |
|---|---|---:|---:|---:|---:|---:|
| Original | Beam 1 (Greedy) | 35,88% | — | 15,5× | 0,0645 | 151,3 / 330,8 ms |
| TinyASR-en-km fine-tuned (recomendado) | Beam 1 (Greedy) | 33,72% | −2,16 pp (−6,0%) | 15,6× | 0,0642 | 153,9 / 349,0 ms |
| Original | Beam 4 | 36,31% | — | 14,4× | 0,0693 | 164,2 / 340,0 ms |
| TinyASR-en-km fine-tuned | Beam 4 | 36,26% | −0,05 pp (−0,1%) | 13,1× | 0,0762 | 163,6 / 472,8 ms |

Validación (32 clips, 80,1 s, Beam 4, usada para selección de checkpoint):

| Modelo | CER de validación | Δ vs. original |
|---|---:|---:|
| Original | 39,79% | — |
| TinyASR-en-km fine-tuned | 36,94% | −2,85 pp (−7,2%) |

Métricas declaradas como `cer`: CER de test Beam 1 = 33,72; CER de test Beam 4 = 36,26; CER de validación Beam 4 = 36,94. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks ajenos a ASR en la información disponible.

## Requisitos de hardware

- Runtime de referencia: dkaraush/tinyasr (Rust, commit 388ffb2e) ejecutado en 2 hilos de CPU; el rendimiento declarado se obtuvo en ese entorno, sin GPU.
- VRAM estimada: no disponible; el paquete completo cuantizado ocupa 28,7 MiB y el fichero de cabeceras 10,2 MiB, por lo que cabría con holgura en cualquier GPU de consumo moderno, aunque el autor no reporta mediciones en GPU.
- GPUs recomendadas: no disponibles; los benchmarks no emplean acelerador.
- Opciones de despliegue: runtime nativo dkaraush/tinyasr; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo basado en transformers de texto.
- Latencia y throughput estimados (2 hilos de CPU, test de 64 clips): Beam 1 greedy con 15,6× tiempo real, RTF 0,0642, latencia mediana 153,9 ms y P95 349,0 ms; Beam 4 con 13,1× tiempo real, RTF 0,0762, mediana 163,6 ms y P95 472,8 ms.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / streaming | CER jemer (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TelegramMessenger/TinyASR (en-km, revisión d65e22a2) | Zipformer + RNN-T | No desglosado en la información | Streaming, chunks de 16 fotogramas | 35,88% (Beam 1) | Apache-2.0 | Hugging Face |
| TinyASR-en-km (este checkpoint) | Zipformer INT4 congelado + RNN-T dec/join ajustados | 2.661.408 entrenables | Streaming, chunks de 16 fotogramas | 33,72% (Beam 1) | Apache-2.0 | Hugging Face (VannethYann/tinyasr-en-km) |
| Otros modelos ASR para jemer | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable documentado es el modelo base, dado que este checkpoint es un fine-tune suyo. La información disponible no enumera otras alternativas de la misma categoría (ASR ligero para jemer).

## Limitaciones y advertencias

- Entrenamiento mínimo: una sola época con 256 clips; los propios autores advierten de que las probabilidades del joiner RNN-T no están calibradas, lo que explica que Beam 4 apenas mejore (36,26% frente a 36,31%).
- Recomendación de decodificación: usar Beam 1 (Greedy), que ofrece mejor precisión, mayor throughput y latencias más estables que Beam 4.
- Evaluación de inglés pendiente: el decodificador `en-km` es compartido; el ajuste solo en jemer puede degradar el reconocimiento en inglés y no se ha vuelto a medir su WER/CER.
- Cobertura del conjunto de evaluación: el test consta de 64 clips (171,7 s) de un único shard, deduplicado por texto pero no separado por hablante; los resultados pueden no generalizar a otros dominios o hablantes.
- Riesgo de alucinación y sesgos: no disponible; no hay análisis documentado.
- Licencia: Apache-2.0 permite uso comercial con las obligaciones habituales de atribución y aviso; el dataset seanghay/km-speech-corpus se distribuye bajo CC BY 4.0 y exige atribución.
- Verificación de métricas: los valores del `model-index` están marcados como `verified: false`.
- Despliegue no convencional: requiere el runtime dkaraush/tinyasr y, para inferencia, emparejar el paquete `en-km-finetuned.tzf.gz` con `silero_vad.onnx.gz`; no es compatible con pilas estándar como transformers sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VannethYann/tinyasr-en-km
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Runtime de inferencia: https://github.com/dkaraush/tinyasr
- Dataset: https://huggingface.co/datasets/seanghay/km-speech-corpus
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
