# shefowl/otus-114m-pl

## Resumen

Otus es un modelo de reconocimiento automático del habla (ASR) en streaming para polaco, desarrollado por el usuario shefowl y publicado en Hugging Face bajo licencia CC-BY-4.0. Con 114 millones de parámetros, está diseñado para funcionar íntegramente offline en teléfonos de gama media, con un factor de tiempo real de 0,18 en un núcleo de un Pixel 10a y 0,33 en un Galaxy A53 de 2022. El modelo parte de los pesos de NVIDIA FastConformer (base `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` y `nvidia/stt_pl_fastconformer_hybrid_large_pc`) y se ha afinado para polaco.

La propuesta técnica más destacable es su doble pasada con un único conjunto de pesos: durante el habla genera texto en vivo con 560 ms de look-ahead y, al terminar cada frase, vuelve a leerla con contexto completo para corregirla. El modelo soporta cuatro latencias (80 ms, 160 ms, 560 ms y 1,12 s) desde los mismos pesos y produce texto con mayúsculas y puntuación. Está orientado a aplicaciones de accesibilidad para personas sordas o con discapacidad auditiva, y se distribuye empaquetado para sherpa-onnx en cuantización int8 de 358 MB con modelo de lenguaje incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con transductor RNN-T (cache-aware, streaming) |
| Parametros totales | 114 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming con look-ahead configurable de 80 ms, 160 ms, 560 ms o 1,12 s) |
| Tipos de cuantizacion | int8 (paquete de teléfono de 358 MB); pesos originales en precisión completa |
| Idiomas soportados | polaco (pl) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (librería `nemo`), exportación a ONNX para sherpa-onnx |
| Tamano del repo | 2,3 GB |
| Modelo base | nvidia/stt_en_fastconformer_hybrid_large_streaming_multi, nvidia/stt_pl_fastconformer_hybrid_large_pc |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer con decodificador transductor RNN-T, en configuración cache-aware para inferencia en streaming. Esta configuración permite procesar audio por fragmentos manteniendo un estado de caché limitado, de modo que la latencia depende del look-ahead elegido y no de la duración total de la locución. La doble pasada (texto en vivo y relectura de la frase completa) se realiza con el mismo conjunto de pesos, sin un segundo modelo.

El ajuste fino parte de los modelos FastConformer de NVIDIA para inglés y polaco. Los conjuntos de datos empleados en el entrenamiento o ajuste son `espnet/yodas3`, `espnet/yodas2`, `facebook/voxpopuli` y `facebook/multilingual_librispeech`. No se detalla en la información disponible el número total de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de refuerzo como RLHF o DPO (en ASR no son habituales). El paquete de teléfono incorpora un modelo de lenguaje que reduce la tasa de error respecto a la decodificación greedy simple (24,3 % frente a 20,7 % de media en 22 conjuntos de prueba).

## Capacidades

- Reconocimiento de voz en streaming para polaco con salida en mayúsculas y puntuación.
- Cuatro niveles de look-ahead (80 ms, 160 ms, 560 ms, 1,12 s) seleccionables desde los mismos pesos.
- Doble pasada: texto en vivo durante el habla y relectura con contexto completo al finalizar la frase.
- Decodificación con modelo de lenguaje integrado o greedy simple (opción sin LM).
- Ejecución completamente offline en dispositivo, sin dependencia de red.
- Exportación a ONNX y ejecución en sherpa-onnx.
- Factor de tiempo real de 0,18 en un núcleo de Pixel 10a (más 0,13 para la relectura) y 0,33 en un núcleo de Galaxy A53 de 2022.
- No dispone de capacidades de visión, audio generativo, tool calling ni agentes: es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado en vivo para personas sordas o con discapacidad auditiva: el modelo muestra cada palabra unos 500 ms después de pronunciarse y corrige la frase al terminar, lo que encaja con una app de accesibilidad en teléfonos de gama media.
- Dictado médico en consulta: con 11,0 % de WER en vivo y 9,8 % tras relectura en ADMEDVOICE clinic, es adecuado para transcribir notas clínicas en dispositivos sin conexión.
- Transcripción de entrevistas y conversaciones de negocios: 14,9 % → 14,1 % en SpokesMix y 21,6 % → 20,0 % en SpokesBiz talks, útil para actas y resúmenes posteriores.
- Asistentes de voz en el dispositivo: el paquete int8 de 358 MB con LM integrado permite reconocimiento local en móviles sin enviar audio a la nube.
- Transcripción de audio de YouTube y contenidos en polaco: 12,4 % de WER en YODAS held-out, apto para pipelines de indexación y búsqueda.
- Atención telefónica y grabaciones de call center: aunque el WER sube a 48,0 % en DiaBiz (dominio telefónico ruidoso), sigue siendo la mejor cifra de la comparativa y puede servir para transcripción asistida con revisión humana.
- Captura en campo lejano (aulas, salas, altavoces): 22,0–35,0 % de WER en salas reales según dominio, útil para notas de reuniones con corrección posterior.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, %) en texto en vivo, menor es mejor. Otus, live usa el paquete int8 con LM y 560 ms de look-ahead. TinyASR es el rival pequeño más fuerte; Nemotron 3.5 es el modelo de NVIDIA de 0,6 B.

