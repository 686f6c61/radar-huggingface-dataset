# zhiyi-ime/zhiyi-zhen-feather-E28M

## Resumen

Zhiyi Zhen Feather E28M (denominado en la model card como zhen-feather-1222, de la familia E25M) es un modelo para sistemas de entrada de texto (IME) chino e inglés desarrollado por zhiyi-ime para el proyecto Zhiyi IME. Resuelve tres tareas concretas de un método de entrada: selección de candidatos (word choice), composición de frases completas a partir de sílabas tecleadas y predicción de la siguiente palabra o unidad, incluyendo signos de puntuación.

El modelo se distribuye en un único archivo de 37,5 MB (repositorio de 0,8 GB) y combina 8 capas ModernBERT de anchura 256 con un decodificador de 4 capas de anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria de n-gramas con hash compartida (1.000.003 filas × 64, almacenada como cuantización de producto PQ16, 16 MB). Los metadatos del Hub reportan 32.967.361 parámetros de pesos, mientras que la model card declara unos 25 M efectivos más 64 M de valores de tabla de búsqueda (aproximadamente 89 M en total).

Su relevancia radica en que cubre pinyin simplificado (con y sin tonos), pinyin tradicional, Zhuyin, Jyutping y múltiples códigos de forma (Cangjie, Quick, Array 30 y Dayi, estos dos últimos nuevos en la versión 1222) dentro de un modelo lo bastante pequeño para ejecutarse en entornos de escritorio o móviles, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-small (8 capas, anchura 256) + decodificador de 4 capas (anchura 384) + tabla de memoria de n-gramas con hash compartida |
| Parámetros totales | 32.967.361 (metadatos Hub); ~89 M en total según la model card (~25 M efectivos + 64 M de valores de tabla) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | 8-bit (tag `8-bit`); tabla de n-gramas almacenada como cuantización de producto PQ16; pesos en fp32 en PyTorch según la model card |
| Idiomas soportados | Chino (zh), inglés (en), cantonés Yue (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo parte de la base `jhu-clsp/mmBERT-small` (variante cuantizada de 8 bits) y le añade un decodificador de 4 capas de anchura 384 y una tabla de memoria de n-gramas con hash de 1.000.003 filas × 64, almacenada con cuantización de producto PQ16 (16 MB). El vocabulario es de 32.000 tokens y la ventana de contexto de 128 tokens. La codificación de sílabas usa una unidad de identificación por sílaba más 3833 × tono (tonos 1-4, o 5 para el tono neutro).

El entrenamiento de la versión 1222 partió de los pesos de 1212, con una ronda adicional sobre su mezcla propia más las filas nuevas (tonos de pinyin simplificado, códigos Array 30 y Dayi), y después se aplicó un promediado de pesos 0,7 / 0,3 con el modelo 1212. La tabla de n-gramas se volvió a almacenar como PQ16. La model card no detalla el número total de tokens de entrenamiento ni la composición completa del dataset, aunque sí menciona que los conjuntos de prueba para Array 30 y Dayi se extrajeron de FineWeb-2 (subconjunto `cmn_Hani`). No se indica el uso de RLHF ni DPO.

Innovaciones técnicas destacables: marcas de código en la entrada para códigos de forma sin marca en Cangjie/Quick (`array:` y `dayi:`), lectura de tonos tipados en pinyin simplificado, capacidad de rellenar huecos en mitad del texto leyendo lo que hay tras el cursor, y la propia tabla de n-gramas con hash que se consulta solo en unas pocas filas por posición con coste de cómputo casi nulo.

## Capacidades

- Selección de palabras (word choice): puntuación por candidato para chino simplificado, pinyin completo con y sin tonos, inglés, chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi.
- Composición de frases (sentence composition): genera la frase completa a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping) y reordena las frases generadas como modelo de lenguaje.
- Predicción de la siguiente palabra (next word) en modo chino e inglés, incluyendo caracteres sueltos cuando se solicitan.
- Predicción de signos de puntuación como siguientes unidades (chino: `，。？》`; inglés: `.,!`).
- Completado de palabras chinas cuyo prefijo ya está tecleado.
- Rellenado de huecos en mitad del texto, leyendo el contexto posterior al cursor.
- Memoria de n-gramas con hash para predicción de siguiente unidad y puntuación.
- Capacidades multilingües: chino simplificado y tradicional, inglés y cantonés (Yue).
- Clasificación de texto (pipeline declarado: `text-classification`).

