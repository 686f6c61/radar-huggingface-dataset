# zhiyi-ime/zhiyi-ml-pumpkin-E92M

## Resumen

Zhiyi ml-pumpkin-E92M (denominación interna ml-pumpkin-1222) es un modelo especializado en métodos de entrada (IME) desarrollado por zhiyi-ime para su proyecto Zhiyi IME. No es un modelo de propósito general: resuelve tres tareas concretas de escritura asistida —elección de palabra (word choice) entre candidatos, composición de frase larga a partir de sílabas tecleadas y predicción de la siguiente palabra o signo de puntuación— en chino simplificado, chino tradicional, inglés, japonés, coreano y vietnamita.

Se construye sobre el encoder jhu-clsp/mmBERT-small, con 16 capas ModernBERT de anchura 384 y un vocabulario de 100.000 tokens, al que se añade una tabla de memoria de n-gramas con hash compartida (2.000.003 filas × 64, almacenada en cuantización de producto PQ16, 32 MB) y un decodificador de 8 capas (4 con self-attention y 4 ligeras con cross-attention coseno). El conjunto se distribuye en un único archivo ONNX.

La nomenclatura E92M sigue la convención de parámetros efectivos de Gemma 3n: unos 92 millones de parámetros efectivos en la red que se ejecuta y unos 128 millones de valores en la tabla de n-gramas, que solo se consultan por filas (casi sin cómputo), para un total de aproximadamente 220 millones. La versión 1222 añade tonos escritos en pinyin simplificado y dos códigos de forma para chino tradicional (Array 30 y Dayi).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (mmBERT-small, 16 capas, anchura 384) + tabla de memoria de n-gramas con hash + decodificador de 8 capas (4 con self-attention, 4 con cross-attention coseno) |
| Parametros totales | 124.022.665 (metadatos del Hub); ~220 M contando la tabla de n-gramas de 128 M valores |
| Parametros activos | ~92 M efectivos (red que se ejecuta); la tabla de n-gramas se consulta por filas |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Tabla de n-gramas en cuantización de producto PQ16; pesos exportados a ONNX y safetensors; cuantizaciones adicionales no disponibles |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (un único archivo) y safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder jhu-clsp/mmBERT-small, configurado con 16 capas ModernBERT de anchura 384 y un vocabulario reducido a 100.000 tokens del tokenizador de mmBERT-small. Sobre esa representación opera una tabla de memoria de n-gramas con hash compartida de 2.000.003 filas por 64 dimensiones, almacenada en cuantización de producto PQ16 (32 MB), que se consulta para unas pocas filas por posición con un coste de cómputo mínimo. La cabeza de salida es un decodificador de 8 capas: las 4 primeras usan self-attention y las 4 restantes son capas ligeras con cross-attention coseno y un bloque feed-forward, sin self-attention. Todo el grafo se empaqueta en un único archivo ONNX.