| Conjunto de prueba | Otus, live | Otus, live, no LM | TinyASR, live | Nemotron 3.5 PL fine-tune | Nemotron 3.5 | Nemotron 3.5 int8 (sherpa) | Unified ASR 0.6B | Vosk small pl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FLEURS (lectura) | 8,7 | 12,4 | 7,4 | 13,6 | 18,6 | 18,6 | 9,7 | 20,2 |
| AZON read | 9,2 | 11,5 | 5,2 | 8,3 | 10,9 | 11,8 | 7,7 | 49,9 |
| Clarin mobile | 11,1 | 13,1 | 9,0 | 16,9 | 25,8 | 26,2 | 14,7 | 27,2 |
| FLEURS en Pixel | 13,4 | 16,9 | 15,2 | 18,2 | 27,8 | 30,4 | 18,1 | 31,1 |
| ADMEDVOICE clinic | 11,0 | 16,7 | 15,2 | 13,6 | 26,4 | 29,1 | 22,5 | 45,5 |
| ADMEDVOICE online | 12,0 | 18,1 | 14,6 | 16,7 | 29,4 | 30,8 | 21,7 | 40,1 |
| SpokesMix | 14,9 | 15,9 | 17,2 | 21,3 | 27,8 | 29,3 | 17,5 | 26,7 |
| SpokesBiz talks | 21,6 | 23,6 | 21,6 | 28,6 | 45,6 | 46,0 | 29,9 | 44,2 |
| SpokesBiz other | 18,1 | 19,7 | 20,7 | 28,5 | 37,9 | 35,4 | 23,3 | 38,6 |
| AZON spontaneous | 11,3 | 12,8 | 13,4 | 19,2 | 22,3 | 21,9 | 13,3 | 25,4 |
| LUNA | 20,6 | 23,0 | 25,4 | 29,3 | 50,0 | 47,8 | 29,6 | 44,8 |
| DiaBiz (telefono) | 48,0 | 49,6 | 51,9 | 56,6 | 74,6 | 71,4 | 56,7 | 66,2 |
| YODAS held-out | 12,4 | 13,8 | 13,1 | 18,5 | 33,5 | 33,0 | 18,4 | 35,9 |
| FLEURS, sala simulada | 20,2 | 26,1 | 18,9 | 30,3 | 45,8 | 51,7 | 29,8 | 68,3 |
| ADMEDVOICE, sala simulada | 22,5 | 30,3 | 25,0 | 26,6 | 45,5 | 49,8 | 36,7 | 75,0 |
| Clarin, sala simulada | 21,3 | 24,7 | 19,3 | 31,7 | 53,3 | 55,2 | 34,4 | 64,7 |
| SpokesBiz, sala simulada | 32,2 | 33,7 | 32,3 | 41,8 | 65,5 | 65,9 | 45,3 | 75,5 |
| FLEURS, salas reales | 24,3 | 30,1 | 22,0 | 34,9 | 53,8 | 57,0 | 35,4 | 69,8 |
| ADMEDVOICE, salas reales | 25,1 | 32,8 | 27,6 | 31,4 | 50,5 | 52,8 | 40,5 | 76,0 |
| SpokesBiz, salas reales | 35,0 | 36,8 | 35,0 | 46,2 | 69,0 | 69,7 | 47,9 | 78,4 |
| SpokesMix, salas reales | 22,0 | 24,0 | 24,3 | 31,8 | 51,1 | 53,9 | 29,5 | 59,6 |
| Altavoz de portatil a Pixel, 2 m | 41,5 | 48,7 | 44,9 | 55,3 | 74,1 | 78,9 | 79,4 | 99,9 |
| **Media de 22 conjuntos** | **20,7** | 24,3 | 21,8 | 28,2 | 42,7 | 43,9 | 30,1 | 52,9 |

