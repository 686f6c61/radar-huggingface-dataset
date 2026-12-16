# zhiyi-ime/zhiyi-ml-flash-0.2B

## Resumen

Zhiyi Flash-E73M (ml-flash-1213) es un modelo multilingue para metodos de entrada (IME) desarrollado por Zhiyi IME. Resuelve tres tareas propias de un motor de entrada: eleccion de palabra (word choice) entre candidatos, composicion de frases largas a partir de silabas tecleadas y prediccion de siguientes palabras o signos de puntuacion. Su relevancia radica en que integra las tres tareas en un unico archivo ONNX de 116 MB con cuantizacion Q8_0, lo que permite ejecutarlo en dispositivos de usuario final.

La arquitectura combina un encoder basado en mmBERT-small (8 capas ModernBERT de anchura 384, con 100.000 tokens del tokenizador de Gemma), una tabla de memoria de n-gramas compartida con hash (2.000.003 filas x 64, en cuantizacion de producto PQ16, 32 MB) y un decoder de 6 capas (4 con self-attention y 2 ligeras con cross-attention y bloque feed-forward). El autor reporta unos 73 millones de parametros efectivos en la red que se ejecuta y unos 201 millones en total contando la tabla de n-gramas, que solo se consulta. Soporta chino simplificado y tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japones, coreano, vietnamita e ingles.

Es la sustitucion de ml-flash-next-1130 en el mismo repositorio. La novedad principal es que la composicion de frases la realiza el decoder generando 8 hipotesis (beam 8) y reordenandolas como modelo de lenguaje, lo que mejora la tasa de frase completa en los conjuntos de prueba (por ejemplo, Zhuyin del 73,5% al 78,2% y japones kana del 68,1% al 76,7%). El coste es mayor computo: unos 11,2 G multiply-adds por fila en web frente a 3,5 G del modelo anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 384) + tabla de n-gramas con hash (PQ16) + decoder de 6 capas (4 con self-attention, 2 ligeras con cross-attention) |
| Parametros totales | 105.132.145 (metadatos del Hub); el autor reporta ~201 M contando la tabla de n-gramas |
| Parametros activos | ~73 M efectivos (la red que se ejecuta) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (matrices F16 cuantizadas al cargar) y PQ16 para la tabla de n-gramas |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 182 MB), ONNX, mas JSON auxiliares (config, tokenizer, next_rows, unified_vocab) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small como base del encoder, con 8 capas ModernBERT de anchura 384 y un tokenizador de 256.000 tokens (vocabulario de Gemma) del que se conservan 100.000 filas mediante un mapa de remapeo. Sobre el encoder se anaden una cabeza de eleccion de palabra, una tabla de memoria de n-gramas con hash compartida (2.000.003 filas x 64 valores, almacenada en cuantizacion de producto PQ16, 32 MB) y un decoder de 6 capas. El decoder usa 4 capas con self-attention seguidas de 2 capas ligeras con cross-attention y bloque feed-forward, sin self-attention; el autor indica que la self-attention en esas dos capas no aportaba tras el entrenamiento. Todo se exporta en un unico archivo ONNX.

El entrenamiento se realizo de nuevo a partir de los pesos de ml-flash-next-1130 sobre los mismos datos, en dos ejecuciones. La composicion funciona generando 8 frases candidatas (beam 8) desde un vector de inicio de composicion y reordenandolas con el mismo decoder leido como modelo de lenguaje, usando un tercer vector de inicio y su propio sesgo de salida. El decoder dispone ademas de un vector de inicio para listas de palabras (`dec_word`, palabras chinas y japonesas de dos o mas caracteres). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Eleccion de palabra (word choice): puntua cada candidato en chino simplificado, ingles, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japones, coreano y vietnamita.
- Composicion de frases largas: convierte una secuencia de silabas tecleadas en una frase, un caracter por silaba (en japones, por kana), en chino simplificado, chino tradicional y japones; genera 8 hipotesis y las reordena.
- Prediccion de siguientes palabras en los seis idiomas: completar palabra, prediccion a mitad de texto (lee tambien el texto posterior al cursor) y caracteres sueltos cuando se solicita.
- Prediccion de signos de puntuacion como unidad siguiente (`，`, `。`, `！`, `.`, `,` y el resto de marcas de cada idioma).
- Clasificacion de texto (pipeline declarado: text-classification).
- Soporte multilingue en zh, en, ja, ko, vi y yue.
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Motor de entrada de escritorio para chino simplificado: el modelo puntua candidatos de pinyin y compone frases largas cuando el usuario teclea una secuencia completa de silabas, algo habitual en escritura rapida con IME.
- Entrada de chino tradicional con Zhuyin, Jyutping, Cangjie o Quick: la eleccion de palabra cubre los cinco esquemas y la composicion por decoder mejora la tasa de frase completa (78,2% en Zhuyin en los conjuntos de prueba).
- Teclado japones: composicion por kana (76,7% de frases completas) y prediccion de siguientes palabras en japones, util en teclados moviles con conversion kana-kanji.
- Prediccion de siguiente palabra en moviles: tras confirmar una palabra, el modelo sugiere completar la palabra, predecir a mitad de texto leyendo lo que sigue al cursor o proponer caracteres sueltos, con 29,8% de acierto en completado en coreano.
- Asistencia a la puntuacion: cuando se solicita, el modelo propone el signo de puntuacion como unidad siguiente (primero en el 50-71% de los lugares con marca; 50,3% en chino simplificado y 69,4% en japones), integrable en un boton de puntuacion del teclado.
- Despliegue en dispositivo: al ser un unico ONNX de 116 MB en Q8_0 (92 MB en version slim), puede ejecutarse en portatiles y telefonos sin GPU dedicada, con latencias bajas para inferencia por pulsacion.
- Correccion y reordenacion de candidatos en entradas de vietnamita, coreano e ingles: el modelo actua como clasificador de texto para elegir entre candidatos y predecir la continuacion en el idioma activo.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no se indica el tamano de los conjuntos de prueba):

