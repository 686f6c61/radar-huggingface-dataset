# zhiyi-ime/zhiyi-zhen-mini-E15M

## Resumen

Zhiyi Mini-E15M (denominación interna zhen-mini-1212) es un modelo de clasificación de texto en formato ONNX desarrollado por zhiyi-ime para su uso como motor de método de entrada (IME) en teléfonos. Se construye sobre jhu-clsp/mmBERT-small y se redistribuye en un paquete de aproximadamente 12 MB, con pesos cuantizados a 4 bits y una tabla de memoria n-grama compartida con hash de 250.007 filas × 64 valores almacenada como cuantización de producto (4 MB).

El modelo resuelve tres tareas propias de un teclado predictivo chino e inglés: selección de palabra candidata (chino simplificado, inglés, y chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick), composición de frases completas a partir de sílabas tecleadas y predicción de siguientes unidades (palabras, caracteres sueltos y, desde la versión 1212, signos de puntuación). Su relevancia radica en que comprime un encoder tipo ModernBERT de 4 capas y anchura 256 en un ciclo de dos pasadas con los mismos pesos, con contexto de 32 tokens y vocabulario de 32.000 tokens, lo que permite inferencia local en dispositivos móviles.

La versión 1212 sustituye a zhen-mini-1203 en el mismo repositorio manteniendo la misma estructura y los mismos archivos ONNX, con las mismas entradas y salidas. Solo se reentrenó el decodificador en dos rondas breves para incorporar signos de puntuación como siguiente unidad; el encoder, la cabeza de selección de palabra y la tabla n-grama son idénticos bit a bit a los de 1203.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (4 capas, anchura 256) con pesos compartidos en bucle de dos pasadas, más decodificador de 2 capas y tabla de memoria n-grama con hash |
| Parametros totales | 12.578.433 (pesos completos según metadatos del Hub); aproximadamente 31 M contando la tabla n-grama de 16 M valores |
| Parametros activos | No aplica (no es MoE); el autor indica "E15M" como unos 15 M de parámetros efectivos en la red que se ejecuta |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (pesos), 8 bits (etiqueta del repo), tabla n-grama en cuantización de producto (PQ16) |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small y se reorganiza como un encoder en bucle: 4 capas ModernBERT de anchura 256 que se ejecutan dos veces con los mismos pesos, lo que duplica la profundidad efectiva sin aumentar el número de parámetros. El vocabulario es de 32.000 tokens y la ventana de contexto es de 32 tokens, suficiente para las tareas de IME. Se añade una tabla de memoria n-grama compartida con hash de 250.007 filas por 64 valores (16 M valores en total), almacenada como cuantización de producto y consultada con unas pocas filas por posición, con coste computacional casi nulo.

El decodificador de 2 capas actúa como modelo de lenguaje: propone la siguiente palabra tras un commit, completa palabras chinas ya iniciadas, rellena huecos en mitad del texto leyendo también lo que hay tras el cursor, y desde 1203 compone frases completas a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) y luego reordena sus propias frases como modelo de lenguaje. La composición no usa una cabeza separada: el decodificador dispone de un segundo vector de inicio que, al activarse, lee las sílabas codificadas y escribe la frase token a token sobre los mismos 32.000 tokens, restringiendo en cada paso a los caracteres permitidos por cada sílaba para que la salida siempre coincida con la entrada tecleada.

