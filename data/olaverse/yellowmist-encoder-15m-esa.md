# olaverse/YellowMIST-Encoder-15M-ESA

## Resumen

YellowMIST-Encoder-15M-ESA es un encoder de caracteres de tamaño muy reducido (15,0 millones de parámetros) desarrollado por olaverse, pensado como modelo base para fine-tuning en tareas de procesamiento de texto en dispositivo. Cubre 44 lenguas de África Central, Oriental y Meridional escritas en alfabeto latino, más el inglés, y emplea una arquitectura híbrida propietaria denominada "Dew", que combina capas bidireccionales de Gated DeltaNet con capas de atención clásica.

El modelo no genera texto: lee caracteres (puntos de código NFC) en lugar de tokens, por lo que no necesita tokenizador y tolera cualquier grafía o marca tonal de su script. Está diseñado para tareas como detección de code-switching, segmentación de palabras, autocorrección, restauración de tonos y diacríticos, puntuación, mayúsculas y NER ligero, siempre mediante fine-tuning sobre el encoder preentrenado con objetivo de caracteres enmascarados.

Su relevancia radica en el tamaño: 60 MB en fp32 y unos 15 MB en int8, lo que lo hace desplegable en dispositivos con recursos muy limitados y en escenarios de baja conectividad, además de cubrir lenguas africanas de bajos recursos que rara vez aparecen en modelos multilingües de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder: 6 capas con patrón GGAGGA (4 capas bidireccionales Gated DeltaNet + 2 capas de atención), bloque feed-forward SwiGLU denso en cada capa |
| Parámetros totales | 15.018.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; el autor indica que funciona sobre texto más largo |
| Tipos de cuantización | int8 mencionado (unos 15 MB), aunque el archivo no está exportado todavía; fp32 disponible (60 MB) |
| Idiomas soportados | 44 lenguas de África Central, Oriental y Meridional en script latino, más inglés (afr, crs, dik, dov, eng, gaz, her, kam, kik, kin, kua, kwn, lin, lua, lub, lug, luo, mas, mfe, naq, nbl, ndc, nde, ndo, nso, nya, nyn, plt, rcf, run, seh, sgc, sid, sna, som, sot, ssw, swh, teo, tsn, tso, ven, xho, zul) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); exportación a ONNX disponible a través de la librería yellowmist |

## Arquitectura y entrenamiento

La arquitectura Dew es un encoder híbrido de 6 capas con patrón GGAGGA: cuatro capas de Gated DeltaNet (memoria de tamaño fijo leída en ambas direcciones) y dos capas de atención, con tamaño oculto de 320 y un bloque SwiGLU denso por capa. El modelo procesa el texto de forma bidireccional, como BERT, y el primer token de cada texto es una etiqueta de idioma con el formato `<|lang:xxx_Xxxx|>`. El autor justifica esta disposición frente a un transformer encoder de igual tamaño: en un piloto de 3 semillas sobre datos de África Occidental, la arquitectura Dew superó al transformer en todas las pruebas por más que la dispersión entre semillas (caracteres enmascarados 65,89 ± 0,13 frente a 64,43 ± 0,19; restauración de marcas 82,89 ± 0,04 frente a 82,44 ± 0,02; F1 de puntuación 36,67 ± 0,35 frente a 34,33 ± 1,10; F1 de mayúsculas 59,07 ± 0,59 frente a 57,07 ± 1,44).

