# olaverse/YellowMIST-Punct-1.0-CY

## Resumen

YellowMIST-Punct-1.0-CY es un modelo de restauración de puntuación y mayúsculas (punctuation restoration y truecasing) desarrollado por olaverse. Toma texto sin puntuar y en minúsculas —típico de salidas de reconocimiento automático del habla, mensajes rápidos de chat o transcripciones— y le devuelve los signos de puntuación y las mayúsculas que le corresponden. Está especializado en lenguas de escritura cirílica: cubre 42 idiomas, desde el ruso y el ucraniano hasta lenguas minoritarias como el udmurto, el mari o el chuvasio.

El modelo se construye sobre el encoder de caracteres YellowMIST-Encoder-15M-CY, de 15 millones de parámetros, al que se añaden dos cabezas de clasificación de tokens: una predice el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra decide si el carácter va en mayúscula. Al operar a nivel de carácter, no depende de un tokenizador y resiste bien grafías irregulares o diacríticos ausentes.

Es relevante por su relación tamaño-rendimiento: con 15 millones de parámetros supera en F1 de puntuación a XLM-RoBERTa (unas 18 veces mayor) en la mayoría de lenguas cirílicas comparadas, y está pensado para ejecutarse en dispositivo (on-device) con ONNX Runtime sobre CPU. El repositorio está marcado como movido al modelo agregado `olaverse/YellowMIST-Punct-1.0`, carpeta `CY/`, y se mantiene para versiones antiguas de la librería `yellowmist`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificación de tokens |
| Parametros totales | 15.003.415 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con piezas de hasta 256 caracteres) |
| Tipos de cuantizacion | ONNX int8 (`model.int8.onnx`); pesos safetensors sin cuantizar en el repo |
| Idiomas soportados | 42 lenguas de escritura cirílica (rus, ukr, bel, bul, srp, mkd, kaz, kir, tgk, bak, chv, sah, udm, mhr, myv, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

La arquitectura es un encoder de caracteres de 15 millones de parámetros (modelo base `olaverse/YellowMIST-Encoder-15M-CY`) con dos cabezas lineales superpuestas: una de etiquetado de puntuación por carácter y otra de decisión de mayúscula por carácter. Al procesar caracteres en lugar de subpalabras, evita los problemas de tokenización en lenguas con ortografía variable o marcas diacríticas irregulares.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST (aproximadamente 20 millones de caracteres por lengua). La entrada se construye eliminando la puntuación y pasando el texto a minúsculas, de modo que el modelo aprende a reconstruir ambas señales. Las lenguas se muestrean en proporción al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la representación de lenguas minoritarias frente a las mayoritarias. Como decisión de diseño, los signos `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, paréntesis y guiones se dejan intactos. No se documenta en la información disponible el uso de RLHF o DPO, algo esperable en una tarea de etiquetado supervisado.

## Capacidades

- Restauración de puntuación: inserta punto, coma, interrogación y exclamación tras cada carácter cuando corresponde.
- Truecasing: decide la mayúscula inicial de palabra y de frase según la lengua y la escritura.
- Puntuación específica por lengua: usa los signos propios de cada sistema, como el danda (।) en hindi, ። y ፣ en amareño, o ، y ؟ en escritura árabe (aunque esta variante CY se centra en cirílico).
- Procesamiento a nivel de carácter: robusto ante grafías no estándar y marcas diacríticas ausentes.
- Multilingüe: 42 lenguas cirílicas en un único modelo.
- Ejecución on-device: inferencia en CPU mediante ONNX Runtime, sin GPU.
- Integración con librería: API en Python, JavaScript y CLI a través de `yellowmist`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de etiquetado, no generativo.

## Casos de uso

- Post-procesado de reconocimiento automático del habla (ASR): las transcripciones suelen salir sin puntuar y en minúsculas; el modelo restaura comas, puntos y mayúsculas antes de mostrarlas o almacenarlas, mejorando la legibilidad sin coste de GPU.
- Normalización de subtítulos y transcripciones: en pipelines de vídeo o reuniones, se aplica sobre el texto crudo para generar subtítulos con puntuación correcta en ruso, ucraniano o kazajo.
- Preprocesado para traducción automática: la puntuación y el casing influyen en la calidad de la traducción; restaurarlos antes de enviar el texto a un traductor mejora la segmentación de frases.
- Limpieza de corpus y datos de entrenamiento: normaliza grandes volúmenes de texto cirílico sin puntuar (por ejemplo, de foros o chats) para construir datasets de calidad.
- Mensajería y chat en vivo: al ser un modelo de 15M ejecutable en CPU, puede puntuar mensajes de usuario en el propio dispositivo o servidor de borde sin latencia apreciable.
- Accesibilidad y lectura fácil: convierte salidas de dictado o voz a texto en texto puntuado y con mayúsculas, facilitando la lectura a personas con dificultades.
- Indexación y búsqueda: la puntuación ayuda a segmentar frases en sistemas de recuperación de información multilingüe sobre lenguas cirílicas minoritarias.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST (nunca usados en entrenamiento), con entrada en minúsculas y sin puntuación. La F1 de puntuación solo cuenta un signo como correcto si es el signo correcto en la posición correcta.

| Metrica | Valor |
|---|---|
| F1 medio de puntuación | 67,0% |
| F1 medio de mayúsculas | 76,1% |

Comparativa con XLM-RoBERTa (1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase, ~18 veces mayor) en lenguas comunes:

| Idioma | Puntuación (este) | Puntuación (XLM-R) | Mayúsculas (este) | Mayúsculas (XLM-R) |
|---|---|---|---|---|
| bul_Cyrl | 80,7% | 73,4% | 72,7% | 67,2% |
| kaz_Cyrl | 85,0% | 74,1% | 73,7% | 69,3% |
| kir_Cyrl | 74,0% | 67,1% | 87,1% | 80,3% |
| mkd_Cyrl | 73,1% | 67,5% | 70,1% | 74,6% |
| rus_Cyrl | 86,2% | 84,1% | 89,7% | 89,7% |
| srp_Cyrl | 63,4% | 63,5% | 82,3% | 82,4% |
| ukr_Cyrl | 81,5% | 81,1% | 88,9% | 85,1% |

Rendimiento por lengua (extracto de la tabla completa del autor): mhr 69,3%/75,4%, udm 51,6%/38,4%, myv 70,2%/79,2%, rue 54,5%/66,0%, che 61,7%/85,7%, mrj 59,4%/44,8%, bak 76,6%/85,7%, oss 61,1%/74,0%, sah 75,1%/85,6%, kbd 57,6%/89,1%, kpv 65,6%/79,1%, tgk 79,9%/86,0%, bxr 39,7%/35,4%, inh 56,8%/85,1%, ady 70,7%/94,3%, abq 52,4%/93,7%, uzn 80,2%/89,9%, bel 79,1%/80,2%, crh 72,5%/87,2%, chv 66,1%/78,6%, kaa 77,3%/84,2%, tyv 69,6%/85,6%, khk 71,9%/82,7%, tat 79,7%/90,5%, krc 53,2%/69,4%, kjh 44,9%/8,4%, lez 69,4%/88,9%, alt 78,6%/91,7%, ava 66,2%/87,1%, abk 67,7%/87,5%, orv 66,3%/61,5%, uig 72,2%/67,4%, chu 9,1%/29,1%, kum 82,6%/95,9%, xal 66,7%/75,0%.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo int8 ONNX ocupa del orden de decenas de MB y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En GPU sería trivial pero innecesario.
- Cabe en cualquier dispositivo consumer: móvil, Raspberry Pi, portátil de gama baja o servidor de borde.
- Opciones de despliegue: ONNX Runtime (recomendado, vía `yellowmist` en Python, JavaScript o CLI), PyTorch para los pesos safetensors.
- Latencia y throughput: no se publican cifras concretas; al ser un encoder de 15M sobre fragmentos de hasta 256 caracteres, la inferencia en CPU es de milisegundos por fragmento.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-CY | 15M | 42 cirílicos | no disponible (fragmentos de 256 caracteres) | Apache 2.0 | safetensors, ONNX int8 |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M | multilingüe (XLM-R) | 512 tokens | no disponible | safetensors |
| Modelos de puntuación basados en BERT multilingüe | ~178M | multilingüe | 512 tokens | variable | safetensors |

Frente a XLM-RoBERTa, este modelo es aproximadamente 18 veces menor y obtiene mejor F1 de puntuación en la mayoría de lenguas cirílicas comparadas (bul, kaz, kir, mkd, rus, ukr), con resultados similares en srp y algo peor en mayúsculas en mkd. Su ventaja principal es el despliegue on-device y la cobertura de lenguas minoritarias que los modelos multilingües grandes suelen infrarepresentar.

## Limitaciones y advertencias

- Solo cubre lenguas de escritura cirílica; no debe usarse con otras escrituras (el modelo agregado tiene variantes por región).
- Los signos `;` y `:` se normalizan como comas, lo que puede no ser deseable en textos formales.
- Comillas, paréntesis y guiones no se restauran; se dejan tal cual.
- Rendimiento muy desigual entre lenguas: desde 87,9% de F1 en ruso hasta 9,1% en eslavo eclesiástico (chu) o 39,7% en buryat (bxr), por escasez de datos.
- Riesgo de inserción incorrecta de puntuación en textos ambiguos o sin contexto suficiente; la F1 media del 67% implica un margen de error considerable.
- No es un modelo generativo: no corrige contenido, solo añade puntuación y mayúsculas.
- El repositorio está marcado como movido; para versiones recientes de la librería debe usarse `olaverse/YellowMIST-Punct-1.0` (carpeta `CY/`).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia del corpus de entrenamiento para usos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-CY
- Modelo agregado (destino): https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta CY del modelo agregado: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/CY
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-CY
- Modelo de comparación XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