En la versión 1212 solo se reentrenó el decodificador en dos rondas breves para añadir signos de puntuación como siguiente unidad; el encoder, la cabeza de selección de palabra y la tabla n-grama no cambiaron. Los detalles concretos de composición del dataset de entrenamiento, número de tokens y uso de RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Selección de palabra: una puntuación por candidato para chino simplificado e inglés, y chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) el decodificador escribe la frase completa, por ejemplo `qu gong yuan san bu` a `去公园散步`, `w m ming tian jian` a `我们明天见`, `nei hou maa` a `你好嗎`, y después reordena sus frases como modelo de lenguaje.
- Predicción de siguientes palabras: tras confirmar una palabra, propone las siguientes (palabras chinas en modo chino, palabras inglesas en modo inglés), caracteres sueltos cuando se solicitan (`是`, `我`, `的`), y signos de puntuación cuando se solicitan (`，`, `。`, `？`, `》` tras commit chino; `.`, `,`, `!` tras palabra inglesa).
- Completado de palabras chinas cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también el texto posterior al cursor (`你的作业｜了吗`).
- Soporte multilingüe limitado a chino, inglés y cantonés.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo de clasificación y predicción para IME.

## Casos de uso

- Teclado predictivo en teléfonos: integración del ONNX en la app de teclado para ofrecer candidatos de palabra y predicciones de siguiente unidad con un paquete de unos 12 MB y pesos a 4 bits, adecuado para dispositivos con memoria limitada.
- Composición de frases en pinyin: el usuario teclea iniciales o sílabas completas y el decodificador escribe la frase entera, con reordenación posterior como modelo de lenguaje para mejorar la elección entre alternativas.
- Entrada en chino tradicional y cantonés: soporte de zhuyin con tonos, jyutping, cangjie y Quick para usuarios de Taiwán, Hong Kong y Macao dentro de la misma app.
- Autocompletado de palabras a medio teclear: cuando el usuario ha introducido los primeros caracteres de una palabra china, el modelo completa el resto a partir del contexto de 32 tokens.
- Edición de texto en mitad de una frase: el modelo lee el texto posterior al cursor y propone la unidad que falta, útil en corrección y edición sobre textos ya escritos.
- Sugerencia de puntuación: tras confirmar una palabra o carácter, el decodificador ofrece signos de puntuación junto a palabras y caracteres, lo que reduce pulsaciones en la escritura de frases largas.
- Predicción de siguiente palabra en inglés: en modo inglés propone palabras y signos tras cada commit, para usuarios bilingües que alternan entre chino e inglés.

## Benchmarks y rendimiento

Resultados publicados por el autor (PyTorch fp32, tabla n-grama en PQ16, beam 12, primeros 5 de la lista; textos de validación de C4 y LCCC, diálogos de test de LCCC-base y filas en inglés cuya siguiente unidad es un signo):

| Metrica | zhen-mini-1212 | zhen-feather-1212 |
|---|---|---|
| Texto web, siguiente unidad es signo (2.191 filas), @1 / @5 | 48,3 / 82,0 % | 51,8 / 83,5 % |
| Texto web, signo entre las 5 en algún puesto | 92,4 % | 93,3 % |
| Texto web, siguiente unidad es palabra o carácter (11.841 filas), @1 / @5 | 12,6 / 26,1 % | 14,6 / 28,9 % |
| Texto web, signo primero en filas cuya siguiente unidad es palabra | 12,7 % | 12,4 % |
| Chat, siguiente unidad es signo (1.026 filas), @1 / @5 | 24,9 / 67,4 % | 32,5 / 71,5 % |
| Chat, siguiente unidad es palabra o carácter (8.509 filas), @1 / @5 | 10,8 / 25,6 % | 13,0 / 29,4 % |
| Inglés, signo tras palabra (5.653 filas), @1 / @5 | 51,1 / 80,8 % | 56,3 / 84,9 % |

Precisión por signo en texto web (dentro de las 5): `，` 93,7 %, `。` 89,9 %, `、` 75,0 %, `”` 72,4 %, `？` 74,3 %, `》` 83,9 %, `：` 46,5 %, `“` 44,4 %, `《` 28,1 %. El decodificador de 1203, nunca entrenado con signos, colocaba el signo correcto primero en el 1,9 % de las filas de signo de una versión anterior de este conjunto web (solo los 7 signos más comunes).

Sin signos (`marks=False`, valor por defecto), comparación con 1203:

