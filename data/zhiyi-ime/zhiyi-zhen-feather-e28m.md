# zhiyi-ime/zhiyi-zhen-feather-E28M

## Resumen

Zhiyi Zhen Feather E28M es un modelo de método de entrada (IME) para chino y inglés desarrollado por el proyecto Zhiyi IME, publicado en Hugging Face bajo el identificador `zhiyi-ime/zhiyi-zhen-feather-E28M`. Resuelve tres tareas propias de un teclado inteligente: elección de palabra (word choice) entre candidatos, composición de frases completas a partir de sílabas tecleadas y predicción de la siguiente palabra o carácter. Está construido sobre el modelo base `jhu-clsp/mmBERT-small` y se distribuye en formato ONNX y safetensors con cuantización de 8 bits.

La arquitectura combina ocho capas de ModernBERT de anchura 256 que leen 128 tokens de contexto, un decodificador de cuatro capas de anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria de n-gramas con hash compartida (1.000.003 filas por 64 valores, almacenada con cuantización de producto PQ16). El autor denomina "E28M" al modelo por sus aproximadamente 25-28 millones de parámetros efectivos, siguiendo la convención de parámetros efectivos de Gemma 3n; los metadatos del Hub registran 32.967.361 parámetros totales y el repositorio ocupa 0,8 GB.

