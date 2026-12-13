# zhiyi-ime/zhiyi-zhen-feather-E28M

## Resumen

Zhiyi Zhen-Feather-E28M es un modelo especializado en métodos de entrada (IME) para chino, inglés y cantonés, desarrollado por zhiyi-ime como parte del proyecto de código abierto Zhiyi IME. No es un modelo de lenguaje generativo de propósito general, sino una red compacta que resuelve tres tareas concretas dentro de un teclado predictivo: selección de palabra entre candidatos, composición de frases a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) y predicción de la siguiente unidad de texto (palabra, carácter o signo de puntuación).

El modelo parte de jhu-clsp/mmBERT-small y se distribuye en un único archivo de 37,5 MB que combina 8 capas de encoder ModernBERT de anchura 256 con 128 tokens de contexto, un decodificador de 4 capas y anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria n-gram compartida y hasheada de 1.000.003 filas por 64 valores almacenada en cuantización de producto. La nomenclatura "E28M" sigue el criterio de parámetros efectivos de Gemma 3n: alrededor de 25 millones de parámetros efectivos en la red que se ejecuta, más 64 millones de valores en la tabla de memoria que solo se consultan, sumando unos 89 millones en total.

La relevancia actual del modelo radica en su eficiencia extrema para despliegue en dispositivo: cabe en un archivo de decenas de megabytes, se exporta a ONNX y resuelve tareas de IME con latencias compatibles con la escritura interactiva. La versión 1212 que ocupa este repositorio añade signos de puntuación como siguiente unidad predecible, manteniendo intactos el encoder, la cabeza de selección de palabra y la tabla n-gram respecto a 1206, por lo que la selección de palabra es idéntica a la de su predecesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decodificador (4 capas, anchura 384) + tabla de memoria n-gram hasheada compartida |
| Parametros totales | 32.967.361 (safetensors); ~25 M efectivos en la red que se ejecuta, más 64 M de valores en la tabla n-gram consultada (~89 M en total) |
| Parametros activos | No es MoE; ~25 M efectivos por inferencia |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit (tag del repositorio); tabla n-gram almacenada como cuantización de producto de 16 bits (PQ16) |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo combina un encoder ModernBERT de 8 capas y anchura 256 que lee 128 tokens de contexto, un decodificador de 4 capas y anchura 384, un vocabulario de 32.000 tokens y una tabla de memoria n-gram compartida y hasheada de 1.000.003 filas por 64 valores almacenada en cuantización de producto (16 MB). La tabla se consulta por unas pocas filas por posición, con un coste computacional casi nulo, lo que explica la distinción entre parámetros efectivos (~25 M) y totales (~89 M). El modelo base es jhu-clsp/mmBERT-small, un encoder multilingüe compacto.

La composición de frases la escribe el decodificador, no se lee un carácter por sílaba como en versiones anteriores (1127 puntuaba cada sílaba por separado mediante la cabeza de selección de palabra). El decodificador actúa además como modelo de lenguaje que reordena sus propias frases candidatas. En la versión 1212 solo se entrenó adicionalmente el decodificador, en dos rondas cortas, para ofrecer signos de puntuación como siguiente unidad; el encoder, la cabeza de selección de palabra y la tabla n-gram son idénticos bit a bit a los de 1206. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que las evaluaciones usan texto web retenido de C4 y LCCC, diálogos de test de LCCC-base y filas en inglés.

## Capacidades

- Selección de palabra: una puntuación por candidato para chino simplificado e inglés, y para chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases a partir de sílabas tecleadas: pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos y jyutping. Ejemplos de la model card: `qu gong yuan san bu` → `去公园散步`, `w m ming tian jian` → `我们明天见`, `nei hou maa` → `你好嗎`.
- Reordenación de las frases compuestas por el propio decodificador actuando como modelo de lenguaje.
- Predicción de siguientes palabras tras confirmar una unidad: palabras en chino simplificado en modo chino y palabras en inglés en modo inglés.
- Predicción de caracteres sueltos cuando se solicitan (`是`, `我`, `的`).
- Predicción de signos de puntuación como siguiente unidad cuando se solicitan (novedad de 1212): `，` `。` `？` `》` tras confirmar en chino, `.` `,` `!` tras una palabra en inglés.
- Completado de una palabra china cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en medio del texto: con el cursor dentro del texto, lee también el texto posterior al cursor (`你的作业｜了吗`).
- Capacidades multilingües limitadas a chino, inglés y cantonés.

## Casos de uso

- Teclados predictivos en dispositivo: el modelo cabe en un archivo de 37,5 MB y se exporta a ONNX, por lo que puede integrarse en aplicaciones móviles o de escritorio sin depender de la nube, ofreciendo predicción de siguiente palabra y caracteres con latencia propia de la escritura interactiva.
- Composición de frases en pinyin para usuarios de chino simplificado: a partir de iniciales o pinyin completo, el decodificador escribe la frase completa y la reordena, reduciendo el número de pulsaciones necesarias en conversaciones cotidianas.
- Entrada en chino tradicional con múltiples esquemas: soporte de pinyin tradicional, zhuyin con tonos, jyutping, cangjie y Quick, útil para usuarios de Taiwán, Hong Kong y comunidades que emplean estos métodos.
- Escritura en cantonés: la composición a partir de jyutping (`nei hou maa` → `你好嗎`) permite teclear cantonés escrito sin cambiar de herramienta.
- Inserción de puntuación asistida: tras confirmar una unidad, el modelo ofrece signos de puntuación en la misma lista que palabras y caracteres (`你吃饭了吗` → `？` `，` `！` `啊` `。`), lo que agiliza la redacción sin recurrir a un teclado secundario.
- Edición y relleno de huecos en medio del texto: con el cursor dentro de una frase, el modelo lee el texto posterior y propone la unidad que falta, útil en correctores o en la edición de borradores.
- Completado de palabras chinas a medio teclear: cuando los primeros caracteres ya están escritos, el modelo completa la palabra, lo que acelera la escritura de términos frecuentes.
- Filtrado y reordenación de candidatos en un IME existente: la cabeza de selección de palabra puntúa cada candidato y puede integrarse en un motor de entrada ya desplegado para mejorar el orden de la lista.

