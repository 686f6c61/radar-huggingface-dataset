# Xylolabs/GigaAM-v4-Tenstorrent-Tensix

## Resumen

GigaAM-v4-Tenstorrent-Tensix es una exportación cuantizada para aceleradores Tenstorrent Tensix del modelo de reconocimiento automático del habla GigaAM-v4, desarrollado originalmente por ai-sage. El modelo base emplea una arquitectura Conformer (Zapformer) y está disponible en dos variantes de cabezales: RNN-T y CTC, con un encoder compartido. Esta versión concreta es una conversión de los pesos a formatos empaquetados por tiles `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4), pensada para ejecutarse sobre hardware Tensix de Tenstorrent.

La relevancia de esta ficha radica en que permite desplegar un modelo ASR de 238 millones de parámetros (versión RNN-T) en hardware especializado de bajo consumo, manteniendo una paridad de pesos muy alta respecto al checkpoint original (PCC medio de 0,999973 en BFP8 y 0,993528 en BFP4). El modelo está orientado a transcripción de ruso e inglés, con soporte para contexto completo y modos de streaming de 160, 320 y 640 ms.

La cuantización afecta únicamente a 134 matrices lineales alineadas con tiles del encoder Conformer y de los cabezales conjuntos; embeddings, convoluciones depthwise, normalizaciones y sesgos permanecen sin cuantizar. La licencia es MIT, lo que facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (Zapformer) con cabezales duales RNN-T y CTC |
| Parametros totales | 238M (variante RNN-T); 234M (variante CTC) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (modelo ASR; soporta contexto completo y streaming de 160/320/640 ms) |
| Tipos de cuantizacion | BFP8 (bfloat8_b empaquetado por tiles) y BFP4 (bfloat4_b empaquetado por tiles); pesos sin cuantizar en embeddings, convoluciones depthwise, normas y sesgos |
| Idiomas soportados | Ruso e inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado por tiles en carpetas `bfp8-packed/` y `bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base GigaAM-v4 es un modelo fundacional de voz basado en Conformer (denominado Zapformer por el autor) pretrenado con 7 millones de horas de audio sin etiquetar y entrenado con 58.000 horas de voz supervisada. La arquitectura combina un encoder compartido con dos cabezales de decodificación: RNN-T (transductor recurrente neuronal) y CTC. Esta revisión concreta corresponde a la variante RNN-T, que incluye tokenizadores SentencePiece emparejados.

La versión publicada por Xylolabs no entrena el modelo, sino que aplica una cuantización GPTQ por bloques con formato de tiles Tensix (`bfloat8_b` y `bfloat4_b`). Se cuantizan 134 matrices lineales alineadas con tiles, mientras que el resto de componentes (embeddings, convoluciones depthwise, normas, sesgos y el archivo `vad.safetensors`) se mantienen en precisión original. El proceso de verificación y desempaquetado se realiza mediante la herramienta `tensix-bfp-gptq`.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Transcripción en modo de contexto completo y en modo streaming con ventanas de 160 ms, 320 ms y 640 ms.
- Salidas duales: transcripción cruda y transcripción end-to-end (E2E) mediante cabezales RNN-T y CTC.
- Detección de actividad de voz (VAD) incluida en `vad.safetensors`.
- Soporte de tokenización SentencePiece emparejada.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de llamadas de centro de contacto: el modelo está entrenado con datos de callcenter y obtiene un WER medio de 6,71% en RNN-T sobre ruso, lo que lo hace adecuado para transcripción de conversaciones telefónicas con ruido y habla espontánea.
- Subtitulado y transcripción en streaming: los modos de 160, 320 y 640 ms permiten generar subtítulos en tiempo real para vídeo o retransmisiones en ruso e inglés.
- Asistentes de voz en dispositivos con aceleradores Tenstorrent: al estar empaquetado en formato Tensix, puede desplegarse en hardware Wormhole o Blackhole para inferencia local de bajo consumo.
- Análisis de grabaciones de entornos educativos: el modelo reporta un WER de 6,80% en el conjunto Education, adecuado para transcribir clases y material formativo.
- Procesamiento de habla con trastornos del lenguaje: con un WER de 12,88% en Disordered Speech, puede emplearse en aplicaciones de accesibilidad y transcripción clínica.
- Transcripción de vocabulario técnico de TI: el conjunto Synth IT Terms obtiene un WER de 5,07%, útil para documentación técnica y soporte especializado.
- Evaluación de calidad de audio y transcripción en pipelines de datos: la combinación de VAD y ASR permite segmentar y transcribir grandes volúmenes de audio en inglés y ruso.

## Benchmarks y rendimiento

Resultados de WER (%) en ruso para GigaAM-v4 (contexto completo, E2E):

