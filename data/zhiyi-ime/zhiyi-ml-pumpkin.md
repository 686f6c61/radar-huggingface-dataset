# zhiyi-ime/zhiyi-ml-pumpkin

## Resumen

Zhiyi ml-pumpkin (concretamente la version pumpkin-E92M, tambien denominada ml-pumpkin-1222) es un modelo multilingue para metodos de entrada (IME, *input method editor*) desarrollado por zhiyi-ime, el proyecto detras de Zhiyi IME. Su proposito es resolver tres tareas propias de un motor de teclado predictivo: seleccion de palabra candidata (*word choice*), composicion de frases largas a partir de silabas tecleadas (pinyin, zhuyin, jyutping, cangjie, etc.) y prediccion de la siguiente palabra o signo de puntuacion. A diferencia de los grandes modelos de lenguaje generalistas, esta disenado para ejecutarse localmente en un teclado con latencia de milisegundos.

El modelo parte de jhu-clsp/mmBERT-small como base: 16 capas tipo ModernBERT de anchura 384 con el tokenizador de mmBERT-small (100 000 tokens retenidos), ventana de contexto de 256 tokens y un decodificador de 8 capas que combina 4 capas con auto-atencion y 4 capas ligeras con atencion cruzada coseno. Incorpora ademas una tabla de memoria de n-gramas hasheada de 2 000 003 filas x 64, almacenada en cuantizacion de producto (32 MB), que actua como memoria de consulta.