El entrenamiento de la versión 1222 partió de ml-pumpkin-1214, que recibió una ronda corta adicional sobre su propia mezcla de datos más las nuevas filas de tonos y códigos de forma, y después se promedió con pesos 0,7 / 0,3 respecto a 1214. La tabla de n-gramas se volvió a almacenar como PQ16. Los datos de entrenamiento concretos (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La composición de frases largas se realiza de forma autorregresiva con el decodificador, generando 8 hipótesis con beam 8 que el mismo decodificador reordena leídas como modelo de lenguaje.

## Capacidades

- Elección de palabra (word choice): una puntuación por candidato en chino simplificado (pinyin completo con o sin tonos tecleados), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita.
- Composición de frases: convierte una entrada larga en una frase escrita token a token por el decodificador, un carácter por sílaba tecleada (en japonés, por kana), en chino simplificado, chino tradicional y japonés; genera 8 frases con beam 8 y las reordena con el mismo decodificador usado como modelo de lenguaje.
- Predicción de siguientes palabras en los seis idiomas: tras confirmar una palabra, para completar una palabra, a mitad de texto (leyendo también el texto posterior al cursor), caracteres sueltos cuando se solicitan y signos de puntuación (por ejemplo `，`, `。`, `！`, `.`, `,`) como unidad propia.
- Lectura de tonos en pinyin simplificado: cada sílaba lleva id de unidad + 3833 × tono (tonos 1-4 o 5 para el neutro), configurable en `config.json` (`ml.tones`).
- Códigos de forma para chino tradicional con marca explícita: `array:` para Array 30 (行列 30) y `dayi:` para Dayi (大易), configurables en `ml.shape_marks`.
- Compatibilidad de interfaz con ml-pumpkin-1214: las entradas y salidas del archivo son las mismas, de modo que un cliente escrito para 1214 funciona sin cambios.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento.

## Casos de uso

- Motor de método de entrada en escritorio y móvil: el modelo puntúa los candidatos de cada sílaba tecleada en pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 o Dayi y devuelve el orden de preferencia; su tamaño efectivo de ~92 M y su formato ONNX permiten ejecutarlo en local junto al teclado sin depender de la nube.
- Composición de pinyin largo a frase completa: cuando el usuario teclea una secuencia larga sin elegir candidatos intermedios, el decodificador escribe la frase carácter a carácter y reordena 8 hipótesis con beam 8; la ventana de 256 tokens cubre entradas de varias decenas de sílabas.
- Predicción de siguiente palabra en chino, inglés, japonés, coreano y vietnamita: tras confirmar una palabra, el modelo propone la siguiente (o completa la actual) leyendo tanto el texto anterior como el posterior al cursor, útil para acelerar la escritura en editores y formularios.
- Sugerencia automática de puntuación: el modelo puede emitir signos como `，`, `。`, `！`, `.` o `,` como unidad siguiente, lo que permite insertar puntuación sin interrumpir el flujo de tecleo.
- Transcripción de chino tradicional con códigos de forma: un usuario de Taiwán o Hong Kong que teclee Cangjie, Quick, Array 30 o Dayi obtiene la elección de palabra con una precisión del 88,0 % y 88,6 % en Array 30 y Dayi (frente al 54,9 % y 57,6 % del orden de la tabla de códigos), y del 95,4 % y 79,3 % en Cangjie 5 y Quick 3.
- Entrada multilingüe con cambio de idioma: al cubrir seis idiomas en un mismo modelo, un IME puede atender a usuarios que alternan chino, inglés, japonés, coreano y vietnamita sin cargar modelos separados por idioma.
- Investigación sobre IME de bajo coste: la combinación de encoder compacto, tabla de n-gramas consultada por filas y decodificador ligero con cross-attention coseno sirve como referencia reproducible para estudiar el equilibrio entre parámetros efectivos y almacenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (PyTorch fp32, tabla de n-gramas como PQ16):

| Prueba | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|
| Elección de palabra, pinyin simplificado completo, palabras y pares (4.719): sin tonos / todas las sílabas con tono | 91,5 / 92,2 % | 91,6 / 92,9 % |
| Elección de palabra, entrada larga (1.345): sin tonos / todas las sílabas con tono | 86,4 / 89,6 % | 86,5 / 90,0 % |
| Composición, pinyin largo (3.000), frase completa: sin tonos / todas las sílabas / aproximadamente la mitad | 62,8 / 66,3 / 62,3 % | 62,7 / 67,1 / 63,3 % |
| Elección de palabra, Array 30 (3.000 filas) | 83,2 % | 88,0 % |
| Elección de palabra, Dayi (3.000 filas) | 85,0 % | 88,6 % |
| Elección de palabra, Cangjie 5 (comparación) | 95,5 % | 95,4 % |
| Elección de palabra, Quick 3 (comparación) | 79,4 % | 79,3 % |
| Elección de palabra, neutral v2 / v3 / v4 / v5 | 94,97 / 94,53 / 91,92 / 76,88 % | 94,82 / 94,50 / 92,08 / 76,86 % |
| Composición reordenada, web / chat | 58,6 / 46,5 % | 57,8 / 46,3 % |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 56,1 / 79,8 / 51,2 % | 56,1 / 79,3 / 52,0 % |
| Composición reordenada, kana japonés | 77,8 % | 77,6 % |
| Siguiente palabra, chino, primera / en el top 5 | 15,6 / 27,8 % | 15,7 / 28,0 % |
| Siguiente unidad, incluidos caracteres sueltos | 20,8 / 36,8 % | 20,4 / 36,9 % |
| Siguiente palabra, inglés | 24,0 / 43,9 % | 24,5 / 44,1 % |
| Completado en inglés | 27,9 / 38,0 % | 26,4 / 39,5 % |
| Completado en japonés | 53,0 / 75,2 % | 52,0 / 75,2 % |

Para Array 30 y Dayi, la referencia del orden de la tabla de códigos es 54,9 % y 57,6 % respectivamente; para Cangjie 5 y Quick 3, 67,4 % y 39,1 %. En los conjuntos completos de elección de palabra, 10 de 23 pruebas mejoran y 12 empeoran según la model card. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,1 GB; el modelo en ONNX con la tabla de n-gramas en PQ16 (32 MB) y ~92 M de parámetros efectivos debería caber holgadamente en menos de 1 GB en fp32 y bastante menos en cuantizaciones de 8 o 4 bits. No se han publicado cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) debería ser suficiente.
- Cabe en GPU consumer: sí, por el tamaño efectivo del modelo; no hay datos oficiales de latencia ni throughput.
- Opciones de despliegue: el artefacto principal es ONNX, ejecutable con ONNX Runtime; los pesos también están en safetensors. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ml-pumpkin-E92M (1222) | ~92 M efectivos (~220 M con la tabla de n-gramas) | 256 tokens | IME: elección de palabra, composición, siguiente palabra | Apache 2.0 | Hugging Face (ONNX, safetensors) |
| zhiyi-ml-pumpkin-1214 | ~92 M efectivos | 256 tokens | IME, sin tonos en pinyin simplificado ni Array 30/Dayi | Apache 2.0 | Historial del mismo repositorio |
| zhiyi-ml-flash-E73M (Flash 1222) | ~73 M efectivos | No disponible | IME; 8 capas de encoder y 2 capas ligeras de decodificador | No disponible | Hugging Face (zhiyi-ime) |
| jhu-clsp/mmBERT-small | Modelo base multilingüe | No disponible | Encoder multilingüe de propósito general | No disponible | Hugging Face |

