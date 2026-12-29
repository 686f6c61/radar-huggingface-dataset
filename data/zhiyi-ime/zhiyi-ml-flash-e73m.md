# zhiyi-ime/zhiyi-ml-flash-E73M

## Resumen

Zhiyi Flash-E73M (ml-flash-1225) es un modelo multilingue de metodo de entrada (IME) desarrollado por zhiyi-ime, pensado para integracion directa en teclados y motores de entrada. Se apoya en jhu-clsp/mmBERT-small como modelo base y lo amplia con una tabla de memoria de n-gramas con hash y un decodificador de 6 capas, todo empaquetado en un unico fichero ONNX.

El modelo resuelve tres tareas propias de un IME: seleccion de palabras (word choice) sobre candidatos de pinyin, zhuyin, jyutping, cangjie, Array 30, Dayi, japones, coreano y vietnamita; composicion de frases largas mediante un decodificador que escribe token a token y reordena 8 hipotesis (beam 8); y prediccion de la siguiente palabra o unidad, incluida puntuacion. La nomenclatura E73M la toma prestada de Gemma 3n: unos 73 millones de parametros efectivos ejecutados mas una tabla de n-gramas de 128 millones de valores consultada por filas. Sustituye a ml-flash-1222 en el mismo repositorio, manteniendo compatibilidad de entradas y salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, ancho 384) + cabeza de word choice + tabla de n-gramas compartida (2.000.003 filas x 64, product quantization, 32 MB) + decodificador de 6 capas (4 con self-attention, 2 ligeras con cross-attention y bloque feed-forward), en un unico ONNX |
| Parametros totales | 105.132.145 segun metadatos del Hub; la model card indica ~73 M efectivos + 128 M valores de tabla (~201 M en total) |
| Parametros activos | No es MoE; ~73 M efectivos ejecutados por inferencia |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Autores: matrices en F16 y tabla de n-gramas en PQ16; pesos distribuidos en ONNX y safetensors |
| Idiomas soportados | zh, en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria principal) y safetensors (model.safetensors, 182 MB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, del que conserva el tokenizer multilingue conservando 100.000 tokens. El encoder tiene 8 capas ModernBERT de ancho 384. Sobre el se construye una tabla de memoria de n-gramas con hash, compartida, de 2.000.003 filas x 64 valores almacenados en cuantizacion de productos (32 MB) y consultada por unas pocas filas por posicion, con coste computacional minimo. El decodificador de 6 capas usa self-attention en 4 capas y dos capas ligeras con cross-attention mas bloque feed-forward unicamente. La model card menciona modulos de configuracion `encoder.layer_types`, `prefix_mask`, `shared_head`, `next_word_decoder` y `composition`. El diagrama de arquitectura figura en `media/flash_arch.svg`.

No se publica informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. En la evaluacion de candidatos largos se indica que los objetivos en chino tradicional, ingles y chino simplificado provienen de FineWeb-2, C4, SODA, Tatoeba y muestras web y de dialogo. Los datos de evaluacion propios son un conjunto de desarrollo del equipo autor, no un benchmark independiente; segun la model card, entre las filas con al menos cuatro caracteres de texto previo, el final del contexto junto con la respuesta aparece literalmente en el texto de entrenamiento en un 20 % (chino tradicional), 19 % (ingles) y 40 % (chino simplificado). 1225 reemplaza a ml-flash-1222 con el mismo grafo, los mismos costes de computo y velocidad, y compatibilidad de entradas y salidas.

## Capacidades

- Seleccion de palabras: una puntuacion por candidato en chino simplificado (pinyin completo, con o sin tonos escritos), ingles, chino tradicional (pinyin, zhuyin, jyutping, cangjie, Quick, Array 30 y Dayi), japones, coreano y vietnamita.
- Composicion de frases largas: el decodificador escribe la frase token a token, un caracter por silaba tecleada (en japones, por kana), en chino simplificado, chino tradicional y japones; genera 8 hipotesis (beam 8) y el mismo decodificador, leido como modelo de lenguaje, las reordena.
- Prediccion de siguiente palabra en las seis lenguas, tras confirmar una palabra: completar palabra, en mitad del texto (leyendo tambien el texto posterior al cursor), caracteres sueltos si se piden y signos de puntuacion (`，`, `。`, `！`, `.`, `,` y el resto de marcas de cada idioma) como unidad propia.
- Clasificacion de texto y puntuacion de candidatos (pipeline `text-classification`).
- Multilingue: zh, en, ja, ko, vi y yue.
- Formato ONNX para inferencia en produccion junto a safetensors para pesos completos.

## Casos de uso

- Teclados y metodos de entrada de escritorio o moviles: el modelo puntua candidatos y predice la siguiente palabra dentro del propio IME, reduciendo pulsaciones en escritura de chino, japones y coreano.
- Escritura de chino tradicional con esquemas no pinyin (zhuyin, jyutping, cangjie, Array 30, Dayi): la seleccion de palabras y la composicion cubren explicitamente estos esquemas, con una mejora en candidatos largos de 55,7 % a 88,3 % respecto a 1222.
- Composicion de frases largas en chino simplificado y tradicional: el decodificador escribe la frase completa por silaba tecleada y reordena 8 hipotesis, util cuando el usuario teclea pinyin continuo sin separar palabras.
- Soporte de japones: composicion por kana y prediccion de siguiente palabra, con una tasa de reordenacion de composicion de 75,7 % en el conjunto propio del autor.
- Escribir vietnamita o coreano junto a chino e ingles: la prediccion de siguiente palabra esta disponible en las seis lenguas, adecuada para usuarios bilingues en un mismo teclado.
- Insercion automatica de puntuacion: la puntuacion se modela como unidad de siguiente paso (49,8 % de aciertos en primera posicion y 81,5 % en el top 5 para chino simplificado, en el conjunto de desarrollo del autor).
- Despliegue en cliente con recursos limitados: al tratarse de un unico ONNX con ~73 M parametros efectivos y tabla de 32 MB, puede ejecutarse en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

Los datos publicados comparan ml-flash-1225 con ml-flash-1222, ambos en PyTorch fp32 y con la tabla en PQ16, sobre conjuntos de desarrollo propios del autor (no son benchmarks independientes).

| Prueba (conjunto propio del autor) | ml-flash-1222 | ml-flash-1225 |
|---|---|---|
| Word choice, neutral v2 / v3 / v4 / v5 | **93,99** / **94,03** / **91,78** / 75,04 % | 93,92 / 93,74 / 91,45 / **75,29** % |
| Candidatos largos, span completo: simplificado / tradicional / ingles | **78,8** / 55,7 / 69,5 % | 78,4 / **88,3** / **74,7** % |
| Composicion reordenada, web neutral / chat | **56,0** / **44,8** % | 55,6 / 43,6 % |
| Composicion reordenada: pinyin tradicional / zhuyin / jyutping | **53,5** / **78,4** / **49,2** % | 53,0 / 78,0 / 49,1 % |
| Composicion reordenada, kana japones | **76,7** % | 75,7 % |
| Siguiente palabra, chino: primera / en el top 5 | **14,0** / **26,4** % | **14,0** / 25,7 % |
| Siguiente unidad, incluidos caracteres sueltos | **19,5** / **35,3** % | 19,4 / 35,1 % |
| Siguiente palabra, ingles | **22,6** / **42,0** % | 22,1 / 41,4 % |
| Siguiente palabra, japones | 14,4 / **26,7** % | **14,5** / **26,7** % |
| Puntuacion, chino simplificado: primera / en el top 5 | **49,8** / **83,3** % | **49,8** / 81,5 % |

En los conjuntos completos de word choice, 3 de 23 suben y 18 bajan, la mayoria menos de 1 punto; la mayor caida es de 2,6 puntos en texto web simplificado con entrada larga. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- Inferencia en cliente: ~73 M parametros efectivos en un unico ONNX con matrices F16 (fichero de pesos de 182 MB) y tabla de n-gramas de 32 MB en PQ16; el coste de consulta de la tabla es minimo.
- GPU: no se especifican modelos recomendados; por tamano, cabe en cualquier GPU consumer y puede ejecutarse en CPU.
- Despliegue: runtime ONNX en dispositivos; para safetensors se requiere conversion previa. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en cifras; la model card indica que el coste por fila y la velocidad son los mismos que en ml-flash-1222 (mismo grafo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| zhiyi-ml-flash-E73M (1225) | ~73 M efectivos + tabla de 128 M valores (~105 M segun metadatos) | No disponible | Apache 2.0 | IME multilingue con word choice, composicion y siguiente palabra |
| ml-flash-1222 | Mismo grafo y coste | No disponible | Apache 2.0 | Version anterior del mismo modelo; mejor en la mayoria de tareas salvo candidatos largos |
| jhu-clsp/mmBERT-small | Modelo base; parametros totales no disponibles en la informacion | No disponible | No disponible en la informacion | Encoder multilingue generico; carece de cabezas IME y de decodificador de composicion |

No se dispone en la informacion proporcionada de otros modelos de IME comparables (por ejemplo, motores de pinyin de terceros) ni de sus condiciones.

## Limitaciones y advertencias

- Los resultados de word choice, composicion y prediccion provienen de conjuntos de desarrollo del propio autor, no de benchmarks independientes; la tasa de solapamiento con el texto de entrenamiento (20 % chino tradicional, 19 % ingles, 40 % chino simplificado) limita la interpretacion de las cifras.
- Regresiones respecto a 1222: composicion 0,1-1,2 puntos por debajo en oraciones completas, siguiente palabra hasta 0,7 puntos, neutral v2-v4 0,1-0,3 puntos; caida maxima de 2,6 puntos en word choice sobre web simplificado con entrada larga. Para palabras cortas u oraciones cortas, 1222 puede ser igual o algo mejor.
- No se informan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion: no evaluado; el decodificador genera texto y podria producir frases plausibles pero incorrectas en composicion.
- Longitud de contexto y ventana maxima de entrada no disponibles; la entrada se gestiona por `prefix_mask` y ajustes de secuencia definidos en `config.json`.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion y conservacion del aviso de licencia; verificar las condiciones del modelo base jhu-clsp/mmBERT-small, cuya licencia no figura en la informacion disponible.
- Cambios de compatibilidad: las entradas y salidas son las de 1222, por lo que codigo escrito para 1222 funciona sin cambios; revisar de todos modos los nuevos modulos de configuracion (`encoder.layer_types`, `prefix_mask`, `shared_head`, `next_word_decoder`, `composition`, `ml`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Todos los modelos de Zhiyi: https://huggingface.co/zhiyi-ime
- Modelo base: jhu-clsp/mmBERT-small (referenciado en los metadatos; enlace no incluido en la informacion)
- Diagrama de arquitectura: `media/flash_arch.svg` dentro del repositorio del modelo
