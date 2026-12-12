# zhiyi-ime/zhiyi-zhen-mini

## Resumen

Zhiyi Mini-E15M (zhen-mini-1212) es un modelo compacto especializado en métodos de entrada (IME) para chino y inglés, desarrollado por el proyecto Zhiyi IME. No es un modelo de lenguaje conversacional al uso: es un clasificador y generador de candidatos de texto diseñado para teclados de móvil, con un tamaño de repositorio de apenas 0,4 GB y unos 12,5 millones de parámetros reales en safetensors. Su función es triple: elección de palabra entre candidatos, composición de frases a partir de sílabas tecleadas (pinyin, zhuyin, jyutping, cangjie) y predicción de siguientes palabras o caracteres.

Técnicamente se apoya en jhu-clsp/mmBERT-small, del que hereda la arquitectura ModernBERT, reducida aquí a 4 capas de anchura 256 que se ejecutan dos veces con los mismos pesos (encoder en bucle). Lee 32 tokens de contexto, usa un vocabulario de 32.000 tokens y almacena los pesos en 4 bits. Además incorpora una tabla de memoria n-grama con hash compartida (250.007 filas por 64 valores, almacenada como cuantización de producto, 4 MB) que solo se consulta, sin coste de cómputo relevante.

La relevancia actual del modelo radica en su eficiencia extrema para despliegue en dispositivos: el autor lo describe como un modelo de unos 12 MB que corre en teléfonos, con unas 15 M de parámetros efectivos más 16 M de valores de memoria n-grama (unos 31 M en total). La versión 1212 añade signos de puntuación como unidades siguientes en la predicción, manteniendo intactos el encoder, la cabeza de elección de palabra y la tabla n-grama respecto a la versión 1203.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT reducido: 4 capas de anchura 256, encoder en bucle (mismos pesos ejecutados dos veces) |
| Parámetros totales | 12.578.433 (safetensors); ~15 M efectivos + 16 M de tabla n-grama (~31 M en total) |
| Parámetros activos | No es MoE; ~15 M efectivos en cómputo |
| Longitud de contexto | 32 tokens |
| Tipos de cuantización | 4 bits (pesos); tabla n-grama en cuantización de producto (PQ16); también 8-bit según tags |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Vocabulario | 32.000 tokens |
| Tamaño del repositorio | 0,4 GB |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados de jhu-clsp/mmBERT-small y los reduce a un encoder ModernBERT de 4 capas y anchura 256, que se ejecuta en bucle dos veces compartiendo pesos. Sobre esa base se añade una cabeza de elección de palabra (una puntuación por candidato) y un decodificador de 2 capas que actúa como modelo de lenguaje para la composición de frases y la predicción de siguientes unidades. La composición no usa una cabeza separada: el decodificador dispone de un segundo vector de inicio y, al arrancar con él, lee las sílabas codificadas y escribe la frase token a token sobre los mismos 32.000 tokens, restringiendo en cada paso los caracteres que permite cada sílaba para que la salida siempre coincida con la entrada tecleada. Las frases generadas se reordenan después con el propio decodificador como modelo de lenguaje (novedad de la versión 1203).

El entrenamiento de la versión 1212 solo afectó al decodificador, con dos rondas cortas adicionales para incorporar signos de puntuación como unidades siguientes; el encoder, la cabeza de elección de palabra y la tabla n-grama se mantienen idénticos bit a bit a la versión 1203. La memoria n-grama es una tabla con hash compartida de 250.007 filas por 64 valores almacenada como cuantización de producto, que solo se consulta (unas pocas filas por posición, casi sin cómputo). No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset, aunque se mencionan textos web de C4 y LCCC como datos de evaluación retenidos.

## Capacidades

