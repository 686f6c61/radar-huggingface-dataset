# zhiyi-ime/zhiyi-zhen-mini

## Resumen

Zhiyi Mini-E15M (denominado internamente `zhen-mini-1212`) es un modelo compacto de método de entrada (IME) para chino, ingles y cantonés, desarrollado por Zhiyi IME para su uso en telefonos. Se trata de un encoder ModernBERT de 4 capas y anchura 256 derivado de `jhu-clsp/mmBERT-small`, con pesos cuantizados a 4 bits y una tabla de memoria n-grama compartida de 250.007 filas x 64 valores almacenada como cuantizacion de producto (4 MB). El conjunto de pesos ocupa aproximadamente 12 MB en disco, con unos 12,5 millones de parametros totales segun los metadatos del Hub y un tamanio de repositorio de 0,4 GB.

El modelo resuelve tres tareas propias de un teclado predictivo: seleccion de palabras candidatas (chino simplificado, ingles y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie y Quick), composicion de frases completas a partir de silabas escritas (`qu gong yuan san bu` -> `去公园散步`) y prediccion de siguientes palabras, caracteres o signos de puntuacion. La version 1212 aniadio signos de puntuacion como unidad siguiente en la lista del decodificador, manteniendo intactos el encoder, la cabeza de seleccion de palabras y la tabla n-grama de la version 1203.

