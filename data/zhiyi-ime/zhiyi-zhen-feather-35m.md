# zhiyi-ime/zhiyi-zhen-feather-35M

## Resumen

Zhiyi Feather-E25M (denominado `zhen-feather-1222`) es un modelo especializado en métodos de entrada (IME) para chino y ingles, desarrollado por zhiyi-ime como componente del proyecto Zhiyi IME. Resuelve tres tareas propias de un motor de entrada: seleccion de palabras candidatas (word choice), composicion de frases completas a partir de silabas tecleadas y prediccion de la siguiente palabra o caracter. Su relevancia radica en que cubre tanto chino simplificado (pinyin con y sin tonos) como chino tradicional con multiples esquemas codificados (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), ademas de ingles.

El modelo deriva de `jhu-clsp/mmBERT-small` y se distribuye en un unico archivo de 37,5 MB, con unos 32,97 millones de parametros totales en los pesos. El autor describe unos 25 millones de parametros efectivos en la red que se ejecuta mas una tabla de memoria n-grama de 64 millones de valores (1.000.003 filas x 64, cuantizada en PQ16), lo que da un total aproximado de 89 millones de entradas. La arquitectura combina 8 capas de ModernBERT de anchura 256 con contexto de 128 tokens y un decodificador de 4 capas de anchura 384, con un vocabulario de 32.000 tokens.