El preentrenamiento emplea un objetivo de caracteres enmascarados: se ocultan tramos de 3 caracteres en el 15 % de las posiciones y el modelo los rellena. Los datos proceden de texto web y de chat del corpus YellowMIST, cribado por licencia, con 4.760 millones de caracteres únicos en este grupo. El entrenamiento total fue de 8.000 millones de caracteres (122.070 pasos de 128 × 512); las lenguas pequeñas se repiten como máximo 4 veces y el inglés se limita a una cuarta parte del texto de entrenamiento.

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de carácter, sin tokenizador.
- Detección de code-switching y etiquetado de idioma por palabra.
- Segmentación de palabras y delimitación de fronteras léxicas.
- Restauración de marcas tonales y diacríticos (solo en lenguas que los usan).
- Restauración de puntuación y de mayúsculas.
- NER ligero y etiquetado de secuencias tras fine-tuning.
- Autocorrección y normalización ortográfica.
- Procesamiento bidireccional del contexto (no generación autoregresiva).
- Soporte de etiqueta de idioma como primer token para condicionar el procesamiento.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio.

## Casos de uso

- Puntuación y mayúsculas en producción: tras un fine-tune con `finetune_punct`, el encoder puede insertar puntuación y capitalización en transcripciones o chats sin puntuar; su tamaño de 15 MB permite ejecutarlo en el propio dispositivo.
- Restauración de tonos y diacríticos: útil para normalizar texto de lenguas como el ven, el nso o el rcf escritos sin marcas; el autor reporta hasta un 98,7 % de palabras correctas en nso y un 95,5 % de media en tres lenguas.
- Detección de code-switching: etiquetar qué palabras de una frase pertenecen a qué lengua en contextos multilingües africanos, gracias a la etiqueta de idioma y al entrenamiento sobre 44 lenguas.
- Segmentación de palabras para lenguas con escritura continua o límites ambiguos: el modelo puede aprender fronteras léxicas mediante fine-tuning y exportarse a ONNX para su integración en apps móviles.
- Autocorrección en teclados y editores móviles: con 15 MB en int8, cabe en el runtime de un teclado de smartphone y corrige errores ortográficos sin conexión.
- NER ligero para extracción de entidades en textos de chat o web: identificación de nombres, lugares y organizaciones en lenguas de bajos recursos donde los modelos grandes no rinden.
- Preprocesado en pipelines de NLP: normalización de texto (puntuación, mayúsculas, marcas) antes de alimentar modelos generativos mayores, reduciendo coste computacional.

## Benchmarks y rendimiento

Resultados sobre documentos retenidos (no vistos en entrenamiento). El modelo completo logra un 72,2 % de caracteres enmascarados rellenados correctamente; en pruebas cortas de fine-tuning, restauración de marcas del 95,5 % de palabras correctas (media de 3 lenguas), F1 de puntuación de 40,4 y F1 de mayúsculas de 63,9.

| Lengua | Caracteres enmascarados % | Restauración de marcas % | F1 puntuación | F1 mayúsculas | Caracteres únicos |
|---|---|---|---|---|---|
| afr_Latn | 73,6 | – | 43,5 | 78,4 | 378M |
| swh_Latn | 80,9 | – | 39,4 | 66,1 | 341M |
| som_Latn | 83,5 | – | 42,1 | 75,4 | 296M |
| plt_Latn | 80,5 | – | 25,5 | 70,6 | 279M |
| kin_Latn | 84,0 | – | 32,4 | 76,5 | 287M |
| xho_Latn | 78,8 | – | 42,2 | 68,1 | 297M |
| zul_Latn | 77,5 | – | 41,5 | 62,6 | 294M |
| nya_Latn | 79,3 | – | 35,2 | 73,8 | 295M |
| sna_Latn | 80,7 | – | 43,9 | 74,9 | 293M |
| sot_Latn | 80,0 | – | 41,9 | 73,0 | 292M |
| gaz_Latn | 77,1 | – | 51,7 | 81,4 | 202M |
| lug_Latn | 78,9 | – | 34,1 | 66,7 | 64M |
| run_Latn | 83,6 | – | 46,3 | 83,3 | 157M |
| crs_Latn | 71,4 | – | 38,4 | 68,1 | 5M |
| lin_Latn | 72,9 | – | 35,1 | 41,6 | 35M |
| tso_Latn | 74,4 | – | 49,1 | 74,7 | 13M |
| nde_Latn | 76,7 | – | 45,4 | 77,5 | 4M |
| mfe_Latn | 65,6 | – | 37,1 | 52,2 | 14M |
| tsn_Latn | 75,1 | – | 47,3 | 55,6 | 15M |
| rcf_Latn | 46,2 | 92,8 | 22,9 | 42,7 | 2M |
| ven_Latn | 71,4 | 94,9 | 56,6 | 46,3 | 3M |
| nso_Latn | 70,5 | 98,7 | 42,6 | 29,6 | 10M |
| dov_Latn | 58,6 | – | – | – | <1M |
| ssw_Latn | 72,2 | – | 59,1 | 52,0 | 4M |
| nbl_Latn | 71,3 | – | 53,7 | 50,6 | 2M |
| luo_Latn | 50,7 | – | 12,1 | 33,5 | 2M |
| nyn_Latn | 58,4 | – | – | – | <1M |
| dik_Latn | 53,1 | – | 39,4 | 55,7 | 1M |
| ndc_Latn | 57,0 | – | – | – | <1M |
| eng_Latn | 82,2 | – | 45,4 | 81,6 | 1.160M |

