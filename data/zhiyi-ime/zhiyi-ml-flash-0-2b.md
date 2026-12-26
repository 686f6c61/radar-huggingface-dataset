# zhiyi-ime/zhiyi-ml-flash-0.2B

## Resumen

Zhiyi Flash-E73M (ml-flash-1222) es un modelo multimodal de entrada de texto (IME, *input method editor*) desarrollado por zhiyi-ime para su proyecto Zhiyi IME. No es un modelo de chat generico: es una red compacta de inferencia disenada para tres tareas concretas de teclado inteligente —seleccion de candidatos (*word choice*), composicion de frases a partir de pinyin o codigos de trazo, y prediccion de la siguiente palabra o unidad de puntuacion— en chino simplificado, chino tradicional, ingles, japones, coreano, vietnamita y cantonés.

El modelo parte de `jhu-clsp/mmBERT-small` (encoder de 8 capas de ModernBERT con anchura 384 y tokenizador de 100.000 tokens) y le anade un decodificador de 6 capas (4 con autoatencion y 2 ligeras con atencion cruzada) y una tabla de memoria de n-gramas con hash compartida de 2.000.003 filas x 64 valores almacenada en cuantizacion de producto (32 MB). Los metadatos del Hub reportan 105.132.145 parametros; el autor describe unos 73 M de parametros efectivos mas 128 M de valores de tabla de n-gramas consultados sin computo (unos 201 M en total, de ahi "E73M", siguiendo la convencion de parametros efectivos de Gemma 3n).

Su relevancia actual radica en que sustituye a `ml-flash-1213` en el mismo repositorio manteniendo exactamente la misma firma de entradas y salidas (las tonos y los dos nuevos codigos son solo valores nuevos de los inputs existentes), de modo que cualquier integracion escrita para 1213 funciona sin cambios. La version 1222 anade pinyin simplificado con tonos tecleados y dos codigos de forma para chino tradicional (Array 30 y Dayi). Se distribuye en un unico archivo ONNX con licencia Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 384) + decodificador de 6 capas (4 con autoatencion, 2 ligeras con atencion cruzada) + tabla compartida de memoria de n-gramas con hash (product quantization PQ16) |
| Parametros totales | 105.132.145 (metadatos Hub); ~201 M segun el autor (~73 M efectivos + 128 M valores de tabla) |
| Parametros activos | No aplica (no es MoE). Parametros efectivos: ~73 M (E73M) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX (grafo de inferencia); tabla de n-gramas en product quantization PQ16 (32 MB). Otros formatos no disponibles |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La red combina tres piezas: un encoder de 8 capas ModernBERT de anchura 384 que conserva 100.000 tokens del tokenizador `jhu-clsp/mmBERT-small`; una tabla compartida de memoria de n-gramas con hash de 2.000.003 filas x 64 valores almacenada como product quantization (32 MB), que solo se consulta mediante lookup (unas pocas filas por posicion, sin practicamente computo); y un decodificador de 6 capas formado por 4 capas con autoatencion seguidas de 2 capas ligeras unicamente con atencion cruzada y bloque feed-forward. Todo el conjunto se empaqueta en un unico archivo ONNX.

El entrenamiento consiste, segun la model card, en una ronda corta adicional de ml-flash-1213 sobre su propia mezcla de datos mas las filas nuevas (tonos en pinyin simplificado, Array 30 y Dayi), seguida de un promedio de pesos 0.7 / 0.3 entre el modelo recien entrenado y 1213, y el re-almacenamiento de la tabla de n-gramas como PQ16. No se indica el numero de tokens totales ni la composicion del dataset, ni si se empleo RLHF o DPO. Los tonos se codifican como id de unidad de la silaba + 3833 x tono (tonos 1-4 y 5 para neutro, parametro `ml.tones` en `config.json`), y los codigos de forma Array 30 y Dayi se anteponen a su marca (`array:` o `dayi:`, parametro `ml.shape_marks`).

## Capacidades

