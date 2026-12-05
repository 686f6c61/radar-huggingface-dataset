# olaverse/YellowMIST-Punct-1.0-AR

## Resumen

YellowMIST-Punct-1.0-AR es un modelo de restauración de puntuación y uso de mayúsculas (punctuation restoration y truecasing) especializado en lenguas de escritura árabe. Lo desarrolla olaverse y se distribuye bajo licencia Apache 2.0. Su función es tomar texto que carece de puntuación y mayúsculas —típico de la salida de sistemas de reconocimiento automático del habla o de mensajes rápidos de chat— y devolver el texto con los signos de puntuación propios de cada lengua (coma árabe ،, signo de interrogación ؟, etc.) insertados en su posición correcta.

El modelo es un encoder de caracteres de aproximadamente 15 millones de parámetros (15.000.855 según los pesos en safetensors), construido sobre el checkpoint base `olaverse/YellowMIST-Encoder-15M-AR`. Sobre ese encoder se añaden dos cabezas ligeras: una que predice el signo de puntuación que sigue a cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra que determina si el carácter debe ir en mayúscula. Al operar a nivel de carácter, evita depender de un tokenizador y tolera grafías irregulares o marcas diacríticas ausentes.

Su relevancia práctica reside en el tamaño: es un modelo pensado para ejecutarse en dispositivo (on-device) con ONNX Runtime sobre CPU, lo que permite integrar la restauración de puntuación en pipelines locales sin depender de infraestructura GPU. Cubre 21 lenguas de escritura árabe, entre ellas árabe estándar (arb), urdu (urd), persa (pes), kurdo sorani (ckb), uigur (uig) y sindhi (snd), y se distribuye con la librería `yellowmist` para Python, JavaScript y CLI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificación por token (puntuación y capitalización) |
| Parámetros totales | 15.000.855 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres por pieza de entrenamiento; inferencia recomendada en fragmentos de hasta 255 caracteres |
| Tipos de cuantización | INT8 (archivo `model.int8.onnx`); pesos PyTorch/safetensors en precisión original |
| Idiomas soportados | 21 lenguas de escritura árabe: acm, aeb, apc, arb, ars, ary, arz, azb, bjn, brh, ckb, glk, hac, mzn, pbt, pes, pnb, sdh, skr, snd, uig, urd, uzs |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (incluye variante INT8), PyTorch |

## Arquitectura y entrenamiento

