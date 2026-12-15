# zhiyi-ime/zhiyi-zhen-mini-12M

## Resumen

Zhiyi Mini-E15M (zhen-mini-1212) es un modelo compacto de método de entrada (IME) para chino, inglés y cantonés desarrollado por zhiyi-ime, pensado para ejecutarse en teléfonos móviles con un peso de aproximadamente 12 MB. Se basa en jhu-clsp/mmBERT-small y emplea un codificador "looped" de 4 capas ModernBERT de anchura 256 que se ejecuta dos veces con los mismos pesos, leyendo 32 tokens de contexto sobre un vocabulario de 32.000 tokens. Los pesos se almacenan en 4 bits y se acompaña de una tabla de memoria n-grama compartida y hasheada (250.007 filas x 64, cuantizada por product quantization, 4 MB).

El modelo resuelve tres tareas propias de un teclado predictivo: selección de palabra candidata (chino simplificado, inglés y chino tradicional con pinyin, zhuyin, jyutping, cangjie y quick), composición de frases a partir de sílabas tecleadas (pinyin completo o iniciales, zhuyin con tonos, jyutping) con re-ranking posterior como modelo de lenguaje, y predicción de siguientes palabras o caracteres, incluyendo signos de puntuación como unidad siguiente (novedad en la versión 1212). Su relevancia radica en ofrecer inferencia local de bajo coste con calidad competitiva frente a modelos IME más grandes, en un formato ONNX listo para despliegue en dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT "looped" (4 capas, anchura 256, ejecutado dos veces con los mismos pesos) + decodificador de 2 capas + tabla de memoria n-grama hasheada |
| Parametros totales | 12.578.433 (pesos en el Hub); ~15 M efectivos en cómputo + tabla n-grama de 16 M valores (~31 M en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (pesos), 8 bits (etiqueta), product quantization para la tabla n-grama (PQ16) |
| Idiomas soportados | zh (chino mandarín), en (inglés), yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small y aplica una arquitectura de codificador repetido: 4 capas ModernBERT de anchura 256 que se ejecutan dos veces con los mismos pesos, lo que permite aumentar la profundidad efectiva sin duplicar parámetros. El decodificador de 2 capas se apoya en un vector de inicio adicional para la tarea de composición de frases, escribiendo la oración token a token sobre el vocabulario de 32.000 tokens y restringiendo los caracteres posibles a los permitidos por cada sílaba tecleada, de modo que la salida siempre coincide con la entrada del usuario. La tabla n-grama hasheada se consulta por filas (pocas por posición) y aporta memoria léxica sin coste de cómputo apreciable.

La versión 1212 se obtiene de la 1203 entrenando únicamente el decodificador en dos rondas cortas adicionales para incorporar signos de puntuación como unidad siguiente; el codificador, la cabeza de selección de palabra y la tabla n-grama son idénticos bit a bit a los de 1203, por lo que la selección de palabra mantiene exactamente el mismo rendimiento. El decodificador se entrena como modelo de lenguaje sobre los mismos pesos preentrenados, y la composición de frases se reordena mediante el propio decodificador como modelo de lenguaje (novedad introducida en 1203). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Selección de palabra (word choice): puntuación por candidato para chino simplificado, inglés y chino tradicional con pinyin, zhuyin, jyutping, cangjie y quick.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo o iniciales, pinyin tradicional, zhuyin con tonos, jyutping) genera la oración completa y la reordena como modelo de lenguaje.
- Predicción de siguiente palabra o carácter: propone las siguientes unidades tras confirmar una palabra, tanto en modo chino como en inglés, incluyendo caracteres individuales cuando se solicita.
- Signos de puntuación como unidad siguiente: puede ofrecer marcas de puntuación (`，`, `。`, `？`, `》`, `.`, `,`, `!`, etc.) en la misma lista que caracteres y palabras, solo cuando se activa la opción correspondiente.
- Completado de palabras chinas: completa una palabra cuyos primeros caracteres ya han sido tecleados.
- Relleno en mitad del texto (mid-text): con el cursor dentro del texto, también lee el texto posterior al cursor para predecir el hueco.
- Multilingüe: chino (simplificado y tradicional), inglés y cantonés.
- Tareas de clasificación de texto (pipeline text-classification en el Hub).

## Casos de uso

- Teclados predictivos en móviles: el modelo cabe en unos 12 MB y lee 32 tokens de contexto, lo que permite integrarlo en teclados de Android o iOS para selección de candidatos y predicción de siguiente palabra con inferencia local y sin conexión.
- Composición de frases en pinyin: un usuario que teclea `qu gong yuan san bu` obtiene `去公园散步`; el decodificador restringe los caracteres a los permitidos por cada sílaba, evitando salidas inconsistentes con la entrada.
- Entrada en chino tradicional y cantonés: soporta pinyin tradicional, zhuyin con tonos, jyutping, cangjie y quick, cubriendo usuarios de Taiwán, Hong Kong y Macao en un único modelo.
- Autocompletado y predicción de puntuación: tras confirmar una palabra, el modelo ofrece signos como `？`, `，` o `!` junto a palabras y caracteres, útil para acelerar la escritura en chats y redes sociales.
- Edición en mitad de texto: con el cursor dentro de una frase, el modelo lee el texto posterior al cursor (por ejemplo `你的作业｜了吗`) y predice la unidad que falta, lo que sirve para corregir o insertar texto en editores móviles.
- Integración en pipelines de procesamiento de texto chino: al exponerse como modelo de clasificación ONNX, puede emplearse en tareas de puntuación de candidatos, desambiguación léxica o re-ranking de hipótesis en sistemas de transcripción o traducción.