- **Seleccion de candidatos (*word choice*):** puntua una lista de candidatos en chino simplificado (pinyin completo con y sin tonos tecleados), ingles, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japones, coreano y vietnamita.
- **Composicion:** el decodificador escribe la frase token a token a partir de una entrada larga, un caracter por silaba tecleada (en japones, por kana), en chino simplificado, chino tradicional y japones; genera 8 frases con beam 8 y el mismo decodificador, leido como modelo de lenguaje, las reordena.
- **Prediccion de siguientes palabras:** tras confirmar una palabra, para completar otra, en medio del texto (lee tambien el texto posterior al cursor), caracteres sueltos cuando se solicitan y signos de puntuacion (`，` `。` `！` `.` `,` y el resto de marcas de cada idioma) como unidad completa propia.
- **Multilingue:** chino simplificado, chino tradicional, ingles, japonés, coreano, vietnamita y cantonés.
- **No dispone de:** generacion libre de texto conversacional, vision, audio, tool calling, function calling, razonamiento multimano ni modo de pensamiento. Las etiquetas think no aparecen en la model card.

## Casos de uso

- **Integracion en un IME de escritorio o movil:** el modelo resuelve las tres llamadas de un metodo de entrada moderno (puntuacion de candidatos, composicion de frases y siguiente palabra) en un unico grafo ONNX, lo que reduce el numero de archivos y latencias de cambio de contexto a desplegar en el cliente.
- **Escritura rapida en chino simplificado con pinyin completo:** al admitir tonos tecleados (`shi4 jian4` -> `事件` frente a `shi2 jian1` -> `时间`), desambigua homofonos en entradas de varios caracteres donde el pinyin sin tonos es ambiguo.
- **Entrada en chino tradicional por codigos de forma:** los usuarios de Cangjie, Quick, Array 30 y Dayi obtienen candidatos ordenados por contexto; Array 30 sube del 54.9% (orden bruto de la tabla) al 88.1% y Dayi del 57.6% al 88.1% en el conjunto de prueba de 3.000 filas por codigo.
- **Composicion de frases largas en chino y japones:** para entradas de pinyin o kana que superan la longitud de una palabra, el decodificador escribe frases completas con beam 8 y las reordena, util en teclados de movil donde el usuario teclea una idea entera antes de confirmar.
- **Prediccion de siguiente unidad y puntuacion:** al predecir tambien signos de puntuacion como unidad completa, se puede ofrecer la coma o el punto como primer candidato en el idioma activo (en vietnamita, la marca queda primera en el 53.8% de los casos y entre las 5 primeras en el 82.9%).
- **Prediccion de siguiente palabra en contexto bilingue:** lee tanto el texto anterior como el posterior al cursor, por lo que sirve para completar palabras en textos mixtos chino-ingles (22.6% primera opcion en ingles) o en chino tradicional (13.9%).
- **Deteccion de idioma/codigo de entrada en un IME multi-teclado:** el modelo cubre los siete idiomas y variantes en una sola red, lo que permite mantener un unico binario ONNX para todos los esquemas de teclado.

## Benchmarks y rendimiento

Los datos publicados comparan ml-flash-1222 con su predecesor ml-flash-1213 en PyTorch fp32 con la tabla almacenada como PQ16. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de LLM: las metricas son internas de tareas de IME.

| Tarea (PyTorch, tabla PQ16) | ml-flash-1213 | ml-flash-1222 |
|---|---|---|
| Word choice, pinyin simplificado completo, palabras y pares (4.719): sin tonos / toda silaba con tono | 90.9 / 91.6% | 91.0 / 91.9% |
| Word choice, entrada larga (1.345): sin tonos / toda silaba con tono | 87.2 / 88.5% | 86.8 / 88.7% |
| Composicion, pinyin largo (3.000), frase completa: sin tonos / toda silaba / la mitad | 60.3 / 62.6 / 55.1% | 59.7 / 64.1 / 58.3% |
| Word choice Array 30 (3.000 filas, primer candidato correcto) | 86.4% | 88.1% |
| Word choice Dayi (3.000 filas) | 88.2% | 88.1% |
| Word choice Cangjie 5 (3.000 filas, referencia) | 94.5% | 94.4% |
| Word choice Quick 3 (3.000 filas, referencia) | 77.8% | 78.2% |
| Word choice neutral v2 / v3 / v4 / v5 | 94.09 / 94.02 / 91.79 / 74.67% | 93.99 / 94.03 / 91.78 / 75.04% |
| Composicion reordenada, web / chat | 55.5 / 44.6% | 56.0 / 44.8% |
| Composicion reordenada, pinyin tradicional / Zhuyin / Jyutping | 53.1 / 78.2 / 49.5% | 53.5 / 78.4 / 49.2% |
| Siguiente palabra, chino, primera / entre las 5 | 14.2 / 26.6% | 14.0 / 26.4% |
| Siguiente unidad, incluidos caracteres sueltos, primera / entre las 5 | 19.7 / 35.4% | 19.5 / 35.3% |
| Completado en chino, primera / entre las 5 | 55.0 / 77.4% | 54.6 / 77.5% |
| Siguiente palabra, ingles, primera / entre las 5 | 22.4 / 41.8% | 22.6 / 42.0% |
| Siguiente palabra, chino tradicional, primera / entre las 5 | 13.5 / 24.5% | 13.9 / 24.6% |
| Siguiente palabra, japones, primera / entre las 5 | 14.8 / 27.0% | 14.4 / 26.7% |
| Puntuacion, vietnamita, primera / entre las 5 | 56.0 / 84.2% | 53.8 / 82.9% |

