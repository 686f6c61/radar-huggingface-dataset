# ttv20/zipformer2-he-personal-v6

## Resumen

Zipformer2 66M v6 es un modelo de reconocimiento automático del habla (ASR) en hebreo, desarrollado por el usuario ttv20 como un ajuste fino (fine-tuning) del modelo base `ivrit-ai/zipformer2-66m-streaming-he`, que a su vez deriva del trabajo de Yakov Kolani. Se distribuye en formato ONNX cuantizado a INT8 y está pensado para su uso con sherpa-onnx, tanto en modo offline como en streaming. El modelo resuelve la transcripción de voz en hebreo con un enfoque en la reducción del error semántico en dominios personales (mensajes de voz, dictado) y en conjuntos públicos.

La relevancia de esta versión radica en que el autor publica cuatro variantes empaquetadas (General 20/90, Dictation, Soup y Live) con métricas comparativas frente al modelo original y frente a Whisper Large v3 y Whisper Turbo. En el conjunto público de seis datasets, la variante General 20/90 reduce el error semántico medio del 6,08% al 5,46% (mejora relativa del 10,3%), mientras que la variante Dictation baja del 13,25% al 6,36% en el conjunto personal. El modelo tiene 66 millones de parámetros, lo que lo sitúa en la categoría de modelos ligeros aptos para despliegue en CPU y dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transformer eficiente para ASR en streaming) |
| Parametros totales | 66M (según el modelo base `zipformer2-66m-streaming-he`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming con chunk size 64 y left context 512 en la variante Live) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | hebreo (he), inglés (en) |
| Licencia | `zipformer-v6-source-notices` (licencia "other" con avisos de código fuente) |
| Formato de pesos | ONNX (INT8), empaquetado en ZIP junto con tokenizer, ejemplo en Python, dependencias y checksums |

## Arquitectura y entrenamiento

El modelo se basa en Zipformer2, una arquitectura de transformer eficiente diseñada para reconocimiento de voz en streaming, con 66 millones de parámetros. El checkpoint adaptado promedia tres ejecuciones de fine-tuning con pesos iguales, utilizando CTC auxiliar y aumentación de longitud, rebalanceo de dominios y ejemplos adicionales de CoSIH. La variante Dictation recibió además dos épocas con una mezcla del 25% de datos de dictado.

La variante General 20/90 combina pesos mediante interpolación de parámetros: el encoder usa un 20% de pesos adaptados y un 80% de pesos originales, mientras que el decoder y el joiner usan un 90% de pesos adaptados y un 10% de pesos originales. Esta combinación offline no requirió entrenamiento adicional. A diferencia de los modelos calibrados, no utiliza Prior20 ni Dense12. La variante Live está configurada para reconocimiento incremental con chunk size 64 y left context 512.

## Capacidades

- Reconocimiento automático del habla en hebreo, con soporte declarado también para inglés.
- Transcripción offline de audio grabado (variante General 20/90) y reconocimiento incremental en streaming (variante Live).
- Dictado personal y transcripción de mensajes de voz entrantes (variante Dictation).
- Empaquetado listo para sherpa-onnx con tokenizer, ejemplo en Python y dependencias incluidas.
- Cuantización INT8 para reducir el tamaño y facilitar el despliegue en CPU.
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de mensajes de voz en aplicaciones de mensajería: la variante Dictation reduce el error semántico en mensajes entrantes del 9,16% (modelo original) al 4,84%, lo que la hace adecuada para convertir notas de voz en texto en hebreo con alta fidelidad.
- Dictado personal en escritorio o móvil: el modelo está optimizado para dictado con un 25% de mezcla de datos de dictado durante el fine-tuning, lo que permite integrarlo en herramientas de escritura por voz.
- Reconocimiento en streaming para asistentes de voz: la variante Live, con chunk size 64 y left context 512, permite transcripción incremental con baja latencia en sherpa-onnx.
- Transcripción offline de grabaciones de fuentes desconocidas: la variante General 20/90 obtiene el menor error semántico medio en seis conjuntos públicos (5,46% frente a 6,08% del original).
- Despliegue en dispositivos con recursos limitados: con 66M de parámetros y cuantización INT8, el modelo cabe en CPU y en dispositivos embebidos, sin necesidad de GPU.
- Evaluación comparativa de ASR en hebreo: los paquetes incluyen un informe de comparación en hebreo y métricas detalladas, útiles para investigadores que necesiten reproducir o comparar resultados.
- Integración en pipelines de subtitulado o análisis de llamadas en hebreo: el formato ONNX y sherpa-onnx facilitan la integración en servicios backend.

## Benchmarks y rendimiento

El autor publica dos tablas de resultados: error semántico estimado (ediciones de palabras que cambian el significado por cada 100 palabras de referencia normalizadas) y WER normalizado. Se comparan el Zipformer original, v6 Dictation, General 20/90, 35/90, Whisper Large v3 y Whisper Turbo.

Error semántico estimado (%):