| Tarea / conjunto | Flash 1213 | ml-flash-next-1130 |
|---|---|---|
| Composicion frase completa, pinyin tradicional | 53,1% | 45,1% |
| Composicion frase completa, Zhuyin | 78,2% | 73,5% |
| Composicion frase completa, Jyutping | 49,5% | 41,1% |
| Composicion frase completa, japones kana | 76,7% | 68,1% |
| Composicion neutral (simplificado, web / chat) | 55,5% / 44,6% | 44,0% / 38,6% |
| Eleccion de palabra, conjuntos neutrales v2-v5 | 94,09 / 94,02 / 91,79 / 74,67% | 93,78 / 93,67 / 91,70 / 73,43% |
| Siguiente palabra, japones (primera) | 14,8% | 14,0% |
| Completado de palabra, coreano | 29,8% | 25,2% |
| Completado de palabra, ingles (primera / top 5) | 24,8% / 35,7% | 31,8% / 38,8% |
| Puntuacion, primera posicion | 50-71% (50,3% zh simplificado, 69,4% ja) | no disponible |
| Puntuacion, top 5 | 83-88% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo w8 ocupa 116 MB y la version slim 92 MB, por lo que la huella de pesos es inferior a 200 MB.
- GPU recomendadas: no se especifican; por tamano, el modelo es apto para CPU y para cualquier GPU consumer.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual (por ejemplo RTX 4090) y previsiblemente en GPUs integradas, dado el tamano de los pesos.
- Opciones de despliegue: ONNX Runtime (formato principal del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de computo, el autor indica unos 11,2 G multiply-adds por fila en composicion web (4,2 G generando las 8 frases y 7,0 G reordenandolas), frente a 3,5 G del modelo anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M (ml-flash-1213) | ~73 M efectivos, ~201 M totales | no disponible | IME multilingue: word choice, composicion, siguiente palabra | Apache 2.0 | Hugging Face, ONNX |
| ml-flash-next-1130 (version anterior en el mismo repo) | no disponible | no disponible | IME multilingue | Apache 2.0 | Historial del repositorio |
| jhu-clsp/mmBERT-small (modelo base) | no disponible en la informacion | no disponible | Encoder multilingue general | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables de IME en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una vista previa: Zhiyi IME no lo usa todavia porque su motor aun no ejecuta las capas ligeras del decoder.
- Regresion conocida en completado de palabra en ingles: 24,8% en primera posicion frente al 31,8% del modelo anterior (35,7% frente a 38,8% en top 5); el autor no ha identificado la causa.
- Mayor coste de computo en composicion (11,2 G multiply-adds por fila frente a 3,5 G), lo que puede afectar a la latencia en dispositivos lentos.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de robustez; al ser un modelo de clasificacion y prediccion de unidades de texto, el riesgo de alucinacion se limita a candidatos y continuaciones incorrectas.
- No se especifica la longitud de contexto soportada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de jhu-clsp/mmBERT-small y del tokenizador de Gemma; conviene verificar las condiciones de esos componentes antes de distribuirlo.
- El entrenamiento se realizo sobre los datos de la version 1130 y la model card no detalla su composicion ni el numero de tokens.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-0.2B
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
