# zhiyi-ime/zhiyi-zhen-feather

## Resumen

Zhiyi Feather-E25M (etiquetado internamente como zhen-feather-1212) es un modelo compacto de método de entrada (IME) desarrollado por el proyecto Zhiyi IME, orientado a la composición de texto en chino, inglés y cantonés. Se distribuye como un único archivo de 37,5 MB que combina un codificador de 8 capas ModernBERT de anchura 256 con una ventana de 128 tokens, un decodificador de 4 capas y anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria n-gram con hash compartida de 1.000.003 filas por 64 valores almacenada mediante cuantización de producto.

El modelo resuelve tres tareas dentro del flujo de escritura: selección de palabras candidatas (una puntuación por candidato), composición de frases completas a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) y predicción de la siguiente unidad (palabras, caracteres sueltos o signos de puntuación). Su relevancia actual radica en que ofrece estas capacidades en un paquete de 37,5 MB ejecutable en ONNX, con un coste computacional muy bajo, lo que lo hace apto para teclados móviles y aplicaciones de escritorio sin acelerador dedicado.

La versión 1212 sustituye a la 1206 en el mismo repositorio y añade la predicción de signos de puntuación como siguiente unidad, manteniendo intactos el codificador, la cabeza de selección de palabras y la tabla n-gram, por lo que la selección de palabras es idéntica a la de 1206. La aplicación Zhiyi IME todavía distribuye la versión 1206 desde la 1.8.0, no la 1212.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT (8 capas, anchura 256) + decodificador (4 capas, anchura 384) + tabla n-gram con hash (cuantización de producto) |
| Parametros totales | 32.967.361 (pesos completos en el Hub); aproximadamente 25 M efectivos en la red que se ejecuta, más 64 M de valores de tabla n-gram consultados por búsqueda |
| Parametros activos | No aplica (no es MoE); aproximadamente 25 M efectivos por token |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit (según tags); tabla n-gram en PQ16 (cuantización de producto de 16 bytes); pesos en fp32 para evaluación |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo sigue una estructura de dos torres: un codificador de 8 capas ModernBERT con anchura 256 que lee 128 tokens de contexto y produce representaciones para la selección de palabras, y un decodificador de 4 capas con anchura 384 que escribe directamente la frase completa a partir de las sílabas tecleadas y luego la reordena como modelo de lenguaje. A esto se suma una tabla de memoria n-gram con hash compartida de 1.000.003 filas por 64 valores, almacenada como cuantización de producto en 16 MB, que se consulta por filas (unas pocas por posición) con un coste computacional mínimo. El vocabulario es de 32.000 tokens.

La versión 1212 se obtuvo entrenando únicamente el decodificador durante dos rondas cortas adicionales para incorporar los signos de puntuación como siguiente unidad; el codificador, la cabeza de selección de palabras y la tabla n-gram permanecen bit a bit idénticos a los de 1206. La composición de frases la escribe el decodificador (no se lee un carácter por sílaba como en versiones anteriores), y después el propio decodificador reordena las frases generadas actuando como modelo de lenguaje. La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque las evaluaciones emplean textos retenidos de C4 y LCCC.

## Capacidades

- Selección de palabras: asigna una puntuación a cada candidato en chino simplificado, inglés, y chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) genera la frase completa, por ejemplo `qu gong yuan san bu` → `去公园散步` o `nei hou maa` → `你好嗎`.
- Predicción de siguientes palabras: el decodificador propone las próximas palabras tras confirmar una unidad, en chino o en inglés según el modo.
- Predicción de caracteres sueltos: ofrece caracteres individuales como siguiente unidad cuando se solicita.
- Predicción de signos de puntuación (novedad de 1212): propone marcas como `，`, `。`, `？`, `》` tras una confirmación en chino, o `.`, `,`, `!` tras una palabra en inglés, solo cuando se solicita explícitamente.
- Completado de palabras chinas cuyos primeros caracteres ya están escritos.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también lo que hay después del cursor (por ejemplo `你的作业｜了吗`).
- Reordenación de frases generadas actuando como modelo de lenguaje.
- Capacidades multilingües en chino, inglés y cantonés.

## Casos de uso

- Teclados móviles y de escritorio: el modelo cabe en 37,5 MB y se ejecuta en ONNX sin acelerador, por lo que puede integrarse en aplicaciones de IME en dispositivos con recursos limitados para ofrecer selección de palabras y predicción en tiempo real.
- Composición asistida de chino: un usuario teclea solo las iniciales o el pinyin completo y el decodificador escribe la frase entera, lo que reduce pulsaciones en la escritura de mensajes largos.
- Entrada de chino tradicional para usuarios de zhuyin, jyutping o cangjie: el modelo cubre estos esquemas de entrada con selección de candidatos y composición de frases, útil en Taiwán, Hong Kong y comunidades de habla cantonesa.
- Predicción de siguiente palabra en chats y correo: tras confirmar una palabra, el decodificador propone las siguientes unidades con una precisión @1 del 13,9 % en chino y del 22,0 % en inglés, adecuada para acelerar la escritura conversacional.
- Autocompletado de puntuación: en la redacción de textos, el modelo sugiere la marca adecuada (`，`, `。`, `？`) tras una confirmación, con una precisión @1 del 51,8 % en texto web y del 56,3 % en inglés cuando la siguiente unidad real es una marca.
- Relleno de huecos en edición de texto: con el cursor en mitad de una frase, el modelo lee el contexto posterior y propone la unidad que falta, útil en correctores y herramientas de edición.
- Completado de palabras parciales: cuando el usuario ya ha escrito los primeros caracteres de una palabra china, el modelo la completa, con una precisión @1 del 53,5 % en la tarea de completado.

