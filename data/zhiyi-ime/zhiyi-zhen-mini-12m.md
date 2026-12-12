# zhiyi-ime/zhiyi-zhen-mini-12M

## Resumen

Zhiyi Mini-E15M (zhen-mini-1212) es un modelo compacto de clasificación de texto diseñado específicamente para motores de entrada (IME) de chino e inglés en dispositivos móviles. Lo desarrolla el proyecto Zhiyi IME y se construye sobre el modelo base jhu-clsp/mmBERT-small, del que hereda la arquitectura transformer. Con solo 12,58 millones de parámetros reales almacenados en safetensors, el modelo está pensado para ejecutarse en el propio teléfono con un consumo de recursos mínimo: el repositorio completo ocupa 0,4 GB y los pesos se cuantizan a 4 bits, con una tabla de memoria n-gram compartida de 250.007 filas por 64 valores.

El modelo resuelve tres tareas clásicas de un teclado predictivo: elección de palabra entre candidatos (chino simplificado, inglés y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie y Quick), composición de frases a partir de sílabas tecleadas (pinyin completo o iniciales, Zhuyin con tonos, Jyutping) y predicción de la siguiente palabra o carácter, incluyendo signos de puntuación desde la versión 1212. La novedad de esta revisión es precisamente esa capacidad de ofrecer marcas de puntuación como siguiente unidad en la misma lista que caracteres y palabras, algo que el decodificador de la versión 1203 no hacía.

Es relevante ahora porque demuestra que un modelo de 12 MB puede realizar composición de frases y reordenación de candidatos con calidad medible, sin depender de la nube. La arquitectura es un encoder ModernBERT de 4 capas y anchura 256 que se ejecuta dos veces con los mismos pesos (encoder en bucle), lee 32 tokens de contexto y maneja un vocabulario de 32.000 tokens. El modelo se distribuye en formato ONNX y safetensors, con licencia Apache 2.0, y soporta chino, inglés y cantonés (yue).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT de 4 capas y anchura 256, encoder en bucle (se ejecuta dos veces con los mismos pesos) + decodificador de 2 capas |
| Parámetros totales | 12.578.433 (safetensors); ~15 M efectivos según el autor, ~31 M contando la tabla n-gram de 16 M valores |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantización | 4 bits (pesos), 8 bits mencionado en tags; tabla n-gram en product quantization (PQ16) |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small y lo adapta a un encoder ModernBERT de 4 capas con anchura 256 que se ejecuta dos veces reutilizando los mismos pesos (looped encoder), una técnica que aumenta la profundidad efectiva sin incrementar el número de parámetros. Lee únicamente 32 tokens de contexto y emplea un vocabulario de 32.000 tokens. Los pesos se almacenan en 4 bits y se complementan con una tabla de memoria n-gram compartida y hasheada de 250.007 filas por 64 valores, guardada como product quantization (4 MB), que se consulta por búsqueda de unas pocas filas por posición con un coste computacional casi nulo.

El decodificador de 2 capas cumple una doble función: predice la siguiente palabra o carácter y, mediante un segundo vector de inicio, escribe la frase completa a partir de las sílabas codificadas por el encoder, token a token sobre el vocabulario de 32k, restringiendo los caracteres permitidos por cada sílaba para que la salida siempre coincida con la entrada tecleada. En la versión 1212 solo se entrenó adicionalmente el decodificador (dos rondas cortas) para añadir signos de puntuación como siguiente unidad; el encoder, la cabeza de elección de palabra y la tabla n-gram son idénticos bit a bit a los de 1203, por lo que la elección de palabra es exactamente la de 1203. La composición de frases se reordena después con el propio decodificador actuando como modelo de lenguaje.

## Capacidades

- Elección de palabra: asigna una puntuación a cada candidato en chino simplificado e inglés, y en chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie y Quick.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping) el decodificador escribe la frase completa, por ejemplo `qu gong yuan san bu` → `去公园散步` o `nei hou maa` → `你好嗎`.
- Reordenación de frases: el decodificador vuelve a puntuar las frases generadas como modelo de lenguaje.
- Predicción de siguientes palabras: propone las siguientes palabras tras confirmar una, en chino o inglés según el modo, y también caracteres sueltos cuando se le pide.
- Predicción de puntuación: desde 1212 ofrece signos de puntuación como siguiente unidad en la misma lista que palabras y caracteres (`，` `。` `？` `》` tras una confirmación en chino; `.` `,` `!` tras una palabra en inglés).
- Completado de palabras: completa una palabra china cuyos primeros caracteres ya están tecleados.
- Relleno a mitad de texto: con el cursor dentro del texto lee también lo que hay después del cursor (`你的作业｜了吗`).
- Multilingüe: chino, inglés y cantonés.

## Casos de uso

- Teclados predictivos en móvil: el modelo se integra en el IME Zhiyi para ofrecer elección de palabra y predicción de siguiente unidad con un coste de 12 MB y ejecución local, sin enviar pulsaciones a la nube.
- Composición de frases en pinyin: un usuario teclea solo iniciales o sílabas completas y el decodificador genera la frase entera, restringiendo los caracteres a los permitidos por cada sílaba para evitar errores de entrada.
- Entrada en chino tradicional con métodos fonéticos y de forma: soporta pinyin tradicional, Zhuyin con tonos, Jyutping para cantonés y Cangjie, lo que cubre usuarios de Taiwán, Hong Kong y Macao.
- Predicción de puntuación en escritura: tras confirmar una palabra, el teclado sugiere comas, puntos, signos de interrogación o comillas en el mismo listado de candidatos, agilizando la redacción.
- Autocompletado de palabras a medio teclear: completa términos chinos cuando el usuario ya ha escrito los primeros caracteres, útil en pantallas pequeñas donde cada pulsación cuenta.
- Relleno de huecos en edición de texto: con el cursor en medio de una frase, el modelo lee el contexto posterior y propone la unidad que falta, útil para corregir o insertar palabras en redacciones ya escritas.
- Aplicaciones de escritura asistida sin conexión: al ser un modelo ONNX de 0,4 GB de repositorio, puede desplegarse en entornos con conectividad limitada o requisitos de privacidad estrictos.