## Casos de uso

- Método de entrada de teclado (IME) de escritorio: integración directa en el motor de un IME para pinyin simplificado, con selección de candidatos y predicción de siguiente palabra en el mismo modelo de 37,5 MB.
- IME para chino tradicional con códigos de forma: soporte de Cangjie, Quick, Array 30 y Dayi en el mismo ejecutable, útil para usuarios de Taiwán y Hong Kong con métodos de entrada de formas de caracteres.
- Teclado de telefonía móvil: por su tamaño (25 M efectivos, archivo ONNX de 37,5 MB) y su coste de cómputo bajo, puede distribuirse embebido en aplicaciones Android/iOS sin depender de la nube.
- Composición de frases en dictado/ayuda a la escritura: en escenarios donde el usuario teclea iniciales (`w m ming tian jian` → "我们明天见"), el decodificador genera la frase completa y el modelo como LM la reordena.
- Predicción de puntuación en codificación de texto: el modelo propone el signo siguiente tras confirmar una palabra o carácter, lo que reduce el número de pulsaciones para escribir prosa en chino o inglés.
- Rellenado en mitad de texto para editores y procesadores de texto: con el cursor dentro de una frase, el modelo lee el texto posterior al cursor para completar la palabra o el hueco.
- Investigación sobre IME de bajo coste: la arquitectura (encoder ModernBERT + decodificador + tabla de n-gramas con hash) sirve de referencia para estudiar modelos de tamaño reducido con memoria externa de n-gramas.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a PyTorch fp32 con la tabla en PQ16. La comparativa es con la versión anterior zhen-feather-1212 del mismo autor.

| Prueba (PyTorch, tabla PQ16) | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|
| Word choice, pinyin simplificado completo, sin tonos / todas las sílabas con tono (4.719) | 90,8 / 91,2 % | 90,7 / 92,6 % |
| Word choice, entrada larga (1.345), sin tonos / con tonos | 85,2 / 86,9 % | 85,8 / 88,2 % |
| Word choice, entrada larga con filtro de lectura, sin tonos / con tonos | 88,9 / 91,0 % | 89,1 / 91,4 % |
| Composición, pinyin largo (3.000), frase completa, sin tonos / todos / mitad | 59,3 / 64,9 / 62,3 % | 60,0 / 65,9 / 62,7 % |
| Word choice, Array 30 (3.000) | 84,4 % | 88,4 % |
| Word choice, Dayi (3.000) | 87,0 % | 88,6 % |
| Word choice, Cangjie 5 (3.000), comparación | 94,3 % | 94,2 % |
| Word choice, Quick 3 (3.000), comparación | 76,3 % | 77,4 % |
| Word choice, neutral v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49 % | 94,30 / 94,38 / 92,58 / 72,80 % |
| Composición reordenada, web / chat | 56,7 / 46,3 % | 57,4 / 46,2 % |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 50,5 / 75,7 / 47,1 % | 50,6 / 75,1 / 46,2 % |
| Siguiente palabra china (modo palabra), primera / en las 5 | 13,9 / 25,9 % | 14,2 / 25,7 % |
| Siguiente unidad, incluyendo caracteres sueltos (3.548) | 20,3 / 35,5 % | 20,4 / 35,3 % |
| Completado chino | 53,5 / 75,2 % | 53,4 / 75,2 % |
| Siguiente palabra en inglés | 22,0 / 41,4 % | 21,9 / 41,2 % |
| Puntuación: texto web, siguiente unidad es signo (2.191), primera / en las 5 | 51,8 / 83,5 % | 52,5 / 83,6 % |