Resultados adicionales tras la relectura de frase: media de 18,7 % en 22 conjuntos, por delante de Parakeet TDT 0.6B v3 (20,7 %). Por dominio: 7,5 % en FLEURS, 9,8 % en dictado médico, 14,1 % en entrevistas y 20,0 % en conversaciones de negocios. En una evaluación ciega con juez LLM sobre 300 enunciados por dominio, entre el 86 % y el 94 % de los enunciados siguen siendo comprensibles y como máximo un 3 % se pierde por completo.

## Requisitos de hardware

- Inferencia en CPU: factor de tiempo real de 0,18 en un núcleo de Pixel 10a (0,13 adicional para la relectura) y 0,33 en un núcleo de Galaxy A53 de 2022, con el paquete int8 de 358 MB.
- VRAM estimada: no disponible; el modelo está pensado para ejecutarse en CPU. El paquete int8 (358 MB) cabe holgadamente en cualquier móvil; los pesos completos en el repo ocupan 2,3 GB.
- GPU recomendadas: no disponible. No se publican requisitos de GPU; el diseño prioriza CPU en dispositivo.
- Cabe en GPU de consumo (RTX 4090, etc.): sí por tamaño, aunque no se documenta su rendimiento en GPU.
- Opciones de despliegue: sherpa-onnx (runtime principal, con exportación ONNX), NeMo para el modelo original, y exportación a ONNX para otros runtimes.
- Latencia: look-ahead configurable de 80 ms, 160 ms, 560 ms o 1,12 s; el texto en vivo aparece unos 500 ms tras cada palabra.
- Throughput: no disponible en términos absolutos; el RTF de 0,18 implica aproximadamente 5,5 veces tiempo real en un núcleo de Pixel 10a.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / latencia | Rendimiento (media 22 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Otus (este modelo) | 114 M | look-ahead 80 ms–1,12 s | 20,7 % en vivo; 18,7 % relectura | CC-BY-4.0 | Hugging Face (shefowl/otus-114m-pl) |
| TinyASR (pl-cs-sk) | no disponible | relectura al final de frase; actualización cada 320 ms | 21,8 % en vivo; ~1 punto peor tras relectura | no disponible | runtime propio (Telegram, dic. 2026) |
| NVIDIA Nemotron 3.5 streaming (PL fine-tune) | 0,6 B | 560 ms | 28,2 % en vivo | no disponible | NeMo |
| NVIDIA Nemotron 3.5 streaming (base) | 0,6 B | 560 ms | 42,7 % en vivo | no disponible | NeMo |
| Unified ASR 0.6B | 0,6 B | no disponible | 30,1 % en vivo | no disponible | no disponible |
| Vosk small pl | no disponible | no disponible | 52,9 % en vivo | no disponible | no disponible |

Otus supera a Nemotron 3.5 (0,6 B) con un quinto de sus parámetros y el mismo look-ahead de 560 ms, y gana a su propio ajuste fino de Nemotron en 21 de 22 conjuntos. Frente a TinyASR, Otus es mejor en conversación y campo lejano, mientras que TinyASR gana en habla leída limpia (FLEURS, AZON read, Clarin mobile).

## Limitaciones y advertencias

- Solo soporta polaco; no hay capacidades multilingües.
- El WER en dominio telefónico (DiaBiz, 48,0 %) y en campo lejano con salas reales (hasta 35,0 % en SpokesBiz) es elevado, por lo que requiere revisión humana en esos escenarios.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con solapamiento de hablantes; no se documentan mecanismos de detección de confianza.
- Sesgos conocidos: no se han publicado análisis de sesgo por acento, edad o género en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige mantener el aviso de licencia y citar al autor.
- El modelo se distribuye principalmente como paquete int8 para sherpa-onnx; no se documenta el rendimiento en GPU ni en otros runtimes.
- El paquete de teléfono incluye un LM que mejora el WER, pero el modelo sin LM empeora notablemente (24,3 % frente a 20,7 % de media).
- El repositorio tiene pocas descargas (18) y ningún like en el momento de la consulta, lo que indica un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/otus-114m-pl
- Modelo base inglés: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Modelo base polaco: https://huggingface.co/nvidia/stt_pl_fastconformer_hybrid_large_pc
- Dataset espnet/yodas3: https://huggingface.co/datasets/espnet/yodas3
- Dataset espnet/yodas2: https://huggingface.co/datasets/espnet/yodas2
- Dataset facebook/voxpopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset facebook/multilingual_librispeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Runtime sherpa-onnx: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