La version 1222 es relevante porque anade pinyin simplificado con tonos tecleados explicitamente y dos nuevos codigos de forma para chino tradicional (Array 30 y Dayi), manteniendo compatibilidad binaria de entradas y salidas con ml-pumpkin-1214. El modelo se publica en ONNX y safetensors con licencia Apache 2.0, lo que facilita su integracion en clientes de IME comerciales o de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (mmBERT-small: 16 capas, anchura 384) + decodificador de 8 capas (4 con self-attention, 4 con cosine cross-attention) y tabla de memoria de n-gramas hasheada con cuantizacion de producto |
| Parametros totales | Aproximadamente 220 M en total (92 M efectivos en la red que se ejecuta + tabla de n-gramas de 128 M valores consultados; 124 022 665 parametros en los pesos completos de los metadatos del Hub) |
| Parametros activos | Aproximadamente 92 M efectivos (denominacion E92M; la tabla de n-gramas solo se consulta, pocas filas por posicion, casi sin computo) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | La tabla de n-gramas se almacena como cuantizacion de producto PQ16 (32 MB); hay pesos en safetensors y exportacion ONNX; no se detallan otras cuantizaciones |
| Idiomas soportados | zh (chino simplificado y tradicional), en (ingles), ja (japones), ko (coreano), vi (vietnamita), yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (libreria `onnx`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida encoder-decodificador construida sobre mmBERT-small. El encoder consta de 16 capas de tipo ModernBERT con anchura 384 y un tokenizador de 100 000 tokens derivado de mmBERT-small, con una ventana fija de 256 tokens. A continuacion, un decodificador de 8 capas genera secuencias: las 4 primeras usan auto-atencion convencional y las 4 restantes son capas ligeras con atencion cruzada coseno (*cosine cross-attention*) y un bloque feed-forward, sin auto-atencion. El conjunto se complementa con una tabla unica de memoria de n-gramas hasheada (2 000 003 filas por 64 dimensiones) almacenada en cuantizacion de producto de 16 bits, que la model card describe como de consulta por filas, con un coste de computo minimo.

En cuanto al entrenamiento, la model card indica que la version 1222 se construyo como ml-pumpkin-1214, que a su vez entreno una ronda corta adicional sobre su mezcla propia anadiendo las nuevas filas (tonos de pinyin simplificado, Array 30 y Dayi), y que los pesos finales resultan de promediar 0,7 / 0,3 entre el nuevo modelo y 1214. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset, ni se confirma el uso de RLHF o DPO. La innovacion tecnica clave es la atencion cruzada coseno en el decodificador, que reduce el coste frente a auto-atencion, junto con el diseno de bajo parametraje efectivo orientado a latencia.

## Capacidades

- Seleccion de palabra candidata (*word choice*): puntua cada candidato en chino simplificado (pinyin completo con o sin tonos), ingles, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japones, coreano y vietnamita.
- Composicion: transforma entradas largas en frases escritas token a token por el decodificador, un caracter por silaba tecleada (en japones, por kana), en chino simplificado, chino tradicional y japones. Genera 8 frases con beam 8 y reordena usando el mismo decodificador leido como modelo de lenguaje.
- Prediccion de la siguiente palabra o unidad: tras confirmar una palabra, sugiere completar palabras, caracteres individuales y signos de puntuacion (`，` `。` `！` `.` `,` y el resto de marcas de cada idioma) en los seis idiomas.
- Prediccion consciente del contexto posterior al cursor (el texto que sigue al cursor tambien se lee).
- Soporte de tonos tecleados en pinyin simplificado (tono 1 a 4 y tono 5 para el neutro) mediante identificadores de tono (sistema `ml.tones` en `config.json`).
- Soporte de marcas de forma para codigos de chino tradicional (`ml.shape_marks` en `config.json`): `array:` y `dayi:`.
- Compatibilidad de interfaz con ml-pumpkin-1214: mismas entradas y salidas, los tonos y los dos nuevos codigos son valores nuevos de los mismos campos.

## Casos de uso

- Motor de IME de escritorio para chino simplificado: el modelo puntua candidatos y compone frases largas a partir de pinyin, por lo que puede integrarse como capa de seleccion y composicion en un cliente de teclado con ventana de 256 tokens.
- Teclados para chino tradicional con codigos de forma: cubre pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi, lo que permite un unico motor para usuarios de Taiwan, Hong Kong y comunidades de la diaspora.
- Prediccion de siguiente palabra y signo de puntuacion en barra de sugerencias: los seis idiomas soportados permiten un teclado multilingue con sugerencias de continuacion, incluida la puntuacion como unidad propia.
- Integracion en aplicaciones moviles con inferencia local: el modelo ocupa aproximadamente 92 M de parametros efectivos y se exporta en ONNX, por lo que es viable ejecutarlo en dispositivos sin GPU dedicada.
- Autocompletado de texto en formularios y chats multilingues: el modelo lee el texto posterior al cursor, lo que permite sugerencias contextualizadas en campos de entrada con texto ya redactado.
- Sistemas de dictado o transliteracion asistida: la composicion con beam 8 y reordenacion puede usarse para convertir secuencias de silabas en frases completas en japones (por kana) y en chino.
- Normalizacion de textos con tonos: gracias al soporte de pinyin con tonos tecleados, puede usarse para desambiguar homofonos en aplicaciones de aprendizaje de idiomas o correccion ortografica.

## Benchmarks y rendimiento

La model card incluye resultados propios de prueba, en PyTorch fp32 con la tabla en PQ16, comparando ml-pumpkin-1214 frente a ml-pumpkin-1222.

| Prueba (pinyin simplificado, PyTorch) | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|
| Seleccion de palabra, palabras y pares (4 719): sin tonos / todas las silabas con tono | 91,5 / 92,2 % | 91,6 / 92,9 % |
| Seleccion de palabra, entrada larga (1 345): sin tonos / todas las silabas con tono | 86,4 / 89,6 % | 86,5 / 90,0 % |
| Composicion, pinyin largo (3 000), frase completa: sin tonos / todas / aproximadamente la mitad | 62,8 / 66,3 / 62,3 % | 62,7 / 67,1 / 63,3 % |

| Seleccion de palabra, 3 000 filas cada una (PyTorch) | Orden de la tabla de codigos | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54,9 % | 83,2 % | 88,0 % |
| Dayi (大易) | 57,6 % | 85,0 % | 88,6 % |
| Cangjie 5 (comparacion) | 67,4 % | 95,5 % | 95,4 % |
| Quick 3 (comparacion) | 39,1 % | 79,4 % | 79,3 % |

| Prueba (PyTorch, tabla en PQ16) | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|
| Seleccion de palabra, neutral v2 / v3 / v4 / v5 | 94,97 / 94,53 / 91,92 / 76,88 % | 94,82 / 94,50 / 92,08 / 76,86 % |
| Composicion reordenada, web / chat en ingles | 58,6 / 46,5 % | 57,8 / 46,3 % |
| Composicion reordenada, pinyin tradicional / Zhuyin / Jyutping | 56,1 / 79,8 / 51,2 % | 56,1 / 79,3 / 52,0 % |
| Composicion reordenada, kana japones | 77,8 % | 77,6 % |
| Siguiente palabra, chino, primero / entre los 5 | 15,6 / 27,8 % | 15,7 / 28,0 % |
| Siguiente unidad, incluidos caracteres individuales | 20,8 / 36,8 % | 20,4 / 36,9 % |
| Siguiente palabra, ingles | 24,0 / 43,9 % | 24,5 / 44,1 % |
| Completado en ingles | 27,9 / 38,0 % | 26,4 / 39,5 % |
| Completado en japones | 53,0 / 75,2 % | 52,0 / 75,2 % |

Segun la model card, en los conjuntos completos de seleccion de palabra ("Accuracy") 10 de 23 mejoran y 12 empeoran, ninguno en mas de 0,5 puntos. La model card original queda truncada en la seccion de resultados de completado en ingles y japones, por lo que no hay mas cifras disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. El modelo tiene 124 022 665 parametros en el Hub (tamano del repo 2,1 GB, que incluye safetensors y ONNX); la red efectiva ronda los 92 M y la tabla de n-gramas en PQ16 ocupa 32 MB.
- GPU recomendadas: no se especifican en la informacion disponible.
- Compatibilidad con GPU de consumo: no se indica explicitamente; el diseno de bajo parametraje efectivo y el empaquetado en ONNX estan orientados a ejecucion en CPU y en dispositivos de consumo, pero no hay datos verificables en la model card.
- Opciones de despliegue: exportacion ONNX (libreria `onnx` declarada) y pesos safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La informacion proporcionada no publica modelos comparables de terceros en la misma categoria. Las unicas comparaciones disponibles son internas del propio proyecto:

| Aspecto | ml-pumpkin-1214 | ml-pumpkin-1222 | ml-flash-E73M (Flash 1222) |
|---|---|---|---|
| Profundidad de encoder | 16 capas | 16 capas | La mitad (8 capas, con el mismo diseno) |
| Contexto | 256 tokens | 256 tokens | La mitad |
| Decodificador | No detallado en la informacion | 8 capas (4 con self-attention, 4 con cosine cross-attention) | 4 capas ligeras (2 mas que Flash en version anterior) |
| Tonos de pinyin simplificado | No entrenado | Si | Si |
| Array 30 y Dayi | No | Si | Si |
| Seleccion de palabra Array 30 | 83,2 % | 88,0 % | No disponible |

Para otros modelos comparables, el dato es no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card se encuentra truncada en la seccion de resultados de completado en ingles y japones; pueden faltar cifras de rendimiento.
- El modelo no es un LLM generalista: esta especializado en tareas de IME (seleccion de palabra, composicion y predicion de siguiente unidad) con un contexto limitado de 256 tokens.
- El contexto de 256 tokens implica que composiciones o predicciones sobre textos mas largos requeriran truncado o segmentacion externa.
- Algunas metricas empeoran respecto a 1214 (por ejemplo, seleccion de palabra neutral v2 y v3, composicion reordenada web/chat, completado en ingles y japones en el primer criterio), lo que sugiere que la actualizacion no es estrictamente monoticamente mejor.
- El modelo trabaja sobre un conjunto reducido de idiomas (zh, en, ja, ko, vi, yue); no hay cobertura de otras lenguas.
- No se detallan sesgos conocidos ni riesgos de alucinacion en la informacion proporcionada; al ser un modelo de clasificacion y composicion restringida, el riesgo de generacion libre es bajo pero no evaluado en la model card.
- La licencia Apache 2.0 permite uso comercial y modificacion con atribucion y aviso de cambios; no se anaden restricciones adicionales en la informacion disponible.
- El modelo depende de la tabla de n-gramas en cuantizacion de producto; la model card no detalla el impacto de cuantizaciones adicionales de los pesos del encoder/decodificador.
- La interfaz es compatible hacia atras con 1214, pero los tonos y los codigos Array 30/Dayi son valores nuevos que requieren actualizar el llamador si se quieren aprovechar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo hermano Flash 1222 (E73M): https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Organizacion zhiyi-ime en Hugging Face: https://huggingface.co/zhiyi-ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
