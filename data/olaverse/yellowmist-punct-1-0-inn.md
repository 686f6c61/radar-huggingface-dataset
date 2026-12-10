# olaverse/YellowMIST-Punct-1.0-INN

## Resumen

YellowMIST-Punct-1.0-INN es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) desarrollado por Olaverse Labs. Su función es tomar texto que carece de puntuación y mayúsculas —típico de salidas de reconocimiento automático del habla, mensajes rápidos de chat o transcripciones— y devolverle los signos y las mayúsculas correspondientes. Está especializado en lenguas de escrituras índicas del norte (Devanagari, Bengalí, Guyaratí, Gurmuji, Oriya), con 18 idiomas probados y etiquetas para 24 códigos de idioma.

El modelo se construye sobre un encoder de caracteres de 15 millones de parámetros (`olaverse/YellowMIST-Encoder-15M-INN`) al que se añaden dos cabezas ligeras: una que predice el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra que decide si el carácter va en mayúscula. Al operar a nivel de carácter, evita los problemas de tokenización con ortografías irregulares o marcas diacríticas ausentes.

Su relevancia actual radica en su tamaño reducido (15M de parámetros, repo de 0,4 GB) y su orientación a ejecución en dispositivo (on-device) mediante ONNX Runtime sobre CPU, lo que lo hace viable para aplicaciones de accesibilidad, subtitulado o asistentes de voz en lenguas índicas sin depender de infraestructura de GPU. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) de 15M de parámetros con dos cabezas de clasificación de tokens (puntuación y capitalización) |
| Parametros totales | 15.002.775 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 caracteres por pieza (se trocea el texto en fragmentos de hasta 255 caracteres) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en el repo |
| Idiomas soportados | 24 códigos: anp, asm, awa, ben, bho, bpy, brx, doi, gom, guj, hin, hne, mag, mai, mar, mni, new, npi, ori, ory, pan, san, snd, thl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de 15M de parámetros con dos cabezas de clasificación de tokens superpuestas: una para el signo de puntuación que sigue a cada carácter (cinco clases: ninguno, punto, coma, interrogación, exclamación) y otra para determinar si el carácter es mayúscula. La entrada es texto normalizado en NFC, en minúsculas y sin puntuación, precedido por un token de idioma (`<|lang:xx_YY|>`). Al trabajar a nivel de carácter, el modelo no depende de un tokenizador subword y tolera ortografías irregulares o marcas ausentes.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST (aproximadamente 20 millones de caracteres por idioma), con la puntuación eliminada y el texto en minúsculas. Los idiomas se muestrean en proporción al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la representación de lenguas con menos datos. El modelo aprende a tratar `;` y `:` como comas (salvo el signo de interrogación griego), mientras que comillas, paréntesis y guiones se dejan intactos. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Restauración de puntuación: inserta el signo adecuado (punto, coma, interrogación, exclamación) tras cada carácter según el contexto.
- Truecasing: restaura las mayúsculas en escrituras que las distinguen (las lenguas índicas del norte no las usan, por lo que la métrica de mayúsculas figura como no disponible para estos idiomas).
- Puntuación específica por escritura: emplea el danda (।) en Devanagari, ። y ፣ en amhárico, ، y ؟ en escritura árabe, etc.
- Procesamiento a nivel de carácter: robusto ante ortografías no estándar y ausencia de marcas diacríticas.
- Multilingüe: 18 idiomas probados, con etiquetas para 24 códigos de idioma de escrituras índicas del norte.
- Ejecución en dispositivo: inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integración con librería: API en Python, JavaScript y CLI mediante el paquete `yellowmist`.
- No se menciona soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento del habla en hindi, bengalí o maratí, el modelo inserta puntos, comas e interrogaciones y restaura mayúsculas donde corresponda, mejorando la legibilidad sin coste de GPU.
- Subtitulado y accesibilidad: para generar subtítulos legibles a partir de audio en lenguas índicas, el modelo añade la puntuación que los sistemas ASR suelen omitir, facilitando la lectura en tiempo real en dispositivos de bajo consumo.
- Normalización de mensajes de chat: en aplicaciones de mensajería donde los usuarios escriben sin puntuación, el modelo puede ofrecer una versión "puntuada" del mensaje antes de enviarlo o archivarlo.
- Procesamiento de documentos históricos o digitalizados: textos OCR sin puntuación en sánscrito, nepalí o guyaratí pueden restaurarse para su publicación o indexación.
- Asistentes de voz en dispositivos: al ejecutarse en CPU con ONNX int8, puede integrarse en asistentes locales que transcriben y puntúan en el propio dispositivo, preservando la privacidad.
- Enriquecimiento de corpus para entrenamiento: textos sin puntuar de lenguas con pocos recursos pueden normalizarse para alimentar otros modelos de NLP (traducción, resumen) que esperan texto bien formado.
- Herramientas de escritura para lenguas índicas: correctores o editores que sugieren puntuación y mayúsculas en tiempo real en aplicaciones de escritura.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST (nunca vistos en entrenamiento). La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. La F1 de puntuación cuenta un signo como correcto solo si es el signo adecuado en la posición adecuada.

