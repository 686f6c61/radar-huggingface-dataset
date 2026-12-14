# zhiyi-ime/zhiyi-zhen-feather-35M

## Resumen

Zhiyi Zhen-Feather-35M es un modelo especializado en métodos de entrada (IME) para chino, desarrollado por zhiyi-ime como parte del proyecto Zhiyi IME. Resuelve tres tareas concretas dentro de un teclado predictivo: selección de palabra (word choice), composición de frases a partir de sílabas tecleadas (pinyin, zhuyin, jyutping, cangjie) y predicción de la siguiente palabra o carácter. Es relevante porque empaqueta todo el pipeline en un único archivo de 37,5 MB con inferencia ligera, pensado para ejecutarse en dispositivos de usuario final sin GPU dedicada.

El modelo parte de jhu-clsp/mmBERT-small como base del codificador y añade un decodificador propio de 4 capas más una tabla de memoria n-gram con hashing compartido. La versión 1212 (zhen-feather-1212) sustituye a la 1206 en el repositorio y añade la capacidad de proponer signos de puntuación como siguiente unidad, además de completar huecos en mitad del texto leyendo el contexto posterior al cursor.

La nomenclatura E25M hace referencia a los parámetros efectivos (unos 25 M en la red que se ejecuta), frente a los 32,97 M de pesos completos reportados por el Hub y los aproximadamente 89 M si se cuenta la tabla n-gram de 64 M valores que solo se consulta. El contexto de lectura es de 128 tokens y el vocabulario de 32.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT (8 capas, ancho 256) + decodificador de 4 capas (ancho 384) + tabla n-gram hasheada compartida |
| Parametros totales | 32.967.361 (pesos completos según metadatos del Hub); ~89 M contando la tabla n-gram de 64 M valores |
| Parametros activos | ~25 M efectivos en la red que se ejecuta (nomenclatura E25M) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit (tag del Hub); tabla n-gram almacenada como product quantization (PQ16, 16 MB) |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (librería onnx); un único archivo de 37,5 MB para despliegue |
| Vocabulario | 32.000 tokens |
| Tamaño del repo | 0,7 GB |

## Arquitectura y entrenamiento

La arquitectura combina un codificador tipo ModernBERT de 8 capas y ancho 256 que lee hasta 128 tokens de contexto, con un decodificador de 4 capas y ancho 384 que genera la frase completa a partir de las sílabas tecleadas. La tabla de memoria n-gram compartida (1.000.003 filas × 64 valores, almacenada como product quantization de 16 MB) se consulta mediante hashing y solo se accede a unas pocas filas por posición, con un coste computacional casi nulo. Esta estructura hereda de zhen-mini-1203, pero sin el bucle: las 8 capas del codificador se ejecutan una sola vez.

En cuanto al entrenamiento, la versión 1212 solo reentrenó el decodificador en dos rondas cortas para añadir los signos de puntuación como siguiente unidad. El codificador, la cabeza de selección de palabra y la tabla n-gram son idénticos bit a bit a los de la versión 1206, por lo que la selección de palabra es exactamente la de 1206. La composición de frases la escribe el decodificador (no se lee un carácter por sílaba como en versiones anteriores) y después el propio modelo reordena sus frases como modelo de lenguaje. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de referencias a textos web retenidos de C4 y LCCC para evaluación.

## Capacidades

- Selección de palabra (word choice): asigna una puntuación a cada candidato en chino simplificado, inglés y chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping): por ejemplo `qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`.
- Reordenación de las frases compuestas actuando como modelo de lenguaje.
- Predicción de siguientes palabras tras confirmar una unidad, en chino o inglés según el modo, incluyendo caracteres sueltos cuando se solicitan.
- Predicción de signos de puntuación como siguiente unidad (nuevo en 1212): `，`, `。`, `？`, `》` tras confirmar en chino; `.`, `,`, `!` tras una palabra en inglés.
- Completado de palabras chinas cuyos primeros caracteres ya están escritos.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también lo que hay después del cursor (`你的作业｜了吗`).
- Clasificación de texto (pipeline_tag del Hub: text-classification).
- Soporte multilingüe limitado a chino, inglés y cantonés.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Teclados predictivos en móvil y escritorio: el modelo ocupa 37,5 MB en un único archivo y ejecuta ~25 M de parámetros efectivos, lo que permite integrarlo en aplicaciones de IME con latencia baja sin GPU dedicada.
- Selección de candidatos en entrada pinyin: la cabeza de word choice puntúa cada candidato (94,38 % en el conjunto neutral v2) para ordenar la lista que ve el usuario al teclear.
- Composición de frases en chino simplificado: el decodificador convierte secuencias de sílabas en frases completas y las reordena como modelo de lenguaje, útil para entrada rápida por iniciales.
- Entrada en chino tradicional con zhuyin, jyutping o cangjie: cubre métodos de entrada de Taiwán, Hong Kong y cantonés, con reordenación de composición reportada en 75,8 % para zhuyin y 47,4 % para jyutping.
- Predicción de siguiente palabra y puntuación en chat: tras confirmar una unidad el modelo propone la siguiente palabra o signo, con acierto @1 del 32,5 % en chat para signos de puntuación, lo que acelera la escritura conversacional.
- Completado y relleno de huecos en edición de texto: con el cursor en mitad de una frase, lee el contexto posterior y propone la unidad que falta, útil en correctores o asistentes de redacción integrados en el teclado.
- Entrada bilingüe chino-inglés: en modo inglés propone siguientes palabras y puntuación (56,3 % @1 para signos tras palabra), adecuado para usuarios que alternan idiomas en la misma conversación.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan zhen-feather-1212 con zhen-mini-1212 y con zhen-feather-1206. Se presentan a continuación los valores de la model card (PyTorch fp32, tabla como PQ16, beam 12, primeras 5 de la lista).