## Benchmarks y rendimiento

Resultados de la model card (PyTorch fp32, tabla como PQ16, beam 12, primeras 5 propuestas; textos retenidos de C4, LCCC y filas en inglés):

| Tarea | zhen-feather-1212 @1 / @5 | zhen-mini-1212 @1 / @5 |
|---|---|---|
| Texto web, siguiente unidad es una marca (2.191 filas) | 51,8 / 83,5 % | 48,3 / 82,0 % |
| Texto web, una marca entre las 5 | 93,3 % | 92,4 % |
| Texto web, siguiente unidad es palabra o carácter (11.841) | 14,6 / 28,9 % | 12,6 / 26,1 % |
| Chat, siguiente unidad es una marca (1.026) | 32,5 / 71,5 % | 24,9 / 67,4 % |
| Chat, siguiente unidad es palabra o carácter (8.509) | 13,0 / 29,4 % | 10,8 / 25,6 % |
| Inglés, marca tras una palabra (5.653) | 56,3 / 84,9 % | 51,1 / 80,8 % |

Precisión por marca en texto web (entre las 5 propuestas): `，` 94,4 %, `。` 88,8 %, `、` 77,1 %, `”` 78,2 %, `？` 77,1 %, `》` 80,6 %, `）` 82,1 %, `：` 62,8 %, `“` 48,1 %, `《` 34,4 %. En filas cuya siguiente unidad es una palabra, una marca aparece primera en el 12,4 % de los casos.

Comparativa sin marcas (modo por defecto) entre 1206 y 1212:

| Tarea | zhen-feather-1206 | zhen-feather-1212 |
|---|---|---|
| Siguiente palabra, chino (modo palabra), primera / entre 5 | 13,6 / 25,8 % | 13,9 / 25,9 % |
| Siguiente unidad, con caracteres sueltos (3.548) | 19,1 / 34,4 % | 20,3 / 35,5 % |
| De ellas, caracteres sueltos (1.489) | 28,1 / 47,6 % | 31,9 / 51,2 % |
| Completado en chino | 53,3 / 75,4 % | 53,5 / 75,2 % |
| Siguiente palabra, inglés | 21,9 / 41,3 % | 22,0 / 41,4 % |
| Composición reordenada, web / chat neutro | 57,3 / 46,8 % | 56,7 / 46,3 % |
| Composición reordenada, pinyin tradicional / zhuyin / jyutping | 50,8 / 75,8 / 47,4 % | 50,5 / 75,7 / 47,1 % |
| Selección de palabras, neutro v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49 % | idéntico (codificador y cabeza de 1206) |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los aproximadamente 25 M de parámetros efectivos; el archivo completo es de 37,5 MB, por lo que la inferencia en 8 bits ocupa decenas de megabytes.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobradamente suficiente, pero no es necesaria.
- Cabe en cualquier GPU consumer y en dispositivos móviles o de bajo consumo gracias al formato ONNX y a la cuantización de 8 bits.
- Opciones de despliegue: ONNX Runtime (formato principal del repositorio), safetensors con PyTorch, y cualquier runtime compatible con ONNX. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño (128 tokens de contexto, 8 capas de anchura 256, consulta de unas pocas filas de tabla por posición) apunta a una latencia muy baja en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-feather (1212) | ~25 M efectivos + 64 M de tabla | 128 tokens | IME: selección, composición, predicción | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhiyi-zhen-mini (1212) | ~15 M efectivos (E15M) | no disponible | IME: selección, composición, predicción | Apache 2.0 | Hugging Face |
| zhen-feather-1206 | ~25 M efectivos | 128 tokens | IME (sin marcas) | Apache 2.0 | Hugging Face (versión anterior) |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta (128 tokens): no apta para contextos largos ni documentos extensos.
- La selección de palabras en la versión 1212 es idéntica a la de 1206; no incorpora mejoras en esa tarea.
- La composición reordenada baja entre 0,1 y 0,6 puntos respecto a 1206 en algunos conjuntos, y la predicción de palabras queda hasta 0,6 puntos por detrás en ciertos sets.
- Los signos de puntuación solo se ofrecen cuando se solicitan explícitamente (`marks=True`); por defecto no aparecen.
- Una marca ocupa un lugar en la lista de propuestas: en el 12,4 % de las filas cuya siguiente unidad es una palabra, una marca aparece primera, lo que puede introducir ruido.
- Precisión desigual por marca: `《` (34,4 %) y `“` (48,1 %) son claramente inferiores a `，` (94,4 %) o `。` (88,8 %).
- La aplicación Zhiyi IME distribuye todavía la versión 1206, no la 1212, por lo que la integración en producción requiere actualización manual.
- No se detallan en la model card los sesgos conocidos, la composición del dataset de entrenamiento ni los riesgos de alucinación; al ser un modelo de IME, el riesgo se limita a sugerencias incorrectas de palabras o frases.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales destacables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo relacionado zhen-mini: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
