# zhiyi-ime/zhiyi-ml-pumpkin

## Resumen

Zhiyi pumpkin-E92M (ml-pumpkin-1222) es un modelo especializado en métodos de entrada (IME) desarrollado por zhiyi-ime, orientado a la selección de palabras candidatas, la composición de texto a partir de entradas fonéticas o de trazos y la predicción de la siguiente palabra. Se construye sobre el encoder multilingüe jhu-clsp/mmBERT-small (16 capas ModernBERT de anchura 384) y añade una tabla de memoria de n-gramas con hash compartida (2.000.003 filas × 64, almacenada en cuantización de producto, 32 MB) y un decodificador de 8 capas, de las cuales 4 usan self-attention y 4 son capas ligeras con cross-attention coseno y bloque feed-forward.

El modelo procesa hasta 256 tokens de contexto y cubre chino simplificado (pinyin completo con y sin tonos), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita. Su relevancia actual radica en que unifica en un único archivo ONNX tres tareas que tradicionalmente requieren modelos separados (word choice, composition y next-word prediction) con un coste computacional bajo: unos 92 M de parámetros efectivos y 220 M en total contando la tabla de memoria.

La versión 1222 sustituye a ml-pumpkin-1214 en el mismo repositorio y añade pinyin simplificado con tonos tecleados y dos códigos de forma para chino tradicional (Array 30 y Dayi), manteniendo la compatibilidad de entradas y salidas con la versión anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384) + tabla de memoria de n-gramas con hash + decodificador de 8 capas (4 con self-attention, 4 ligeras con cross-attention coseno) |
| Parametros totales | 124.022.665 (metadatos del Hub); ~220 M contando la tabla de memoria de n-gramas |
| Parametros activos | ~92 M efectivos (E92M) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Tabla de n-gramas en cuantizacion de producto PQ16; pesos en fp32 (PyTorch) y ONNX |
| Idiomas soportados | zh, en, ja, ko, vi, yue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe, y conserva 100.000 tokens de su tokenizador. Sobre ese encoder se añade una tabla de memoria de n-gramas con hash compartida de 2.000.003 filas × 64 valores, almacenada como cuantización de producto (32 MB), que se consulta mediante búsqueda de unas pocas filas por posición con apenas cómputo. El decodificador consta de 8 capas: las 4 primeras emplean self-attention y las 4 restantes son capas ligeras con cross-attention coseno y bloque feed-forward, sin self-attention.

El entrenamiento de la versión 1222 consistió en una ronda corta adicional sobre la mezcla propia del modelo 1214 más las nuevas filas de datos (tonos en pinyin simplificado, Array 30 y Dayi), seguida de un promediado de pesos 0.7 / 0.3 con el modelo 1214. La tabla de n-gramas se volvió a almacenar como PQ16. No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Selección de palabras (word choice): una puntuación por candidato en chino simplificado (pinyin completo con o sin tonos tecleados), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita.
- Composición: el decodificador escribe una frase token a token a partir de entradas largas, un carácter por sílaba tecleada (en japonés, por kana), en chino simplificado, chino tradicional y japonés. Genera 8 frases con beam 8 y el mismo decodificador, leído como modelo de lenguaje, las reordena.
- Predicción de la siguiente palabra en los seis idiomas: tras confirmar una palabra, para completar una palabra, a mitad de texto (leyendo también el texto posterior al cursor), caracteres sueltos cuando se solicita y signos de puntuación (，。！., y el resto de marcas de cada idioma) como unidad propia.
- Soporte de tonos en pinyin simplificado: cada sílaba puede llevar tono tecleado (1-4 o 5 para el tono neutro), en todas las sílabas o solo en algunas.
- Códigos de forma para chino tradicional con marca explícita: `array:` para Array 30 (行列 30) y `dayi:` para Dayi (大易).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Motor de métodos de entrada en escritorio y móvil: el modelo puntúa candidatos de word choice y compone frases en chino simplificado, chino tradicional y japonés, integrándose como archivo ONNX único en el pipeline del IME Zhiyi con 256 tokens de contexto.
- Predicción de siguiente palabra en teclados virtuales: tras confirmar una palabra, el modelo sugiere la siguiente unidad (palabra, carácter o signo de puntuación) en los seis idiomas soportados, con tasas de acierto medidas de 15,7 % en primera posición y 28,0 % en top-5 para chino.
- Entrada de chino tradicional mediante códigos de forma: usuarios de Cangjie, Quick, Array 30 o Dayi obtienen selección de candidatos con precisión del 88,0 % (Array 30) y 88,6 % (Dayi) frente al 54,9 % y 57,6 % del orden de la tabla de códigos.
- Entrada de chino simplificado con tonos: el modelo distingue candidatos homófonos cuando el usuario teclea los tonos (`shi4 jian4` → 事件 frente a `shi2 jian1` → 时间), con un 92,9 % de acierto en palabras y pares de palabras.
- Composición de frases largas en pinyin: para entradas de pinyin largo, el decodificador genera 8 hipótesis con beam 8 y las reordena como modelo de lenguaje, con un 67,1 % de frases completas correctas cuando todas las sílabas llevan tono.
- Autocompletado multilingüe en aplicaciones de escritura: el modelo completa palabras en inglés (24,5 % en primera posición), japonés (52,0 %) y chino, leyendo también el texto posterior al cursor para el contexto de mitad de texto.
- Reordenación de candidatos en pipelines existentes: al mantener las entradas y salidas de ml-pumpkin-1214, un llamante escrito para 1214 puede ejecutar 1222 sin cambios y beneficiarse de las mejoras en tonos, Array 30 y Dayi.

