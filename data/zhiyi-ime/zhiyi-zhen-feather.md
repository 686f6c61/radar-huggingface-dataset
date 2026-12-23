# zhiyi-ime/zhiyi-zhen-feather

## Resumen

Zhiyi Zhen-Feather (zhen-feather-1222) es un modelo para métodos de entrada (IME) en chino, inglés y cantonés desarrollado por zhiyi-ime. Construido sobre jhu-clsp/mmBERT-small, resuelve tres tareas propias de un teclado inteligente: selección de palabra candidata (word choice), composición de frases completas a partir de sílabas tecleadas (sentence composition) y predicción de la siguiente palabra o carácter (next-word prediction). Su interés radica en que comprime todo el sistema en un único archivo de 37,5 MB con unos 25 millones de parámetros efectivos, más una tabla de memoria de n-gramas con hash de 64 millones de valores almacenada en cuantización de producto (PQ16, 16 MB), lo que suma unos 89 millones de parámetros en total.

La versión 1222 añade pinyin simplificado con tonos tecleados y dos códigos de forma tradicional nuevos (Array 30 y Dayi), manteniendo las entradas y salidas de la versión 1212. Está pensada para ejecutarse localmente en el propio dispositivo del usuario, con inferencia ONNX y pesos safetensors, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decoder de 4 capas (anchura 384) + tabla de memoria de n-gramas con hash compartida |
| Parametros totales | 32.967.361 (metadatos Hub); ~25 M efectivos + tabla de 64 M valores (~89 M en total) |
| Parametros activos | No es MoE; ~25 M efectivos en la red que se ejecuta |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit; tabla de n-gramas en product quantization PQ16 |
| Idiomas soportados | zh, en, yue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (un archivo de 37,5 MB) |
| Vocabulario | 32.000 tokens |
| Modelo base | jhu-clsp/mmBERT-small |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo combina un encoder de 8 capas ModernBERT de anchura 256 que lee 128 tokens de contexto, un decoder de 4 capas de anchura 384 y una tabla de memoria de n-gramas con hash compartida de 1.000.003 filas por 64 valores, almacenada en cuantización de producto PQ16. La tabla se consulta por pocas filas en cada posición, de modo que aporta capacidad de memoria sin apenas coste de cómputo; de ahí la distinción entre parámetros efectivos (~25 M) y totales (~89 M), siguiendo la nomenclatura de Gemma 3n.

El entrenamiento de la versión 1222 parte de la 1212, que recibió una ronda adicional sobre su propia mezcla de datos más las filas nuevas (tonos en pinyin simplificado, Array 30 y Dayi), y luego se promediaron los pesos con la 1212 en proporción 0,7 / 0,3. La tabla de n-gramas se volvió a almacenar como PQ16. No se detallan en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Selección de palabra (word choice): puntúa candidatos para chino simplificado (pinyin completo con o sin tonos tecleados), inglés y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping) el decoder escribe la frase completa y luego la reordena como modelo de lenguaje; por ejemplo `qu gong yuan san bu` → `去公园散步`.
- Predicción de siguientes palabras: tras confirmar una palabra, propone las siguientes en chino o inglés, incluidos caracteres individuales cuando se solicita y signos de puntuación.
- Autocompletado de palabras chinas cuando ya se han tecleado los primeros caracteres.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también lo que hay después del cursor (`你的作业｜了吗`).
- Reconocimiento de tonos en pinyin simplificado: cada sílaba lleva id de unidad + 3833 × tono (tonos 1-4 o 5 para el neutro).
- Soporte multilingüe: chino (simplificado y tradicional), inglés y cantonés (yue) mediante Jyutping.
- Clasificación de texto como tarea de pipeline declarada (text-classification).

## Casos de uso

- Teclado chino en escritorio y móvil: integrar el modelo como motor de candidatos en un IME (el proyecto Zhiyi IME ya lo distribuye desde la versión 1.8.2, con la 1212) para seleccionar palabras y componer frases con 128 tokens de contexto.
- Composición de frases en pinyin sin tonos: en entornos donde el usuario teclea solo iniciales o pinyin completo, el decoder genera la frase entera y la reordena, reduciendo pulsaciones en mensajería.
- Predicción de siguiente palabra en chats: proponer palabras en chino o inglés y signos de puntuación tras cada confirmación, útil para acelerar la escritura en aplicaciones de mensajería.
- Entrada en chino tradicional con códigos de forma: usuarios de Cangjie, Quick, Array 30 o Dayi obtienen selección de candidatos con precisión del 77-94 % en los conjuntos de prueba reportados.
- Entrada en cantonés con Jyutping: composición y selección de palabras para hablantes de cantonés, un caso poco cubierto por IMEs genéricos.
- Autocompletado en mitad de texto: edición de documentos donde el cursor está en medio de una frase y se necesita completar o predecir el hueco (`你的作业｜了吗`).
- Despliegue en dispositivo con recursos limitados: al ocupar 37,5 MB en un archivo ONNX y ~25 M parámetros efectivos, es viable en móviles o navegadores sin GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados por el autor en PyTorch fp32 con la tabla en PQ16, comparando 1212 y 1222:

