# oogasawa/fcitx5-slm-ime

## Resumen

fcitx5-slm-ime (modelo *standard*) es un modelo de lenguaje a nivel de carácter de tipo Transformer encoder-decoder, desarrollado por el usuario oogasawa, que resuelve la conversión de hiragana a texto kanji-kana con marcas de frontera de unidad fraseológica (bunsetsu) para un método de entrada japonés integrado en fcitx5. Con 62.516.405 parámetros de pesos entrenados (62.616.757 según los metadatos del Hub) y un vocabulario de 11.957 caracteres, está diseñado para ejecutarse en CPU dentro del propio motor de entrada, no como un asistente conversacional.

Su relevancia radica en que sustituye heurísticas y diccionarios clásicos de conversión kana-kanji por un modelo neuronal pequeño que lee hasta 100 caracteres previos al cursor y la lectura a convertir, y devuelve la salida segmentada en bunsetsu. Se publica en dos formatos: `model.pt` (TorchScript, usado por la versión 1.5 con un servidor de conversión en Java) y `model.safetensors` (usado por la versión 2.5, con inferencia en C++ dentro del motor).

El modelo se entrenó sobre una quinta parte de la Wikipedia japonesa (volcado de 2026-07-01), con decodificación voraz, licencia CC BY-SA 4.0 y únicamente japonés como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder a nivel de carácter |
| Parametros totales | 62.516.405 (pesos entrenados; los metadatos del Hub indican 62.616.757) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de hasta 192 caracteres en entrenamiento; inferencia con los 100 caracteres anteriores al cursor más la lectura |
| Tipos de cuantizacion | No disponible (pesos en float32) |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | TorchScript (`model.pt`) y safetensors (`model.safetensors`), más `tokenizer.json` |

## Arquitectura y entrenamiento

Transformer encoder-decoder de dimensiones reducidas: `d_model` 512, 8 cabezas de atención, 6 capas de encoder y 6 capas de decoder, `d_ff` 2048, dropout 0,1 y una codificación posicional fija (`pos_enc.pe`) que no se cuenta en el total de parámetros. El vocabulario es de 11.957 caracteres. La entrada está formada por los últimos 100 caracteres antes del cursor, un separador (`\x1f`, convertido en el token `[SEP]`), el hiragana a convertir y el token de fin de secuencia; opcionalmente, las palabras del diccionario de usuario (`lectura=palabra` separadas por espacio) se colocan al principio. La salida es el texto kanji-kana con `|` entre unidades fraseológicas, decodificado de forma voraz.

El entrenamiento empleó 4.776.020 filas procedentes de un quinto de la Wikipedia japonesa. Cada fila es un fragmento de una oración que empieza y termina en frontera de bunsetsu, acompañado del texto anterior como contexto. Las lecturas y las fronteras de bunsetsu se generaron con el modelo Gemma 4 (`google/gemma-4-26B-A4B-it`, Apache 2.0) y se validaron contra KANJIDIC2, JMdict y Sudachi; no se revisaron manualmente. Aproximadamente el 0,17 % de las filas no son oraciones de Wikipedia, sino respuestas del propio Gemma 4 (por ejemplo, mensajes indicando que la entrada está vacía), y no se eliminaron. En 784.829 filas se añadieron hasta 10 pistas de diccionario. Se entrenó durante 8 épocas con lotes de 1.024 filas, optimizador AdamW y un plan de tasa de aprendizaje one-cycle hasta 0,001, sobre una sola RTX 4080. Los pesos publicados corresponden a la última época, la de menor pérdida de validación.

## Capacidades

- Conversión de hiragana a texto kanji-kana con segmentación en unidades fraseológicas (bunsetsu) mediante `|`.
- Condicionamiento en el contexto previo al cursor (hasta 100 caracteres), lo que permite resolver ambigüedades en función del texto anterior.
- Uso de pistas de diccionario de usuario en el formato `lectura=palabra`, hasta 10 entradas por fila en los datos de entrenamiento.
- Inferencia en CPU, integrada directamente en el motor de entrada (C++ en la versión 2.5) o en un servidor de conversión Java (versión 1.5).
- Decodificación voraz determinista y formato de pesos exportable a TorchScript y safetensors.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes ni modo de etiquetas think.

## Casos de uso

- Sustitución de un método de entrada japonés convencional: el modelo convierte la lectura escrita por el usuario en kanji-kana dentro de fcitx5, ejecutándose en CPU sin GPU ni servicios en la nube.
- Escritura en escritorio Linux con privacidad estricta: al correr localmente y sin conexión, el texto que el usuario compone no se envía a terceros.
- Desambiguación contextual de homófonos: al recibir los 100 caracteres previos al cursor, puede elegir entre formas kanji distintas para la misma lectura según el contexto inmediato.
- Integración de diccionarios de usuario en flujos especializados: añadiendo pistas `lectura=palabra` se adapta la conversión a nombres propios, terminología técnica o jerga, sin reentrenar.
- Segmentación de bunsetsu con fines de posprocesado: la salida marcada con `|` permite a herramientas posteriores dividir la frase en unidades y, por ejemplo, recorrer la composición con la tecla de cursor.
- Evaluación de investigación sobre conversión kana-kanji: el par modelo/dataset público (`oogasawa/fcitx5-slm-ime-training-data`) sirve como referencia reproducible para medir el efecto de pistas de diccionario o de distintos decodificadores.
- Despliegue en equipos de recursos limitados: con 62,5 millones de parámetros en float32 y vocabulario de 11.957 caracteres, la inferencia cabe en CPU y no compite por VRAM con otras cargas.