| Dataset | Clips | Original | v6 Dictation | General 20/90 | 35/90 | Whisper Large v3 | Whisper Turbo |
|---|---:|---:|---:|---:|---:|---:|---:|
| eval-d1 | 17 | 1,72 | 1,71 | 1,47 | 1,48 | 1,22 | 1,40 |
| Public WhatsApp | 54 | 4,00 | 3,57 | 3,18 | 3,25 | 2,77 | 2,82 |
| SASpeech | 2986 | 1,65 | 1,71 | 1,39 | 1,42 | 1,49 | 1,51 |
| Kan | 2000 | 5,34 | 6,23 | 4,88 | 5,17 | 2,95 | 3,29 |
| Common Voice 17 | 260 | 10,32 | 10,32 | 8,82 | 9,25 | 7,59 | 7,75 |
| FLEURS | 792 | 13,48 | 14,67 | 12,99 | 13,31 | 8,69 | 8,97 |
| **Media pública** | — | 6,08 | 6,37 | 5,46 | 5,64 | 4,12 | 4,29 |
| Personal legacy | 300 | 17,34 | 7,89 | 12,27 | 9,87 | 12,02 | — |
| Incoming voice notes | 793 | 9,16 | 4,84 | 6,20 | 5,75 | 6,91 | — |
| **Media personal** | — | 13,25 | 6,36 | 9,24 | 7,81 | 9,47 | — |
| Incoming subset | 88 | 8,18 | 4,34 | 6,02 | 5,77 | 6,24 | — |
| CoSIH | 166 | 23,58 | 19,87 | 20,85 | 20,43 | — | — |

WER normalizado (%):

| Dataset | Clips | Original | v6 Dictation | General 20/90 | 35/90 | Whisper Large v3 | Whisper Turbo |
|---|---:|---:|---:|---:|---:|---:|---:|
| eval-d1 | 17 | 5,32 | 8,16 | 4,94 | 5,17 | 5,01 | 5,18 |
| Public WhatsApp | 54 | 8,82 | 12,17 | 7,97 | 8,37 | 7,19 | 7,10 |
| SASpeech | 2986 | 6,45 | 7,53 | 6,05 | 6,22 | 6,19 | 6,40 |
| Kan | 2000 | 11,83 | 15,12 | 11,91 | 12,85 | 8,06 | 8,30 |
| Common Voice 17 | 260 | 17,66 | 17,29 | 15,48 | 15,74 | 14,84 | 15,05 |
| FLEURS | 792 | 23,44 | 26,15 | 21,95 | 22,54 | 17,56 | 18,24 |
| **Media pública** | — | 12,25 | 14,40 | 11,38 | — | — | — |

Nota del autor: la media pública da el mismo peso a los seis datasets; la media personal da el mismo peso a legacy e incoming. La diferencia en la media pública entre General 20/90 y el original es de −0,63 puntos porcentuales (intervalo bootstrap del 95% emparejado: −0,97 a −0,02); solo los intervalos individuales de WhatsApp, Kan y SASpeech excluyen el cero. Ambos modelos Whisper obtuvieron mejor media pública, pero en SASpeech la estimación puntual de General 20/90 fue inferior a la de ambos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 66M de parámetros en INT8, el modelo ocupa aproximadamente 66 MB de pesos, por lo que puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX INT8 de 66M, no requiere GPU dedicada. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería más que suficiente si se desea aceleración.
- Cabe en GPU consumer: sí, con margen amplio; también en CPU y dispositivos embebidos.
- Opciones de despliegue: sherpa-onnx (mencionado en los tags y en los paquetes), ejecución local con Python (se incluye ejemplo y dependencias en cada ZIP).
- Latencia y throughput: no disponibles. La variante Live usa chunk size 64 y left context 512 para streaming incremental, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Error semántico medio público | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zipformer2 66M v6 (General 20/90) | 66M | no disponible | 5,46% | `zipformer-v6-source-notices` | Hugging Face (ttv20) |
| Zipformer2 66M original (`ivrit-ai/zipformer2-66m-streaming-he`) | 66M | no disponible | 6,08% | no disponible | Hugging Face (ivrit-ai) |
| Whisper Large v3 | no disponible en la información | no disponible | 4,12% | no disponible | no disponible |
| Whisper Turbo | no disponible en la información | no disponible | 4,29% | no disponible | no disponible |

El modelo v6 mejora al Zipformer original en la media pública y, especialmente, en los conjuntos personales (Dictation: 6,36% frente a 13,25%). Whisper Large v3 y Whisper Turbo obtienen mejores medias públicas, pero General 20/90 supera a ambos en SASpeech y Dictation supera a Whisper Large v3 en mensajes entrantes (4,84% frente a 6,91%).

## Limitaciones y advertencias

- El modelo está orientado principalmente al hebreo; aunque declara soporte de inglés, no se publican métricas específicas para inglés.
- Los resultados se basan en estimaciones por comparación de textos y la selección de variantes se hizo sobre esos mismos conjuntos, lo que puede introducir sesgo de selección.
- En la media pública, Whisper Large v3 y Whisper Turbo rinden mejor; el modelo no es el estado del arte absoluto en ASR multilingüe.
- La licencia `zipformer-v6-source-notices` es de tipo "other" con avisos de código fuente; es necesario revisar `LICENSE.md` antes de uso comercial.
- El subconjunto de 88 mensajes usa exclusión basada en cuenta, lo que no garantiza la identidad del hablante.
- No se publican datos sobre sesgos, alucinaciones ni robustez frente a ruido o acentos no representados en los conjuntos de evaluación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- Cada paquete ZIP debe mantenerse en su propio directorio; mezclar archivos de distintos paquetes puede causar errores.

## Enlaces

- Hugging Face: https://huggingface.co/ttv20/zipformer2-he-personal-v6
- Paquete General 20/90: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-general-e20d90-offline-int8.zip?download=true
- Paquete Dictation: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-dictation-adaptive-int8.zip?download=true
- Paquete Soup: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-soup-adaptive-int8.zip?download=true
- Paquete Live: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-live-adaptive-int8.zip?download=true
- Informe de comparación en hebreo: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-benchmarks.zip?download=true
- Demo (Adva): https://adva.ttv20.com/
- Modelo base en ivrit.ai: https://huggingface.co/ivrit-ai/zipformer2-66m-streaming-he
- Zipformer2 de Yakov Kolani: https://huggingface.co/thewh1teagle/zipformer2-66m-streaming-he
