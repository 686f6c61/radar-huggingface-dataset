# zhiyi-ime/zhiyi-ml-flash-E73M

## Resumen

Zhiyi Flash-E73M (ml-flash-1222) es un modelo multilingue disenado especificamente para motores de entrada de texto (IME, input method editor) y desarrollado por el proyecto Zhiyi IME, publicado en Hugging Face bajo el identificador `zhiyi-ime/zhiyi-ml-flash-E73M`. No es un modelo generativo de proposito general: es una red de clasificacion y puntuacion de candidatos que resuelve tres tareas concretas de un IME moderno, la eleccion de palabra entre candidatos, la composicion de frases largas a partir de silabas tecleadas y la prediccion de la siguiente palabra o signo de puntuacion.

El modelo parte del encoder `jhu-clsp/mmBERT-small` (8 capas ModernBERT de anchura 384, con un tokenizador reducido a 100.000 tokens) y le anade una cabeza de eleccion de palabra, una tabla de memoria de n-gramas con hash compartida (2.000.003 filas x 64 valores almacenados como product quantization, 32 MB) y un decodificador de 6 capas (4 con self-attention y 2 ligeras con cross-attention y feed-forward). El autor distingue entre parametros efectivos (unos 73 M, la red que se ejecuta) y el total con la tabla de n-gramas (unos 201 M), de ahi la nomenclatura E73M seguida de la convencion de Gemma 3n.

La relevancia actual del modelo radica en su cobertura linguistica y en su empaquetado: cubre chino simplificado (pinyin completo con o sin tonos tecleados), chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japones, coreano y vietnamita, con prediccion de siguiente palabra y de signos de puntuacion, y se distribuye en un unico archivo ONNX con licencia Apache 2.0. La version 1222 sustituye a ml-flash-1213 manteniendo exactamente las mismas entradas y salidas, por lo que los integradores pueden actualizar sin cambiar codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (base `jhu-clsp/mmBERT-small`, 8 capas, anchura 384) + cabeza de eleccion de palabra + tabla de n-gramas con hash compartida (product quantization) + decodificador de 6 capas (4 con self-attention, 2 ligeras con cross-attention y feed-forward) |
| Parametros totales | Aproximadamente 201 M con la tabla de n-gramas; 105.132.145 segun los metadatos del Hub |
| Parametros activos | Aproximadamente 73 M efectivos (red ejecutada) + 128 M valores de tabla consultados por filas |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Tabla de n-gramas almacenada como PQ16 (product quantization, 32 MB); pesos exportados a ONNX y safetensors (precision de inferencia no especificada) |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un solo archivo) y safetensors |

## Arquitectura y entrenamiento

La red se compone de tres bloques dentro de un unico grafo ONNX. Primero, un encoder de 8 capas ModernBERT de anchura 384 procedente de mmBERT-small, cuyo tokenizador se recorta a los 100.000 tokens mas relevantes. Segundo, una cabeza de clasificacion que asigna una puntuacion a cada candidato de palabra, alimentada tambien por una tabla de memoria de n-gramas con hash compartida entre idiomas (2.000.003 filas x 64 valores, almacenada como product quantization de 16 bits, 32 MB), que solo se consulta en unas pocas filas por posicion y por tanto aporta capacidad de memorizacion con coste computacional casi nulo. Tercero, un decodificador de 6 capas, 4 con self-attention y 2 ligeras con cross-attention y bloque feed-forward, que genera la composicion escrita token a token cuando la entrada tecleada es larga.

El decodificador realiza busqueda por haz de tamano 8 para producir 8 frases candidatas y, a continuacion, el mismo decodificador leido como modelo de lenguaje las reordena. La tarea de eleccion de palabra puntua candidatos en chino simplificado (pinyin completo con o sin tonos), chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japones, coreano y vietnamita. Los tonos tecleados se codifican como identificador de unidad mas 3833 por el tono (tonos 1 a 4 y 5 para el tono neutro, segun `ml.tones` en `config.json`), y los codigos de forma Array 30 y Dayi se introducen tras las marcas `array:` y `dayi:` (`ml.shape_marks`).