| Métrica | zhen-feather-1212 | zhen-mini-1212 |
|---|---|---|
| Texto web, siguiente unidad es signo (2.191 filas), @1 / @5 | 51,8 / 83,5 % | 48,3 / 82,0 % |
| Texto web, signo entre las 5 | 93,3 % | 92,4 % |
| Texto web, siguiente unidad es palabra o carácter (11.841), @1 / @5 | 14,6 / 28,9 % | 12,6 / 26,1 % |
| Chat, siguiente unidad es signo (1.026), @1 / @5 | 32,5 / 71,5 % | 24,9 / 67,4 % |
| Chat, siguiente unidad es palabra o carácter (8.509), @1 / @5 | 13,0 / 29,4 % | 10,8 / 25,6 % |
| Inglés, signo tras palabra (5.653), @1 / @5 | 56,3 / 84,9 % | 51,1 / 80,8 % |

Acierto por signo (web, entre las 5): `，` 94,4 %, `。` 88,8 %, `、` 77,1 %, `”` 78,2 %, `？` 77,1 %, `》` 80,6 %, `）` 82,1 %, `：` 62,8 %, `“` 48,1 %, `《` 34,4 %.

| Métrica (sin signos) | zhen-feather-1206 | zhen-feather-1212 |
|---|---|---|
| Siguiente palabra, chino (modo palabra), primero / entre las 5 | 13,6 / 25,8 % | 13,9 / 25,9 % |
| Siguiente unidad, incluidos caracteres sueltos (3.548) | 19,1 / 34,4 % | 20,3 / 35,5 % |
| De ellos, caracteres sueltos (1.489) | 28,1 / 47,6 % | 31,9 / 51,2 % |
| Completado en chino | 53,3 / 75,4 % | 53,5 / 75,2 % |
| Siguiente palabra, inglés | 21,9 / 41,3 % | 22,0 / 41,4 % |
| Composición reordenada, web neutral / chat | 57,3 / 46,8 % | 56,7 / 46,3 % |
| Composición reordenada, pinyin tradicional / zhuyin / jyutping | 50,8 / 75,8 / 47,4 % | 50,5 / 75,7 / 47,1 % |
| Selección de palabra, neutral v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49 % | idéntico (codificador y cabeza de 1206) |

No se han publicado resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo completo pesa 37,5 MB y los pesos están en 8-bit, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU, en iGPU o en GPU consumer de gama baja (GTX 1050, RTX 3050, etc.). Para lotes grandes, cualquier GPU con 1-2 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas.
- Opciones de despliegue: ONNX Runtime (formato principal, librería onnx), safetensors con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no encajan con el tamaño ni con el propósito del modelo.
- Latencia y throughput: no se publican cifras concretas; el diseño (25 M de parámetros efectivos, tabla n-gram consultada por hashing con pocas filas por posición) apunta a latencias de milisegundos en CPU para una sola consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-feather-35M (1212) | 32,97 M pesos; ~25 M efectivos; ~89 M con tabla | 128 tokens | IME: word choice, composición, siguiente palabra | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhiyi-zhen-mini-E15M (1203/1212) | ~15 M efectivos | no disponible | IME: composición, siguiente palabra | Apache 2.0 | Hugging Face |
| zhen-feather-1206 | misma base que 1212 | 128 tokens | IME sin signos de puntuación | Apache 2.0 | Hugging Face (versión anterior) |

La comparación con modelos de propósito general no es representativa: se trata de un modelo de dominio específico (IME) y no de un LLM. Frente a zhen-mini-1212, la versión feather obtiene mejores resultados en todas las métricas de siguiente unidad publicadas (por ejemplo, 51,8 % frente a 48,3 % @1 en signos de texto web).

## Limitaciones y advertencias

- Modelo de dominio específico: no es un LLM general; no debe esperarse razonamiento abierto, código, matemáticas ni generación libre de texto.
- Contexto muy corto (128 tokens): no apto para documentos largos ni conversaciones de muchos turnos.
- Idiomas limitados a chino, inglés y cantonés; el resto de idiomas no están soportados.
- La selección de palabra es idéntica a la de 1206 (codificador y cabeza sin cambios), con lo que los errores de esa versión persisten.
- La composición reordenada baja ligeramente respecto a 1206 (0,1-0,6 puntos) y el acierto de siguiente palabra puede quedar hasta 0,6 puntos por detrás en algunos conjuntos.
- Los signos de puntuación solo se proponen cuando se solicitan explícitamente (`marks=True`); el comportamiento por defecto no los incluye.
- La aplicación Zhiyi IME distribuye todavía zhen-feather-1206 (desde la versión 1.8.0), no la 1212; la integración de la nueva versión está pendiente.
- Riesgo de alucinación en las predicciones: al ser un modelo predictivo, puede proponer unidades plausibles pero incorrectas, especialmente en texto ambiguo o fuera de dominio.
- No se documentan sesgos específicos ni evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias del proyecto Zhiyi IME y del modelo base mmBERT-small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-35M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo relacionado zhen-mini-E15M: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
