# oogasawa/fcitx5-slm-ime-wikipedia-fineweb2

## Resumen

El modelo `oogasawa/fcitx5-slm-ime-wikipedia-fineweb2` es un pequeño Transformer encoder-decoder a nivel de carácter desarrollado por el autor independiente oogasawa como parte del proyecto de método de entrada (IME) japonés `fcitx5-slm-ime`. Su tarea es la conversión de kana a kanji (kana-kanji conversion): recibe la lectura en hiragana junto con el contexto anterior al cursor y produce el texto en kanji-kana segmentado en unidades frasales (bunsetsu) delimitadas por el carácter `|`.

Se trata de la variante "extended" no oficial del proyecto, entrenada sobre la Wikipedia japonesa y el subconjunto japonés de FineWeb-2, e incluye un vocabulario de 18.497 caracteres y 72.568.385 parámetros entrenados (el Hub reporta 72.668.737 pesos totales). Se distribuye en dos formatos según la versión del IME: TorchScript (`model.pt`) para la versión 1.5 y safetensors (`model.safetensors`) para la versión 2.5. Es relevante porque demuestra que un modelo de 72M de parámetros, ejecutable en CPU, consigue tasas de acierto (exact match) del 84,1 % estricto y 89,8 % laxo en Wikipedia japonesa y del 81,2 % estricto y 93,2 % laxo en FineWeb-2, cifras superiores a la variante estándar entrenada solo con Wikipedia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder a nivel de carácter |
| Parametros totales | 72.568.385 (pesos entrenados; el Hub reporta 72.668.737 incluyendo `pos_enc.pe` no contabilizado en el recuento del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 100 caracteres de contexto anterior al cursor + lectura a convertir + `[SEP]`; entrada máxima de 192 caracteres |
| Tipos de cuantizacion | no disponible (pesos en float32 little-endian) |
| Idiomas soportados | japonés (`ja`) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`, para 2.5) y TorchScript (`model.pt`, para 1.5); tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un Transformer encoder-decoder pequeño con `d_model` 512, 8 cabezas de atención, 6 capas en el encoder, 6 capas en el decoder, `d_ff` 2048 y una longitud máxima de entrada de 192 caracteres. La entrada consiste en los últimos 100 caracteres anteriores al cursor, un separador `\x1f` que el tokenizador convierte en `[SEP]`, la lectura en hiragana a convertir y el token de fin de secuencia; la salida es el texto kanji-kana con `|` entre unidades frasales. La decodificación es voraz (greedy).

Los datos de entrenamiento son pares de lectura y texto kanji-kana extraídos de fragmentos de frase delimitados por fronteras de bunsetsu, con el texto previo como contexto. Las lecturas y las fronteras frasales fueron generadas por un modelo grande (en esta variante, `Qwen/Qwen3.8-Flash-Next`, ejecutado en cuantización NVFP4 `Inferact/Qwen3.8-Flash-Next-NVFP4`, bajo licencia Qwen Community License 1.0) y verificadas contra KANJIDIC2, JMdict y Sudachi; no se anotaron a mano. Parte de las filas de entrenamiento incluyen "pistas" (hints) consistentes en una palabra de diccionario con formato `lectura=palabra` antepuesta a la lectura, que el modelo aprende a copiar; el diccionario de pistas empleado fue `hard_words2b_jmed.tsv`, con un máximo de 4 pistas por conversión.

## Capacidades

- Conversión kana-kanji a nivel de carácter para japonés, con segmentación en unidades frasales (`bunsetsu`) mediante el delimitador `|`.
- Uso del contexto previo al cursor (hasta 100 caracteres) para desambiguar lecturas homófonas.
- Gestiona pistas léxicas opcionales (`lectura=palabra`) que el modelo reproduce en la salida.
- Inferencia en CPU; pensado para integrarse en el servidor de conversión del motor fcitx5-slm-ime.
- No soporta tool calling, razonamiento multi-paso, visión, audio ni otras modalidades; su especialización es exclusivamente la conversión de kana a kanji.

## Casos de uso

- Integración en IME japonés sobre Linux: el modelo se instala en `/usr/share/slm-ime/model/` y da servicio al motor fcitx5-slm-ime, permitiendo conversiones de kana a kanji con segmentación frasal directamente en el escritorio.
- Equipos sin GPU: al ejecutarse en CPU, permite escribir japonés en entornos de bajos recursos (netbooks, contenedores, servidores sin acelerador) con las tasas de acierto descritas (84,1 % exacto en Wikipedia).
- Diccionarios personalizados: las pistas `lectura=palabra` permiten forzar la conversión de nombres propios, topónimos o terminología técnica que el diccionario general no cubre.
- Aplicaciones de corrección tipográfica japonesa: la segmentación en bunsetsu puede usarse como paso previo a análisis lingüístico o para segmentar texto de entrada en un editor.
- Investigación sobre modelos de lenguaje pequeños: el modelo sirve como referencia reproducible (`train_from_scratch.sh` en el repositorio) para estudiar el efecto de los datos pretrain (Wikipedia frente a Wikipedia + FineWeb-2) en una tarea específica de 72M parámetros.
- Despliegue embebido vía TorchScript: la versión 1.5 exporta el grafo completo en `model.pt`, lo que facilita su carga en entornos Java/PyTorch sin dependencia del repositorio fuente.

## Benchmarks y rendimiento

Exact match con decodificación voraz sobre frases de test (36.116 de Wikipedia japonesa y 41.787 de FineWeb-2 japonés); la puntuación estricta cuenta cada carácter distinto como error y la laxa acepta escrituras alternativas (okurigana, kana o kanji, ancho de carácter, numerales y símbolos).

| Modelo | Pistas | Wikipedia, estricta | Wikipedia, laxa | FineWeb-2, estricta | FineWeb-2, laxa |
|---|---|---|---|---|---|
| standard | ninguna | 80,6 % | 86,2 % | 70,3 % | 84,7 % |
| standard | sí (1) | 81,9 % | 87,6 % | 71,3 % | 86,0 % |
| extended | ninguna | 84,1 % | 89,8 % | 81,2 % | 93,2 % |
| extended | sí (2) | 84,7 % | 90,4 % | 81,5 % | 93,5 % |

La fila (1) empleó un diccionario de pistas restringido a las palabras presentes en los textos correctos de las frases de test (11.771 palabras), por lo que sus cifras son favorables respecto a un uso real; la fila (2) empleó el diccionario completo `hard_words2b_jmed.tsv` con hasta 4 pistas por conversión. Las dos filas con pistas se midieron en condiciones distintas y no son comparables entre sí.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 72,5M de parámetros en float32 el peso bruto ronda los 290 MB, y la ejecución es en CPU, por lo que no requiere memoria de GPU.
- GPU recomendadas: no se especifican; el modelo está diseñado exclusivamente para CPU. Puede ejecutarse en cualquier GPU (A100, H100, RTX 4090, RTX 3060) solo si se traslada manualmente, sin datos de rendimiento publicados en GPU.
- Cabe en GPU de consumo o en cualquier CPU, según el propio modelo card.
- Opciones de despliegue: como paquete de fcitx5-slm-ime (versiones 1.5 con PyTorch/TorchScript y 2.5 con C++/safetensors); compatible con llama.cpp, vLLM, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible en esta información; los tiempos de la sección "Speed" del repositorio se midieron con la versión 2.0.0 del modelo y no son aplicables a esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Exact match Wikipedia (estricta) | Licencia |
|---|---|---|---|---|---|
| fcitx5-slm-ime standard (oogasawa) | 62.516.405 | 11.957 | 100 chars de contexto, 192 chars de entrada | 80,6 % sin pistas | no disponible en la información de esta ficha |
| fcitx5-slm-ime extended (este modelo) | 72.568.385 | 18.497 | 100 chars de contexto, 192 chars de entrada | 84,1 % sin pistas / 84,7 % con pistas | cc-by-sa-4.0 |
| Alternativas de modelos IME kana-kanji ligeros | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado es la variante estándar del mismo proyecto, entrenada solo con Wikipedia; la variante extended mejora en 3,5 puntos la tasa estricta en Wikipedia y en 10,9 puntos en FineWeb-2.

## Limitaciones y advertencias

- Modelo altamente especializado: solo realiza conversión kana-kanji; no sirve para generación de texto general, código ni matemáticas.
- Depende de pistas y de un diccionario de vocabulario japonés fijado en entrenamiento; palabras fuera del vocabulario de 18.497 caracteres o del corpus pueden convertirse incorrectamente.
- Riesgo de alucinación en la conversión cuando hay ambigüedad: el modelo elige la salida más probable y puede generar kanji erróneos para lecturas homófonas fuera de distribución.
- Las lecturas y segmentaciones de entrenamiento fueron generadas por un LLM (Qwen3.8-Flash-Next en esta variante), por lo que la calidad y los sesgos del corpus herdan del modelo generador; el autor advierte de que no se escribieron manualmente.
- El diccionario de pistas empleado en las mediciones con pistas de la variante estándar se construyó mirando los textos correctos de test, por lo que sus cifras son optimistas; no extrapolar a producción.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone atribución y share-alike en las obras derivadas; hay que verificar las implicaciones del share-alike al redistribuir pesos o versiones adaptadas.
- La variante extended se declara no oficial por el autor; los datos publicados de exact match con pistas (fila 2) y sin pistas no se midieron en las mismas condiciones y no son directamente comparables.
- No hay datos de latencia publicados para estas versiones; los tiempos del repositorio corresponden a la versión 2.0.0 del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oogasawa/fcitx5-slm-ime-wikipedia-fineweb2
- Modelo estándar: https://huggingface.co/oogasawa/fcitx5-slm-ime
- Repositorio del proyecto: https://github.com/oogasawa/fcitx5-slm-ime
- Releases del proyecto: https://github.com/oogasawa/fcitx5-slm-ime/releases
- Dataset de entrenamiento (pares generados por Gemma 4): https://huggingface.co/datasets/oogasawa/fcitx5-slm-ime-training-data
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