En cuanto al entrenamiento, la informacion disponible indica que ml-flash-1222 se obtuvo entrenando una ronda corta adicional de ml-flash-1213 sobre su propia mezcla de datos mas las nuevas filas (tonos de pinyin simplificado, Array 30 y Dayi) y promediando los pesos 0.7 / 0.3 con los de 1213. No se detalla en la informacion proporcionada el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Eleccion de palabra con una puntuacion por candidato en chino simplificado (pinyin completo, con o sin tonos tecleados), chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japones, coreano y vietnamita.
- Composicion de frases largas: el decodificador escribe una frase token a token, un caracter por silaba tecleada (en japones, por kana), en chino simplificado, chino tradicional y japones, con haz de 8 y reordenacion posterior por el mismo decodificador usado como modelo de lenguaje.
- Prediccion de siguiente palabra en los seis idiomas, tras confirmar una palabra, para completar una palabra o a mitad de texto (leyendo tambien el texto posterior al cursor).
- Prediccion de caracteres individuales sueltos cuando se solicita.
- Prediccion de signos de puntuacion de cada idioma (`，`, `。`, `！`, `.`, `,` y el resto) como unidad completa y autonoma.
- Clasificacion de texto (pipeline `text-classification` en el Hub).
- Integracion directa en el IME Zhiyi mediante una unica entrada ONNX, con entradas y salidas compatibles con la version 1213.
- Capacidades de agente, tool calling, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Eleccion de candidatos en un IME de pinyin simplificado: el modelo puntua cada candidato para una secuencia tecleada, con independencia de si el usuario marca tonos o no; en las pruebas de palabras y pares ronda el 91% de acierto, lo que lo hace adecuado para un motor de escritura chino de escritorio o movil.
- Soporte de chino tradicional con multiples sistemas de codificacion: un IME que deba aceptar Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi puede usar el mismo modelo para puntuar candidatos, con marcas `array:` y `dayi:` para los codigos de forma, y precisiones entre el 78% y el 94% segun el codigo.
- Composicion de entradas largas de pinyin: cuando el usuario teclea una frase completa antes de confirmar, el decodificador con haz de 8 genera la frase completa y la reordena; en el conjunto de pinyin largo con tonos tecleados alcanza el 64,1%.
- Prediccion de siguiente palabra y autocompletado en barras de busqueda, chats y editores: tras confirmar una palabra, el modelo propone la siguiente o completa la actual, e incluye caracteres sueltos cuando se le pide, lo que permite autocompletado de baja latencia dentro del propio IME.
- Prediccion de signos de puntuacion: en vietnamita y en el resto de idiomas, el modelo puede proponer comas, puntos y signos locales como unidad siguiente, lo que facilita la escritura rapida sin cambiar de capa de teclado.
- IMEs multilingues embebidos en dispositivos de gama baja: al tratarse de un unico archivo ONNX con unos 73 M de parametros efectivos y una tabla de n-gramas de 32 MB consultada por filas, el coste computacional por pulsacion es bajo y cabe en CPU o GPU integrada.
- Actualizacion sin cambios de codigo en integraciones existentes: al mantener las mismas entradas y salidas que ml-flash-1213 (los tonos y los dos codigos nuevos son valores de entradas ya existentes), un cliente escrito para 1213 puede adoptar 1222 directamente para ganar cobertura de tonos y de codigos de forma.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (PyTorch fp32, tabla de n-gramas como PQ16):

| Prueba | ml-flash-1213 | ml-flash-1222 |
|---|---|---|
| Eleccion de palabra, palabras y pares (4.719), sin tonos / con todos los tonos | 90,9 / 91,6 % | 91,0 / 91,9 % |
| Eleccion de palabra, entrada larga (1.345), sin tonos / con todos los tonos | 87,2 / 88,5 % | 86,8 / 88,7 % |
| Composicion, pinyin largo (3.000), frase completa: sin tonos / todos / aprox. la mitad | 60,3 / 62,6 / 55,1 % | 59,7 / 64,1 / 58,3 % |
| Eleccion de palabra, Array 30 (3.000 filas) | 86,4 % | 88,1 % |
| Eleccion de palabra, Dayi (3.000 filas) | 88,2 % | 88,1 % |
| Eleccion de palabra, Cangjie 5 (comparacion) | 94,5 % | 94,4 % |
| Eleccion de palabra, Quick 3 (comparacion) | 77,8 % | 78,2 % |
| Eleccion de palabra, neutral v2 / v3 / v4 / v5 | 94,09 / 94,02 / 91,79 / 74,67 % | 93,99 / 94,03 / 91,78 / 75,04 % |
| Composicion reordenada, web / chat | 55,5 / 44,6 % | 56,0 / 44,8 % |
| Composicion reordenada, pinyin tradicional / Zhuyin / Jyutping | 53,1 / 78,2 / 49,5 % | 53,5 / 78,4 / 49,2 % |
| Siguiente palabra, chino, primera / en el top 5 | 14,2 / 26,6 % | 14,0 / 26,4 % |
| Siguiente unidad (incluidos caracteres sueltos), primera / top 5 | 19,7 / 35,4 % | 19,5 / 35,3 % |
| Completado en chino | 55,0 / 77,4 % | 54,6 / 77,5 % |
| Siguiente palabra, ingles | 22,4 / 41,8 % | 22,6 / 42,0 % |
| Siguiente palabra, chino tradicional | 13,5 / 24,5 % | 13,9 / 24,6 % |
| Siguiente palabra, japones | 14,8 / 27,0 % | 14,4 / 26,7 % |
| Puntuacion, vietnamita, primera / en el top 5 | 56,0 / 84,2 % | 53,8 / 82,9 % |

