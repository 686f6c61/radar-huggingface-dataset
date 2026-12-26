# zhiyi-ime/zhiyi-ml-flash

## Resumen

Zhiyi Flash-E73M (ml-flash-1222) es un modelo multilingue para metodos de entrada (IME) desarrollado por zhiyi-ime, el equipo detras del proyecto Zhiyi IME. Resuelve tres tareas propias de un motor de teclado predictivo: eleccion de palabra candidata a partir de la entrada fonetica o de codigo de forma (pinyin simplificado, pinyin con tonos, Zhuyin, Jyutping, Cangjie, Quick, Array 30, Dayi, japones, coreano y vietnamita), composicion de frases largas a partir de la entrada tecleada y prediccion de la siguiente unidad (palabra, caracter o signo de puntuacion).

El modelo parte de `jhu-clsp/mmBERT-small` y anade una arquitectura propia: 8 capas de encoder de anchura 384, una tabla de memoria de n-gramas con hash compartida (2.000.003 filas x 64 valores, almacenada como cuantizacion de producto de 32 MB) y un decodificador de 6 capas. El autor cifra unos 73 millones de parametros efectivos, mas la tabla de n-gramas (128 millones de valores), para un total de aproximadamente 201 millones.

Su relevancia actual radica en que es un modelo pequeno, de licencia Apache 2.0, exportado en ONNX y disenado para ejecutarse en el dispositivo del usuario (escritorio y movil) con latencia baja, cubriendo un espectro amplio de metodos de entrada de Asia oriental en un unico grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (8 capas, anchura 384, base mmBERT-small) + tabla de memoria de n-gramas con hash compartida + decodificador de 6 capas (4 con self-attention y 2 ligeras con cross-attention y bloque feed-forward) |
| Parametros totales | ~201 M en total (73 M efectivos en la red que se ejecuta + 128 M valores en la tabla de n-gramas); metadatos del Hub: 105.132.145 |
| Parametros activos | No es un MoE; ~73 M efectivos (la red que computa) y busqueda en pocas filas de la tabla de n-gramas por posicion |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tabla de n-gramas almacenada como cuantizacion de producto PQ16 (32 MB); modelo exportado en ONNX; el resto de cuantizaciones no disponible |
| Idiomas soportados | Chino simplificado, chino tradicional (incl. yue/cantonés), ingles, japones, coreano y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un unico archivo) y safetensors |
| Vocabulario | Tokenizador de mmBERT-small con 100.000 tokens conservados |
| Libreria | ONNX |
| Pipeline | text-classification |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo se apoya en `jhu-clsp/mmBERT-small` como base, del que conserva 8 capas de encoder de anchura 384 y un subconjunto de 100.000 tokens del tokenizador. Sobre ese encoder se anade una tabla de memoria de n-gramas con hash compartida de 2.000.003 filas x 64 valores almacenada con cuantizacion de producto PQ16 (32 MB); en cada posicion solo se consultan unas pocas filas, por lo que el coste computacional es minimo. El decodificador tiene 6 capas: 4 con self-attention y 2 ligeras con cross-attention y un bloque feed-forward. Todo se empaqueta en un unico grafo ONNX.

El decodificador escribe frases token a token (un caracter por silaba tecleada; en japones, por kana) en chino simplificado, chino tradicional y japones. Genera 8 frases con beam 8 y el mismo decodificador, leido como modelo de lenguaje, las reordena. En cuanto al entrenamiento, la model card indica que la version 1222 partio de 1213, entreno una ronda corta adicional sobre su propia mezcla mas las nuevas filas correspondientes a los tonos del pinyin simplificado y a los codigos Array 30 y Dayi, y luego promedió los pesos con 1213 en proporcion 0,7 / 0,3. La tabla de n-gramas se volvio a almacenar como PQ16. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Entre las innovaciones tecnicas destacables estan el uso de memoria de n-gramas con cuantizacion de producto para reducir el coste de almacenamiento, la reordenacion de candidatos por beam search con el propio decodificador actuando como modelo de lenguaje, y la codificacion de tonos como identificador de unidad mas un desplazamiento (unidad + 3833 x tono, con tono 1-4 y 5 para el neutro, segun `config.json` `ml.tones`). Los codigos de forma de chino tradicional se introducen detras de una marca (`array:` o `dayi:`, segun `config.json` `ml.shape_marks`), mientras que Cangjie y Quick no llevan marca.