La comparativa con modelos de IME de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de clasificación y generación restringida a tareas de IME; no es un modelo de chat ni de propósito general.
- La ventana de contexto es de 256 tokens, insuficiente para documentos largos.
- La composición de frases largas tiene una precisión moderada: 62,7-67,1 % en pinyin simplificado y 46,3-58,6 % tras reordenar en web y chat; conviene ofrecer siempre alternativas al usuario.
- La predicción de siguiente palabra es baja en primera posición (15,7 % en chino, 24,5 % en inglés), aunque sube en el top 5 (28,0 % y 44,1 %).
- La versión 1222 es una vista previa: según la model card, Zhiyi IME todavía no la usa porque su motor no puede ejecutar las capas ligeras del decodificador.
- Los tonos en pinyin simplificado se aprendieron a partir de los vectores de tono que el modelo había aprendido con Zhuyin, no de entrenamiento específico previo en 1214; la mejora es modesta (92,2 % → 92,9 %).
- En los conjuntos completos de elección de palabra, 12 de 23 pruebas empeoran respecto a 1214, por lo que la actualización no es uniformemente mejor.
- No hay datos publicados sobre sesgos, tasas de alucinación ni evaluación fuera de los conjuntos internos del autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base jhu-clsp/mmBERT-small debe verificarse por separado.
- El modelo no tiene soporte de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-E92M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo relacionado (Flash 1222): https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Todos los modelos Zhiyi: https://huggingface.co/zhiyi-ime
- Modelo base: jhu-clsp/mmBERT-small (referenciado en los metadatos; no se proporciona URL en la información disponible)
