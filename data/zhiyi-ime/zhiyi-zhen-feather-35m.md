# zhiyi-ime/zhiyi-zhen-feather-35M

## Resumen

Zhiyi Zhen Feather E25M (zhen-feather-1212) es un modelo especializado en métodos de entrada (IME) para chino y inglés, desarrollado por zhiyi-ime como parte del proyecto Zhiyi IME. Resuelve tres tareas concretas de un teclado predictivo: selección de palabras candidatas, composición de oraciones a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping) y predicción de la siguiente unidad de texto (palabras, caracteres sueltos y signos de puntuación).

El modelo parte de jhu-clsp/mmBERT-small y añade una arquitectura en dos etapas: un codificador de 8 capas ModernBERT de anchura 256 que lee 128 tokens de contexto, y un decodificador de 4 capas de anchura 384 que genera las unidades de texto. Incorpora además una tabla de memoria de n-gramas con hash compartida (1.000.003 filas x 64, cuantizada a 16 MB) de 64 millones de valores que solo se consulta, no se computa. Todo el modelo cabe en un único archivo de 37,5 MB, con unos 25 millones de parámetros efectivos en la red que se ejecuta y unos 89 millones en total contando la tabla.

La relevancia actual radica en su eficiencia extrema para un despliegue en cliente: un IME que corre en un teléfono o un escritorio con ONNX, con 128 tokens de contexto y capacidad de predicción mid-text (rellenar un hueco con el cursor dentro del texto) y de ofrecer signos de puntuación como siguiente unidad. La versión 1212 reemplaza a 1206 en el repositorio, aunque la aplicación Zhiyi IME todavía distribuye 1206 desde la versión 1.8.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT (8 capas, anchura 256) + decodificador de 4 capas (anchura 384) + tabla de memoria de n-gramas con hash |
| Parametros totales | 32.967.361 (metadatos del Hub); ~89 M en total según la model card (25 M efectivos en la red + 64 M en la tabla de n-gramas) |
| Parametros activos | No disponible (no es MoE; la model card usa el término "E25M" al estilo de Gemma 3n para parámetros efectivos) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | 8-bit (etiqueta del Hub); la tabla de n-gramas se almacena como product quantization (PQ16, 16 MB) |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors; archivo único de 37,5 MB; repositorio de 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un híbrido de codificador y decodificador. El codificador son 8 capas de ModernBERT de anchura 256 que procesan 128 tokens de contexto y alimentan una cabeza de selección de palabras (word choice). El decodificador es un transformer de 4 capas y anchura 384 que genera las unidades de texto: escribe la oración completa a partir de las sílabas tecleadas (por ejemplo, `qu gong yuan san bu` → `去公园散步`, `nei hou maa` → `你好嗎`) y luego reordena sus propias oraciones como modelo de lenguaje. La tabla de memoria de n-gramas con hash (1.000.003 filas x 64, en product quantization) se consulta en unas pocas filas por posición, con casi ningún coste de cómputo. El vocabulario es de 32.000 tokens.

La versión 1212 solo reentrenó el decodificador (dos rondas cortas) para añadir signos de puntuación como siguiente unidad; el codificador, la cabeza de selección de palabras y la tabla de n-gramas son idénticos bit a bit a los de 1206. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, aunque las evaluaciones se hicieron sobre texto web retenido de C4 y LCCC, diálogos de test de LCCC-base y filas en inglés. No se menciona RLHF ni DPO. La innovación destacable es la sustitución de la puntuación por carácter (que en 1127 evaluaba cada sílaba tecleada por separado con la cabeza de selección de palabras) por una composición generada por el decodificador y reordenada como modelo de lenguaje.

## Capacidades

