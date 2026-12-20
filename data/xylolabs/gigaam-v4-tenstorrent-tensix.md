# Xylolabs/GigaAM-v4-Tenstorrent-Tensix

## Resumen

GigaAM-v4-Tenstorrent-Tensix es una exportación cuantizada del modelo de reconocimiento automático del habla ai-sage/GigaAM-v4, preparada por Xylolabs para su ejecución sobre hardware Tenstorrent Tensix. No es un modelo nuevo: se trata de los pesos del encoder Conformer y de las cabezas conjuntas RNNT del checkpoint upstream (revisión `180301a192bb`), empaquetados en formato de bloques `bfloat8_b` y `bfloat4_b` alineados a tiles para aprovechar las unidades de cómputo Tensix de Tenstorrent.

El modelo base es un sistema ASR de tipo Zapformer con doble cabeza (RNN-T y CTC sobre un encoder compartido), con 238M de parámetros en la variante RNN-T y 234M en la CTC, entrenado sobre 7 millones de horas de audio sin etiquetar y 58.000 horas de habla supervisada. Soporta transcripción de contexto completo y en streaming con ventanas de 160 ms, 320 ms y 640 ms, y cubre ruso e inglés.

La relevancia de esta ficha concreta es de despliegue: ofrece una vía práctica para ejecutar un ASR de 238M de parámetros en aceleradores Tenstorrent con reducciones de tamaño de 271 MB (bfp8) y 154 MB (bfp4), manteniendo una correlación de pesos muy alta con el checkpoint original. La licencia MIT facilita su integración en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer / Zapformer (encoder compartido con cabezas RNNT y CTC) |
| Parametros totales | 238M (variante RNN-T); 234M (variante CTC) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio); streaming con ventanas de 160 ms, 320 ms y 640 ms |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed, 271,0 MB) y `bfloat4_b` (bfp4-packed, 154,0 MB); 134 matrices lineales empaquetadas; embeddings, convoluciones depthwise, normalizaciones y sesgos sin cuantizar |
| Idiomas soportados | ruso e inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (tile-packed; `model.safetensors` y `vad.safetensors`), librería transformers |

## Arquitectura y entrenamiento

El modelo base GigaAM-v4 es un Zapformer: un encoder Conformer con doble cabeza de decodificación (RNN-T y CTC) que comparte representaciones internas y produce transcripciones tanto en bruto (`raw`) como formateadas de extremo a extremo (`e2e`). Se entrenó en dos fases: preentrenamiento auto-supervisado sobre 7 millones de horas de audio sin etiquetar y ajuste supervisado sobre 58.000 horas de habla. La revisión RNN-T incluye dos tokenizadores SentencePiece emparejados.

La versión de Xylolabs no modifica la arquitectura: aplica cuantización de pesos en espacio de bloques alineados a tile sobre las 134 matrices lineales del encoder y de las cabezas conjuntas. Las embeddings, convoluciones depthwise, normalizaciones, sesgos y el archivo `vad.safetensors` permanecen en precisión completa. La paridad en espacio de pesos medida en CPU contra el checkpoint upstream es de PCC mínimo 0,999961 y PCC medio 0,999973 con rel-L2 medio de 0,00740 en bfp8, y PCC mínimo 0,991957 y PCC medio 0,993528 con rel-L2 medio de 0,11356 en bfp4. No se documenta en la información disponible si hubo RLHF, DPO ni detalles de la composición del dataset.

## Capacidades

