# olaverse/YellowMIST-Punct-1.0-INS

## Resumen

YellowMIST-Punct-1.0-INS es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) desarrollado por Olaverse. Se trata de un encoder a nivel de carácter de tan solo 15 millones de parámetros, afinado a partir de `olaverse/YellowMIST-Encoder-15M-INS`, que recibe texto sin puntuar y en minúsculas —típico de salidas de reconocimiento de voz o mensajes rápidos de chat— y devuelve el texto con los signos de puntuación y las mayúsculas restituidos.

El modelo forma parte de una familia de modelos pequeños pensados para ejecución en dispositivo (on-device), uno por grupo de escritura o región. Esta variante cubre cinco lenguas de escritura índica meridional: kannada, malabar (malayalam), cingalés, tamil y télugu, además de tulu (tcy). Al operar a nivel de carácter, evita los problemas de tokenización ante grafías inusuales o marcas diacríticas ausentes.

Su relevancia actual reside en la relación calidad/tamaño: con 15 M de parámetros supera en F1 de puntuación a un XLM-RoBERTa aproximadamente 18 veces mayor en las lenguas evaluadas, y puede ejecutarse en CPU mediante ONNX Runtime con pesos cuantizados a int8, lo que lo hace apto para despliegue en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder a nivel de carácter (transformer) con dos cabezas de clasificación de tokens: signo de puntuación y capitalización |
| Parametros totales | 15.007.895 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres por pieza (ventana del modelo); textos más largos se segmentan en trozos de hasta 255 caracteres |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en el repo |
| Idiomas soportados | kan (kannada), mal (malayalam), sin (cingalés), tam (tamil), tcy (tulu), tel (télugu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo se construye sobre un encoder de caracteres de 15 M de parámetros (`YellowMIST-Encoder-15M-INS`) y añade dos cabezas ligeras: una que predice, para cada carácter, el signo de puntuación posterior (ninguno, punto, coma, interrogación o exclamación) y otra que predice si el carácter va en mayúscula. Al trabajar sobre caracteres en lugar de subpalabras, el modelo no depende de un tokenizador BPE y tolera variaciones ortográficas.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST (aproximadamente 20 M de caracteres por lengua), con la puntuación eliminada y el texto en minúsculas. Las lenguas se muestrean proporcionalmente al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la representación de lenguas con menos datos. Los signos `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, paréntesis y guiones se dejan intactos. La model card no detalla el uso de RLHF o DPO.

## Capacidades

- Restauración de puntuación: inserta punto, coma, interrogación y exclamación tras cada carácter cuando corresponde.
- Truecasing: restaura mayúsculas en escrituras que las distinguen (las escrituras índicas evaluadas no las usan, por lo que el F1 de mayúsculas figura como no disponible).
- Puntuación específica por escritura: emplea los signos propios de cada lengua (por ejemplo, danda para hindi, ። y ፣ para amharés, ، y ؟ para escritura árabe), aunque esta variante se centra en escrituras índicas meridionales.
- Procesamiento a nivel de carácter: robusto ante grafías inusuales y marcas diacríticas ausentes.
- Multilingüe dentro de su grupo: cinco lenguas evaluadas (kan, mal, sin, tam, tel) más tcy.
- Ejecución en dispositivo: inferencia en CPU con ONNX Runtime y pesos int8.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de etiquetado de tokens, no generativo.
- No dispone de visión ni audio.

## Casos de uso

- Postprocesado de transcripciones de voz a texto: tras un sistema ASR que emite texto sin puntuar ni mayúsculas, el modelo restituye comas, puntos y signos de interrogación, mejorando la legibilidad de subtítulos y actas. Su ventana de 256 caracteres permite procesar segmentos cortos típicos de ASR.
- Normalización de mensajes de chat: en aplicaciones de mensajería donde los usuarios escriben sin puntuación, el modelo puede añadirla antes de reenviar o archivar el mensaje, con latencia mínima al ejecutarse en CPU.
- Limpieza de corpus para NLP: en pipelines de preprocesado de textos en lenguas índicas meridionales, se usa para restaurar puntuación en datos extraídos de web o redes sociales antes de alimentar otros modelos.
- Subtitulado automático en tamil, kannada, malayalam, télugu y cingalés: integrado en herramientas de generación de subtítulos, restaura la puntuación de las pistas generadas por ASR para cumplir estándares de accesibilidad.
- Sistemas de dictado en dispositivos móviles: al ser un modelo de 15 M de parámetros ejecutable con ONNX Runtime en CPU, puede incorporarse a aplicaciones móviles sin depender de la nube, preservando la privacidad del texto dictado.
- Enriquecimiento de registros de atención al cliente: los chats transcritos o los tickets sin puntuar se normalizan antes de indexarlos o analizarlos, facilitando la búsqueda y el análisis de sentimiento sobre texto legible.
- Preprocesado para traducción automática: restaurar la puntuación antes de traducir mejora la segmentación de frases y la calidad de la traducción en lenguas del sur de la India.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. El F1 de puntuación cuenta un signo como correcto solo si es el signo correcto en la posición correcta.

| Lengua | F1 puntuación (este modelo) | F1 puntuación (XLM-R) | F1 mayúsculas (este modelo) | F1 mayúsculas (XLM-R) | Signos en test |
|---|---|---|---|---|---|
| kan_Knda | 71,2 % | 57,1 % | – | – | 1.547 |
| mal_Mlym | 69,6 % | 53,0 % | – | – | 1.432 |
| tam_Taml | 82,5 % | 63,3 % | – | – | 1.212 |
| tel_Telu | 74,9 % | 56,0 % | – | – | 1.300 |

Resultados completos por lengua (F1 de puntuación):

| Lengua | F1 puntuación | Signos en test |
|---|---|---|
| kan_Knda | 72,7 % | 1.547 |
| mal_Mlym | 64,0 % | 1.432 |
| tel_Telu | 77,6 % | 1.300 |
| sin_Sinh | 81,6 % | 1.255 |
| tam_Taml | 82,6 % | 1.212 |

F1 medio de puntuación: 75,7 %. El modelo comparado es `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase`, un XLM-RoBERTa aproximadamente 18 veces mayor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en int8 ONNX; el repo completo ocupa 0,4 GB.
- GPU recomendadas: no requiere GPU; está diseñado para CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo, pero es innecesaria.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (recomendado, con `model.int8.onnx`), librería `yellowmist` (Python, npm, CLI), PyTorch para entrenamiento o afinado.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un encoder de 15 M de parámetros sobre secuencias de 256 caracteres, se espera latencia de milisegundos en CPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 puntuación (tam) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-INS | 15 M | 256 caracteres | 82,5 % | apache-2.0 | Hugging Face, ONNX, librería yellowmist |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278 M (18× mayor) | 512 tokens | 63,3 % | no disponible en la información | Hugging Face |
| Otros modelos de la familia YellowMIST (por región) | 15 M | 256 caracteres | no disponible | apache-2.0 | Hugging Face |

La comparativa directa disponible en la model card se limita al modelo XLM-RoBERTa de referencia; no se aportan datos de otros modelos de restauración de puntuación para lenguas índicas.

## Limitaciones y advertencias

- Ventana de contexto de 256 caracteres: los textos más largos deben segmentarse en trozos de hasta 255 caracteres, lo que puede romper la coherencia de la puntuación en los límites entre segmentos.
- Los signos `;` y `:` se aprenden como comas; las comillas, paréntesis y guiones no se modifican, lo que puede dejar el texto con puntuación incompleta en esos casos.
- El F1 de mayúsculas no está disponible para las lenguas evaluadas porque sus escrituras no distinguen mayúsculas; el rendimiento en truecasing para escrituras que sí las usan no se documenta en esta variante.
- Riesgo de alucinación: al ser un modelo discriminativo de etiquetado, no genera texto nuevo, pero puede insertar puntuación incorrecta o en posiciones erróneas, especialmente en textos ambiguos o con errores ortográficos graves.
- Sesgos: no se documentan sesgos específicos; el rendimiento depende de la distribución del corpus YellowMIST y puede degradarse en dominios alejados (texto técnico, jurídico, redes sociales muy informales).
- Cobertura limitada a seis lenguas del sur de la India; no cubre otras lenguas ni variantes dialectales no incluidas en el entrenamiento.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del corpus de entrenamiento si se redistribuye el modelo.
- Para producción, es recomendable validar el F1 en el dominio concreto antes de desplegarlo, dado que las cifras publicadas corresponden a documentos web del corpus YellowMIST.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-INS
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INS
- Documentación: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Notebook de afinado: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Modelo de comparación: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Librería Dew (entrenamiento): https://pypi.org/project/dew-lm/