- Selección de palabras (word choice): una puntuación por candidato para chino simplificado, inglés y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie y Quick.
- Composición de oraciones a partir de sílabas tecleadas: pinyin completo o iniciales, pinyin tradicional, Zhuyin con tonos y Jyutping.
- Predicción de la siguiente palabra tras confirmar una palabra: palabras en chino simplificado en modo chino y palabras en inglés en modo inglés.
- Predicción de caracteres sueltos (`是`, `我`, `的`) cuando se solicita.
- Predicción de signos de puntuación como siguiente unidad (novedad en 1212): `，` `。` `？` `》` tras una confirmación en chino y `.` `,` `!` tras una palabra en inglés, solo cuando se pide (`marks=True`).
- Completado de una palabra china cuyos primeros caracteres ya están tecleados.
- Relleno de huecos mid-text: con el cursor dentro del texto, el modelo también lee el texto posterior (`你的作业｜了吗`).
- Reordenación de sus propias oraciones como modelo de lenguaje (composition re-ranked).
- Salida en un único archivo ONNX de 37,5 MB apta para ejecución en cliente.

## Casos de uso

- Teclado predictivo en móvil y escritorio: el modelo cabe en 37,5 MB y ofrece selección de palabras, composición y siguiente palabra con 128 tokens de contexto, lo que permite integrarlo en un IME sin depender de la nube.
- Entrada en chino simplificado con pinyin: a partir de iniciales o pinyin completo, el decodificador escribe la oración completa (`w m ming tian jian` → `我们明天见`) y la reordena como modelo de lenguaje; la selección de palabras alcanza el 94,38% en el conjunto neutral v2.
- Entrada en chino tradicional con Zhuyin o Jyutping: el modelo soporta Zhuyin con tonos y Jyutping, con una precisión de composición reordenada del 75,8% y 47,4% respectivamente, adecuado para usuarios de Taiwán, Hong Kong y Macao.
- Entrada en cantonés: con `nei hou maa` → `你好嗎`, el modelo cubre la escritura en cantonés (yue) dentro del mismo archivo, sin un modelo separado.
- Autocompletado con puntuación: al confirmar `你吃饭了吗`, el decodificador ofrece `？` `，` `！` `啊` `。`; en texto web con siguiente unidad de puntuación, el signo correcto aparece en el top-5 el 83,5% de las veces.
- Relleno de huecos en edición de texto: con el cursor en medio de una frase (`你的作业｜了吗`), el modelo lee el texto posterior y propone la unidad que falta, útil en correctores y editores integrados.
- Predicción de siguiente palabra en inglés: en modo inglés propone palabras y signos (`.`, `,`, `!`) tras una palabra confirmada, con un 22,0% de acierto en primera posición y 41,4% en top-5.
- Evaluación de candidatos en pipelines de IME: la tarea de text-classification permite puntuar listas de candidatos y ordenarlas, integrándose en el flujo de confirmación del teclado.

## Benchmarks y rendimiento

Resultados de la model card (PyTorch fp32, tabla como PQ16, beam 12, top-5 de la lista; texto web retenido de C4 y LCCC, diálogos de test de LCCC-base y filas en inglés):

| Metrica | zhen-feather-1212 | zhen-mini-1212 |
|---|---|---|
| Texto web, siguiente unidad es signo (2.191 filas), @1 / @5 | 51,8 / 83,5% | 48,3 / 82,0% |
| ... signo entre los 5 | 93,3% | 92,4% |
| Texto web, siguiente unidad es palabra o carácter (11.841), @1 / @5 | 14,6 / 28,9% | 12,6 / 26,1% |
| ... signo primero | 12,4% | 12,7% |
| Chat, siguiente unidad es signo (1.026), @1 / @5 | 32,5 / 71,5% | 24,9 / 67,4% |
| Chat, siguiente unidad es palabra o carácter (8.509), @1 / @5 | 13,0 / 29,4% | 10,8 / 25,6% |
| Inglés, signo tras palabra (5.653), @1 / @5 | 56,3 / 84,9% | 51,1 / 80,8% |

