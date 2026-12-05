# olaverse/YellowMIST-Punct-1.0-ESA

## Resumen

YellowMIST-Punct-1.0-ESA es un modelo de restauración de puntuación y uso de mayúsculas (punctuation restoration y truecasing) desarrollado por olaverse. Resuelve un problema muy concreto: tomar texto que carece de puntuación y mayúsculas —típico de salidas de reconocimiento automático del habla, mensajes rápidos de chat o transcripciones— y devolverle los signos y capitalizaciones correctos. Este checkpoint concreto cubre África Central, Oriental y Austral en escritura latina, con 30 idiomas evaluados.

Técnicamente es un encoder de caracteres de tan solo 15 millones de parámetros (15.021.015 exactos según los pesos en safetensors), construido sobre el modelo base olaverse/YellowMIST-Encoder-15M-ESA y afinado con dos cabezas de clasificación: una que predice el signo de puntuación tras cada carácter (ninguno, punto, coma, interrogación, exclamación) y otra que determina si el carácter va en mayúscula. Al operar a nivel de carácter prescinde del tokenizador, lo que lo hace robusto ante ortografías irregulares o marcas diacríticas ausentes.

Su relevancia actual radica en la eficiencia: con un tamaño ínfimo supera en las métricas publicadas a un XLM-RoBERTa aproximadamente 18 veces mayor en las lenguas que ambos cubren, y está pensado para ejecutarse en dispositivo (CPU, ONNX Runtime) sin depender de infraestructura de GPU. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificación de tokens |
| Parametros totales | 15.021.015 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 caracteres por fragmento (inferencia práctica hasta 255 caracteres) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en precisión completa |
| Idiomas soportados | 30 idiomas (afr, crs, dik, dov, eng, gaz, her, kam, kik, kin, kua, kwn, lin, lua, lub, lug, luo, mas, mfe, naq, nbl, ndc, nde, ndo, nso, nya, nyn, plt, rcf, run, seh, sgc, sid, sna, som, sot, ssw, swh, teo, tsn, tso, ven, xho, zul) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de 15 millones de parámetros con dos cabezas lineales superpuestas: una de clasificación de puntuación con cinco clases (ninguno, punto, coma, interrogación, exclamación) y otra binaria de capitalización. Cada carácter se mapea a un identificador mediante un vocabulario propio (vocab.json), y se antepone un token especial de idioma con el formato de etiqueta lang. Al trabajar sobre caracteres en lugar de subpalabras, evita los fallos de tokenización ante grafías no estándar y marcas tonales ausentes.

El entrenamiento consistió en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraídos del corpus YellowMIST, con aproximadamente 20 millones de caracteres por idioma. La entrada se prepara eliminando la puntuación y pasando el texto a minúsculas, de modo que el modelo aprende a reconstruir ambas señales. Los idiomas se muestrean en proporción al tamaño de su corpus elevado a la potencia 0,3, lo que equilibra la representación de lenguas con pocos datos. Como detalle de diseño, los caracteres `;` y `:` se aprenden como comas (salvo el signo de interrogación griego), y las comillas, paréntesis y guiones se dejan intactos.

## Capacidades

- Restauración de puntuación: inserta punto, coma, interrogación y exclamación tras cada carácter según el contexto.
- Truecasing: decide qué caracteres deben ir en mayúscula, cuando la escritura del idioma lo permite.
- Soporte de signos propios de cada escritura: danda (।) para hindi, ። y ፣ para amharés, ، y ؟ para escrituras arábigas, entre otros, mediante el fichero punct.json.
- Procesamiento a nivel de carácter, robusto ante ortografías irregulares y diacríticos ausentes.
- Multilingüe: 30 idiomas de África Central, Oriental y Austral en escritura latina.
- Ejecución en dispositivo mediante ONNX Runtime sobre CPU, sin necesidad de GPU.
- Integración con la librería yellowmist (Python, JavaScript y CLI).
- No soporta tool calling, agentes ni razonamiento multi-paso; es una tarea de etiquetado de tokens pura.

## Casos de uso

- Post-procesado de transcripciones ASR: tras un motor de reconocimiento de voz que devuelve texto en minúsculas y sin signos, el modelo restaura puntuación y mayúsculas antes de mostrar el resultado al usuario, mejorando la legibilidad sin coste de GPU.
- Normalización de mensajes de chat: en aplicaciones de mensajería donde los usuarios escriben sin puntuar, el modelo puede ofrecer una versión "limpia" del texto para resúmenes o búsquedas, ejecutándose en el propio dispositivo.
- Preparación de corpus para entrenamiento: textos crudos de fuentes web o subtítulos sin puntuar pueden normalizarse para alimentar pipelines de NLP posteriores, con la ventaja de cubrir lenguas africanas poco representadas.
- Subtitulado automático: los subtítulos generados por ASR carecen de puntuación; este modelo los dota de puntos y comas para cumplir estándares de accesibilidad.
- Digitalización de documentos históricos o informales: textos transcritos sin mayúsculas ni signos pueden restaurarse para su publicación o archivo.
- Aplicaciones de accesibilidad: lectores de pantalla y sistemas de texto a voz se benefician de una puntuación correcta para una prosodia adecuada; el modelo cabe en CPU y no añade latencia perceptible.
- Procesamiento en el borde (edge computing): al ser un modelo de 15M de parámetros y formato ONNX int8, puede desplegarse en dispositivos móviles o embebidos para normalizar texto localmente sin conexión.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST, con entrada en minúsculas y sin puntuación. La F1 de puntuación solo cuenta un acierto si el signo es el correcto en la posición correcta.

