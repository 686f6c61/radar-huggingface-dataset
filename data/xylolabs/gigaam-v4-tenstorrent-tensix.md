# Xylolabs/GigaAM-v4-Tenstorrent-Tensix

## Resumen

GigaAM-v4-Tenstorrent-Tensix es una versión cuantizada y empaquetada en tiles para la arquitectura Tensix de Tenstorrent del modelo de reconocimiento automático del habla ai-sage/GigaAM-v4. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y está pensado para ejecutar inferencia ASR sobre aceleradores Tensix (Wormhole/Blackhole) usando formatos propietarios `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) en lugar de FP16/BF16 estándar.

El modelo original es un ASR Conformer/Zapformer de 238 M de parámetros para ruso e inglés, con cabeceras RNN-T y CTC, y capacidad de operar en modo full-context y en streaming con ventanas de 160 ms, 320 ms y 640 ms. Esta variante empaqueta los 134 matrices lineales alineadas a tiles del encoder Conformer y de las cabeceras del joint RNNT, mientras que embeddings, convoluciones depthwise, normalizaciones, sesgos y `vad.safetensors` permanecen sin cuantizar.

Su relevancia radica en que permite desplegar un ASR de baja latencia y tamaño reducido (271 MB en bfp8, 154 MB en bfp4) directamente sobre hardware Tenstorrent, con paridad de pesos verificada frente al checkpoint original (PCC medio de 0,999973 en bfp8). La licencia MIT heredada del modelo base simplifica su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer / Zapformer (encoder compartido) con cabeceras duales RNN-T y CTC |
| Parámetros totales | aproximadamente 238 M (revisión RNN-T del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | full-context y streaming (160 ms, 320 ms, 640 ms) |
| Tipos de cuantización | `bfloat8_b` (bfp8, empaquetado en tiles) y `bfloat4_b` (bfp4, 4,5 bits empaquetados) |
| Idiomas soportados | ruso e inglés |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles (`bfp8-packed/`, `bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base GigaAM-v4 es un modelo fundacional de voz basado en Zapformer (familia Conformer) compartido para tareas ASR. Se preentrenó de forma auto-supervisada con 7 millones de horas de audio sin etiquetar y se afinó con 58 000 horas de voz supervisada. La revisión RNN-T emplea dos cabeceras de decodificación (RNN-T y CTC) sobre un mismo encoder, con tokenizadores SentencePiece emparejados, y admite inferencia full-context y en streaming con latencias de 160, 320 y 640 ms.

Esta versión de Xylolabs no modifica el entrenamiento del modelo base (que ya viene dado), sino que aplica una cuantización post-entrenamiento específica para Tensix: 134 matrices lineales se empaquetan en tiles y se convierten a `bfloat8_b` o `bfloat4_b`, mientras que el resto de los tensores se conserva sin cuantizar. No se informa de RLHF ni de técnicas de alineación adicionales en la información disponible.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés con salida end-to-end.
- Doble decodificación RNN-T y CTC sobre el mismo encoder, lo que permite elegir entre precisión y simplicidad de decodificación.
- Decodificación en streaming con latencias de 160 ms, 320 ms y 640 ms para aplicaciones en tiempo real.
- Detección de actividad de voz (VAD) mediante `vad.safetensors` (no cuantizado).
- Manejo de audio farfield, voz telefónica y habla con trastornos (datos de evaluación incluidos).
- Ejecución sobre aceleradores Tenstorrent Tensix (Wormhole/Blackhole) mediante el toolkit `tensix-bfp-gptq`.

## Casos de uso

- Transcripción de llamadas telefónicas para contact centers: el modelo RNN-T obtiene un WER de 6,71 en el conjunto Callcenter, lo que lo hace competitivo frente a Whisper large-v3 (25,96) y Qwen3-ASR (23,95), con un tamaño inferior a 300 MB.
- Subtitulado y transcripción en tiempo real con streaming de 160–640 ms: la inferencia en streaming a 640 ms mantiene 8,49 de WER medio en inglés, adecuado para captions en directo sobre hardware Tenstorrent.
- Sistemas de asistencia a personas con trastornos del habla: el modelo obtiene 12,78–12,88 de WER frente a 33,69 de Whisper large-v3 en el conjunto Disordered Speech, gracias a los 58 000 h de datos supervisados variados.
- Dictado por voz en aplicaciones rusas o bilingües ruso/inglés: el modelo rinde mejor que Nemotron 30B-A4B en el conjunto ruso promedio (5,99 frente a 14,48) con dos órdenes de magnitud menos de parámetros.
- Procesamiento de audio farfield para dispositivos domésticos o conferencias: el WER de 3,62 en Golos Farfield situa al modelo como referencia para audio a distancia.
- Transcripción de contenido educativo con terminología técnica: el WER de 6,80 en Education y 5,07 en Synth IT Terms indica buen manejo de vocabulario especializado.
- Despliegue en entornos edge sobre Tenstorrent Wormhole/Blackhole con cuantización de 4,5 bits: reduce el uso de memoria y ancho de banda de pesos al 57 % respecto a bfp8 (154 MB frente a 271 MB) con una caída controlada de PCC (0,991957 mínimo).

## Benchmarks y rendimiento

WER en ruso (menor es mejor, salida full-context end-to-end):