## Benchmarks y rendimiento

Resultados publicados en la model card para predicción de siguiente unidad con marcas permitidas (PyTorch fp32, tabla como PQ16, beam 12, primeros 5 de la lista):

| @1 / @5 | zhen-mini-1212 | zhen-feather-1212 |
|---|---|---|
| Texto web, siguiente unidad es marca (2.191 filas) | 48,3 / 82,0 % | 51,8 / 83,5 % |
| ... una marca entre las 5 en total | 92,4 % | 93,3 % |
| Texto web, siguiente unidad es palabra o carácter (11.841) | 12,6 / 26,1 % | 14,6 / 28,9 % |
| ... una marca primero de todos modos | 12,7 % | 12,4 % |
| Chat, siguiente unidad es marca (1.026) | 24,9 / 67,4 % | 32,5 / 71,5 % |
| Chat, siguiente unidad es palabra o carácter (8.509) | 10,8 / 25,6 % | 13,0 / 29,4 % |
| Inglés, marca tras una palabra (5.653) | 51,1 / 80,8 % | 56,3 / 84,9 % |

Precisión por marca en texto web (entre las 5 ofrecidas): `，` 93,7 %, `。` 89,9 %, `、` 75,0 %, `”` 72,4 %, `？` 74,3 %, `》` 83,9 %, `：` 46,5 %, `“` 44,4 %, `《` 28,1 %.

Comparativa sin marcas frente a zhen-mini-1203 (PyTorch fp32, tabla como PQ16):

| Métrica | zhen-mini-1203 | zhen-mini-1212 |
|---|---|---|
| Siguiente palabra, chino, primero / entre 5 | 10,6 / 20,9 % | 10,6 / 20,0 % |
| Siguiente unidad, caracteres individuales incluidos (3.548) | 15,6 / 30,1 % | 16,2 / 30,6 % |
| ... de ellos caracteres individuales (1.489) | 24,5 / 45,3 % | 26,5 / 47,5 % |
| Completado en chino | 47,2 / 69,4 % | 45,4 / 68,0 % |
| Siguiente palabra, inglés | 19,4 / 36,5 % | 19,6 / 36,6 % |
| Composición, texto web neutro, reordenado (w = 1.0) | 47,8 % | 47,2 % |
| Composición, chat neutro, reordenado | 38,6 % | 38,7 % |
| Composición, pinyin tradicional / zhuyin / jyutping, reordenado (w = 0.5) | 43,3 / 70,5 / 39,4 % | 42,9 / 70,4 / 39,1 % |
| Selección de palabra, neutro v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84 % | idéntico (mismo codificador y cabeza que 1203) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa aproximadamente 12 MB en pesos de 4 bits, más la tabla n-grama de 4 MB; la inferencia cabe holgadamente en cualquier dispositivo con unos pocos cientos de MB de memoria disponible.
- GPU recomendadas: no requiere GPU; está diseñado para ejecutarse en CPU de teléfonos móviles. En servidor puede ejecutarse en cualquier CPU o GPU, incluidas RTX 4090, A100 o H100, sin que el modelo las aproveche de forma significativa.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos; no hay requisito mínimo relevante.
- Opciones de despliegue: formato ONNX (librería onnx) y safetensors; puede ejecutarse con ONNX Runtime, así como en entornos PyTorch para evaluación. No se indican integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se han publicado datos de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en siguiente unidad (web, marca) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhen-mini-1212 | ~15 M efectivos (~31 M con tabla) | 32 tokens | 48,3 / 82,0 % @1/@5 | Apache 2.0 | Hub de Hugging Face (ONNX, safetensors) |
| zhen-feather-1212 | no disponible | no disponible | 51,8 / 83,5 % @1/@5 | no disponible | no disponible |
| zhen-mini-1203 | ~15 M efectivos | 32 tokens | no entrenado en marcas; 1,9 % de acierto de marca en conjunto previo | Apache 2.0 | Hub de Hugging Face |

zhen-feather-1212 supera a zhen-mini-1212 en todas las métricas publicadas de predicción de siguiente unidad, pero no se dispone de sus especificaciones de parámetros, contexto ni licencia en la información proporcionada. zhen-mini-1203 comparte arquitectura y rendimiento de selección de palabra con 1212, pero carece del entrenamiento en marcas de puntuación.

## Limitaciones y advertencias

- Contexto muy limitado: solo 32 tokens, insuficiente para tareas de razonamiento o generación de texto largo; el modelo está especializado en predicción local de unidades.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible, pero al entrenarse con texto web (C4, LCCC) puede reflejar sesgos de esos corpus.
- Riesgo de alucinación: bajo en selección de palabra y composición (los caracteres se restringen a los permitidos por las sílabas tecleadas), pero la predicción de siguiente unidad puede ofrecer candidatos incorrectos; las tasas @1 son bajas (10-20 % en palabras y caracteres).
- Limitaciones de idioma: solo chino (simplificado y tradicional), inglés y cantonés; no cubre otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; no se indican restricciones adicionales.
- Caveat para producción: las marcas de puntuación solo se ofrecen cuando se activa explícitamente la opción (`marks=True`); el decodificador de 1212 se entrenó solo en dos rondas cortas adicionales, y la selección de palabra es idéntica a 1203. El rendimiento publicado corresponde a PyTorch fp32 con la tabla como PQ16, por lo que la inferencia en ONNX con cuantización de 4 bits puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-12M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