| Conjunto | GigaAM-v4 RNN-T | GigaAM-v4 CTC | GigaAM-v3 RNN-T | Whisper large-v3 (auto) | Nemotron 30B-A4B (auto) | Parakeet Ultra | Qwen3-ASR 1.7B (auto) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Golos Crowd | 4,56 | 5,05 | 7,43 | 12,22 | 4,36 | 2,86 | 13,14 |
| Golos Farfield | 3,62 | 4,07 | 4,97 | 16,11 | 8,25 | 6,47 | 20,22 |
| Russian LibriSpeech | 3,69 | 4,06 | 5,77 | 8,61 | 9,16 | 9,19 | 15,16 |
| Mozilla Common Voice 27 | 2,29 | 2,68 | 2,24 | 5,88 | 4,81 | 5,41 | 7,55 |
| Disordered Speech | 12,88 | 12,78 | 18,68 | 33,69 | 35,45 | 32,13 | 44,29 |
| Callcenter | 6,71 | 7,20 | 11,04 | 25,96 | 26,70 | 20,77 | 23,95 |
| Natural Speech | 8,32 | 8,43 | 10,37 | 16,22 | 14,26 | 13,99 | 17,53 |
| Synth IT Terms | 5,07 | 5,61 | 15,27 | 9,63 | 14,63 | 12,57 | 15,31 |
| Education | 6,80 | 7,04 | 9,83 | 15,72 | 12,71 | 12,19 | 15,65 |
| Promedio | 5,99 | 6,33 | 9,51 | 16,01 | 14,48 | 12,84 | 19,20 |

Resultados de WER (%) en inglés (subconjunto público de Open ASR):

| Conjunto | GigaAM-v4 RNN-T | GigaAM-v4 CTC | Whisper large-v3 | Qwen3-ASR | Canary Flash 1B | Parakeet TDT-CTC | GigaAM-v4 RNN-T (640 ms) | Nemotron 3.5 ASR (1120 ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Promedio | 7,28 | 7,83 | 7,70 | 6,67 | 7,96 | 7,85 | 8,49 | 9,51 |
| AMI-Cleaned | 7,47 | 11,34 | 13,66 | 9,47 | 11,76 | 12,19 | 8,47 | 12,19 |
| Earnings22-Cleaned-AA-chunked | 7,91 | 7,71 | 7,81 | 8,07 | 6,99 | 8,36 | 8,66 | 13,54 |
| Gigaspeech-Cleaned | 8,38 | 9,78 | 8,37 | 7,62 | 8,65 | 8,43 | 8,98 | 9,36 |
| SPGISpeech | 2,00 | 2,15 | 2,69 | 2,74 | 1,69 | 1,99 | 2,36 | 3,03 |
| URGENT24 | 15,57 | 14,84 | 13,65 | 11,59 | 17,66 | 14,96 | 19 | No disponible |

Paridad de pesos de la cuantización respecto al checkpoint original:

| Carpeta | Tamano | Matrices empaquetadas | Min weight PCC | Mean weight PCC | Mean rel-L2 |
|---|---:|---:|---:|---:|---:|
| BFP8 (`bfp8-packed/`) | 271,0 MB | 134 | 0,999961 | 0,999973 | 0,00740 |
| BFP4 (`bfp4-packed/`) | 154,0 MB | 134 | 0,991957 | 0,993528 | 0,11356 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está orientado a aceleradores Tenstorrent Tensix, no a GPU convencional.
- GPU recomendadas: no aplica; el formato de pesos empaquetado por tiles Tensix requiere hardware Tenstorrent (Wormhole, Blackhole).
- Cabe en consumer GPU: no disponible; la ejecución sobre GPU requiere desempaquetar los pesos a BF16 y usar el checkpoint original.
- Opciones de despliegue: el repositorio incluye instrucciones para verificar y desempaquetar pesos con la herramienta `tensix-bfp-gptq`; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER promedio ruso | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| GigaAM-v4 RNN-T (base) | 238M | Ruso, ingles | 5,99 | MIT | Hugging Face |
| GigaAM-v4 CTC (base) | 234M | Ruso, ingles | 6,33 | MIT | Hugging Face |
| Whisper large-v3 | 1,5B | Multilingue | 16,01 | MIT | Hugging Face |
| Parakeet Ultra | 627M | Ingles | 12,84 | No disponible | No disponible |
| Qwen3-ASR 1.7B | 2B | Multilingue | 19,20 | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos están empaquetados en formato Tensix y no son directamente cargables por transformers sin desempaquetar a BF16.
- La cuantización BFP4 introduce una pérdida mayor (rel-L2 medio de 0,11356) que BFP8 (0,00740), lo que puede degradar la precisión en producción.
- El modelo está especializado en ruso e inglés; no se documentan otros idiomas.
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o vocabulario muy especializado, aunque no se han publicado tasas específicas.
- El entrenamiento emplea 7 millones de horas de audio sin etiquetar y 58.000 horas supervisadas; pueden existir sesgos derivados de la distribución de esos datos.
- La licencia MIT permite uso comercial, pero es necesario revisar el archivo NOTICE para conocer las modificaciones respecto al modelo original.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GigaAM-v4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Revisión concreta del modelo base: https://huggingface.co/ai-sage/GigaAM-v4/tree/180301a192bb45bc2b2ca122e0d4aab24ffe7a96
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/gigaam-v4-tenstorrent-tensix/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/GigaAM-v4-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- quant_report.json: https://huggingface.co/Xylolabs/GigaAM-v4-Tenstorrent-Tensix/blob/main/quant_report.json
- MANIFEST: https://huggingface.co/Xylolabs/GigaAM-v4-Tenstorrent-Tensix/blob/main/MANIFEST
- LICENSE: https://huggingface.co/Xylolabs/GigaAM-v4-Tenstorrent-Tensix/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/GigaAM-v4-Tenstorrent-Tensix/blob/main/NOTICE