## Benchmarks y rendimiento

Resultados publicados en la model card: exact match (oraciones convertidas sin ningún error) con decodificación voraz, sobre 36.116 oraciones de prueba de la Wikipedia japonesa y 41.787 de la parte japonesa de FineWeb-2. El modelo recibe la lectura y el texto previo al cursor. La puntuación estricta cuenta cualquier carácter distinto como error; la laxa acepta otras formas de escribir las mismas palabras (okurigana, kana o kanji, ancho de carácter, numerales y símbolos).

| Modelo | Pistas | Wikipedia, estricta | Wikipedia, laxa | FineWeb-2, estricta | FineWeb-2, laxa |
|---|---|---|---|---|---|
| standard | sin pistas | 80,6 % | 86,2 % | 70,3 % | 84,7 % |
| standard | con pistas | 81,9 % | 87,7 % | 71,3 % | 86,0 % |

La tabla de pistas contenía solo las palabras del diccionario de pistas presentes en los textos correctos de las oraciones de prueba (11.771 palabras), lo que imita a un usuario que hubiera registrado sus propios términos; como esas palabras se eligieron mirando los textos correctos, las cifras son favorables. No se publican resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; la model card indica explícitamente que el modelo se ejecuta en CPU.
- Pesos en float32 de 62,5 millones de parámetros: aproximadamente 250 MB de pesos, dentro de un repositorio de 3,7 GB que incluye el resto de artefactos y formatos.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una única RTX 4080, pero la inferencia está pensada para CPU.
- Cabe en cualquier equipo de escritorio con fcitx5, sin necesitar GPU de consumo.
- Opciones de despliegue: paquetes deb y rpm publicados en GitHub Releases; inferencia C++ en el motor (versión 2.5) o servidor de conversión Java con PyTorch/TorchScript (versión 1.5). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card remite a la sección "Speed" del README en GitHub; los números concretos no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fcitx5-slm-ime (standard) | 62.516.405 | 100 caracteres previos + lectura, máximo 192 en entrenamiento | Japonés | CC BY-SA 4.0 | Hugging Face y paquetes deb/rpm en GitHub Releases |
| Gemma 4 (`google/gemma-4-26B-A4B-it`) | No disponible (se usó para generar datos) | No disponible | No disponible | Apache 2.0 | No disponible |
| Otros modelos de conversión kana-kanji | No disponible | No disponible | No disponible | No disponible | No disponible |

Los dos primeros no son comparables en tarea ni en tamaño: Gemma 4 se cita únicamente como generador de los pares de entrenamiento. Los metadatos mencionan un modelo *extended* (Wikipedia japonesa más FineWeb-2) con repositorio propio en GitHub, pero sus especificaciones no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con japonés y sobre una quinta parte de la Wikipedia japonesa; el dominio de FineWeb-2 refleja un rendimiento menor (70,3 % estricto frente a 80,6 % en Wikipedia).
- Los datos de entrenamiento se generaron automáticamente con Gemma 4 y se validaron con diccionarios, sin revisión manual; un 0,17 % de las filas son respuestas del propio Gemma 4 que se dejaron en el conjunto.
- Las cifras "con pistas" son optimistas: las palabras de la tabla de pistas se seleccionaron observando los textos correctos de prueba.
- La licencia CC BY-SA 4.0 impone condiciones de compartición y atribución; la model card corta la sección de licencia en "Creative Commons A…", por lo que conviene consultar el texto completo de la licencia antes de un uso comercial.
- La puntuación publicada es exact match con decodificación voraz; no hay evidencia de robustez ante entradas fuera de distribución distintas de las filas anómalas mencionadas.
- Verificar los paquetes deb/rpm provistos por el autor antes de instalarlos en producción; la model card no incluye detalles de integración ni de seguridad.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; el ecosistema de usuarios es reducido y los reportes de errores dependerán del mantenimiento del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oogasawa/fcitx5-slm-ime
- Repositorio del programa: https://github.com/oogasawa/fcitx5-slm-ime
- Revisión con los modelos anteriores: https://huggingface.co/oogasawa/fcitx5-slm-ime/tree/a13a00785838fccd6b87b241c9010b98e488609e
- Paquete deb para 1.5: https://github.com/oogasawa/fcitx5-slm-ime/releases/download/v1.5.0/fcitx5-slm-ime-model-torchscript_1-1_all.deb
- Paquete deb para 2.5: https://github.com/oogasawa/fcitx5-slm-ime/releases/download/v2.5.0/fcitx5-slm-ime-model_1-1_all.deb
- Paquete rpm para 2.5: https://github.com/oogasawa/fcitx5-slm-ime/releases/download/v2.5.0/fcitx5-slm-ime-model-1-1.fc44.noarch.rpm
- Modelo extended (repo del programa): https://github.com/oogasawa/fcitx5-slm-ime-extended-model
- Dataset de entrenamiento: https://huggingface.co/datasets/oogasawa/fcitx5-slm-ime-training-data
