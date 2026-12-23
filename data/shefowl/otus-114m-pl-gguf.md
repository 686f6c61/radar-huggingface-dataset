# shefowl/otus-114m-pl-GGUF

## Resumen

Otus 114M es un modelo de reconocimiento automático del habla (ASR) en streaming para polaco, desarrollado por el usuario shefowl. Con 119,9 millones de parámetros, está diseñado para ejecutarse íntegramente en local en teléfonos de gama media de 2022, procesando audio tres veces más rápido que el tiempo real en un solo núcleo de CPU y mostrando cada palabra unos 560 ms después de ser pronunciada. La salida incluye mayúsculas y puntuación.

La versión GGUF aquí descrita es una cuantización del modelo base `shefowl/otus-114m-pl`, pensada para el runtime NeMo-Speech.cpp (ggml), que ofrece CLI, servidor HTTP/WebSocket y gRPC compatible con Riva. El modelo emplea una arquitectura FastConformer con cabezal transducer (RNNT) cache-aware, y está orientado a aplicaciones de accesibilidad para personas sordas o con discapacidad auditiva.

Su relevancia radica en que combina un tamaño muy reducido (96-252 MB según cuantización) con un esquema de dos pasadas sobre el mismo conjunto de pesos: texto en vivo durante el habla y una relectura con contexto completo al terminar la frase, lo que reduce la tasa de error de palabras (WER) de forma notable sin cambiar de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabezal transducer (RNNT), cache-aware |
| Parametros totales | 119.919.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de look-ahead configurable: 80 ms, 160 ms, 560 ms o 1,12 s) |
| Tipos de cuantizacion | q8_0, q6_k, q5_k, q4_k, f16 |
| Idiomas soportados | polaco (pl) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (runtime NeMo-Speech.cpp / ggml) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura FastConformer con cabezal transducer (RNNT) de tipo cache-aware, lo que permite decodificación en streaming con un look-ahead configurable en tramas de 80 ms. Según la model card, el mismo conjunto de pesos soporta cuatro latencias distintas (80 ms, 160 ms, 560 ms y 1,12 s), y el modelo está ajustado y medido para 560 ms (6 tramas de look-ahead). La decodificación en NeMo-Speech.cpp es greedy, por lo que los archivos GGUF funcionan sin el modelo de lenguaje incluido en el paquete int8 de sherpa-onnx.

Los datos de entrenamiento citados en las etiquetas incluyen los corpus espnet/yodas3, espnet/yodas2, facebook/voxpopuli y facebook/multilingual_librispeech. No se especifica en la información disponible el número total de tokens ni la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en ASR). La innovación destacable es el esquema de dos pasadas: una pasada en vivo con look-ahead limitado y una relectura de la frase completa con contexto total al finalizar, reutilizando los mismos pesos.

## Capacidades

- Reconocimiento automático del habla en streaming para polaco, con salida en mayúsculas y puntuación.
- Decodificación en vivo con latencia configurable (80 ms, 160 ms, 560 ms o 1,12 s de look-ahead).
- Relectura de frases completas con contexto total ("re-read") para corregir el texto en vivo.
- Ejecución completamente offline en dispositivos de gama media (teléfonos de 2022).
- Modo servidor: CLI, servidor HTTP/WebSocket y gRPC compatible con Riva mediante NeMo-Speech.cpp.
- Procesamiento de audio en piezas de hasta 30 s sin `--stream`, con contexto completo por pieza.
- No requiere priming de silencio al inicio de un stream.
- No dispone de tool calling, agentes, visión, audio de salida ni modo de razonamiento (es un modelo exclusivamente ASR).

## Casos de uso

- Subtitulado en vivo para personas sordas o con discapacidad auditiva: el modelo muestra cada palabra unos 560 ms después de pronunciarse y puede releer la frase al terminar, lo que encaja con una app de accesibilidad en teléfonos de gama media.
- Dictado médico en polaco: la model card reporta un WER de 11,0% en vivo y 9,8% en relectura sobre dictado médico, adecuado para transcripción de consultas en entornos con privacidad de datos.
- Transcripción de entrevistas y conversaciones de negocios: con WER de 14,9% en entrevistas y 21,6% en charlas de negocios (en vivo), sirve para generar actas automáticas en local sin subir audio a la nube.
- Integración en pipelines de accesibilidad web o móvil: el paquete int8 de 358 MB con LM y un factor de tiempo real de 0,18 en un núcleo grande de Pixel 10a permite desplegar transcripción en dispositivos sin conexión.
- Servidor de transcripción para aplicaciones internas: mediante `nemo-speech serve` con gRPC compatible con Riva se puede exponer el modelo como servicio ASR en una infraestructura existente.
- Procesamiento por lotes de archivos de audio en polaco: con `nemo-speech transcribe` sin `--stream`, el runtime lee piezas de hasta 30 s con contexto completo, útil para transcribir grabaciones archivadas.
- Evaluación comparativa de ASR en polaco: al estar disponible en GGUF y con métricas publicadas frente a Nemotron 3.5, TinyASR, Unified ASR 0.6B y Vosk, sirve como referencia reproducible en benchmarks de habla polaca.

## Benchmarks y rendimiento

La model card publica tasas de error de palabras (WER, %) sobre conjuntos de test completos. Los resultados de los archivos GGUF se obtuvieron con decodificación greedy (sin LM); los del paquete int8 de sherpa-onnx incluyen el modelo de lenguaje.