| Metrica | Valor |
|---|---|
| F1 medio de puntuación | 54,2 % |
| F1 medio de mayúsculas | 71,0 % |

Comparativa con 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase (XLM-RoBERTa, ~18 veces mayor) en los idiomas que ambos cubren:

| Idioma | Puntuación (este modelo) | Puntuación (XLM-R) | Mayúsculas (este modelo) | Mayúsculas (XLM-R) |
|---|---|---|---|---|
| afr_Latn | 76,5 % | 65,4 % | 90,9 % | 85,3 % |
| eng_Latn | 74,9 % | 48,2 % | 91,4 % | 74,8 % |
| kin_Latn | 60,5 % | 44,0 % | 88,4 % | 78,8 % |
| som_Latn | 70,4 % | 53,9 % | 81,5 % | 79,0 % |
| swh_Latn | 61,5 % | 55,3 % | 81,8 % | 75,6 % |

Resultados por idioma destacados del conjunto completo: afr_Latn 76,7 % de puntuación y 91,9 % de mayúsculas; eng_Latn 72,3 % y 91,7 %; nya_Latn 48,4 % y 84,3 %; luo_Latn 26,8 % y 48,2 %; rcf_Latn 20,5 % y 43,1 %. Los idiomas con menos datos de test (nyn_Latn, ndc_Latn) muestran métricas menos estables.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX int8 ocupa del orden de decenas de megabytes y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de usar GPU, una RTX 4090 o A100 estarían sobredimensionadas para esta carga.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles y embebidos.
- Opciones de despliegue: ONNX Runtime (recomendado, con model.int8.onnx), librería yellowmist (Python/JavaScript/CLI), PyTorch para los pesos safetensors.
- Latencia y throughput: no se publican cifras concretas; al procesar fragmentos de hasta 256 caracteres en CPU con un modelo de 15M de parámetros, la latencia esperada es de pocos milisegundos por fragmento en hardware convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-ESA | 15 M | 256 caracteres | 30 (África Central, Oriental y Austral) | Apache 2.0 | Carácter a carácter, on-device |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278 M (XLM-R base) | 512 tokens | Multilingüe amplio | No disponible en la información | Subpalabras, requiere GPU o CPU potente |
| Modelos de restauración de puntuación basados en BERT multilingüe | Variable (100-300 M típico) | 512 tokens | Multilingüe | Variable | Subpalabras |

El modelo de olaverse supera al XLM-RoBERTa en las cinco lenguas comparadas publicadas, pese a ser aproximadamente 18 veces menor, y añade la ventaja de ejecución en dispositivo. Su limitación es la cobertura geográfica acotada y la ventana de 256 caracteres, inferior a los 512 tokens de las alternativas basadas en subpalabras.

## Limitaciones y advertencias

- Ventana de contexto corta: 256 caracteres por fragmento; textos largos deben dividirse, lo que puede perder coherencia entre fragmentos.
- Cobertura lingüística limitada a 30 idiomas de África Central, Oriental y Austral en escritura latina; no cubre otras regiones ni escrituras no latinas en este checkpoint.
- Rendimiento desigual: idiomas con pocos datos (luo_Latn, rcf_Latn, nyn_Latn) presentan F1 de puntuación por debajo del 31 %, lo que desaconseja su uso en producción para esas lenguas sin validación previa.
- Los signos `;` y `:` se tratan como comas, lo que puede ser inaceptable en contextos que requieran puntuación fina.
- Riesgo de alucinación de puntuación: al ser un clasificador, puede insertar signos donde no corresponden, especialmente en textos ambiguos o con estructura atípica.
- Sesgos derivados del corpus YellowMIST: la distribución de entrenamiento pondera los idiomas por volumen de texto elevado a 0,3, lo que puede infrarepresentar lenguas con corpus pequeños.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia del corpus de entrenamiento para cumplir con posibles restricciones de datos subyacentes.
- No es un modelo generativo: no produce texto nuevo, solo etiqueta caracteres; no sirve para tareas de razonamiento, código o diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-ESA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ESA
- Modelo de comparación XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Librería yellowmist (Python): pip install yellowmist
- Librería yellowmist (JavaScript): npm install yellowmist