| Metrica | zhen-mini-1203 | zhen-mini-1212 |
|---|---|---|
| Siguiente palabra, chino, primero / en las 5 | 10,6 / 20,9 % | 10,6 / 20,0 % |
| Siguiente unidad, incluyendo caracteres sueltos (3.548) | 15,6 / 30,1 % | 16,2 / 30,6 % |
| De ellos, caracteres sueltos (1.489) | 24,5 / 45,3 % | 26,5 / 47,5 % |
| Completado en chino | 47,2 / 69,4 % | 45,4 / 68,0 % |
| Siguiente palabra, inglés | 19,4 / 36,5 % | 19,6 / 36,6 % |
| Composición, texto web neutro, reordenada (w = 1,0) | 47,8 % | 47,2 % |
| Composición, chat neutro, reordenada | 38,6 % | 38,7 % |
| Composición, pinyin tradicional / zhuyin / jyutping, reordenada (w = 0,5) | 43,3 / 70,5 / 39,4 % | 42,9 / 70,4 / 39,1 % |
| Selección de palabra, neutro v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84 % | idéntico (encoder y cabeza de 1203) |

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo ocupa unos 12 MB en disco (repositorio de 0,4 GB con todos los formatos); con pesos a 4 bits y tabla n-grama en cuantización de producto de 4 MB, la inferencia cabe holgadamente en cualquier GPU consumer y en memoria de teléfono.
- GPU recomendadas: no requiere GPU dedicada; el caso de uso principal es CPU móvil. En servidor, cualquier GPU consumer (RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo actual; también en CPU.
- Opciones de despliegue: ONNX Runtime (formato principal del repositorio) y PyTorch con safetensors; el repositorio incluye `example.py` con la función `next_words(..., min_chars=1, marks=True)` y el archivo `next_rows.json` con las claves `marks_zh` y `marks_en`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-mini-E15M (1212) | 12,6 M pesos (unos 31 M con tabla n-grama) | 32 tokens | Clasificación y predicción para IME | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhiyi-zhen-mini-1203 | Misma estructura | 32 tokens | IME (sin signos como siguiente unidad) | Apache 2.0 | Sustituido en el mismo repositorio |
| zhiyi-zhen-feather-1212 | No disponible | No disponible | IME (variante de mayor precisión según las tablas del autor) | No disponible | Referenciado en la model card |
| jhu-clsp/mmBERT-small | Modelo base | No disponible en la información | Encoder multilingüe | No disponible en la información | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Ventana de contexto muy corta (32 tokens): no apta para tareas de comprensión de documentos largos ni diálogo extenso; su diseño es específico para IME.
- Cobertura lingüística restringida a chino, inglés y cantonés; no hay soporte declarado para otras lenguas.
- Riesgo de alucinación en la composición de frases: el decodificador restringe los caracteres permitidos por cada sílaba, pero la reordenación como modelo de lenguaje puede elegir frases gramaticalmente plausibles que no correspondan a la intención del usuario.
- En la tarea de siguiente palabra en chino, la precisión @1 es del 10,6 % y @5 del 20,0 %, lo que implica que la mayoría de sugerencias no coinciden con la siguiente unidad real; debe tratarse como asistencia, no como sustitución de la escritura manual.
- El completado en chino pierde 2 puntos respecto a 1203 (47,2 % a 45,4 % en @1), aunque los caracteres sueltos ganan 2 puntos.
- Los signos de puntuación solo se ofrecen cuando se solicitan explícitamente (`marks=True`); con el valor por defecto (`marks=False`) no aparecen.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base jhu-clsp/mmBERT-small, no detallada en la información disponible.
- El modelo está etiquetado como `text-classification` en el Hub, pero su uso real es como componente de IME con decodificador generativo; la integración debe hacerse a través de los archivos ONNX y del script de ejemplo, no como pipeline estándar de transformers.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni evaluaciones de robustez fuera de los conjuntos descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