- F1 media de puntuación: 68,7 %
- F1 media de mayúsculas (escrituras sin caja): no disponible

Comparativa con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, ~18 veces más grande), en los idiomas que ambos cubren:

| Idioma | Este modelo (puntuación) | XLM-R (puntuación) | Este modelo (mayúsculas) | XLM-R (mayúsculas) |
|---|---|---|---|---|
| `ben_Beng` | 76,0 % | 63,7 % | – | – |
| `guj_Gujr` | 70,1 % | 52,1 % | – | – |
| `hin_Deva` | 74,4 % | 68,9 % | – | – |
| `mar_Deva` | 79,2 % | 69,2 % | – | – |
| `ory_Orya` | 64,2 % | 31,4 % | – | – |
| `pan_Guru` | 74,5 % | 51,3 % | – | – |

Resultados por idioma (F1 de puntuación, número de signos en test):

| Idioma | F1 puntuación | Signos en test |
|---|---|---|
| `san_Deva` | 28,2 % | 2187 |
| `hne_Deva` | 52,4 % | 1671 |
| `mai_Deva` | 63,1 % | 1663 |
| `pan_Guru` | 78,5 % | 1661 |
| `bho_Deva` | 65,5 % | 1594 |
| `hin_Deva` | 75,0 % | 1508 |
| `npi_Deva` | 72,4 % | 1318 |
| `ori_Orya` | 50,8 % | 1287 |
| `ory_Orya` | 59,3 % | 1265 |
| `guj_Gujr` | 69,0 % | 1191 |
| `mar_Deva` | 80,2 % | 1180 |
| `awa_Deva` | 82,3 % | 1121 |
| `asm_Beng` | 69,5 % | 1109 |
| `anp_Deva` | 81,4 % | 1097 |
| `ben_Beng` | 78,7 % | 1069 |
| `new_Deva` | 77,0 % | 526 |
| `gom_Deva` | 60,6 % | 133 |
| `doi_Deva` | 92,3 % | 12 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; inferencia en CPU con ONNX Runtime int8.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier GPU puede ejecutarlo, pero no es necesario.
- Cabe en GPU consumer: sí, con un consumo mínimo (repo de 0,4 GB, pesos de 15M de parámetros).
- Opciones de despliegue: ONNX Runtime (recomendado, con `model.int8.onnx`), librería `yellowmist` (Python, JavaScript, CLI), PyTorch (pesos safetensors).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 15M de parámetros sobre CPU, se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 puntuación (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-INN | 15M | 256 caracteres | 68,7 % | Apache 2.0 | Hugging Face, ONNX, librería `yellowmist` |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (XLM-R base) | 512 tokens | No disponible como media global; por idioma inferior en los seis comparados | No disponible en la información | Hugging Face |
| Otros modelos de restauración de puntuación multilingüe | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado en escrituras índicas del norte; no cubre otras familias de escrituras ni lenguas no incluidas en la lista de idiomas.
- La F1 media de puntuación es del 68,7 %, con variación notable entre idiomas: desde el 28,2 % en sánscrito hasta el 92,3 % en dogri (con solo 12 signos en test, muestra poco representativa).
- El rendimiento en `san_Deva` (28,2 %) y `gom_Deva` (60,6 %) es bajo; debe evaluarse por idioma antes de usarlo en producción.
- La longitud de contexto es de 256 caracteres por pieza; textos más largos deben trocearse en espacios, lo que puede perder coherencia en los límites.
- Los signos `;` y `:` se aprenden como comas (excepto el signo de interrogación griego); comillas, paréntesis y guiones se dejan intactos, lo que puede no ser deseable en todos los contextos.
- No se dispone de información sobre sesgos específicos, riesgo de alucinación (al ser un modelo de clasificación de tokens, el riesgo es bajo pero puede insertar puntuación incorrecta) ni evaluaciones de robustez fuera del corpus YellowMIST.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del corpus de entrenamiento (YellowMIST) si se redistribuye el modelo.
- El repositorio ha sido movido a `olaverse/YellowMIST-Punct-1.0` (carpeta `INN/`); este repo se mantiene por compatibilidad con versiones antiguas de la librería.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-INN
- Nuevo repositorio: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INN
- Modelo de comparación: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Repositorio de la librería y notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist
