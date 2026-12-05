# olaverse/YellowMIST-Punct-1.0-WA

## Resumen

YellowMIST-Punct-1.0-WA es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) para 18 lenguas de África Occidental escritas en alfabeto latino, desarrollado por Olaverse Labs. Toma texto sin puntuar y en minúsculas —típico de salidas de reconocimiento automático del habla o de mensajes rápidos de chat— y le devuelve los signos de puntuación y las mayúsculas originales. Es un modelo de clasificación de tokens a nivel de carácter, construido sobre el encoder de 15 millones de parámetros `YellowMIST-Encoder-15M-WA`, con dos cabezas de predicción: una para el signo tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra para determinar si el carácter es mayúscula.

El modelo está pensado para ejecución en dispositivo (on-device): pesa 0,4 GB en el repositorio, se distribuye en formato ONNX con cuantización int8 y se ejecuta en CPU mediante ONNX Runtime, sin necesidad de GPU. Al operar a nivel de carácter, no depende de un tokenizador y por tanto es robusto frente a grafías inusuales o marcas tonales ausentes, algo relevante en lenguas con ortografía poco estandarizada.

Su relevancia radica en cubrir un hueco poco atendido: la mayoría de los modelos de restauración de puntuación se centran en inglés o en grandes lenguas multilingües, mientras que este ofrece cobertura explícita de lenguas como yoruba, hausa, ibo, bambara, wolof, kabileño o bereber, entre otras, con una licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer a nivel de carácter con dos cabezas de clasificación de tokens (puntuación y mayúsculas) |
| Parametros totales | 15.019.415 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 caracteres por fragmento (hasta 255 caracteres de entrada más token de lengua) |
| Tipos de cuantizacion | int8 (ONNX); pesos safetensors en precisión original |
| Idiomas soportados | 18 lenguas de África Occidental en alfabeto latino: bam, ber, dag, dyu, eng, ewe, fon, fuf, fuv, hau, ibo, kab, kbp, kea, kri, mos, nzi, pcm, shi, sus, tiv, twi, wol, yal, yor (según etiquetas del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (incluye `model.int8.onnx`), PyTorch |

## Arquitectura y entrenamiento

El modelo parte del encoder `olaverse/YellowMIST-Encoder-15M-WA`, un transformer de 15 millones de parámetros que procesa texto a nivel de carácter en lugar de tokens subpalabra. Sobre esa representación se añaden dos cabezas pequeñas que, para cada carácter de la secuencia, predicen de forma independiente el signo de puntuación que le sigue y si debe ir en mayúscula. La entrada incorpora un token especial de lengua (`<|lang:...|>`) que condiciona la predicción, de modo que el mismo modelo aplica los signos propios de cada idioma (por ejemplo, el danda en hindi o los signos etíopes en amárico, aunque esta variante se centra en latín).

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST, con aproximadamente 20 millones de caracteres por lengua. El texto de entrada se presenta en minúsculas y sin puntuación, y el modelo debe reconstruir ambas. Las lenguas se muestrean de forma proporcional al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la representación de lenguas con pocos datos. Como decisión de diseño, los caracteres `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, paréntesis y guiones se dejan intactos. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Restauración de puntuación: inserta punto, coma, interrogación y exclamación tras cada carácter, usando los signos propios de la lengua cuando corresponde.
- Restauración de mayúsculas (truecasing): determina qué caracteres deben ir en mayúscula en lenguas con distinción de caja.
- Procesamiento a nivel de carácter: no requiere tokenizador, por lo que tolera grafías irregulares, ausencia de marcas tonales y variaciones ortográficas.
- Multilingüe: cubre 18 lenguas de África Occidental en alfabeto latino mediante un token de lengua explícito.
- Ejecución en dispositivo: inferencia en CPU con ONNX Runtime int8, adecuada para entornos sin GPU.
- Procesamiento de texto largo: el texto se fragmenta en trozos de hasta 255 caracteres cortando por espacios.
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio: es un modelo especializado de etiquetado de tokens.

## Casos de uso

- Postprocesado de transcripción de voz (ASR): tras un sistema de reconocimiento del habla que devuelve texto sin puntuar, el modelo restaura puntos, comas y mayúsculas para mejorar la legibilidad de subtítulos y actas, gracias a su bajo coste computacional en CPU.
- Normalización de mensajes de chat: en aplicaciones de mensajería donde los usuarios escriben sin puntuación ni mayúsculas, el modelo puede reformatear el texto antes de mostrarlo o archivarlo, con latencia mínima al ejecutarse on-device.
- Preparación de corpus para entrenamiento: textos crudos de lenguas africanas sin puntuar pueden normalizarse antes de alimentar modelos mayores o de construir datasets paralelos, aprovechando la cobertura de lenguas poco representadas.
- Accesibilidad y lectura fácil: convertir salidas de dictado o de sistemas de subtitulado en texto con puntuación correcta facilita la lectura a personas con dificultades o el uso de lectores de pantalla.
- Localización de contenidos: al cubrir 18 lenguas con un único modelo pequeño, se puede integrar en pipelines de localización para reformatear borradores traducidos o transcritos sin desplegar un modelo multilingüe grande.
- Aplicaciones móviles y embebidas: por su tamaño (15 M de parámetros, 0,4 GB de repositorio, ONNX int8) puede embeberse en apps de Android o iOS que funcionen sin conexión, por ejemplo para notas de voz o asistentes de dictado.
- Enriquecimiento de datos históricos o periodísticos: digitalización de textos antiguos o transcripciones sin formato que necesitan recuperar una presentación legible antes de su publicación.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, nunca usados en entrenamiento. La entrada es el texto en minúsculas y sin puntuación; el modelo debe restaurar ambos. La F1 de puntuación solo cuenta un acierto si el signo es el correcto en la posición correcta.

| Métrica | Resultado |
|---|---|
| F1 media de puntuación | 55,9 % |
| F1 media de mayúsculas | 70,1 % |

Comparación con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, unas 18 veces mayor) en las lenguas comunes:

| Lengua | Puntuación (este modelo) | Puntuación (XLM-R) | Mayúsculas (este modelo) | Mayúsculas (XLM-R) |
|---|---|---|---|---|
| `eng_Latn` | 79,3 % | 48,2 % | 92,9 % | 74,8 % |

Resultados por lengua (F1 de puntuación / F1 de mayúsculas):

| Lengua | Puntuación | Mayúsculas | Marcas en test |
|---|---|---|---|
| `ber_Latn` | 87,8 % | 94,3 % | 549 |
| `tiv_Latn` | 86,7 % | – | 15 |
| `kab_Latn` | 80,1 % | 94,9 % | 644 |
| `eng_Latn` | 73,9 % | 92,6 % | 1663 |
| `yor_Latn` | 66,0 % | 71,5 % | 1214 |
| `pcm_Latn` | 65,0 % | 87,8 % | 977 |
| `ibo_Latn` | 62,1 % | 80,2 % | 1470 |
| `hau_Latn` | 60,3 % | 86,7 % | 1376 |
| `bam_Latn` | 59,0 % | 77,7 % | 1598 |
| `kea_Latn` | 49,3 % | 61,8 % | 1895 |
| `ewe_Latn` | 48,5 % | 55,5 % | 191 |
| `dyu_Latn` | 46,6 % | 58,4 % | 372 |
| `wol_Latn` | 40,4 % | 55,0 % | 610 |
| `shi_Latn` | 37,9 % | 46,0 % | 413 |
| `fuf_Latn` | 37,7 % | 66,2 % | 1317 |
| `twi_Latn` | 37,5 % | 63,0 % | 865 |
| `mos_Latn` | 34,7 % | 53,9 % | 300 |
| `fuv_Latn` | 32,2 % | 45,5 % | 1725 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ONNX ocupa del orden de decenas de MB y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con soporte de ONNX Runtime serviría, pero no es el escenario previsto.
- Cabe en GPU de consumo: sí, y también en dispositivos móviles y sistemas embebidos, al ser un modelo de 15 M de parámetros.
- Opciones de despliegue: ONNX Runtime (recomendado, con `model.int8.onnx`), librería `yellowmist` (Python, npm o CLI), PyTorch para fine-tuning. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no encajan con este tipo de modelo.
- Latencia y throughput: no se publican cifras concretas. Al ser un encoder de 15 M de parámetros sobre secuencias de hasta 256 caracteres en CPU, se espera una latencia muy baja por fragmento, aunque no se dispone de medidas oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación (eng) | Mayúsculas (eng) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-WA | 15 M | 256 caracteres | 79,3 % | 92,9 % | Apache 2.0 | Hugging Face, ONNX |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278 M (XLM-R base) | 512 tokens | 48,2 % | 74,8 % | no disponible | Hugging Face |
| Modelos multilingües grandes de propósito general (p. ej. XLM-R, mT5) | cientos de millones a miles de millones | 512 tokens o más | no disponible | no disponible | variable | Hugging Face |

La comparación directa con XLM-RoBERTa proviene de la propia model card; el resto de alternativas no dispone de cifras comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento desigual entre lenguas: la F1 de puntuación va del 32,2 % en `fuv_Latn` al 87,8 % en `ber_Latn`; en lenguas con pocos datos el resultado puede ser poco fiable.
- El resultado en `tiv_Latn` se basa en solo 15 marcas de test, por lo que su F1 de 86,7 % no es estadísticamente significativa.
- Ventana de contexto corta: 256 caracteres por fragmento; textos largos deben trocearse por espacios, lo que puede perder coherencia en los límites entre fragmentos.
- Confusión deliberada de signos: `;` y `:` se aprenden como comas, de modo que el modelo no restaura correctamente punto y coma ni dos puntos.
- No modifica comillas, paréntesis ni guiones: se dejan tal cual, lo que puede producir texto con puntuación incompleta en esos casos.
- Riesgo de inserción errónea de puntuación en textos ambiguos, especialmente en lenguas con ortografía no estandarizada o sin marcas tonales.
- No es un modelo generativo: no razona, no responde preguntas ni sigue instrucciones; cualquier uso fuera del etiquetado de tokens no está soportado.
- Sesgos: al entrenarse con documentos web del corpus YellowMIST, puede reflejar los estilos y convenciones de esas fuentes y no de otros registros (por ejemplo, texto literario o técnico).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus de entrenamiento original, no detalladas en la información disponible.
- Para producción, validar el rendimiento en la lengua y el dominio concretos antes de desplegar, dado el rango amplio de F1 observado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-WA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-WA
- Modelo de comparación XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Repositorio GitHub de Olaverse Labs: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