Precisión por signo en web (entre los 5): `，` 94,4%, `。` 88,8%, `、` 77,1%, `”` 78,2%, `？` 77,1%, `》` 80,6%, `）` 82,1%, `：` 62,8%, `“` 48,1%, `《` 34,4%.

Comparativa 1206 frente a 1212 sin signos (`marks=False`):

| Metrica | zhen-feather-1206 | zhen-feather-1212 |
|---|---|---|
| Siguiente palabra, chino (modo palabra), primero / en los 5 | 13,6 / 25,8% | 13,9 / 25,9% |
| Siguiente unidad, con caracteres sueltos (3.548) | 19,1 / 34,4% | 20,3 / 35,5% |
| ... de ellos caracteres sueltos (1.489) | 28,1 / 47,6% | 31,9 / 51,2% |
| Completado en chino | 53,3 / 75,4% | 53,5 / 75,2% |
| Siguiente palabra, inglés | 21,9 / 41,3% | 22,0 / 41,4% |
| Composición reordenada, web neutral / chat | 57,3 / 46,8% | 56,7 / 46,3% |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 50,8 / 75,8 / 47,4% | 50,5 / 75,7 / 47,1% |
| Selección de palabras, neutral v2 / v3 / v4 / v5 | 94,38 / 94,31 / 92,56 / 72,49% | idéntico (codificador y cabeza de 1206) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el archivo único de 37,5 MB (8-bit) sugiere un consumo muy bajo, apto para CPU y dispositivos móviles.
- GPU recomendadas: no disponibles; el modelo está pensado para ejecución en cliente con ONNX, no requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, por tamaño (37,5 MB en un archivo) y arquitectura (8 capas de anchura 256 + 4 capas de anchura 384); no se especifican modelos concretos.
- Opciones de despliegue: ONNX (librería declarada `onnx`) y safetensors; la model card menciona `example.py` y `next_rows.json` en el repositorio de GitHub de Zhiyi IME. No se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la tabla de n-gramas se consulta en unas pocas filas por posición "casi sin cómputo".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-feather-35M (1212) | 32.967.361 (Hub); ~89 M total, 25 M efectivos | 128 tokens | Ver tabla de benchmarks | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhiyi-zhen-mini-E15M (1203) | No disponible | No disponible | Inferior en las métricas de 1212 (ver tabla) | No disponible | Hugging Face (zhiyi-ime/zhiyi-zhen-mini-E15M) |
| zhen-feather-1206 | Mismos pesos de codificador, cabeza y tabla que 1212 | 128 tokens | Ligeramente inferior en siguiente palabra y caracteres sueltos; sin signos | Apache 2.0 (mismo repositorio) | Distribuido por Zhiyi IME desde 1.8.0 |

No se dispone de datos de otros IME neuronales comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinación: la composición de oraciones y la predicción de siguiente unidad son generativas; la model card reporta un acierto del 14,6% en primera posición para siguiente palabra o carácter en texto web, por lo que las propuestas deben tratarse como candidatos, no como texto verificado.
- Limitaciones de contexto: 128 tokens de contexto, insuficiente para documentos largos; el modelo está diseñado para el contexto inmediato de una frase o párrafo corto.
- Limitaciones de idioma: solo chino (simplificado y tradicional con pinyin, Zhuyin, Jyutping, Cangjie y Quick), inglés y cantonés; no cubre otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; no se indican restricciones adicionales.
- Caveat de producción: la aplicación Zhiyi IME distribuye zhen-feather-1206, no 1212; las entradas y salidas del archivo son las de 1206, por lo que un llamador escrito para 1206 funciona sin cambios. Los signos solo se ofrecen cuando se piden (`marks=True`), y la selección de palabras de 1212 es exactamente la de 1206 porque el codificador y la cabeza no se reentrenaron. La composición reordenada es 0,1-0,6 puntos inferior a 1206 en algunos conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-35M
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release 1.8.0: https://github.com/dd1000001000/zhiyi_ime/releases/tag/v1.8.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- zhen-mini-1203: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