Su relevancia actual radica en que cubre entrada en chino simplificado y tradicional con múltiples esquemas (pinyin con y sin tonos, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), además de inglés y cantonés, todo en un único archivo de 37,5 MB apto para ejecutarse en dispositivos de usuario final. La versión 1222 añade pinyin simplificado con tonos tecleados y los códigos de forma Array 30 y Dayi, manteniendo compatibilidad de entradas y salidas con la versión 1212.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-small (8 capas, anchura 256) + decodificador de 4 capas (anchura 384) + tabla de memoria de n-gramas con hash |
| Parametros totales | 32.967.361 (metadatos del Hub); ~25 M efectivos según el autor, ~89 M incluyendo la tabla de n-gramas |
| Parametros activos | No aplica (no es MoE); ~25 M efectivos en la red que se ejecuta |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8 bits (según tags); tabla de n-gramas en PQ16 (cuantización de producto, 16 MB) |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small` y lo adapta a tareas de IME mediante un cabezal de clasificación y un decodificador generativo. El codificador son ocho capas de ModernBERT de anchura 256 con ventana de 128 tokens; el decodificador tiene cuatro capas de anchura 384 y comparte un vocabulario de 32.000 tokens. La pieza diferenciadora es una tabla de memoria de n-gramas con hash compartida de 1.000.003 filas por 64 valores, almacenada con cuantización de producto PQ16 (16 MB), que se consulta por búsqueda de unas pocas filas por posición con coste computacional casi nulo. El autor denomina "E28M" al modelo por sus parámetros efectivos, en línea con la nomenclatura de Gemma 3n.

En cuanto al entrenamiento, la versión 1222 se obtuvo entrenando una ronda adicional sobre la mezcla propia de la versión 1212 más las nuevas filas (tonos en pinyin simplificado, Array 30 y Dayi) y promediando los pesos 0,7/0,3 con 1212. La tabla de n-gramas se volvió a almacenar como PQ16. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se emplearon RLHF o DPO. Las innovaciones destacables son la tabla de memoria de n-gramas con hash de bajo coste, el uso de tonos como identificadores de unidad (id de sílaba + 3833 × tono, con tono 1-4 o 5 para el neutro) y la capacidad de leer texto a ambos lados del cursor para rellenar huecos en mitad de un texto.

## Capacidades

- Elección de palabra (word choice): una puntuación por candidato para chino simplificado con pinyin completo con o sin tonos, inglés, y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping) el decodificador escribe la frase completa y luego la reordena como modelo de lenguaje.
- Predicción de siguientes palabras: el mismo decodificador propone palabras siguientes tras confirmar una palabra, en chino o inglés según el modo, y también caracteres individuales cuando se solicita.
- Predicción de signos de puntuación: incluye marcas como `，`, `。`, `？`, `》` tras confirmar chino y `.`, `,`, `!` tras una palabra en inglés.
- Completado de palabras chinas cuando ya se han tecleado los primeros caracteres.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto lee también lo que hay después del cursor.
- Soporte de tonos tecleados en pinyin simplificado (todos los sílabas o solo algunas).
- Códigos de forma tradicionales Array 30 y Dayi mediante marcas `array:` y `dayi:`.
- Capacidades multilingües limitadas a chino, inglés y cantonés.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Teclado de método de entrada en escritorio y móvil: el modelo integra elección de palabra, composición y predicción en un único archivo de 37,5 MB, lo que permite empaquetarlo dentro de una aplicación de IME sin depender de servicios en la nube.
- Entrada de chino simplificado con pinyin: un usuario teclea `qu gong yuan san bu` y el decodificador compone `去公园散步`; la elección de palabra puntúa candidatos con o sin tonos tecleados.
- Entrada de chino tradicional con múltiples esquemas: usuarios de Zhuyin, Jyutping, Cangjie, Quick, Array 30 o Dayi obtienen elección de palabra y composición desde el mismo modelo, útil para teclados que deben cubrir comunidades de Taiwán, Hong Kong y usuarios de códigos de forma.
- Predicción de siguiente palabra y puntuación: tras confirmar una palabra china o inglesa, el modelo propone la siguiente unidad y signos de puntuación, lo que acelera la escritura en chats y documentos.
- Relleno de huecos en edición de texto: con el cursor en medio de una frase (`你的作业｜了吗`), el modelo lee el texto posterior y sugiere la continuación adecuada, útil en editores y campos de formulario.
- Completado de palabras a medio teclear: cuando ya se han introducido los primeros caracteres de una palabra china, el modelo completa el resto, reduciendo pulsaciones en entrada rápida.
- Entrada bilingüe chino-inglés en un mismo flujo: el modelo alterna entre modo chino y modo inglés y propone palabras y puntuación en el idioma activo, adecuado para usuarios que escriben mezclando ambos idiomas.

## Benchmarks y rendimiento

Los datos publicados comparan la versión 1222 con la 1212 en PyTorch fp32 con la tabla como PQ16.

| Tarea (PyTorch, tabla PQ16) | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|
| Elección de palabra, palabras y pares (4.719), sin tonos / con todos los tonos | 90,8 / 91,2 % | 90,7 / 92,6 % |
| Elección de palabra, entrada larga (1.345), sin tonos / con tonos | 85,2 / 86,9 % | 85,8 / 88,2 % |
| Elección de palabra con filtro de lectura, sin tonos / con tonos | 88,9 / 91,0 % | 89,1 / 91,4 % |
| Composición, pinyin largo (3.000), frase completa: sin tonos / todos / mitad | 59,3 / 64,9 / 62,3 % | 60,0 / 65,9 / 62,7 % |
| Elección de palabra neutral v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49 % | 94,30 / 94,38 / 92,58 / 72,80 % |
| Composición reordenada, web neutral / chat | 56,7 / 46,3 % | 57,4 / 46,2 % |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 50,5 / 75,7 / 47,1 % | 50,6 / 75,1 / 46,2 % |
| Siguiente palabra, chino (modo palabra), primera / en las 5 | 13,9 / 25,9 % | 14,2 / 25,7 % |
| Siguiente unidad, caracteres individuales incluidos (3.548) | 20,3 / 35,5 % | 20,4 / 35,3 % |
| Completado chino | 53,5 / 75,2 % | 53,4 / 75,2 % |
| Siguiente palabra, inglés | 22,0 / 41,4 % | 21,9 / 41,2 % |
| Puntuación: texto web, la siguiente unidad es un signo (2.191), primera / en las 5 | 51,8 / 83,5 % | 52,5 / 83,6 % |

| Elección de palabra, 3.000 filas cada una, PyTorch | Orden de la tabla de códigos | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54,9 % | 84,4 % | 88,4 % |
| Dayi (大易) | 57,6 % | 87,0 % | 88,6 % |
| Cangjie 5, para comparación | 67,4 % | 94,3 % | 94,2 % |
| Quick 3, para comparación | 39,1 % | 76,3 % | 77,4 % |

## Requisitos de hardware

- VRAM estimada: el archivo pesa 37,5 MB y el repositorio 0,8 GB; la inferencia en 8 bits o con la tabla PQ16 ocupa del orden de decenas de megas, apto para dispositivos con muy poca memoria.
- GPU recomendadas: no se especifican; por tamaño, el modelo puede ejecutarse en CPU y en cualquier GPU consumer, incluidas RTX 4090 o inferiores, y en GPUs de centro de datos como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y en dispositivos móviles o integrados, dado el tamaño reducido.
- Opciones de despliegue: el repositorio distribuye pesos en ONNX y safetensors; el autor no detalla en la información disponible si se ha probado con vLLM, llama.cpp, Ollama o TGI. Por el tamaño y el formato ONNX, el despliegue típico sería ONNX Runtime en cliente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos de IME en la información proporcionada. La única comparación interna disponible es con la versión anterior del propio modelo (zhen-feather-1212), recogida en la sección de benchmarks. El modelo base `jhu-clsp/mmBERT-small` es la referencia arquitectónica inmediata, pero no es un modelo de IME y no se ofrecen métricas comparativas frente a él.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zhiyi Zhen Feather E28M | 32,97 M (metadatos Hub); ~25 M efectivos | 128 tokens | Apache 2.0 | Hugging Face (zhiyi-ime/zhiyi-zhen-feather-E28M) |
| Zhiyi Zhen Feather 1212 | No disponible | 128 tokens | Apache 2.0 | Repositorio del mismo autor; incluido en Zhiyi IME 1.8.2 |
| jhu-clsp/mmBERT-small | No disponible en la información | No disponible | No disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre texto web (por ejemplo, FineWeb-2 en las pruebas de Array 30 y Dayi), puede heredar los sesgos de dichos corpus.
- Riesgo de alucinación: al ser un modelo de composición y predicción de texto, puede proponer frases o palabras incorrectas; las tasas de acierto en composición de frases largas rondan el 60-66 %, por lo que no debe usarse sin revisión del usuario en contextos sensibles.
- Limitaciones de contexto e idioma: la ventana de contexto es de solo 128 tokens y los idiomas soportados se limitan a chino, inglés y cantonés; no hay soporte para otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `jhu-clsp/mmBERT-small` y de los corpus de entrenamiento.
- Caveats para producción: el modelo publica la versión 1222, pero Zhiyi IME incluye la 1212 desde la versión 1.8.2; las entradas y salidas son compatibles, aunque las métricas de 1222 son las publicadas. Las cifras de benchmarks están medidas en PyTorch fp32 con la tabla en PQ16 y no necesariamente reflejan el rendimiento en ONNX 8 bits. No se han publicado datos de latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E28M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release v1.8.2 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.2
- Modelo base jhu-clsp/mmBERT-small: no se proporciona URL directa en la información disponible.