| Test set | GGUF q8_0, live, 560 ms | GGUF q8_0, frase completa | int8 con LM, live | int8 con LM, relectura |
|---|---:|---:|---:|---:|
| FLEURS | 12,4 | 10,9 | 8,7 | 7,5 |
| Dictado médico | 17,7 | 15,7 | 11,0 | 9,8 |
| Charlas de negocios | 23,4 | 21,3 | 21,6 | 20,0 |
| Entrevistas | 16,0 | 15,2 | 14,9 | 14,1 |

Comparativa en texto en vivo (WER %, menor es mejor), según la model card:

| Test set | Otus, live | Otus, live, sin LM | TinyASR, live | Nemotron 3.5 PL fine-tune | Nemotron 3.5 | Nemotron 3.5 int8 (sherpa) | Unified ASR 0.6B | Vosk small pl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FLEURS | 8,7 | 12,4 | 7,4 | 13,6 | 18,6 | 18,6 | 9,7 | 20,2 |
| AZON read | 9,2 | 11,5 | 5,2 | 8,3 | 10,9 | 11,8 | 7,7 | 49,9 |
| Clarin mobile | 11,1 | 13,1 | 9,0 | 16,9 | 25,8 | 26,2 | 14,7 | 27,0 |

Otros datos reportados en la model card: en 22 conjuntos de test, el texto en vivo tiene 20,7% de errores de palabra y la relectura 18,7%, por debajo del 20,7% de Parakeet TDT 0.6B v3 offline. El paquete int8 de teléfono ocupa 358 MB con LM incluido y tiene un factor de tiempo real de 0,18 en un núcleo grande de Pixel 10a (0,13 adicional para la relectura) y 0,33 en un núcleo de Galaxy A53 de 2022. Entre el 86% y el 94% de los enunciados siguen siendo comprensibles para un lector en cinco dominios (juez LLM ciego, 300 enunciados por dominio), con como máximo un 3% perdido por completo.

## Requisitos de hardware

- VRAM/tamaño en disco según cuantización: q4_k 96 MB, q5_k 110 MB, q6_k 124 MB, q8_0 159 MB (recomendado), f16 252 MB. El repo completo ocupa 1,5 GB.
- No requiere GPU: está pensado para CPU, con factor de tiempo real de 0,18 en un núcleo grande de Pixel 10a y 0,33 en un núcleo de Galaxy A53 de 2022.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en teléfonos de gama media de 2022; no se especifican GPU de datacenter recomendadas porque el modelo no las necesita.
- Opciones de despliegue: NeMo-Speech.cpp (CLI, servidor HTTP/WebSocket, gRPC compatible con Riva); el paquete int8 con LM se distribuye para sherpa-onnx.
- Latencia: look-ahead configurable de 80 ms, 160 ms, 560 ms (ajuste y medición recomendados) o 1,12 s.
- Throughput: no se publican cifras de throughput más allá del factor de tiempo real citado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / look-ahead | WER FLEURS (live) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Otus 114M (este) | 119,9 M | 80 ms-1,12 s (560 ms recomendado) | 8,7 (con LM) / 12,4 (sin LM) | CC-BY-4.0 | GGUF (NeMo-Speech.cpp) y paquete int8 (sherpa-onnx) |
| Nemotron 3.5 streaming | 0,6 B | 560 ms | 18,6 (PL fine-tune: 13,6) | no disponible en la información | NeMo / sherpa-onnx |
| TinyASR (pl-cs-sk) | no disponible | 160 ms en piezas, actualización cada 320 ms | 7,4 | no disponible en la información | runtime propio (Telegram, dic. 2026) |
| Unified ASR 0.6B | 0,6 B | no disponible | 9,7 | no disponible en la información | no disponible |
| Vosk small pl | no disponible | no disponible | 20,2 | no disponible en la información | Vosk |

## Limitaciones y advertencias

- Solo soporta polaco; no hay capacidades multilingües.
- Los archivos GGUF se decodifican de forma greedy y sin modelo de lenguaje, por lo que su WER es entre 2 y 6 puntos peor que el paquete int8 con LM (por ejemplo, 12,4 frente a 8,7 en FLEURS en vivo).
- El rendimiento en charlas de negocios es notablemente peor (21,6% en vivo con LM) que en habla leída (8,7% en FLEURS).
- La relectura de frase completa añade un coste de cómputo (0,13 de factor de tiempo real adicional en Pixel 10a) y solo está disponible al finalizar cada frase.
- Riesgo de errores en nombres propios, cifras y términos técnicos no cubiertos por los datasets de entrenamiento; la model card no detalla sesgos específicos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se indican restricciones adicionales, pero conviene verificar los términos de los datasets de entrenamiento (YODAS, VoxPopuli, Multilingual LibriSpeech) si se redistribuye.
- No se han publicado datos sobre robustez frente a ruido, acentos regionales o audio de baja calidad más allá de los conjuntos de test citados.
- El modelo está orientado a ASR; no ofrece razonamiento, generación de texto, tool calling ni otras capacidades de LLM.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/shefowl/otus-114m-pl-GGUF
- Modelo base: https://huggingface.co/shefowl/otus-114m-pl
- Runtime NeMo-Speech.cpp: https://github.com/NVIDIA/NeMo-Speech.cpp
- Dataset espnet/yodas3: https://huggingface.co/datasets/espnet/yodas3
- Dataset espnet/yodas2: https://huggingface.co/datasets/espnet/yodas2
- Dataset facebook/voxpopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset facebook/multilingual_librispeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