| Conjunto | GigaAM-v4 RNN-T | GigaAM-v4 CTC | Whisper large-v3 | Parakeet Ultra | Qwen3-ASR 1.7B |
|---|---:|---:|---:|---:|---:|
| Golos Crowd | 4,56 | 5,05 | 12,22 | 2,86 | 13,14 |
| Golos Farfield | 3,62 | 4,07 | 16,11 | 6,47 | 20,22 |
| Russian LibriSpeech | 3,69 | 4,06 | 8,61 | 9,19 | 15,16 |
| Mozilla Common Voice 27 | 2,29 | 2,68 | 5,88 | 5,41 | 7,55 |
| Disordered Speech | 12,88 | 12,78 | 33,69 | 32,13 | 44,29 |
| Callcenter | 6,71 | 7,20 | 25,96 | 20,77 | 23,95 |
| Natural Speech | 8,32 | 8,43 | 16,22 | 13,99 | 17,53 |
| Synth IT Terms | 5,07 | 5,61 | 9,63 | 12,57 | 15,31 |
| Education | 6,80 | 7,04 | 15,72 | 12,19 | 15,65 |
| Promedio | 5,99 | 6,33 | 16,01 | 12,84 | 19,20 |

WER en inglés (subconjunto público de Open ASR, salida end-to-end):

| Conjunto | GigaAM-v4 RNN-T | GigaAM-v4 CTC | Whisper large-v3 | Canary Flash 1B | Parakeet TDT-CTC | GigaAM-v4 RNN-T (640 ms) |
|---|---:|---:|---:|---:|---:|---:|
| Promedio | 7,28 | 7,83 | 7,70 | 7,96 | 7,85 | 8,49 |
| AMI-Cleaned | 7,47 | 11,34 | 13,66 | 11,76 | 12,19 | 8,47 |
| Earnings22-Cleaned-AA-chunked | 7,91 | 7,71 | 7,81 | 6,99 | 8,36 | 8,66 |
| Gigaspeech-Cleaned | 8,38 | 9,78 | 8,37 | 8,65 | 8,43 | 8,98 |
| SPGISpeech | 2,00 | 2,15 | 2,69 | 1,69 | 1,99 | 2,36 |
| URGENT24 | 15,57 | 14,84 | 13,65 | 17,66 | 14,96 | 19,11 |
| Voice Arena Monsoon | 4,88 | 4,44 | 3,95 | 4,58 | 5,10 | 7,06 |

Paridad de pesos (PCC sobre las 134 matrices empaquetadas frente al checkpoint `180301a192bb`):

| Carpeta | Tamaño | Matrices | PCC mínimo | PCC medio | Rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 271,0 MB | 134 | 0,999961 | 0,999973 | 0,00740 |
| `bfp4-packed/` | 154,0 MB | 134 | 0,991957 | 0,993528 | 0,11356 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en bfp8 ocupa 271 MB y en bfp4 154 MB, por lo que cabe cómodamente en cualquier acelerador Tensix actual (Wormhole, Blackhole).
- GPU recomendadas: el modelo está empaquetado para Tensix de Tenstorrent; ejecución sobre GPU NVIDIA/AMD no está documentada en la información disponible.
- Cabida en GPU consumer: no aplica — el formato `bfloat8_b`/`bfloat4_b` empaquetado en tiles es específico de Tensix, aunque puede desempaquetarse a BF16 en CPU para verificación.
- Opciones de despliegue: herramienta `tensix-bfp-gptq` (comandos `verify` y `unpack`), carga mediante `transformers`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la latencia de streaming (160/320/640 ms) es del modelo base, no un dato de rendimiento sobre hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / streaming | WER promedio ruso | Licencia | Formatos |
|---|---|---|---|---|---|
| GigaAM-v4-Tenstorrent-Tensix (este) | ~238 M (bfp8/bfp4) | full-context, 160/320/640 ms | 5,99 (RNN-T) | MIT | safetensors tiles |
| ai-sage/GigaAM-v4 (base) | 238 M / 234 M | full-context, 160/320/640 ms | 5,99 (RNN-T) | MIT | safetensors BF16 |
| Whisper large-v3 | 1,55 B | 30 s ventana, no streaming nativo | 16,01 | MIT | safetensors, GGUF |
| Parakeet Ultra (NVIDIA) | 627 M | no informado | 12,84 | no disponible | no disponible |
| Qwen3-ASR 1.7B | ~1,7 B | no informado | 19,20 | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre ruso e inglés; el resto de idiomas no está soportado.
- La cuantización `bfp4` reduce el tamaño a casi la mitad pero degrada el Rel-L2 medio a 0,11356 y el PCC mínimo a 0,991957; para aplicaciones sensibles conviene usar `bfp8`.
- Algunos tensores (embeddings, convoluciones depthwise, normas, sesgos y VAD) no están cuantizados, por lo que no es un modelo completamente empaquetado.
- El modelo está empaquetado específicamente para Tenstorrent Tensix; ejecutar en otros aceleradores requiere desempaquetar a BF16 primero.
- Proyecto comunitario independiente: no hay garantía de soporte ni compatibilidad con versiones futuras de firmware o toolkits de Tenstorrent.
- No se han publicado evaluaciones end-to-end en hardware Tensix; los benchmarks de WER son del modelo base y la paridad medida es solo en espacio de pesos sobre CPU.
- Riesgo de alucinación en segmentos de audio ruidosos o sin habla; conviene integrar el VAD proporcionado.
- La licencia MIT heredada permite uso comercial sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GigaAM-v4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio del toolkit: https://github.com/XylolabsInc/tensix-bfp-gptq
- Revisión concreta del checkpoint base: https://huggingface.co/ai-sage/GigaAM-v4/tree/180301a192bb45bc2b2ca122e0d4aab24ffe7a96
