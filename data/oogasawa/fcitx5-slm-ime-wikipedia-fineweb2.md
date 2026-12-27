# oogasawa/fcitx5-slm-ime-wikipedia-fineweb2

## Resumen

`fcitx5-slm-ime-wikipedia-fineweb2` es la variante "extended" de un pequeño modelo de lenguaje a nivel de carácter desarrollado por el usuario oogasawa para el método de entrada (IME) japonés `fcitx5-slm-ime`. Su tarea es la conversión kana-kanji: recibe la lectura en hiragana que el usuario está tecleando junto con el contexto previo al cursor y devuelve el texto en kanji-kana segmentado en unidades frasales (bunsetsu) mediante el separador `|`. Es un Transformer encoder-decoder de 72,6 millones de parámetros (sin contar la tabla fija de codificaciones posicionales), con vocabulario de 18.497 caracteres y una ventana de entrada de 192 caracteres, diseñado para ejecutarse íntegramente en CPU.

El modelo se entrenó sobre 90.309.096 pares de lectura y texto kanji-kana extraídos de la Wikipedia japonesa (volcado del 1 de julio de 2026) y de ocho muestras de la parte japonesa de FineWeb-2. La relevancia actual reside en que demuestra que un modelo de ~73 M de parámetros, entrenado con supervisión generada por un LLM grande (Qwen3.8) y verificada contra diccionarios léxicos, puede superar a un modelo estándar más pequeño en una tarea de procesamiento de lenguaje natural real y de baja latencia, sin necesidad de GPU en inferencia.