En los conjuntos completos de word choice (23 tareas), 10 mejoran y 8 empeoran, ninguna por mas de 0.5 puntos. El coste computacional por fila y la velocidad son los de 1213, ya que el grafo es identico.

## Requisitos de hardware

- **VRAM estimada:** no disponible en la informacion proporcionada. Por tamano (105 M parametros en los metadatos del Hub, ~73 M efectivos) y ejecucion como ONNX, la huella de pesos es del orden de cientos de MB, muy por debajo de cualquier GPU moderna.
- **GPU recomendadas:** no disponibles. Cualquier GPU con soporte ONNX Runtime deberia ser suficiente; el repositorio no lista GPU especificas (A100, H100, RTX 4090 u otras).
- **GPU de consumo:** el modelo esta disenado para ejecutarse en cliente (teclado), por lo que el despliegue tipico es en CPU o en hardware movil, no en GPU dedicada.
- **Opciones de despliegue:** ONNX Runtime (es la libreria declarada, `library_name: onnx`); el repositorio incluye tambien pesos en safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles. La model card indica que el coste por fila y la velocidad son identicos a ml-flash-1213 (el grafo no cambia), pero no publica cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ml-flash-0.2B (ml-flash-1222) | 105,1 M (metadata Hub); ~73 M efectivos + 128 M tabla | No disponible | Word choice, composicion y siguiente palabra para IME (7 idiomas) | Apache 2.0 | Hugging Face, ONNX + safetensors |
| zhiyi-ml-flash-1213 | No disponible | No disponible | Igual, sin tonos en pinyin simplificado ni Array 30/Dayi | Apache 2.0 | Historial del mismo repo |
| jhu-clsp/mmBERT-small (modelo base) | No disponible en la informacion | No disponible | Encoder multilingue de proposito general | No disponible en la informacion | Hugging Face |

No se dispone de datos sobre modelos de IME comparables de otros autores en la informacion proporcionada; no se han localizado benchmarks publisados frente a alternativas.

## Limitaciones y advertencias

- **Alcance funcional acotado:** no es un modelo de generacion libre; solo resuelve las tres tareas declaradas (word choice, composicion, siguiente unidad). No soporta tool calling, agentes ni razonamiento multi-paso.
- **Riesgo de alucinacion en composicion:** los resultados de composicion de frases largas son moderados (60% sin tonos, 64.1% con todas las silabas tonadas, 44.8% reordenado en chat), por lo que el decodificador puede proponer frases gramaticales pero semanticamente incorrectas.
- **Prediccion de siguiente palabra de baja precision:** la primera opcion acierta solo en el 13.9% (chino tradicional) al 22.6% (ingles); conviene presentar varias candidaturas y no mostrar solo la primera.
- **Degradacion por variante de entrada:** Jyutping (49.2% reordenado) y Quick 3 (78.2% en word choice) son los esquemas con peores resultados; Dayi no mejora respecto a 1213 (88.1% frente a 88.2%).
- **Idiomas no cubiertos:** no se declara soporte para el resto de idiomas con escritura distinta; solo los siete listados.
- **Contexto no documentado:** la model card no publica la longitud de contexto, lo que impide dimensionar entradas muy largas en produccion.
- **Licencia:** Apache 2.0 permite uso comercial y modificacion, siempre que se conserve el aviso de licencia y atribucion; el modelo base (`jhu-clsp/mmBERT-small`) impone sus propias condiciones, que no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-0.2B
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Organizacion zhiyi-ime en Hugging Face: https://huggingface.co/zhiyi-ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