## Benchmarks y rendimiento

Resultados en PyTorch fp32 con la tabla de n-gramas en PQ16, comparando ml-pumpkin-1214 con ml-pumpkin-1222:

| Prueba | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|
| Word choice, palabras y pares (4.719), pinyin simplificado sin tonos | 91,5 % | 91,6 % |
| Word choice, palabras y pares (4.719), todas las sílabas con tono | 92,2 % | 92,9 % |
| Word choice, entrada larga (1.345), sin tonos | 86,4 % | 86,5 % |
| Word choice, entrada larga (1.345), todas las sílabas con tono | 89,6 % | 90,0 % |
| Composición, pinyin largo (3.000), frase completa, sin tonos | 62,8 % | 62,7 % |
| Composición, pinyin largo (3.000), frase completa, todas las sílabas con tono | 66,3 % | 67,1 % |
| Composición, pinyin largo (3.000), frase completa, aproximadamente la mitad con tono | 62,3 % | 63,3 % |

Word choice con códigos de forma (3.000 filas cada uno, texto web FineWeb-2 `cmn_Hani`):

| Código | Orden de la tabla de códigos | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54,9 % | 83,2 % | 88,0 % |
| Dayi (大易) | 57,6 % | 85,0 % | 88,6 % |
| Cangjie 5 (comparación) | 67,4 % | 95,5 % | 95,4 % |
| Quick 3 (comparación) | 39,1 % | 79,4 % | 79,3 % |

Otras tareas (PyTorch fp32, tabla en PQ16):

| Prueba | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|
| Word choice, neutral v2 / v3 / v4 / v5 | 94,97 / 94,53 / 91,92 / 76,88 % | 94,82 / 94,50 / 92,08 / 76,86 % |
| Composición reordenada, web / chat | 58,6 / 46,5 % | 57,8 / 46,3 % |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 56,1 / 79,8 / 51,2 % | 56,1 / 79,3 / 52,0 % |
| Composición reordenada, kana japonés | 77,8 % | 77,6 % |
| Siguiente palabra, chino, primera / en top-5 | 15,6 / 27,8 % | 15,7 / 28,0 % |
| Siguiente unidad, incluidos caracteres sueltos | 20,8 / 36,8 % | 20,4 / 36,9 % |
| Siguiente palabra, inglés | 24,0 / 43,9 % | 24,5 / 44,1 % |
| Completado en inglés | 27,9 / 38,0 % | 26,4 / 39,5 % |
| Completado en japonés | 53,0 / 75,2 % | 52,0 / 75,2 % |

En los conjuntos completos de word choice, 10 de 23 métricas suben y 12 bajan según la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con ~92 M de parámetros efectivos en fp32 (unos 370 MB) más la tabla de n-gramas de 32 MB, la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (RTX 3060 o superior) y GPUs de centro de datos (A100, H100) son suficientes.
- Cabe en GPU consumer: sí, dado el tamaño reducido del modelo.
- Opciones de despliegue: el modelo se distribuye como archivo ONNX único (librería `onnx`), lo que permite ejecución con ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ml-pumpkin (1222) | ~92 M efectivos / ~220 M totales | 256 tokens | IME multilingüe (word choice, composition, next word) | apache-2.0 | Hugging Face (zhiyi-ime) |
| zhiyi-ml-pumpkin-1214 | ~92 M efectivos | 256 tokens | IME multilingüe | apache-2.0 | Historial del mismo repositorio |
| zhiyi-ml-flash-E73M | ~73 M efectivos | no disponible | IME multilingüe | no disponible | Hugging Face (zhiyi-ime) |
| jhu-clsp/mmBERT-small | no disponible | no disponible | Encoder multilingüe general | no disponible | Hugging Face (jhu-clsp) |

La comparativa con otros motores de IME de código abierto (Rime, librime) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card indica que Zhiyi IME todavía no utiliza este modelo porque su motor aún no puede ejecutar las capas ligeras del decodificador; se trata de una vista previa.
- En los conjuntos completos de word choice, 12 de 23 métricas empeoran ligeramente respecto a ml-pumpkin-1214, aunque las mejoras se concentran en tonos, Array 30 y Dayi.
- La composición reordenada en web y chat retrocede ligeramente (58,6 → 57,8 % y 46,5 → 46,3 %).
- El contexto está limitado a 256 tokens, insuficiente para documentos largos.
- El modelo está especializado en tareas de IME; no es un modelo de propósito general para generación de texto libre, razonamiento o código.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, aunque al ser un modelo de clasificación y generación restringida a candidatos de IME el riesgo es acotado.
- La licencia apache-2.0 permite uso comercial sin restricciones adicionales conocidas.
- No se dispone de información sobre el dataset de entrenamiento ni sobre posibles sesgos derivados de FineWeb-2 u otras fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Todos los modelos de Zhiyi: https://huggingface.co/zhiyi-ime
- Modelo Flash 1222: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