## Benchmarks y rendimiento

Resultados de la model card (PyTorch fp32, tabla como PQ16, beam 12, primera unidad de la lista de 5; texto web retenido de C4 y LCCC, diálogos de test de LCCC-base y filas en inglés):

| Metrica | zhen-feather-1212 | zhen-mini-1212 |
|---|---|---|
| Texto web, siguiente unidad es un signo (@1 / @5) | 51,8 / 83,5 % | 48,3 / 82,0 % |
| Texto web, signo entre las 5 propuestas | 93,3 % | 92,4 % |
| Texto web, siguiente unidad es palabra o carácter (@1 / @5) | 14,6 / 28,9 % | 12,6 / 26,1 % |
| Texto web, signo en primera posición en filas de palabra | 12,4 % | 12,7 % |
| Chat, siguiente unidad es un signo (@1 / @5) | 32,5 / 71,5 % | 24,9 / 67,4 % |
| Chat, siguiente unidad es palabra o carácter (@1 / @5) | 13,0 / 29,4 % | 10,8 / 25,6 % |
| Inglés, signo tras una palabra (@1 / @5) | 56,3 / 84,9 % | 51,1 / 80,8 % |

Precisión por signo (web, entre las 5 propuestas): `，` 94,4 %, `。` 88,8 %, `、` 77,1 %, `”` 78,2 %, `？` 77,1 %, `》` 80,6 %, `）` 82,1 %, `：` 62,8 %, `“` 48,1 %, `《` 34,4 %.

Comparativa 1206 frente a 1212 (sin signos, `marks=False`):

| Metrica | zhen-feather-1206 | zhen-feather-1212 |
|---|---|---|
| Siguiente palabra, chino (modo palabra), primera / entre las 5 | 13,6 / 25,8 % | 13,9 / 25,9 % |
| Siguiente unidad, incluidos caracteres sueltos (3.548) | 19,1 / 34,4 % | 20,3 / 35,5 % |
| De ellos, caracteres sueltos (1.489) | 28,1 / 47,6 % | 31,9 / 51,2 % |
| Completado en chino | 53,3 / 75,4 % | 53,5 / 75,2 % |
| Siguiente palabra, inglés | 21,9 / 41,3 % | 22,0 / 41,4 % |
| Composición reordenada, web neutra / chat | 57,3 / 46,8 % | 56,7 / 46,3 % |
| Composición reordenada, pinyin tradicional / zhuyin / jyutping | 50,8 / 75,8 / 47,4 % | 50,5 / 75,7 / 47,1 % |
| Selección de palabra, neutra v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49 % | idéntica (encoder y cabeza de 1206) |

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, al tratarse de un modelo de ~25 M de parámetros efectivos en un archivo de 37,5 MB; cabe holgadamente en cualquier GPU de consumo actual y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU integradas. Cualquier GPU de consumo (por ejemplo, gama RTX) es más que suficiente.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, y también en dispositivos móviles mediante ONNX.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), PyTorch con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no están orientados a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. El diseño (128 tokens de contexto, tabla n-gram consultada por unas pocas filas por posición) apunta a un coste computacional muy bajo por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-feather-E28M (1212) | ~25 M efectivos / ~89 M totales | 128 tokens | IME: selección, composición, siguiente unidad | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhiyi-zhen-feather-1206 | ~25 M efectivos / ~89 M totales | 128 tokens | IME: selección, composición, siguiente unidad (sin signos) | Apache 2.0 | Hugging Face; incluido en Zhiyi IME desde 1.8.0 |
| zhiyi-zhen-mini-E15M (1203) | ~15 M efectivos | 128 tokens | IME: selección, composición, siguiente unidad | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en IME: no es un modelo de lenguaje generativo de propósito general y no debe emplearse para generación abierta, razonamiento o código.
- Contexto muy corto: 128 tokens, suficiente para la tarea pero insuficiente para documentos largos o conversaciones extensas.
- Cobertura lingüística limitada a chino (simplificado y tradicional), inglés y cantonés; no soporta otras lenguas.
- Riesgo de predicciones incorrectas en la siguiente unidad: la precisión @1 en texto web para palabras y caracteres es del 14,6 %, y algunos signos tienen precisión baja (`《` 34,4 %, `“` 48,1 %), por lo que las sugerencias deben presentarse como opciones, no como sustituciones automáticas.
- Los signos de puntuación solo se ofrecen cuando se solicitan explícitamente (`marks=True`) y únicamente como unidad completa siguiente.
- Respecto a 1206, la composición reordenada baja entre 0,1 y 0,6 puntos y algunas métricas de siguiente palabra quedan hasta 0,6 puntos por detrás; la selección de palabra es idéntica.
- Zhiyi IME distribuye actualmente zhen-feather-1206 (desde la versión 1.8.0), no 1212; la integración de 1212 en la aplicación aún no está confirmada.
- No se documentan en la información disponible sesgos específicos del dataset de entrenamiento ni evaluaciones de robustez frente a entradas adversarias.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E28M
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Modelo predecesor zhen-mini-1203: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