## Benchmarks y rendimiento

El autor publica resultados de precisión sobre texto web retenido (C4 y LCCC), diálogos de test de LCCC-base y filas en inglés, comparando zhen-mini-1212 con zhen-feather-1212 (PyTorch fp32, tabla como PQ16, beam 12, primeros 5 de la lista):

| Métrica (@1 / @5) | zhen-mini-1212 | zhen-feather-1212 |
|---|---|---|
| Texto web, siguiente unidad es un signo (2.191 filas) | 48,3 / 82,0 % | 51,8 / 83,5 % |
| Texto web, signo entre los 5 en algún caso | 92,4 % | 93,3 % |
| Texto web, siguiente unidad es palabra o carácter (11.841) | 12,6 / 26,1 % | 14,6 / 28,9 % |
| Texto web, signo primero igualmente | 12,7 % | 12,4 % |
| Chat, siguiente unidad es un signo (1.026) | 24,9 / 67,4 % | 32,5 / 71,5 % |
| Chat, siguiente unidad es palabra o carácter (8.509) | 10,8 / 25,6 % | 13,0 / 29,4 % |
| Inglés, signo tras una palabra (5.653) | 51,1 / 80,8 % | 56,3 / 84,9 % |

Precisión por signo (web, entre los 5): `，` 93,7 %, `。` 89,9 %, `、` 75,0 %, `”` 72,4 %, `？` 74,3 %, `》` 83,9 %, `：` 46,5 %, `“` 44,4 %, `《` 28,1 %.

Comparativa con la versión anterior (PyTorch fp32, tabla como PQ16):

| Métrica | zhen-mini-1203 | zhen-mini-1212 |
|---|---|---|
| Siguiente palabra, chino, primera / en los 5 | 10,6 / 20,9 % | 10,6 / 20,0 % |
| Siguiente unidad, incluidos caracteres sueltos (3.548) | 15,6 / 30,1 % | 16,2 / 30,6 % |
| De ellos, caracteres sueltos (1.489) | 24,5 / 45,3 % | 26,5 / 47,5 % |
| Completado en chino | 47,2 / 69,4 % | 45,4 / 68,0 % |
| Siguiente palabra, inglés | 19,4 / 36,5 % | 19,6 / 36,6 % |
| Composición, texto web neutro, reordenada (w = 1,0) | 47,8 % | 47,2 % |
| Composición, chat neutro, reordenada | 38,6 % | 38,7 % |
| Composición, pinyin tradicional / Zhuyin / Jyutping, reordenada (w = 0,5) | 43,3 / 70,5 / 39,4 % | 42,9 / 70,4 / 39,1 % |
| Elección de palabra, neutro v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84 % | idéntico (encoder y cabeza de 1203) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los 12,58 M de parámetros; en 4 bits, del orden de decenas de MB incluyendo la tabla n-gram de 4 MB.
- GPU recomendadas: no requiere GPU; está pensado para CPU móvil. Cualquier GPU consumer (RTX 3060 o superior) lo ejecuta con holgura.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles de gama baja.
- Opciones de despliegue: ONNX Runtime (formato principal del repositorio), safetensors con PyTorch, y exportación a otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; el autor destaca el bajo coste computacional de la tabla n-gram ("casi sin cómputo") y el contexto de solo 32 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-mini-12M | 12,58 M | 32 tokens | IME: elección de palabra, composición, siguiente unidad | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhen-feather-1212 | No disponible | No disponible | IME, variante del mismo proyecto | No disponible | No disponible en la información |
| jhu-clsp/mmBERT-small | No disponible | No disponible | Modelo base multilingüe | No disponible | Hugging Face |

No se dispone de datos de otros modelos de IME comparables en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy corto: solo 32 tokens, insuficiente para tareas de comprensión de texto largo o conversaciones extensas.
- Especialización estrecha: el modelo está entrenado para tareas de IME (elección de palabra, composición, siguiente unidad) y no es un modelo de propósito general.
- Idiomas limitados a chino, inglés y cantonés; no cubre otras lenguas.
- La predicción de puntuación tiene precisión desigual según el signo: `《` (28,1 %) y `“` (44,4 %) quedan muy por debajo de `，` (93,7 %).
- El completado en chino pierde 2 puntos respecto a 1203, y la composición reordenada en texto web baja ligeramente (47,8 % → 47,2 %).
- La elección de palabra es idéntica a 1203 porque el encoder y la cabeza no se reentrenaron; las mejoras de 1212 se limitan al decodificador.
- Riesgo de alucinación en la generación de frases: aunque los caracteres se restringen a los permitidos por cada sílaba, la frase elegida puede no ser la que el usuario pretendía.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-small.
- Solo 212 descargas y 1 like en el momento de la consulta: ecosistema pequeño y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-12M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