- Reconocimiento automático del habla en ruso e inglés, con salida en bruto y formateada de extremo a extremo.
- Decodificación dual: RNN-T y CTC sobre el mismo encoder.
- Transcripción de contexto completo y en streaming con latencias de 160 ms, 320 ms y 640 ms.
- Detección de actividad de voz mediante el archivo `vad.safetensors`, que no se cuantiza.
- Manejo de audio de campo lejano, habla telefónica (callcenter), habla natural y habla con trastornos, según los conjuntos de evaluación del modelo base.
- No incluye tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de llamadas de callcenter: el modelo base obtiene un WER de 6,71 % en el conjunto interno de callcenter, el mejor de la comparativa, y la variante bfp8 conserva la paridad de pesos necesaria para un pipeline de transcripción de alta precisión en hardware Tenstorrent.
- Subtitulado y transcripción en streaming: con ventanas de 160 a 640 ms, el modelo puede alimentar subtítulos en directo o transcripción incremental en aplicaciones de voz, sacrificando algo de precisión (8,49 % de WER medio en inglés a 640 ms frente a 7,28 % en contexto completo).
- Dictado y asistentes de voz en ruso: el WER medio de 5,99 % en ruso supera a Whisper large-v3 (16,01 %), Nemotron 30B-A4B (14,48 %) y Qwen3-ASR 1.7B (19,20 %), lo que lo hace adecuado para productos de dictado en ruso con presupuesto de cómputo reducido.
- Despliegue en aceleradores Tenstorrent: los pesos tile-packed en bfp8 y bfp4 están pensados para ejecutarse en Wormhole o Blackhole, permitiendo integrar ASR en servidores de inferencia con hardware Tensix sin depender de GPU NVIDIA.
- Procesamiento de audio de campo lejano: con un WER de 3,62 % en Golos Farfield, es apto para micrófonos de sala, dispositivos domésticos y transcripción de reuniones.
- Transcripción de habla con trastornos: el WER de 12,88 % en Disordered Speech frente a 33,69 % de Whisper large-v3 lo hace útil en aplicaciones de accesibilidad y documentación clínica.
- Filtrado y archivado de audio masivo: el tamaño reducido (154 MB en bfp4, 271 MB en bfp8) y el VAD incluido permiten procesar grandes volúmenes de audio en lotes con detección previa de voz.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base ai-sage/GigaAM-v4, no a la versión cuantizada; esta solo reporta paridad en espacio de pesos.

Ruso, WER (%) en contexto completo:

| Conjunto | GigaAM-v4 RNN-T | GigaAM-v4 CTC | GigaAM-v3 RNN-T | Whisper large-v3 | Nemotron 30B-A4B | Parakeet Ultra | Qwen3-ASR 1.7B |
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
| Media | 5,99 | 6,33 | 9,51 | 16,01 | 14,48 | 12,84 | 19,20 |

Inglés, subconjunto público de Open ASR, WER (%):

