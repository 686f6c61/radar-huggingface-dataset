# zhiyi-ime/zhiyi-zhen-feather-E25M

## Resumen

Zhiyi Zhen Feather-E25M (zhen-feather-1225) es un modelo de eleccion de palabras y composicion de frases para metodos de entrada (IME) desarrollado por Zhiyi IME, un proyecto de teclado/entrada para chino, ingles y cantonés. Parte del modelo base jhu-clsp/mmBERT-small y se distribuye como un unico archivo ONNX de 37,5 MB que corre en local, orientado a escribir en chino simplificado y tradicional, pinyin (con o sin tonos), zhuyin, jyutping, cangjie, quick, array 30 y dayi, ademas de ingles.

El modelo se declara con unos 25 M de parametros efectivos en la red que realmente se ejecuta, mas una tabla de memoria de n-gramas de 64 M de valores que solo se consulta (unas 89 M en total). La red combina 8 capas ModernBERT de anchura 256 que leen 128 tokens de contexto y un decodificador de 4 capas de anchura 384 con vocabulario de 32.000 tokens. Realiza tres tareas: puntuar candidatos (word choice), componer frases a partir de silabas tecleadas y proponer las palabras o caracteres siguientes.

Su relevancia radica en que resuelve inferencia de bajo coste en el propio dispositivo: sin necesidad de GPU, cabe en movil y cubre la escritura china tradicional y cantonés con un solo modelo. La revision 1225 mejora sobre todo la seleccion de candidatos largos en chino tradicional (57,4 -> 83,5 %) y en ingles (65,8 -> 73,1 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: encoder ModernBERT (8 capas, anchura 256) + decodificador (4 capas, anchura 384) + tabla de memoria de n-gramas con hash (1.000.003 filas x 64) |
| Parametros totales | ~89 M en total segun la model card (32.967.361 parametros de pesos en los metadatos del Hub) |
| Parametros activos | ~25 M efectivos en la red que se ejecuta (memoria n-grama solo se consulta) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | ONNX 8-bit (tag 8-bit), product quantization PQ16 para la tabla de memoria; pesos safetensors disponibles |
| Idiomas soportados | Chino (simplificado y tradicional), ingles y cantonés (yue) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La arquitectura parte de jhu-clsp/mmBERT-small (encoder ModernBERT) con 8 capas de anchura 256 y una ventana de contexto de 128 tokens. Sobre esa representacion se anade un decodificador de 4 capas y anchura 384 con un vocabulario de 32.000 tokens, encargado de la composicion de frases y de la generacion de las palabras o caracteres siguientes. Ademas, el modelo incorpora una tabla de memoria de n-gramas con hashing compartido de 1.000.003 filas por 64 valores, almacenada mediante cuantizacion de producto (PQ16, 16 MB): en cada posicion solo se consultan unas pocas filas, por lo que anade casi cero computo.

El nombre "E25M" sigue la convencion de Gemma 3n de parametros efectivos: el modelo declara ~25 M de parametros efectivos mas 64 M en la tabla de n-gramas (unos 89 M en total). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Si se documenta que la model card fue evaluada en PyTorch fp32 con la tabla en PQ16 sobre conjuntos propios de desarrollo.

## Capacidades

- Elegir palabras (word choice): una puntuacion por candidato para chino simplificado (pinyin completo con o sin tonos), ingles y chino tradicional (pinyin, zhuyin, jyutping, cangjie, quick, array 30 y dayi).
- Componer frases completas a partir de silabas tecleadas: pinyin completo con o sin tonos, iniciales, pinyin tradicional, zhuyin con tonos, jyutping (por ejemplo, `qu gong yuan san bu` -> `去公园散步`).
- Reordenar las frases compuestas como modelo de lenguaje para elegir la mejor.
- Prediccion de palabras siguientes tras confirmar una palabra, tanto en modo chino como en ingles.
- Prediccion de caracteres individuales cuando se solicita.
- Prediccion de signos de puntuacion como siguiente unidad (coma, punto, signos de interrogacion o exclamacion, comillas de cierre), solo cuando se habilita la opcion (`marks=True`) y como unidad completa.
- Completar palabras chinas cuyos primeros caracteres ya estan escritos.
- Relleno en medio del texto: con el cursor en mitad de una frase lee tambien el texto posterior al cursor.
- Capacidades multilingues en chino simplificado, chino tradicional, cantonés e ingles.

## Casos de uso

- Teclado de movil en chino simplificado: el modelo puntua candidatos de pinyin (con o sin tonos) y compone frases a partir de iniciales, todo en 37,5 MB y sin depender de red, lo que lo hace adecuado para entrada en el dispositivo con latencia baja.
- Teclado de chino tradicional y cantonés: soporta zhuyin con tonos, jyutping, cangjie, quick, array 30 y dayi, cubriendo metodos de entrada que normalmente no estan en un mismo modelo.
- Escritura de ingles asistida: eleccion de palabras y propuesta de palabras siguientes y de puntuacion (`.` `,` `!`) en modo ingles, util para usuarios bilingues.
- Autocompletado de palabras y caracteres: completa palabras chinas ya empezadas y ofrece el siguiente caracter individual cuando se solicita.
- Edicion y correccion en mitad del texto: al leer tambien el texto posterior al cursor, propone la unidad que encaja en un hueco intermedio.
- Integracion en el motor Zhiyi IME: el archivo es compatible con las entradas y salidas de la version 1222, por lo que puede sustituirla sin cambiar el codigo llamador.
- Sistemas embebidos o de bajo consumo: al declarar ~25 M de parametros efectivos y un ONNX 8-bit, es viable en CPUs y dispositivos sin GPU.

## Benchmarks y rendimiento

Los datos de la model card provienen de conjuntos de desarrollo propios del autor (el propio autor avisa de que no son benchmarks independientes). En filas con al menos cuatro caracteres de texto previo, el final del contexto y la respuesta aparecen literalmente en su texto de entrenamiento en ~20 % (chino tradicional), ~19 % (ingles) y ~40 % (chino simplificado).

| Medido en PyTorch fp32, tabla en PQ16 | zhen-feather-1222 | zhen-feather-1225 |
|---|---|---|
| Word choice, neutral v2 / v3 / v4 / v5 | 94,30 / 94,38 / 92,58 / 72,80 % | 94,13 / 94,21 / 92,42 / 74,54 % |
| Candidatos largos, span completo: simplificado / tradicional / ingles | 79,0 / 57,4 / 65,8 % | 78,6 / 83,5 / 73,1 % |
| Composicion reordenada, neutral web / chat | 57,4 / 46,2 % | 56,5 / 45,9 % |
| Composicion reordenada, pinyin tradicional / zhuyin / jyutping | 50,6 / 75,1 / 46,2 % | 50,0 / 75,8 / 45,9 % |
| Siguiente palabra, chino (modo palabra), primera / en el top 5 | 14,2 / 25,7 % | 13,9 / 25,5 % |
| Siguiente unidad, incluyendo caracteres individuales (3.548) | 20,4 / 35,3 % | 20,4 / 35,9 % |
| Completado chino | 53,4 / 75,2 % | 52,7 / 74,5 % |
| Siguiente palabra, ingles | 21,9 / 41,2 % | 21,6 / 40,3 % |
| Puntuacion: texto web, siguiente unidad es signo (2.191), primera / en el top 5 | 52,5 / 83,6 % | 51,7 / 82,6 % |

Sobre los conjuntos completos de word choice, 5 de 17 suben y 12 bajan, en su mayoria menos de 1 punto; la mayor caida es texto web en ingles (1,1 puntos). Contando como correcto un prefijo mas corto, chino simplificado baja de 86,5 a 84,1 % y el tradicional sube de 86,5 a 88,2 %.

## Requisitos de hardware

- Cabe en CPU y en dispositivos consumer: el archivo ONNX es de 37,5 MB y el modelo declara ~25 M de parametros efectivos, con tabla de memoria de 16 MB en PQ16.
- No se especifican GPU recomendadas ni VRAM minima en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (formato principal publicado) y pesos safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | zhiyi-zhen-feather-E25M | jhu-clsp/mmBERT-small (modelo base) | Otros modelos de IME |
|---|---|---|---|
| Parametros totales | ~89 M (~25 M efectivos segun autor; 32,97 M en metadatos) | No disponible en la informacion | No disponible |
| Contexto | 128 tokens | No disponible | No disponible |
| Tareas | Word choice, composicion de frases, siguiente palabra/caracter, puntuacion | Clasificacion/encoder multilingue | No disponible |
| Licencia | Apache-2.0 | No disponible | No disponible |
| Formato | ONNX 8-bit y safetensors | No disponible | No disponible |

No se dispone de modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados son conjuntos de desarrollo propios, con posible solapamiento con el texto de entrenamiento (hasta ~40 % en chino simplificado en filas con contexto previo); no deben interpretarse como accuracy en texto no visto.
- Contexto limitado a 128 tokens, lo que restringe el texto posterior o previo que puede aprovechar.
- Algunos subconjuntos empeoran respecto a 1222 (v2, v3, v4 de word choice, composicion y siguiente palabra); el mayor retroceso documentado es de 1,1 puntos en texto web en ingles.
- Los signos de puntuacion solo se ofrecen cuando se habilita explicitamente la opcion correspondiente y como unidad completa.
- No se documentan sesgos concretos ni protocolo de mitigacion de alucinacion; el riesgo existe como en cualquier modelo predictivo de texto.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small.
- No se documentan requisitos de hardware ni pruebas de latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E25M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
