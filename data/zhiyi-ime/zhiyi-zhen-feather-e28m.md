# zhiyi-ime/zhiyi-zhen-feather-E28M

## Resumen

Zhiyi Zhen Feather-E28M (denominado `zhen-feather-1212` en la model card) es un modelo de método de entrada (IME) para chino, inglés y cantonés desarrollado por zhiyi-ime, el componente de inteligencia del proyecto Zhiyi IME. No es un modelo de chat generalista: es un clasificador de texto y generador de secuencias especializado en tres tareas concretas de teclado, la elección de palabra candidata, la composición de frases a partir de sílabas tecleadas (pinyin, zhuyin, jyutping, cangjie) y la predicción de la siguiente palabra o carácter.

Su diseño es deliberadamente compacto: parte del encoder `jhu-clsp/mmBERT-small`, con 8 capas ModernBERT de anchura 256 y una ventana de 128 tokens, al que añade un decodificador de 4 capas de anchura 384 y una tabla de memoria de n-gramas con hash compartida de 1.000.003 filas por 64 valores almacenada en cuantización de producto. El resultado son unos 25 millones de parámetros efectivos en la red que se ejecuta y unos 89 millones contando la tabla de memoria, todo empaquetado en un único fichero de 37,5 MB.

La relevancia de esta versión (1212) radica en que el decodificador ahora propone también signos de puntuación como siguiente unidad, además de palabras y caracteres sueltos, algo que la versión anterior (1206) no sabía hacer. Es un modelo pensado para ejecutarse en el dispositivo del usuario, con licencia Apache 2.0 y pesos en ONNX y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decodificador de 4 capas (anchura 384) + tabla de memoria de n-gramas con hash compartida |
| Parametros totales | 32.967.361 (metadatos del Hub); aprox. 89 M contando la tabla de 64 M valores; aprox. 25 M efectivos en la red que se ejecuta |
| Parametros activos | No aplica (no es MoE); la tabla de memoria solo se consulta por filas |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit; tabla de n-gramas en cuantizacion de producto (PQ16) |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo combina un encoder `jhu-clsp/mmBERT-small` (8 capas ModernBERT de anchura 256, contexto de 128 tokens) con un decodificador autorregresivo de 4 capas y anchura 384, más una tabla de memoria de n-gramas con hash compartida de 1.000.003 filas por 64 valores almacenada en cuantización de producto (16 MB). El vocabulario es de 32.000 tokens. La composición de frases la escribe el decodificador, en lugar de puntuar cada sílaba por separado con la cabeza de elección de palabra, como hacía la versión 1127.

En la versión 1212 solo se reentrenó el decodificador, en dos rondas cortas, para añadir signos de puntuación como siguiente unidad. El encoder, la cabeza de elección de palabra y la tabla de n-gramas son idénticos bit a bit a los de 1206, por lo que la elección de palabra tiene exactamente el mismo rendimiento que en 1206. La model card no detalla el número de tokens de entrenamiento ni la composición completa del dataset; sí menciona evaluación sobre textos de C4, LCCC-base y diálogos de test de LCCC.

## Capacidades

- Elección de palabra: una puntuación por candidato para chino simplificado e inglés, y para chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping), con reordenación posterior de las frases generadas como modelo de lenguaje.
- Predicción de siguientes palabras tras confirmar una palabra, en chino o en inglés según el modo, incluyendo caracteres sueltos cuando se solicitan.
- Predicción de signos de puntuación como siguiente unidad (novedad de 1212), solo cuando se piden explícitamente y solo como unidad completa.
- Finalización de palabras chinas ya empezadas y relleno de huecos en mitad del texto, leyendo también el texto posterior al cursor.
- Soporte multilingüe limitado a chino, inglés y cantonés.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Integración en un teclado chino de escritorio o móvil: el modelo puntúa candidatos y predice la siguiente palabra en un fichero de 37,5 MB, lo que permite ejecutarlo en el dispositivo sin GPU dedicada.
- Composición de frases en pinyin: el decodificador convierte secuencias como `qu gong yuan san bu` en `去公园散步`, útil para usuarios que escriben frases completas sin seleccionar carácter a carácter.
- Entrada en chino tradicional con zhuyin o jyutping: cubre usuarios de Taiwán, Hong Kong y Macao con los mismos pesos, sin modelos adicionales.
- Predicción de puntuación en editores de texto: tras confirmar una palabra, el modelo propone `，`, `。`, `？` o `》` como siguiente unidad, lo que acelera la escritura de texto corrido.
- Relleno de huecos en edición: con el cursor en mitad de una frase, el modelo lee el texto posterior y sugiere la unidad que falta, útil en correctores y editores de documentos.
- Autocompletado en inglés dentro del mismo IME: propone palabras y puntuación en inglés cuando el modo activo es inglés, sin cambiar de modelo.
- Evaluación comparativa de IME: sus métricas de acierto @1 y @5 sobre C4 y LCCC permiten medir mejoras de un motor de entrada frente a versiones anteriores.