Su relevancia radica en el enfoque de eficiencia extrema: un encoder de 4 capas que se ejecuta dos veces con los mismos pesos (encoder en bucle), contexto de 32 tokens, vocabulario de 32.000 tokens y cuantizacion a 4 bits, todo con licencia Apache-2.0 y formato ONNX listo para despliegue en movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT en bucle (4 capas, anchura 256) + decodificador de 2 capas + memoria n-grama con hash |
| Parametros totales | 12.578.433 (metadatos del Hub); ~15 M efectivos + 16 M en tabla n-grama = ~31 M en total |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (pesos), 8 bits (etiqueta), PQ16 para la tabla n-grama |
| Idiomas soportados | Chino (zh), ingles (en), cantonés (yue) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small` y aplica un encoder ModernBERT de 4 capas con anchura 256 que se ejecuta dos veces reutilizando los mismos pesos (encoder en bucle). El vocabulario tiene 32.000 tokens y el contexto maximo es de 32 tokens. La memoria n-grama es una tabla compartida con hash de 250.007 filas x 64 valores, almacenada mediante cuantizacion de producto de 4 MB, que se consulta por filas (pocas por posicion, casi sin computo).

La composicion de frases no usa una cabeza separada: el decodificador dispone de un segundo vector de inicio que, al arrancar con el, lee las silabas codificadas y escribe la frase token a token sobre el mismo vocabulario de 32k, recibiendo en cada paso el estado del encoder de la silaba correspondiente. Solo se permiten los caracteres que cada silaba admite, de modo que la salida siempre coincide con la entrada tecleada.

En la version 1212 solo se entreno adicionalmente el decodificador (dos rondas cortas) para aniadir signos de puntuacion como unidad siguiente; el encoder, la cabeza de seleccion de palabras y la tabla n-grama son identicos bit a bit a los de 1203. La version 1203 entrena el decodificador como modelo de lenguaje y reordena con el las frases compuestas. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Seleccion de palabras candidatas con una puntuacion por candidato en chino simplificado e ingles, y en chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie y Quick.
- Composicion de frases completas a partir de silabas tecleadas (pinyin completo o iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping), con reordenacion posterior por el decodificador como modelo de lenguaje.
- Prediccion de siguientes palabras tras confirmar una palabra, en chino o ingles segun el modo.
- Prediccion de caracteres individuales (`是`, `我`, `的`) cuando se solicita.
- Prediccion de signos de puntuacion como unidad siguiente (`，`, `。`, `？`, `》` tras confirmar en chino; `.`, `,`, `!` tras palabra inglesa), solo cuando se activa con `marks=True`.
- Completado de palabras chinas cuyos primeros caracteres ya estan escritos.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto tambien lee lo que hay despues del cursor (`你的作业｜了吗`).
- Capacidades multilingues limitadas a zh, en y yue.
- No dispone de tool calling, soporte de agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Teclados moviles integrados: el modelo ocupa unos 12 MB en disco y se ejecuta en ONNX, por lo que cabe en el presupuesto de memoria de un teclado de sistema en Android o iOS y ofrece prediccion de siguiente palabra y composicion de frases sin conexion.
- Composicion de frases en pinyin y Zhuyin: el decodificador escribe la frase completa a partir de silabas (`qu gong yuan san bu` -> `去公园散步`) y la reordena como modelo de lenguaje, lo que reduce el numero de pulsaciones frente a un IME basado solo en diccionario.
- Entrada en chino tradicional con Jyutping y Cangjie: cubre usuarios de Hong Kong y Taiwan con metodos de entrada distintos del pinyin, con reordenacion de frases medida en 39,4% (Jyutping) y 70,5% (Zhuyin) sobre texto web neutral.
- Autocompletado de palabras en mitad de una edicion: al situar el cursor dentro del texto, el modelo lee lo que hay despues y propone la unidad que falta, util en editores de notas y aplicaciones de mensajeria.
- Sugerencia de puntuacion en chat: con `marks=True`, tras confirmar una unidad ofrece signos como `？`, `，` o `！` en la misma lista que palabras y caracteres, lo que acelera la escritura conversacional (24,9% de acierto @1 en chat segun la model card).
- Correccion y seleccion de candidatos en entrada mixta chino-ingles: la cabeza de seleccion de palabras puntua candidatos en ambos idiomas, adecuada para usuarios que alternan idiomas en la misma conversacion.
- Prediccion de siguiente palabra en modo ingles: tras confirmar una palabra inglesa propone la siguiente (19,6% @1, 36,6% @5 en la evaluacion del autor), aplicable a teclados en ingles con soporte de chino.

## Benchmarks y rendimiento

Resultados publicados en la model card (PyTorch fp32, tabla como PQ16, beam 12, primeros 5 de la lista; texto web reservado de C4 y LCCC, dialogos de test de LCCC-base y filas inglesas con signo como unidad siguiente):

| Metrica | zhen-mini-1212 | zhen-feather-1212 |
|---|---|---|
| Texto web, siguiente unidad es signo (2.191 filas) @1 / @5 | 48,3 / 82,0% | 51,8 / 83,5% |
| Texto web, signo entre los 5 | 92,4% | 93,3% |
| Texto web, siguiente unidad es palabra o caracter (11.841) @1 / @5 | 12,6 / 26,1% | 14,6 / 28,9% |
| Chat, siguiente unidad es signo (1.026) @1 / @5 | 24,9 / 67,4% | 32,5 / 71,5% |
| Chat, siguiente unidad es palabra o caracter (8.509) @1 / @5 | 10,8 / 25,6% | 13,0 / 29,4% |
| Ingles, signo tras palabra (5.653) @1 / @5 | 51,1 / 80,8% | 56,3 / 84,9% |

Por signo (web, entre los 5): `，` 93,7%, `。` 89,9%, `、` 75,0%, `”` 72,4%, `？` 74,3%, `》` 83,9%, `：` 46,5%, `“` 44,4%, `《` 28,1%. Un signo ocupa la primera posicion en el 12,7% de las filas cuyo siguiente unidad es una palabra.

Comparativa con 1203 sin signos (`marks=False`, por defecto):

| Metrica | zhen-mini-1203 | zhen-mini-1212 |
|---|---|---|
| Siguiente palabra, chino, primero / entre los 5 | 10,6 / 20,9% | 10,6 / 20,0% |
| Siguiente unidad, incluidos caracteres sueltos (3.548) | 15,6 / 30,1% | 16,2 / 30,6% |
| De ellos, caracteres sueltos (1.489) | 24,5 / 45,3% | 26,5 / 47,5% |
| Completado en chino | 47,2 / 69,4% | 45,4 / 68,0% |
| Siguiente palabra, ingles | 19,4 / 36,5% | 19,6 / 36,6% |
| Composicion, texto web neutral, reordenada (w = 1,0) | 47,8% | 47,2% |
| Composicion, chat neutral, reordenada | 38,6% | 38,7% |
| Composicion, pinyin tradicional / Zhuyin / Jyutping, reordenada (w = 0,5) | 43,3 / 70,5 / 39,4% | 42,9 / 70,4 / 39,1% |
| Seleccion de palabras, neutral v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84% | identico (encoder y cabeza de 1203) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Los pesos ocupan unos 12 MB en 4 bits y el repositorio completo 0,4 GB; la tabla n-grama son 4 MB en PQ16.
- GPU recomendadas: no requiere GPU. El modelo esta pensado para CPU de movil y ejecucion en ONNX; cualquier GPU consumer (RTX 4090, RTX 3060, etc.) lo ejecuta con holgura.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: runtime ONNX (libreria declarada en el Hub), con soporte de pesos safetensors y ONNX; el repositorio incluye `example.py` con la API `next_words(..., min_chars=1, marks=True)` y `next_rows.json` con las claves `marks_zh` y `marks_en`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-mini (1212) | 12,58 M totales (~15 M efectivos + 16 M tabla) | 32 tokens | IME: seleccion de palabras, composicion, siguiente unidad | Apache-2.0 | Hugging Face, ONNX |
| zhen-mini-1203 | Misma estructura | 32 tokens | IME sin signos como unidad siguiente | Apache-2.0 | Mismo repositorio (reemplazado) |
| zhen-feather-1212 | No disponible | No disponible | IME, variante de mayor rendimiento segun la model card | No disponible | Referenciado en la model card |
| jhu-clsp/mmBERT-small | No disponible en la informacion | No disponible | Modelo base multilingue (encoder) | No disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Riesgo de alucinacion en composicion: el decodificador escribe la frase a partir de las silabas y la reordena como modelo de lenguaje; la model card reporta un 47,2% de acierto en composicion reordenada sobre texto web neutral, lo que implica que mas de la mitad de las frases no coinciden con la referencia.
- Prediccion de siguiente palabra con acierto bajo: 10,6% @1 en chino y 19,6% @1 en ingles; los signos de puntuacion solo alcanzan el 24,9% @1 en chat.
- Contexto muy limitado: 32 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura linguistica restringida a chino, ingles y cantonés; no hay soporte de otras lenguas.
- Los signos de puntuacion solo se ofrecen si se activan explicitamente (`marks=True`); con el valor por defecto no aparecen.
- La seleccion de palabras de 1212 es identica a la de 1203; no hay mejoras en esa tarea respecto a la version anterior.
- El modelo esta orientado a IME y no a generacion de texto abierta, codigo, matematicas ni razonamiento; no dispone de tool calling ni de capacidades multimodales.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base `jhu-clsp/mmBERT-small` si se redistribuye.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