## Capacidades

- Eleccion de palabra candidata en chino simplificado (pinyin completo con y sin tonos), ingles, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japones, coreano y vietnamita.
- Composicion de frases largas: el decodificador genera 8 frases candidatas (beam 8) y las reordena leido como modelo de lenguaje; un caracter por silaba tecleada (japones: por kana), en chino simplificado, tradicional y japones.
- Prediccion de siguiente palabra en las seis lenguas, tanto para completar una palabra, a mitad de texto (leyendo el texto posterior al cursor), como en caracteres sueltos.
- Prediccion de signos de puntuacion como unidad independiente (`,`, `.`, `!`, `,`, `。`, `！`, etc., segun la lengua).
- Manejo de tonos en pinyin simplificado, en todas las silabas o solo en algunas (`shi4 jian4` -> 事件, `shi2 jian1` -> 时间).
- Soporte de codigos de forma de chino tradicional adicionales (Array 30 y Dayi) ademas de Cangjie y Quick.
- Compatibilidad de interfaz con la version anterior (ml-flash-1213): mismas entradas y salidas, con los tonos y los dos codigos nuevos como valores nuevos de las mismas entradas.
- No se declaran capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Teclado de escritorio con pinyin simplificado: el modelo puntua los candidatos y compone frases largas a partir de la silaba tecleada, con o sin tonos, lo que permite ofrecer un IME local en Windows, macOS o Linux sin depender de la nube.
- Teclados de chino tradicional con Zhuyin, Cangjie, Quick, Array 30 y Dayi: el modelo lee cada uno de estos esquemas de entrada y ordena los candidatos superando el orden de la tabla de codigos (por ejemplo, 88,1% en Array 30 frente a 54,9% de la tabla).
- Entrada de japonés por romaji/kana: composicion y prediccion de siguiente palabra y de puntuacion en japones dentro de un IME de escritorio.
- Teclados de coreano y vietnamita: prediccion de siguiente palabra y de signos de puntuacion (en vietnamita, el signo correcto aparece en el top 5 en el 82,9% de los casos segun la model card).
- Aplicaciones moviles con inferencia en el dispositivo: al exportarse en ONNX con una red efectiva de ~73 M parametros y una tabla PQ16 de 32 MB, puede integrarse en teclados de Android o iOS con requisitos de memoria moderados.
- Correccion y desambiguacion en barras de busqueda: la eleccion de palabra con contexto anterior y posterior al cursor permite resolver entradas ambiguas en chino simplificado y tradicional antes de lanzar la consulta.
- Composicion asistida de frases en chino para usuarios que escriben pinyin completo sin elegir candidato: el modelo escribe la frase entera y la reordena por beam search, util en formularios y chat.
- Prediccion de puntuacion para autocompletado de texto en vietnamita y chino, que reduce la pulsacion adicional en plantillas y mensajes repetitivos.

## Benchmarks y rendimiento

Resultados de la model card (PyTorch fp32, tabla en PQ16):

| Tarea | ml-flash-1213 | ml-flash-1222 |
|---|---|---|
| Eleccion de palabra, pinyin completo simplificado, palabras y pares (4.719): sin tonos / todas las silabas con tono | 90,9 / 91,6% | 91,0 / 91,9% |
| Eleccion de palabra, entrada larga (1.345): sin tonos / todas las silabas con tono | 87,2 / 88,5% | 86,8 / 88,7% |
| Composicion, pinyin largo (3.000), frase completa: sin tonos / todas /aproximadamente la mitad | 60,3 / 62,6 / 55,1% | 59,7 / 64,1 / 58,3% |
| Eleccion de palabra, neutro v2 / v3 / v4 / v5 | 94,09 / 94,02 / 91,79 / 74,67% | 93,99 / 94,03 / 91,78 / 75,04% |
| Composicion reordenada, web neutro / chat | 55,5 / 44,6% | 56,0 / 44,8% |
| Composicion reordenada, pinyin tradicional / Zhuyin / Jyutping | 53,1 / 78,2 / 49,5% | 53,5 / 78,4 / 49,2% |
| Siguiente palabra, chino, primera / en el top 5 | 14,2 / 26,6% | 14,0 / 26,4% |
| Siguiente unidad, incl. caracteres sueltos | 19,7 / 35,4% | 19,5 / 35,3% |
| Completado en chino | 55,0 / 77,4% | 54,6 / 77,5% |
| Siguiente palabra, ingles | 22,4 / 41,8% | 22,6 / 42,0% |
| Siguiente palabra, chino tradicional | 13,5 / 24,5% | 13,9 / 24,6% |
| Siguiente palabra, japones | 14,8 / 27,0% | 14,4 / 26,7% |
| Puntuacion, vietnamita, primera / en el top 5 | 56,0 / 84,2% | 53,8 / 82,9% |