Se distribuye en dos formatos según la versión del motor: `model.pt` (TorchScript) para fcitx5-slm-ime 1.5 y `model.safetensors` (float32) para 2.5, acompañados de `tokenizer.json`. La licencia es CC BY-SA 4.0, lo que impone obligaciones de atribución y compartición bajo la misma licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder a nivel de carácter |
| Parámetros totales | 72.568.385 (según model card); 72.668.737 según metadatos del Hub (la diferencia corresponde a la tabla fija `pos_enc.pe`, no contabilizada en la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 caracteres de entrada; el contexto previo al cursor se limita a los últimos 100 caracteres |
| Tipos de cuantización | no disponible (pesos en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | japonés (`ja`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `model.pt` (TorchScript) y `model.safetensors` (float32 little-endian), más `tokenizer.json` |
| Vocabulario | 18.497 caracteres |
| Dimensión del modelo (`d_model`) | 512 |
| Cabezas de atención | 8 |
| Capas | 6 encoder + 6 decoder |
| Dimensión feed-forward (`d_ff`) | 2048 |
| Dropout | 0,1 |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un Transformer encoder-decoder clásico a nivel de carácter con `d_model` 512, 8 cabezas de atención, 6 capas en el encoder y 6 en el decoder, y `d_ff` 2048. La entrada combina los últimos 100 caracteres anteriores al cursor, un separador `\x1f` que el tokenizador convierte en el token `[SEP]`, la lectura en hiragana a convertir y el token de fin de secuencia. Opcionalmente, las palabras del diccionario de usuario se anteponen como pares `reading=word` separados por espacios y cerrados por el mismo separador. La decodificación es voraz (greedy), sin búsqueda en haz.

El entrenamiento empleó 90.309.096 filas generadas a partir de la Wikipedia japonesa (volcado del 1 de julio de 2026) y ocho muestras de FineWeb-2 en japonés. Cada fila es un fragmento de oración que empieza y termina en fronteras de bunsetsu, con el texto previo como contexto. Las lecturas y las fronteras de bunsetsu fueron generadas por un LLM grande (Qwen3.8, en la variante cuantizada NVFP4, bajo Qwen Community License 1.0) y verificadas contra KANJIDIC2, JMdict y Sudachi; no fueron anotadas manualmente. Se añadieron hasta 4 pistas por fila en forma `reading=word`. El entrenamiento duró 8 épocas con lotes de 1.024 filas, optimizador AdamW con tasa de aprendizaje one-cycle hasta 0,001, y se ejecutó sobre cuatro GPU B200. Los pesos publicados corresponden a la época con menor pérdida en validación.

## Capacidades

- Conversión kana-kanji a nivel de carácter: transforma hiragana en texto kanji-kana.
- Segmentación en unidades frasales (bunsetsu) mediante el separador `|` en la salida.
- Uso de contexto previo al cursor: hasta 100 caracteres de texto anterior para desambiguar la conversión.
- Soporte de diccionario de usuario mediante pistas `reading=word` antepuestas a la entrada (hasta 4 pistas por fila en entrenamiento).
- Inferencia en CPU sin GPU, con decodificación voraz.
- Ejecución en dos entornos: servidor de conversión en Java con PyTorch (versión 1.5) y motor C++ integrado (versión 2.5).
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente.

## Casos de uso

- Integración en el IME `fcitx5-slm-ime` en escritorios Linux: el modelo sustituye o complementa la conversión kana-kanji estándar del método de entrada, aprovechando el contexto previo al cursor para desambiguar lecturas homófonas en japonés.
- Conversión con diccionario de usuario: al anteponer pares `reading=word` como pistas, el modelo respeta terminología propia del usuario (nombres, jerga técnica, marcas) en la conversión, algo útil en entornos profesionales.
- Segmentación en bunsetsu para postprocesado lingüístico: la salida con separadores `|` permite dividir el texto convertido en unidades frasales, aprovechable en anotación, análisis morfosintáctico o alineación de corpus.
- Despliegue en equipos sin GPU: al ejecutarse en CPU con ~73 M de parámetros, es adecuado para portátiles, estaciones de trabajo modestas o entornos de escritorio donde no se quiere reservar VRAM.
- Evaluación de técnicas de destilación y supervisión sintética: el modelo sirve como caso de estudio de entrenamiento con datos generados por un LLM grande y verificados contra diccionarios (KANJIDIC2, JMdict, Sudachi).
- Investigación en IME de bajo coste: permite comparar el modelo "standard" (incluido con el programa) frente al "extended" en condiciones controladas con los mismos conjuntos de prueba (36.116 oraciones de Wikipedia y 41.787 de FineWeb-2).

## Benchmarks y rendimiento

Precisión medida como porcentaje de oraciones convertidas sin ningún error (exact match) con decodificación voraz, sobre 36.116 oraciones de prueba de la Wikipedia japonesa y 41.787 de la parte japonesa de FineWeb-2. La puntuación estricta cuenta cada carácter distinto como error; la laxa acepta formas alternativas de escribir las mismas palabras (okurigana, kana o kanji, ancho de carácter, numerales y símbolos).

| Modelo | Pistas | Wikipedia, estricta | Wikipedia, laxa | FineWeb-2, estricta | FineWeb-2, laxa |
|---|---|---|---|---|---|
| standard | ninguna | 80,6 % | 86,2 % | 70,3 % | 84,7 % |
| extended | ninguna | 84,1 % | 89,8 % | 81,2 % | 93,2 % |
| extended | sí | 84,6 % | 90,3 % | 81,3 % | 93,2 % |

La tabla de pistas empleada fue el diccionario que generó las pistas de entrenamiento (`hard_words2b_jmed.tsv`), con un máximo de 4 pistas por conversión. Las oraciones de los conjuntos de prueba no están incluidas en las filas de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no aplica en el uso previsto; el modelo está diseñado para ejecutarse en CPU. Con 72,6 M de parámetros en float32, el peso ronda los 290 MB, más la tabla de codificaciones posicionales, lo que explica el tamaño de repositorio de 0,6 GB.
- GPU recomendadas: no disponible; la model card no documenta requisitos de GPU para inferencia. El entrenamiento se realizó en cuatro GPU B200.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos ~0,5 GB de memoria libre podría alojar los pesos en float32, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: TorchScript (`model.pt`) con PyTorch para la versión 1.5 del motor; `model.safetensors` para la versión 2.5 en C++. Paquetes `.deb` y `.rpm` disponibles en el repositorio `fcitx5-slm-ime-extended-model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Wikipedia, estricta | FineWeb-2, estricta | Licencia |
|---|---|---|---|---|---|
| extended (este modelo) | 72.568.385 | 192 caracteres | 84,1 % | 81,2 % | CC BY-SA 4.0 |
| standard (incluido en fcitx5-slm-ime) | no disponible | no disponible | 80,6 % | 70,3 % | no disponible en la información proporcionada |

No se dispone de datos de otros modelos comparables de conversión kana-kanji en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en conversión kana-kanji en japonés; no es un modelo de propósito general y no debe emplearse para generación de texto libre, código o razonamiento.
- La ventana de entrada es de 192 caracteres y el contexto previo al cursor se limita a 100 caracteres; lecturas que dependan de contexto más lejano no se resolverán correctamente.
- La decodificación es voraz, sin búsqueda en haz ni muestreo; no hay mecanismo de exploración de alternativas.
- Los datos de entrenamiento fueron generados por un LLM grande (Qwen3.8) y verificados contra diccionarios, no anotados manualmente; pueden heredarse sesgos o errores sistemáticos del generador que la verificación léxica no detecte.
- La licencia CC BY-SA 4.0 exige atribución y compartir las obras derivadas bajo la misma licencia; el uso comercial es posible pero con esas obligaciones. Además, los pesos derivan de texto de Wikipedia (CC BY-SA 4.0) y de FineWeb-2, cuyas condiciones deben respetarse.
- El modelo se distribuye como parte de un ecosistema concreto (`fcitx5-slm-ime`); su uso fuera de ese motor requiere implementar el preprocesado (separador `\x1f`, formato `reading=word`, token de fin de secuencia) y el postprocesado de bunsetsu.
- No se documentan cuantizaciones ni formatos ligeros; los pesos están en float32.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/oogasawa/fcitx5-slm-ime-wikipedia-fineweb2
- Programa principal: https://github.com/oogasawa/fcitx5-slm-ime
- Paquetes del modelo extended: https://github.com/oogasawa/fcitx5-slm-ime-extended-model
- Paquete deb TorchScript (1.5): https://github.com/oogasawa/fcitx5-slm-ime-extended-model/releases/download/v1/fcitx5-slm-ime-model-extended-torchscript_1-1_all.deb
- Paquete deb safetensors (2.5): https://github.com/oogasawa/fcitx5-slm-ime-extended-model/releases/download/v1/fcitx5-slm-ime-model-extended_1-1_all.deb
- Paquete rpm safetensors (2.5): https://github.com/oogasawa/fcitx5-slm-ime-extended-model/releases/download/v1/fcitx5-slm-ime-model-extended-1-1.fc44.noarch.rpm
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Wikipedia japonesa: https://ja.wikipedia.org/