Referencia adicional de Array 30 y Dayi: el orden de la tabla de código como línea base da 54,9 % en Array 30 y 57,6 % en Dayi; Cangjie 5 y Quick 3 se incluyen como comparación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX ocupa 37,5 MB y el repositorio completo 0,8 GB, por lo que la inferencia cabe con holgura en cualquier GPU con unos pocos cientos de MB libres.
- GPU recomendadas: no disponibles en la model card. El modelo está pensado para ejecución en CPU o en GPU de gama media, dado su tamaño (25 M efectivos).
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna; el cuello de botella es más el coste de la memoria de n-gramas (16 MB) que los propios pesos.
- Opciones de despliegue: formato ONNX (librería declarada `onnx`), ejecución con ONNX Runtime; pesos safetensors también disponibles. No se mencionan vLLM, llama.cpp ni Ollama en la información.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tarea |
|---|---|---|---|---|
| zhiyi-zhen-feather-E28M (este) | ~25 M efectivos; 32,97 M según Hub; ~89 M con tabla n-gramas | 128 tokens | Apache 2.0 | IME chino/inglés (word choice, composición, siguiente unidad) |
| zhen-feather-1212 (versión anterior, misma familia) | Misma arquitectura | 128 tokens | Apache 2.0 | IME; sin tonos en pinyin simplificado ni códigos Array 30/Dayi |
| jhu-clsp/mmBERT-small (modelo base) | No disponible | No disponible | No disponible | Clasificación/representación multilingüe general |
| Motores IME con LM de n-gramas clásicos | Sin pesos neuronales | N/A | Variable según proyecto | Predicción de siguiente palabra |
| Modelos de IME neuronales de mayor tamaño (no disponibles en la información) | No disponible | No disponible | No disponible | No disponible |

La comparación directa dentro de la información se limita a la versión anterior 1212 de la misma familia; no se han publicado comparaciones frente a IME de terceros.

## Limitaciones y advertencias

- Modelo especializado en IME: no es un modelo de propósito general; no debe esperarse razonamiento, matemáticas o generación abierta.
- Certificación de sesgos: no se documentan sesgos específicos en la model card; al entrenarse sobre datos web (FineWeb-2) y datos de escritura, puede heredar los sesgos de esas fuentes.
- Riesgo de alucinación: en predicción de siguiente palabra y composición, puede proponer candidatos incorrectos; los porcentajes de acierto en next word (14,2 % en primera posición en modo palabra china) implican que la predicción es heurística y requiere integración con diccionarios y filtros.
- Limitación de contexto: ventana de 128 tokens; no capta dependencias más allá de ese tramo.
- Idiomas: chino simplificado, chino tradicional, inglés y cantonés; no se documenta cobertura de otros idiomas.
- Licencia Apache 2.0 con uso comercial permitido, sin restricciones adicionales documentadas.
- Requisito de compatibilidad: el archivo mantiene entradas y salidas de la versión 1212, de modo que una integración existente para 1212 funciona sin cambios; los llamadores deben estar preparados para las nuevas marcas `array:` y `dayi:` y para los tonos en pinyin simplificado.
- Al ser un modelo pequeño con memoria de n-gramas con hash, los resultados sobre entradas fuera de dominio (texto muy técnico o con jerga) pueden degradarse; la model card reporta caídas notables en next word (p. ej. 47,1 % en Jyutping) y conviene validar en el dominio de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E28M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: jhu-clsp/mmBERT-small (referenciado en la model card; no consta URL directa)
- Paper: no disponible
- Blog o demo: no disponible
- Otros repositorios: no disponible