- Elección de palabra: asigna una puntuación a cada candidato en chino simplificado e inglés, y en chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) genera la frase completa, por ejemplo `qu gong yuan san bu` → `去公园散步` o `nei hou maa` → `你好嗎`.
- Reordenación de frases: el propio decodificador actúa como modelo de lenguaje para reordenar las frases compuestas.
- Predicción de siguientes palabras: propone las siguientes palabras tras confirmar una (palabras chinas en modo chino, palabras inglesas en modo inglés).
- Predicción de caracteres sueltos: ofrece caracteres individuales (`是`, `我`, `的`) cuando se solicitan.
- Signos de puntuación como siguiente unidad (novedad de 1212): propone marcas como `，`, `。`, `？`, `》` tras confirmar en chino, o `.`, `,`, `!` tras una palabra inglesa, solo cuando se solicitan explícitamente.
- Completado de palabras: completa una palabra china cuyos primeros caracteres ya están tecleados.
- Relleno en mitad del texto: con el cursor dentro del texto, lee también lo que hay después del cursor (por ejemplo `你的作业｜了吗`).
- Multilingüe: chino, inglés y cantonés.

## Casos de uso

- Teclados móviles con motor de predicción local: el modelo, de unos 12 MB y pesos en 4 bits, puede ejecutarse en el propio teléfono sin conexión, ofreciendo elección de palabra y predicción de siguientes unidades con latencia mínima.
- Entrada de chino simplificado con pinyin: conversión de secuencias de sílabas tecleadas en frases completas (`qu gong yuan san bu` → `去公园散步`), con reordenación de candidatos para elegir la frase más probable.
- Entrada de chino tradicional con zhuyin, jyutping o cangjie: soporte de métodos de entrada regionales (Taiwán, Hong Kong) directamente sobre el mismo modelo, incluyendo tonos en zhuyin.
- Predicción de siguiente palabra en aplicaciones de mensajería: tras confirmar una palabra, el decodificador propone las siguientes unidades en el mismo listado que ofrecen los teclados de móvil, incluyendo signos de puntuación cuando se solicitan.
- Completado y relleno en mitad del texto en editores: con el cursor dentro de una frase, el modelo lee el contexto posterior y rellena el hueco (`你的作业｜了吗`), útil en apps de notas o correo.
- Escritura asistida en cantonés: conversión de jyutping a caracteres (`nei hou maa` → `你好嗎`) para usuarios de teclados cantonenses.
- Filtrado y puntuación de candidatos en pipelines de IME: la cabeza de elección de palabra (clasificación de texto) puede integrarse como componente de ranking en sistemas de entrada existentes.

## Benchmarks y rendimiento

Datos publicados en la model card (PyTorch fp32, tabla como PQ16; beam 12, primeros 5 de la lista; textos web retenidos de C4 y LCCC, diálogos de test de LCCC-base y filas inglesas cuyo siguiente unidad es una marca):

| Métrica | zhen-mini-1212 | zhen-feather-1212 |
|---|---|---|
| Texto web, siguiente unidad es una marca (2.191 filas), @1 / @5 | 48,3 / 82,0 % | 51,8 / 83,5 % |
| ... marca entre las 5 en total | 92,4 % | 93,3 % |
| Texto web, siguiente unidad es palabra o carácter (11.841), @1 / @5 | 12,6 / 26,1 % | 14,6 / 28,9 % |
| ... marca primero igualmente | 12,7 % | 12,4 % |
| Chat, siguiente unidad es una marca (1.026), @1 / @5 | 24,9 / 67,4 % | 32,5 / 71,5 % |
| Chat, siguiente unidad es palabra o carácter (8.509), @1 / @5 | 10,8 / 25,6 % | 13,0 / 29,4 % |
| Inglés, marca tras palabra (5.653), @1 / @5 | 51,1 / 80,8 % | 56,3 / 84,9 % |

Precisión por marca (web, entre las 5): `，` 93,7 %, `。` 89,9 %, `、` 75,0 %, `”` 72,4 %, `？` 74,3 %, `》` 83,9 %, `：` 46,5 %, `“` 44,4 %, `《` 28,1 %. El decodificador de 1203, sin entrenamiento en marcas, acertaba la marca correcta en primer lugar en el 1,9 % de las filas de un conjunto web anterior.