La ultima version, fechada el 22 de diciembre de 2026, anade pinyin simplificado con tonos tecleados y dos codigos de forma tradicional nuevos (Array 30 y Dayi). El modelo se publica bajo licencia Apache 2.0 con pesos en ONNX y safetensors, y es compatible a nivel de interfaz con la version anterior `zhen-feather-1212`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decodificador de 4 capas y anchura 384; memoria n-grama con hash compartida |
| Parametros totales | 32.967.361 (metadatos del Hub); el autor indica ~25 M efectivos + tabla n-grama de 64 M valores, ~89 M en total |
| Parametros activos | No aplica (no es MoE); ~25 M efectivos en la red que se ejecuta, la tabla n-grama solo se consulta |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Cuantizacion de 8 bits (tag `8-bit`); tabla n-grama almacenada como product quantization PQ16 |
| Idiomas soportados | Chino (`zh`), ingles (`en`), cantonés (`yue`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors (repo de 0,8 GB; archivo principal de 37,5 MB) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small` y emplea un codificador estilo ModernBERT de 8 capas con anchura 256 que lee ventanas de 128 tokens. Sobre esa representacion se monta un decodificador de 4 capas y anchura 384 con vocabulario de 32.000 tokens, encargado de la composicion de frases y de la prediccion de siguientes unidades. Adicionalmente, una tabla de memoria n-grama con hash (1.000.003 filas x 64 valores, almacenada como product quantization de 16 subvectores) se consulta por filas en cada posicion, con un coste computacional minimo. El numero de vocabulario y la tabla permiten codificar pinyin completo con o sin tonos, iniciales, Zhuyin con tonos, Jyutping y codigos de forma tradicional como Cangjie, Quick, Array 30 y Dayi.

El entrenamiento de la version 1222 consistio en una ronda adicional sobre la mezcla de datos propia de 1212 ampliada con las nuevas filas (pinyin simplificado con tonos, Array 30 y Dayi), seguida de un promedio de pesos 0,7 / 0,3 con 1212. La tabla n-grama se volvio a almacenar como PQ16. La model card no detalla el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Las pruebas de evaluacion reportadas se realizaron en PyTorch fp32 con la tabla en PQ16, y las filas de prueba de Array 30 y Dayi proceden de texto web de FineWeb-2 (`cmn_Hani`, split de test).

## Capacidades

- Seleccion de palabras (word choice): puntua cada candidato para chino simplificado (pinyin completo con o sin tonos), ingles, y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi.
- Composicion de frases: a partir de silabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping) genera la frase completa y la reordena como modelo de lenguaje. Ejemplos de la model card: `qu gong yuan san bu` produce `去公园散步`.
- Prediccion de siguientes palabras: propone la siguiente palabra o caracter tras confirmar una unidad, en modo chino (palabras chinas) o ingles (palabras inglesas).
- Sugerencia de signos de puntuacion como siguiente unidad (`,`, `。`, `?`, `.`, `,`, `!` segun el idioma de la ultima confirmacion).
- Autocompletado de palabras chinas parcialmente tecleadas y relleno de huecos en mitad del texto leyendo tambien el contenido posterior al cursor (`你的作业|了吗`).
- Soporte de tonos en pinyin simplificado: tonos 1-4 y 5 para tono neutro, codificados como id de unidad mas 3833 x tono.
- Multilingue: chino simplificado, chino tradicional, cantonés e ingles.
- No se mencionan capacidades de tool calling, uso de agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Teclado de escritorio integrado en sistema operativo: el modelo puede seleccionar palabras candidatas en tiempo real para pinyin sin tonos o con tonos y para esquemas tradicionales, con un archivo de 37,5 MB y 25 M de parametros efectivos que se ejecuta en CPU sin GPU dedicada.
- Composicion de frases en pinyin: a partir de silabas tecleadas como `w m ming tian jian` genera `我们明天见`; adecuado para usuarios que teclean pinyin completo sin seleccionar caracter a caracter.
- Entrada de chino tradicional con codigos de forma: soporta Cangjie, Quick, Array 30 y Dayi en seleccion de palabras, con precision reportada del 94,3 % (Cangjie 5) y 88 % (Array 30 y Dayi) en el primer candidato.
- Entrada en cantonés con Jyutping: la composicion y seleccion de palabras soportan Jyutping y el modelo incluye `yue` entre sus idiomas.
- Prediccion de siguiente palabra en moviles: el decodificador propone la siguiente palabra o incluso signos de puntuacion tras cada confirmacion, util para teclados moviles que ofrecen sugerencias en la barra superior.
- Relleno de texto en mitad de linea: permite completar texto con el cursor dentro de una frase leyendo el contexto posterior al cursor, util en editores o correccion de texto.
- Evaluacion comparativa de motores de IME: dada la cantidad de conjuntos de prueba publicados en la model card y la compatibilidad de interfaz con 1212, sirve como linea base reproducible para investigacion en entrada de texto chino.

## Benchmarks y rendimiento

Resultados de la model card (PyTorch fp32, tabla n-grama en PQ16), comparando `zhen-feather-1222` con su predecesor `zhen-feather-1212`:

| Prueba | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|
| Seleccion de palabras, palabras y pares (4.719), sin tonos | 90,8 % | 90,7 % |
| Seleccion de palabras, palabras y pares (4.719), todas las silabas con tono | 91,2 % | 92,6 % |
| Seleccion de palabras, entrada larga (1.345), sin tonos | 85,2 % | 85,8 % |
| Seleccion de palabras, entrada larga (1.345), con tonos | 86,9 % | 88,2 % |
| Composicion, pinyin largo (3.000), frase completa, sin tonos | 59,3 % | 60,0 % |
| Composicion, pinyin largo (3.000), frase completa, todas con tono | 64,9 % | 65,9 % |
| Array 30 (3.000 filas), primer candidato | 84,4 % | 88,4 % |
| Dayi (3.000 filas), primer candidato | 87,0 % | 88,6 % |
| Cangjie 5 (3.000 filas), primer candidato | 94,3 % | 94,2 % |
| Quick 3 (3.000 filas), primer candidato | 76,3 % | 77,4 % |
| Seleccion de palabras neutral v4 / v5 | 92,56 / 72,49 % | 92,58 / 72,80 % |
| Composicion reordenada, web / chat | 56,7 / 46,3 % | 57,4 / 46,2 % |
| Siguiente palabra, chino (modo palabra), primero / en el top 5 | 13,9 / 25,9 % | 14,2 / 25,7 % |
| Siguiente unidad, incluye caracteres individuales (3.548) | 20,3 / 35,5 % | 20,4 / 35,3 % |
| Completado de chino | 53,5 / 75,2 % | 53,4 / 75,2 % |
| Siguiente palabra, ingles | 22,0 / 41,4 % | 21,9 / 41,2 % |
| Puntuacion: siguiente unidad es marca (2.191), primero / top 5 | 51,8 / 83,5 % | 52,5 / 83,6 % |

El autor indica que, en los conjuntos completos de seleccion de palabras, 13 de 17 metricas mejoran y 4 empeoran, ninguna en mas de 0,3 puntos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de proposito general, que no son aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 37,5 MB y el repo completo 0,8 GB, por lo que la inferencia cabe holgadamente en memoria de cualquier GPU consumer; con el modelo en ONNX de 8 bits, el peso residente es inferior a 50 MB.
- Ejecucion en CPU: el autor no detalla requisitos, pero los 25 M de parametros efectivos y la consulta puntual a la tabla n-grama permiten inferencia en CPU sin GPU dedicada.
- GPU recomendadas: no se indican en la informacion disponible; por tamano, no requiere GPUs de datacenter como A100 o H100.
- Opciones de despliegue: el repo se publica como libreria ONNX y con safetensors; la model card no menciona vLLM, llama.cpp, Ollama ni TGI. Se recomienda ONNX Runtime para la ruta principal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada. La comparativa mas cercana disponible es frente a la version anterior del propio modelo:

| Caracteristica | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|
| Pinyin simplificado con tonos | No entrenado (solo via vectores de Zhuyin) | Soportado |
| Array 30 / Dayi | No soportado (sin marca) | Soportado (`array:`, `dayi:`) |
| Seleccion de palabras simplificado con tonos | 91,2 % | 92,6 % |
| Array 30 primer candidato | 84,4 % | 88,4 % |
| Dayi primer candidato | 87,0 % | 88,6 % |
| Interfaz de entrada/salida | Base | Identica a 1212 |
| Licencia | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la model card; el modelo entrena sobre texto web (FineWeb-2 en las pruebas de Array 30 y Dayi), por lo que puede heredar los sesgos de ese corpus.
- Alucinacion: al tratarse de un modelo de IME con reordenacion de frases, genera composiciones que deben validarse con la reordenacion como modelo de lenguaje; la precision de composicion de frases completas es del 60-66 % segun las pruebas, por lo que no es fiable como generador de texto libre.
- Limitaciones de contexto: ventana fija de 128 tokens; tareas de relleno en mitad de texto solo leen el contexto inmediato posterior al cursor.
- Idioma: cubre chino simplificado, chino tradicional, cantonés e ingles; no esta orientado a otros idiomas.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial.
- Produccion: la versiom 1222 mantiene la interfaz de 1212, pero el archivo de pesos cambia; las metricas de la model card son de pruebas en PyTorch con PQ16, no de la ruta ONNX de 8 bits, por lo que el rendimiento desplegado puede diferir.
- El modelo base es `jhu-clsp/mmBERT-small`, por lo que sus restricciones y sesgos pueden propagarse al modelo afinado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-35M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