Eleccion de palabra con codigos de forma de chino tradicional (3.000 filas cada uno, FineWeb-2 `cmn_Hani`, primer candidato correcto):

| Metodo | Orden de la tabla | ml-flash-1213 | ml-flash-1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54,9% | 86,4% | 88,1% |
| Dayi (大易) | 57,6% | 88,2% | 88,1% |
| Cangjie 5 (comparacion) | 67,4% | 94,5% | 94,4% |
| Quick 3 (comparacion) | 39,1% | 77,8% | 78,2% |

Segun el autor, en los conjuntos completos de eleccion de palabra 10 de 23 mejoran y 8 empeoran, ninguna en mas de 0,5 puntos. El coste computacional por fila y la velocidad son los de 1213, dado que el grafo es el mismo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano (red efectiva ~73 M parametros mas tabla PQ16 de 32 MB) puede ejecutarse en memoria muy reducida, pero no se publican cifras concretas.
- GPU recomendadas: no disponibles; el modelo esta exportado en ONNX y orientado a inferencia en dispositivo, no a centros de datos.
- Cabe en GPU de consumo: si, por el tamano del modelo; no se indican modelos concretos.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); no se detallan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la velocidad es la misma que en ml-flash-1213.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas/IME | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M (ml-flash-1222) | ~73 M efectivos (~201 M totales) | No disponible | Chino simplificado y tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30, Dayi), ingles, japones, coreano, vietnamita | Apache 2.0 | ONNX y safetensors en zhiyi-ime |
| ml-flash-1213 (version anterior) | Los mismos (mismo grafo) | No disponible | Igual, sin tonos en pinyin simplificado ni Array 30/Dayi | Apache 2.0 | Historial del repositorio |
| jhu-clsp/mmBERT-small (modelo base) | No disponible | No disponible | Multilingue (no especifico de IME) | No disponible en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos de IME comparables con cifras de rendimiento equivalentes.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinacion; el modelo es un clasificador y generador de candidatos, no un asistente conversacional, por lo que el riesgo se manifiesta como candidatos o frases incorrectas, no como afirmaciones falsas.
- Las cifras de composicion en frase completa son moderadas (en torno al 55-64% segun el caso), por lo que el modelo no garantiza la frase correcta en entradas largas.
- La prediccion de siguiente palabra en japones y chino tradicional tiene tasas bajas (en torno al 13-15% en primera posicion), lo que limita su utilidad en esos idiomas.
- La interfaz de entradas y salidas es heredada de ml-flash-1213: los tonos y los nuevos codigos reutilizan los mismos campos, lo que exige revisar el preprocesado del cliente si se implementan Array 30 o Dayi.
- Los resultados publicados se obtuvieron en PyTorch fp32 con la tabla en PQ16; no se reportan resultados equivalentes con el grafo ONNX completo, aunque el autor indica que el coste y la velocidad son los de 1213.
- No se detalla la composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos derivados de los datos.
- La licencia Apache 2.0 permite uso comercial, pero la informacion proporcionada no incluye notas sobre atribucion adicionales ni marcas del proyecto.
- No se documentan requisitos de hardware, latencia ni pruebas de produccion en ONNX Runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Organizacion en Hugging Face: https://huggingface.co/zhiyi-ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