Comparativa con 1203 (sin marcas, `marks=False`):

| Métrica | zhen-mini-1203 | zhen-mini-1212 |
|---|---|---|
| Siguiente palabra, chino, primero / entre las 5 | 10,6 / 20,9 % | 10,6 / 20,0 % |
| Siguiente unidad, incluidos caracteres sueltos (3.548) | 15,6 / 30,1 % | 16,2 / 30,6 % |
| ... de ellos caracteres sueltos (1.489) | 24,5 / 45,3 % | 26,5 / 47,5 % |
| Completado en chino | 47,2 / 69,4 % | 45,4 / 68,0 % |
| Siguiente palabra, inglés | 19,4 / 36,5 % | 19,6 / 36,6 % |
| Composición, texto web neutro, reordenada (w = 1,0) | 47,8 % | 47,2 % |
| Composición, chat neutro, reordenada | 38,6 % | 38,7 % |
| Composición, pinyin tradicional / zhuyin / jyutping, reordenada (w = 0,5) | 43,3 / 70,5 / 39,4 % | 42,9 / 70,4 / 39,1 % |
| Elección de palabra, neutro v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84 % | idéntico (encoder y cabeza de 1203) |

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo completo ocupa unos 12 MB en pesos de 4 bits y el repositorio 0,4 GB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de móvil. En servidor puede ejecutarse en cualquier GPU (RTX 4090, A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en todas, incluidas integradas; el diseño apunta a ejecución en teléfonos.
- Opciones de despliegue: ONNX Runtime (formato principal del repositorio), PyTorch para fp32; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y por tamaño y tarea no son el objetivo.
- Latencia y throughput: no disponibles en la información proporcionada; el autor destaca el bajo coste de cómputo de la tabla n-grama (solo consulta de unas pocas filas por posición).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-mini (1212) | 12,5 M (safetensors); ~31 M con tabla n-grama | 32 tokens | IME: elección de palabra, composición, predicción | Apache 2.0 | Hugging Face, ONNX |
| zhen-feather-1212 | No disponible | No disponible | IME (misma familia, mejor rendimiento en las tablas) | No disponible | Referenciado en la model card |
| zhen-mini-1203 | Misma estructura | 32 tokens | IME (versión anterior, sin marcas) | Apache 2.0 | Mismo repositorio (sustituido) |

No se dispone de datos de parámetros, contexto ni licencia de zhen-feather-1212 en la información proporcionada. No se identifican en la información otros modelos de IME comparables de terceros.

## Limitaciones y advertencias

- Contexto muy corto: solo 32 tokens, insuficiente para tareas de lenguaje general; está diseñado exclusivamente para predicción local en teclados.
- No es un modelo conversacional ni de generación libre: su salida está restringida a candidatos de palabras, caracteres, signos de puntuación y frases compuestas a partir de sílabas válidas.
- La composición restringe los caracteres permitidos por cada sílaba, lo que evita salidas fuera de la entrada tecleada pero limita la flexibilidad.
- Rendimiento modesto en predicción de palabras: 10,6 % de acierto en primer lugar en chino y 19,6 % en inglés (texto web), con mejora limitada frente a 1203.
- La elección de palabra es idéntica a la de 1203 (encoder y cabeza sin cambios); la versión 1212 solo mejora el decodificador en signos de puntuación.
- Signos de puntuación solo se ofrecen cuando se solicitan explícitamente (`marks=True`); por defecto el listado contiene palabras y caracteres.
- Idiomas limitados a chino, inglés y cantonés; no cubre otras lenguas.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de predicciones incorrectas en contextos ambiguos o poco frecuentes.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base jhu-clsp/mmBERT-small.
- En producción móvil conviene validar el grafo ONNX y la cuantización de 4 bits en el dispositivo objetivo, ya que el rendimiento puede variar respecto a las métricas en PyTorch fp32 publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