Como referencia de eleccion de palabra con tabla de codigos, el autor indica que el orden de la tabla de codigos obtiene el 54,9% en Array 30, el 57,6% en Dayi, el 67,4% en Cangjie 5 y el 39,1% en Quick 3. En los conjuntos completos de eleccion de palabra (23 en total), 10 suben y 8 bajan, ninguna en mas de 0,5 puntos. No hay datos de MMLU, HumanEval ni GSM8K: el modelo no es un LLM de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con unos 73 M de parametros efectivos y una tabla de n-gramas de 32 MB almacenada como PQ16, el modelo es de categoria muy ligera y esta pensado para ejecutarse en CPU o GPU integrada dentro de un IME.
- GPU recomendadas: no se indica ninguna en la informacion proporcionada; por su tamano y su empaquetado en ONNX, cualquier GPU consumer (incluidas RTX 4090 y anteriores) es sobrada, y el escenario habitual es CPU.
- Cabida en GPU consumer: si, con margen amplio en cualquier GPU consumer actual; el cuello de botella es mas bien la latencia por pulsacion que la memoria.
- Opciones de despliegue: inferencia ONNX Runtime (el repositorio se etiqueta como `onnx`), o carga en PyTorch si se usan los pesos safetensors; el proyecto Zhiyi IME lo integra directamente como grafo ONNX.
- Latencia y throughput: no se publican numeros concretos; la model card afirma que el coste computacional por fila y la velocidad son los mismos que en ml-flash-1213, al compartir grafo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Zhiyi Flash-E73M (ml-flash-1222) | ~73 M efectivos, ~201 M con tabla de n-gramas | No disponible | Eleccion de palabra, composicion y siguiente palabra para IME en 6 idiomas | Apache 2.0 |
| Zhiyi Flash-E73M (ml-flash-1213) | Misma arquitectura y tamano | No disponible | Igual, sin tonos en pinyin simplificado ni Array 30/Dayi | Apache 2.0 |
| `jhu-clsp/mmBERT-small` | Modelo base del encoder | No disponible | Encoder multilingue de proposito general | No disponible en la informacion proporcionada |

No se dispone de modelos directamente comparables de otros autores con la misma tarea especifica de IME multilingue en la informacion proporcionada; dentro del catalogo del autor, ml-flash-1222 sustituye a ml-flash-1213, que permanece en el historial del repositorio. Frente al encoder base, la diferencia no es de escala sino de tareas: mmBERT-small no incorpora cabeza de eleccion de candidatos, decodificador de composicion ni memoria de n-gramas.

## Limitaciones y advertencias

- No es un modelo de proposito general: no realiza generacion libre, razonamiento, matematicas, codigo ni vision; usarlo fuera del ambito de un IME no tiene sentido.
- Riesgo de alucinacion acotado pero real en composicion: el decodificador genera frases token a token a partir del pinyin tecleado y la reordenacion mitiga, no elimina, errores de segmentacion o de caracter cara a caracter.
- Rendimiento dependiente del idioma y del codigo de entrada: la precision cae notablemente en entrada larga sin tonos (59,7% en composicion de pinyin largo) y en siguientes palabras de chino tradicional (13,9%) o japones (14,4%), frente al ~91% en eleccion de palabra de palabras y pares.
- En algunas tareas la version 1222 empeora ligeramente respecto a 1213 (por ejemplo, punteado vietnamita 56,0 -> 53,8% en primera posicion, o eleccion de palabra en entrada larga sin tonos 87,2 -> 86,8%).
- Requiere respetar la convencion de entrada de las novedades: los tonos van codificados como identificador de unidad mas 3833 por tono y los codigos Array 30 y Dayi detras de las marcas `array:` y `dayi:`; no hacerlo produce resultados incorrectos.
- El tokenizador se recorta a 100.000 tokens, por lo que caracteres fuera de ese vocabulario pueden degradar la calidad.
- La longitud de contexto no se especifica y la prediccion de siguiente palabra lee el texto posterior al cursor, por lo que entradas muy largas pueden sufrir truncado segun la implementacion del integrador.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y sin restricciones de tipo copyleft; conviene conservar el aviso de licencia en la distribucion.
- La model card indica que la tabla de n-gramas se almacena como PQ16; si se reentrena o se reconvierte a otra precision conviene reverificar las metricas, que se publican para PyTorch fp32 con tabla PQ16.
- No hay informacion sobre sesgos demograficos o de dominio; al entrenar principalmente sobre texto web chino, la cobertura de jerga, nombres propios locales y dominios tecnicos puede ser irregular.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Catalogo de modelos Zhiyi: https://huggingface.co/zhiyi-ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