## Benchmarks y rendimiento

Resultados de la model card (PyTorch fp32, tabla en PQ16, beam 12, primera posición y top-5):

| Conjunto | zhen-feather-1212 | zhen-mini-1212 |
|---|---|---|
| Texto web, siguiente unidad es signo (2.191 filas) | 51,8 / 83,5 % | 48,3 / 82,0 % |
| Texto web, signo entre los 5 | 93,3 % | 92,4 % |
| Texto web, siguiente unidad es palabra o carácter (11.841) | 14,6 / 28,9 % | 12,6 / 26,1 % |
| Chat, siguiente unidad es signo (1.026) | 32,5 / 71,5 % | 24,9 / 67,4 % |
| Chat, siguiente unidad es palabra o carácter (8.509) | 13,0 / 29,4 % | 10,8 / 25,6 % |
| Inglés, signo tras palabra (5.653) | 56,3 / 84,9 % | 51,1 / 80,8 % |

Comparativa con la versión anterior, sin signos (`marks=False`):

| Tarea | zhen-feather-1206 | zhen-feather-1212 |
|---|---|---|
| Siguiente palabra, chino (modo palabra), primero / en los 5 | 13,6 / 25,8 % | 13,9 / 25,9 % |
| Siguiente unidad, caracteres sueltos incluidos (3.548) | 19,1 / 34,4 % | 20,3 / 35,5 % |
| De ellos, caracteres sueltos (1.489) | 28,1 / 47,6 % | 31,9 / 51,2 % |
| Finalización en chino | 53,3 / 75,4 % | 53,5 / 75,2 % |
| Siguiente palabra, inglés | 21,9 / 41,3 % | 22,0 / 41,4 % |
| Composición reordenada, web neutral / chat | 57,3 / 46,8 % | 56,7 / 46,3 % |
| Composición reordenada, pinyin tradicional / zhuyin / jyutping | 50,8 / 75,8 / 47,4 % | 50,5 / 75,7 / 47,1 % |
| Elección de palabra, neutral v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49 % | idéntico |

Por signo (web, entre los 5): `，` 94,4 %, `。` 88,8 %, `、` 77,1 %, `”` 78,2 %, `？` 77,1 %, `》` 80,6 %, `）` 82,1 %, `：` 62,8 %, `“` 48,1 %, `《` 34,4 %. En filas cuyo siguiente elemento es una palabra, un signo aparece primero en el 12,4 % de los casos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el repo completo ocupa 0,7 GB y el fichero de pesos 37,5 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer sirve, pero no aporta ventaja significativa.
- Cabe en cualquier GPU consumer y en dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (formato principal), con pesos también en safetensors; no se mencionan integraciones con vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| zhiyi-zhen-feather-E28M (1212) | aprox. 25 M efectivos / 89 M con tabla | 128 tokens | IME: elección, composición, siguiente palabra | Apache 2.0 |
| zhiyi-zhen-feather-1206 | aprox. 25 M efectivos | 128 tokens | IME sin signos de puntuación | Apache 2.0 |
| zhiyi-zhen-mini-E15M (1203) | aprox. 15 M efectivos | no disponible | IME, misma familia | Apache 2.0 |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Encoder multilingüe base | no disponible |

No se dispone de comparativas con IME comerciales ni con modelos de lenguaje generalistas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en IME: no es un modelo de chat ni de generación libre; usarlo fuera de sus tres tareas produce resultados pobres.
- Contexto muy corto (128 tokens), suficiente para teclado pero insuficiente para documentos largos.
- La ventana de predicción mira solo 128 tokens hacia atrás y, en relleno de huecos, el texto posterior al cursor.
- Los signos de puntuación solo se proponen cuando se piden explícitamente (`marks=True`); por defecto no aparecen.
- En filas cuyo siguiente elemento es una palabra, un signo aparece primero en el 12,4 % de los casos, lo que introduce falsos positivos si se activan los signos.
- La composición reordenada baja entre 0,1 y 0,6 puntos respecto a 1206.
- Idiomas limitados a chino, inglés y cantonés; no hay soporte para otras lenguas.
- Riesgo de sesgo en los datos de entrenamiento (C4, LCCC): no se documenta análisis de sesgos.
- La versión que envía Zhiyi IME 1.8.0 es 1206, no 1212; la integración debe actualizarse manualmente.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E28M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Versión mini de la familia: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