Comparación interna del autor (piloto de 3 semillas, 15M parámetros, mismos datos y pasos):

| Modelo | Caracteres enmascarados | Restauración de marcas | F1 puntuación | F1 mayúsculas |
|---|---|---|---|---|
| Dew hybrid (esta arquitectura) | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

No se han publicado resultados frente a otros modelos de la competencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 60 MB en fp32 y unos 15 MB en int8 (esta última exportación aún no está disponible).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU de gama baja. Cualquier GPU con más de 1 GB de memoria es suficiente.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.) y en dispositivos móviles o de borde.
- Opciones de despliegue: transformers, ONNX Runtime (exportación vía yellowmist), y la librería yellowmist para fine-tuning y despliegue.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, la latencia en CPU debería ser de milisegundos por secuencia de 512 caracteres.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-ESA | 15,0M | 512 caracteres | 44 lenguas africanas + inglés | Apache 2.0 | Encoder de caracteres, fill-mask |
| mBERT (bert-base-multilingual-cased) | 178M | 512 tokens | 104 idiomas | Apache 2.0 | Encoder de subpalabras, fill-mask |
| XLM-RoBERTa base | 278M | 512 tokens | 100 idiomas | MIT | Encoder de subpalabras, fill-mask |
| DistilBERT multilingüe | 135M | 512 tokens | 104 idiomas | Apache 2.0 | Encoder de subpalabras, fill-mask |

Frente a estos modelos, YellowMIST-Encoder-15M-ESA es entre 9 y 18 veces más pequeño, no usa tokenizador y cubre lenguas africanas de bajos recursos que en los modelos multilingües suelen tener representación marginal. No hay datos públicos de benchmarks comparativos directos en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo etiqueta o corrige texto existente.
- Es un modelo base: para tareas concretas requiere fine-tuning; sin él, su utilidad directa es limitada.
- El contexto de entrenamiento es de 512 caracteres; textos más largos pueden degradar el rendimiento.
- Varias lenguas tienen menos de 1 millón de caracteres de entrenamiento y sus métricas no son estables o no se han evaluado (her, kam, kwn, kua, sid, sgc, lua, teo, naq, ndc, seh, mas, lub, etc.).
- La restauración de marcas solo aplica a lenguas con diacríticos o tonos; no se evalúa en el resto.
- Riesgo de sesgo derivado del corpus YellowMIST (texto web y de chat), con posible infrarrepresentación de registros formales o variantes dialectales.
- Riesgo de alucinación limitado al no ser generativo, pero puede producir sustituciones incorrectas de caracteres en dominios alejados del entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la calidad de los datos subyacentes.
- El archivo int8 no está exportado todavía; el despliegue en dispositivos muy limitados requiere cuantización manual.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ESA
- Documentación de yellowmist: https://olaverse-labs.github.io/yellowmist/
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