| Prueba | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|
| Word choice, palabras y pares (4.719), sin tonos / todos los tonos | 90,8 / 91,2 % | 90,7 / 92,6 % |
| Word choice, entrada larga (1.345), sin tonos / con tonos | 85,2 / 86,9 % | 85,8 / 88,2 % |
| Word choice con filtro de lectura, sin tonos / con tonos | 88,9 / 91,0 % | 89,1 / 91,4 % |
| Composición, pinyin largo (3.000), frase completa, sin tonos / todos / mitad | 59,3 / 64,9 / 62,3 % | 60,0 / 65,9 / 62,7 % |
| Array 30 (3.000 filas) | 84,4 % | 88,4 % |
| Dayi (3.000 filas) | 87,0 % | 88,6 % |
| Cangjie 5 (comparación) | 94,3 % | 94,2 % |
| Quick 3 (comparación) | 76,3 % | 77,4 % |
| Word choice neutral v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49 % | 94,30 / 94,38 / 92,58 / 72,80 % |
| Composición reordenada, web / chat | 56,7 / 46,3 % | 57,4 / 46,2 % |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 50,5 / 75,7 / 47,1 % | 50,6 / 75,1 / 46,2 % |
| Siguiente palabra, chino (modo palabra), primera / en el top 5 | 13,9 / 25,9 % | 14,2 / 25,7 % |
| Siguiente unidad, incluidos caracteres sueltos (3.548) | 20,3 / 35,5 % | 20,4 / 35,3 % |
| Completado chino | 53,5 / 75,2 % | 53,4 / 75,2 % |
| Siguiente palabra, inglés | 22,0 / 41,4 % | 21,9 / 41,2 % |
| Puntuación: texto web, siguiente unidad es un signo (2.191), primera / en el top 5 | 51,8 / 83,5 % | 52,5 / 83,6 % |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo ONNX ocupa 37,5 MB y la tabla de n-gramas 16 MB, por lo que cabe holgadamente en cualquier dispositivo con unos pocos cientos de MB de memoria.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) sería sobredimensionada para este modelo.
- Cabe en GPU consumer y en dispositivos móviles o navegadores mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (librería declarada: onnx) y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables directamente en la información proporcionada; la única referencia interna es la versión anterior zhen-feather-1212, que esta 1222 sustituye en el mismo repositorio con las mismas entradas y salidas.

| Aspecto | zhen-feather-1212 | zhen-feather-1222 |
|---|---|---|
| Parámetros efectivos | ~25 M | ~25 M |
| Contexto | 128 tokens | 128 tokens |
| Tonos en pinyin simplificado | No entrenado (lee por vectores de Zhuyin) | Sí, con tonos tecleados |
| Array 30 / Dayi | No (lee el código sin marca) | Sí, con marcas `array:` y `dayi:` |
| Licencia | apache-2.0 | apache-2.0 |
| Disponibilidad | Distribuido en Zhiyi IME 1.8.2 | En el repositorio, aún no distribuido en el IME |

## Limitaciones y advertencias

- Contexto limitado a 128 tokens, insuficiente para documentos largos o conversaciones extensas.
- Precisión de composición de frases moderada (60-66 % en pinyin largo), inferior a la de selección de palabra; conviene combinarla con reordenación o filtros.
- La predicción de siguiente palabra en inglés es baja (21,9 % en primera posición, 41,2 % en el top 5).
- Riesgo de alucinación en la composición libre de frases a partir de sílabas, especialmente con entradas ambiguas o sin tonos.
- La versión 1222 aún no se distribuye en Zhiyi IME (la 1.8.2 usa la 1212); quien la integre debe validar compatibilidad, aunque las entradas y salidas son las de 1212.
- El modelo está especializado en IME y clasificación de texto; no es un modelo de propósito general para generación abierta.
- Licencia Apache 2.0 permite uso comercial con atribución; revisar las obligaciones de la licencia del modelo base jhu-clsp/mmBERT-small.
- No se detallan sesgos conocidos ni composición exacta del dataset de entrenamiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.2 de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.2
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