| Conjunto | GigaAM-v4 RNN-T | GigaAM-v4 CTC | Whisper large-v3 | Qwen3-ASR | Canary Flash 1B | Parakeet TDT-CTC | GigaAM-v4 RNN-T (640 ms) | Nemotron 3.5 ASR (1120 ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Media | 7,28 | 7,83 | 7,70 | 6,67 | 7,96 | 7,85 | 8,49 | 9,51 |
| AMI-Cleaned | 7,47 | 11,34 | 13,66 | 9,47 | 11,76 | 12,19 | 8,47 | 12,19 |
| Earnings22-Cleaned-AA-chunked | 7,91 | 7,71 | 7,81 | 8,07 | 6,99 | 8,36 | 8,66 | 13,54 |
| Gigaspeech-Cleaned | 8,38 | 9,78 | 8,37 | 7,62 | 8,65 | 8,43 | 8,98 | 9,36 |
| SPGISpeech | 2,00 | 2,15 | 2,69 | 2,74 | 1,69 | 1,99 | 2,36 | 3,03 |
| URGENT24 | 15,57 | 14,84 | 13,65 | 11,59 | 17,66 | 14,96 | 19,11 | 18,23 |
| Voice Arena Monsoon | 4,88 | 4,44 | 3,95 | 4,13 | 4,58 | 5,10 | 7,06 | 6,33 |
| Voxpopuli-AA-Cleaned | 4,79 | 4,55 | 3,79 | 3,06 | 4,42 | 3,95 | 4,81 | 3,94 |

Paridad de pesos de la cuantización (CPU, PyTorch 2.15.0, 134 matrices):

| Carpeta | Tamaño | Matrices | PCC mínimo | PCC medio | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| bfp8-packed | 271,0 MB | 134 | 0,999961 | 0,999973 | 0,00740 |
| bfp4-packed | 154,0 MB | 134 | 0,991957 | 0,993528 | 0,11356 |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el destino son aceleradores Tenstorrent Tensix (Wormhole o Blackhole). El tamaño de los pesos es de 271,0 MB en bfp8 y 154,0 MB en bfp4, más los tensores no cuantizados (embeddings, convoluciones depthwise, normalizaciones, sesgos y `vad.safetensors`).
- GPU recomendadas: no disponibles; el formato tile-packed está orientado a Tensix y requiere el flujo de `tensix-bfp-gptq` para verificar y desempaquetar antes de usarse con PyTorch o transformers convencionales.
- GPU de consumo: el modelo base de 238M de parámetros es lo bastante pequeño para caber en cualquier GPU de consumo moderna, pero esta exportación concreta no está pensada para ejecutarse directamente en CUDA sin desempaquetar.
- Opciones de despliegue: inferencia nativa en Tenstorrent Tensix mediante los pesos empaquetados; para otros backends, desempaquetar con `python -m tensix_bfp.packed unpack` y cargar con transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER ruso medio | WER inglés medio | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| GigaAM-v4 RNN-T (base) | 238M | ruso, inglés | 5,99 | 7,28 | MIT | Hugging Face |
| GigaAM-v4-Tenstorrent-Tensix (esta ficha) | 238M | ruso, inglés | no medido tras cuantizar | no medido tras cuantizar | MIT | Hugging Face, pesos tile-packed |
| Whisper large-v3 | 1,5B | multilingüe | 16,01 | 7,70 | MIT | Hugging Face |
| Parakeet Ultra | 627M | inglés | 12,84 | no disponible | no disponible | no disponible |
| Qwen3-ASR 1.7B | 2B | multilingüe | 19,20 | 6,67 | no disponible | no disponible |
| Nemotron 30B-A4B | 34B (4,3B activos) | inglés forzado | 14,48 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización bfp4 introduce una degradación apreciable de pesos (rel-L2 medio 0,11356, PCC mínimo 0,991957); no se han publicado métricas de WER tras cuantizar, por lo que el impacto real en precisión de transcripción no está verificado.
- Los benchmarks publicados corresponden al modelo base, no a esta exportación; extrapolar los WER directamente a bfp8 o bfp4 no es riguroso.
- El modelo solo cubre ruso e inglés; no hay soporte multilingüe general.
- Es un modelo especializado en ASR: no genera texto libre, no hace razonamiento, no soporta tool calling ni agentes.
- El formato tile-packed requiere herramientas específicas (`tensix-bfp-gptq`) para verificar y desempaquetar; no es un checkpoint estándar cargable directamente en transformers sin ese paso.
- El proyecto es una iniciativa comunitaria independiente, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación en audio ruidoso o con hablantes fuera de dominio: los WER en conjuntos como URGENT24 (15,57 %) o Disordered Speech (12,88 %) son sensiblemente peores que en habla limpia.
- Aunque la licencia es MIT, conviene revisar el archivo NOTICE del repositorio para conocer la revisión exacta del modelo origen y las modificaciones aplicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GigaAM-v4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Revisión del modelo base usada: https://huggingface.co/ai-sage/GigaAM-v4/tree/180301a192bb45bc2b2ca122e0d4aab24ffe7a96
- Herramienta de empaquetado y verificación: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del repositorio: BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Informe de cuantización: quant_report.json (en el propio repositorio de Hugging Face)
- Manifiesto: MANIFEST (en el propio repositorio de Hugging Face)