El modelo parte de `olaverse/YellowMIST-Encoder-15M-AR`, un encoder de caracteres de 15 millones de parámetros, y le añade dos cabezas: una de clasificación de puntuación con cinco clases (ninguna, punto, coma, interrogación, exclamación) y otra binaria de capitalización. La entrada es una secuencia de caracteres normalizada en NFC y convertida a minúsculas, precedida de un token de idioma (`<|lang:...|>`), lo que permite que un único checkpoint sirva a varias lenguas eligiendo el comportamiento adecuado por token especial.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST, con aproximadamente 20 millones de caracteres por lengua. La puntuación se eliminó y el texto se pasó a minúsculas para que el modelo aprendiera a reconstruir ambas señales. Las lenguas se muestrearon en proporción al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la representación de lenguas con pocos datos frente a las mayoritarias. Como decisión de diseño, los caracteres `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, paréntesis y guiones se dejan intactos.

## Capacidades

- Restauración de puntuación: inserta punto, coma, interrogación y exclamación tras cada carácter según el contexto, usando los signos propios de cada escritura (danda, ።, ፣, ،, ؟, etc.).
- Truecasing: predice qué caracteres deben ir en mayúscula cuando la escritura dispone de caja (las lenguas de escritura árabe no la tienen, por lo que en este checkpoint la métrica de mayúsculas aparece como no aplicable).
- Procesamiento a nivel de carácter: no requiere tokenizador, por lo que tolera grafías irregulares, errores ortográficos y diacríticos ausentes.
- Multilingüe en escritura árabe: un solo checkpoint cubre 21 lenguas mediante token de idioma.
- Ejecución en dispositivo: inferencia con ONNX Runtime en CPU, sin GPU.
- Integración en librería: API en Python (`ym.punct`), JavaScript (`ym.punct`) y CLI (`yellowmist punct`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo de etiquetado de tokens, no generativo.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento del habla que devuelve texto sin puntuar, el modelo inserta puntos, comas e interrogaciones en la posición correcta, mejorando la legibilidad de subtítulos y actas. Es adecuado por su bajo coste y su ejecución en CPU.
- Normalización de mensajes de chat: en aplicaciones de mensajería donde los usuarios escriben sin puntuación, se puede restaurar el texto antes de mostrarlo o de enviarlo a otro sistema, con los signos propios de la lengua del usuario.
- Preparación de corpus para entrenamiento: textos extraídos de web o de foros sin puntuar pueden normalizarse antes de usarse en el preentrenamiento de modelos mayores, reduciendo ruido en el dataset.
- Indexación y búsqueda: la puntuación restaurada mejora la segmentación en frases para motores de búsqueda o sistemas de recuperación (RAG), lo que facilita el troceado (chunking) de documentos en árabe, urdu o persa.
- Accesibilidad: conversión de texto sin puntuar a texto legible para lectores de pantalla y sistemas de síntesis de voz, donde la puntuación determina las pausas y la entonación.
- Procesamiento en el borde (edge): al ser un modelo de 15 M de parámetros y ~0,4 GB de repo, puede desplegarse en dispositivos móviles o embebidos para normalizar texto localmente sin enviar datos a la nube, útil por privacidad.
- Enriquecimiento de datos multilingües: normalización de texto en las 21 lenguas cubiertas dentro de pipelines de limpieza de datos para proyectos de NLP de bajos recursos.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. La F1 de puntuación cuenta un signo como correcto solo si es el signo correcto en la posición correcta.

- F1 media de puntuación: 54,5 %
- F1 media de mayúsculas: no aplicable (las escrituras árabes no tienen caja)

Comparación con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, unas 18 veces mayor) en las lenguas que ambos cubren:

| Lengua | Este modelo, puntuación | XLM-R, puntuación | Este modelo, mayúsculas | XLM-R, mayúsculas |
|---|---|---|---|---|
| arb_Arab | 70,1 % | 49,6 % | – | – |
| pbt_Arab | 63,7 % | 44,2 % | – | – |
| pes_Arab | 65,5 % | 55,4 % | – | – |

Resultados por lengua en el conjunto de test completo:

| Lengua | F1 puntuación | Signos en test |
|---|---|---|
| ary_Arab | 68,5 % | 1321 |
| pbt_Arab | 57,8 % | 1228 |
| sdh_Arab | 46,5 % | 1218 |
| urd_Arab | 63,4 % | 1158 |
| hac_Arab | 51,3 % | 1141 |
| snd_Arab | 58,6 % | 1134 |
| aeb_Arab | 29,7 % | 1119 |
| uig_Arab | 64,1 % | 1091 |
| arb_Arab | 66,7 % | 1079 |
| ckb_Arab | 54,1 % | 1049 |
| azb_Arab | 50,5 % | 1031 |
| apc_Arab | 31,3 % | 979 |
| pes_Arab | 64,7 % | 959 |
| uzs_Arab | 75,1 % | 902 |
| bjn_Arab | 40,8 % | 847 |
| ars_Arab | 34,5 % | 744 |
| acm_Arab | 42,9 % | 700 |
| arz_Arab | 83,8 % | 623 |
| glk_Arab | 46,5 % | 362 |
| pnb_Arab | 56,8 % | 140 |
| mzn_Arab | 57,1 % | 21 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo se ejecuta en CPU con ONNX Runtime. El repo ocupa ~0,4 GB, y la variante INT8 (`model.int8.onnx`) reduce aún más la huella en memoria.
- GPU recomendadas: no aplica; no es necesario acelerador. En caso de querer acelerar, cualquier GPU consumer (RTX 3060 o superior) puede ejecutar la variante ONNX.
- Cabe en GPU consumer: sí, con enorme margen; también en dispositivos móviles y embebidos.
- Opciones de despliegue: librería `yellowmist` (Python/JS/CLI) con ONNX Runtime; ONNX Runtime directamente; exportación a otros runtimes ONNX. No se documenta soporte nativo para vLLM, TGI o llama.cpp (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 15 M de parámetros sobre CPU, se espera baja latencia por fragmento de 255 caracteres, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 puntuación (arb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-AR | 15 M | 255 caracteres por fragmento | 70,1 % (comparativa) / 66,7 % (test completo) | Apache 2.0 | Hugging Face, ONNX, on-device |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278 M (18× mayor) | 512 tokens | 49,6 % | no disponible en la información | Hugging Face |
| Modelos de restauración de puntuación basados en BERT multilingüe | cientos de millones | 512 tokens | no disponible | variable | Hugging Face |

La comparativa directa publicada por el autor sitúa a este modelo por delante del XLM-RoBERTa de referencia en las tres lenguas comparadas, con un tamaño 18 veces menor y ejecución en CPU.

## Limitaciones y advertencias

- F1 media de 54,5 %: la precisión es moderada y muy variable entre lenguas; en algunas (aeb 29,7 %, apc 31,3 %, ars 34,5 %) el rendimiento es bajo y puede introducir puntuación incorrecta.
- Lenguas con pocos datos de test (mzn con 21 signos, pnb con 140) ofrecen métricas poco fiables estadísticamente.
- El modelo trata `;` y `:` como comas, por lo que no restaura esos signos de forma diferenciada.
- No restaura comillas, paréntesis ni guiones: los deja tal cual estaban.
- Límite de 255 caracteres por fragmento; textos más largos deben cortarse por espacios, lo que puede perder contexto entre fragmentos.
- No es un modelo generativo: no produce texto nuevo, solo etiqueta caracteres; no sirve para traducción, resumen ni generación.
- Riesgo de alucinación de puntuación: puede insertar signos donde no corresponden, especialmente en texto ambiguo o en lenguas con pocos datos.
- Sesgos: el corpus es web y puede reflejar sesgos de dominio y de registro; el muestreo por potencia 0,3 favorece lenguas mayoritarias.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del corpus de entrenamiento original (no detalladas en la información disponible).
- En este checkpoint la capitalización no aplica (escrituras árabes sin caja), por lo que la cabeza de truecasing no aporta valor aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-AR
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-AR
- Modelo de comparación XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Repositorio GitHub de la librería: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
