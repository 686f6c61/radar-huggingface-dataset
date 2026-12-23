# zhiyi-ime/zhiyi-ml-flash

## Resumen

Zhiyi Flash-E73M (ml-flash-1222) es un modelo multilingue especializado en metodos de entrada (IME) desarrollado por zhiyi-ime, disenado para asistir en la escritura en chino simplificado, chino tradicional, japones, coreano y vietnamita. Resuelve tres tareas concretas: seleccion de palabras candidatas (word choice), composicion de frases largas a partir de silabas escritas y prediccion de las siguientes palabras o unidades de texto. Su relevancia radica en que integra todas estas funciones en un unico archivo ONNX optimizado para ejecucion local, con un coste computacional reducido gracias a una arquitectura de parametros efectivos.

El modelo parte del encoder jhu-clsp/mmBERT-small (8 capas, anchura 384, vocabulario de 100.000 tokens) y anade una tabla de memoria de n-gramas con hash (2.000.003 filas x 64, almacenada como product quantization en 32 MB) y un decodificador de 6 capas (4 con self-attention y 2 ligeras con cross-attention). El total de parametros es de aproximadamente 201 millones, de los cuales unos 73 millones son efectivos en la red que se ejecuta. Soporta entrada en pinyin (con o sin tonos), Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi, ademas de japones y vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder sobre mmBERT-small (8 capas encoder + 6 capas decoder) con tabla de memoria de n-gramas compartida |
| Parametros totales | 105.132.145 (metadatos Hub); ~201 M segun model card (73 M efectivos + 128 M en tabla de n-gramas) |
| Parametros activos | ~73 M efectivos (red que se ejecuta); tabla de n-gramas solo se consulta |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Product quantization PQ16 para la tabla de n-gramas; pesos en fp32 en PyTorch; exportacion ONNX |
| Idiomas soportados | zh, en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

El modelo combina un encoder basado en mmBERT-small (8 capas, dimension 384, vocabulario reducido a 100.000 tokens) con un decodificador de 6 capas: 4 capas con self-attention seguidas de 2 capas ligeras con cross-attention y un bloque feed-forward. Ademas, incorpora una tabla de memoria de n-gramas con hash (2.000.003 filas x 64 valores) almacenada mediante product quantization de 16 bits (PQ16), ocupando 32 MB. Esta tabla se consulta con unas pocas filas por posicion, con coste computacional minimo.

El entrenamiento de la version 1222 partio de ml-flash-1213, al que se anadio una ronda corta de entrenamiento con datos nuevos (tonos en pinyin simplificado, codigos Array 30 y Dayi) y se aplico un promediado de pesos 0.7/0.3 con el modelo anterior. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. La innovacion principal es la separacion entre parametros efectivos y memoria de n-gramas, que permite un modelo de ~73 M parametros activos con capacidad de prediccion mejorada por la tabla de memoria.

## Capacidades

- Seleccion de palabras candidatas (word choice) en chino simplificado (pinyin completo con o sin tonos), chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), ingles, japones, coreano y vietnamita.
- Composicion de frases largas: el decodificador genera token a token una frase a partir de la entrada (un caracter por silaba escrita; en japones, por kana), con beam search de 8 y re-ranking mediante el mismo decodificador leido como modelo de lenguaje.
- Prediccion de siguientes palabras (next words) en los seis idiomas, incluyendo finalizacion de palabras, texto intermedio (lee el texto posterior al cursor) y caracteres individuales.
- Prediccion de signos de puntuacion como unidades independientes (，。！., etc.).
- Procesamiento de entrada en pinyin con tonos tipados (tonos 1-4 y 5 para tono neutro).
- Soporte de codigos de forma para chino tradicional: Array 30 (行列 30) y Dayi (大易), introducidos mediante marcas `array:` y `dayi:`.
- Capacidad multilingue en seis idiomas (zh, en, ja, ko, vi, yue).
- No se menciona soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Integracion en motores de entrada (IME) de escritorio y moviles: el modelo puntua candidatos para seleccion de palabras en chino simplificado y tradicional, japones, coreano y vietnamita, sustituyendo heuristicas y diccionarios estaticos por un modelo neuronal ligero que cabe en ONNX.
- Composicion de frases largas en pinyin sin tonos o con tonos: el decodificador genera la frase completa a partir de la secuencia de silabas, util para usuarios que escriben parrafos enteros en pinyin y necesitan que el sistema elija los caracteres correctos.
- Prediccion de siguiente palabra en editores de texto: tras confirmar una palabra, el modelo sugiere la siguiente unidad (palabra, caracter o signo de puntuacion) en funcion del contexto anterior y posterior al cursor.
- Escritura en chino tradicional con codigos de forma: usuarios de Cangjie, Quick, Array 30 o Dayi obtienen seleccion de candidatos asistida por el modelo, con precision reportada del 88,1% en Array 30 y 88,1% en Dayi (primer candidato correcto).
- Autocompletado en japones: prediccion de palabras y composicion a partir de kana, con soporte de next-word prediction en japones (14,4% top-1, 26,7% top-5).
- Asistencia de escritura en vietnamita: prediccion de palabras y signos de puntuacion (53,8% top-1, 82,9% top-5 en puntuacion).
- Despliegue en dispositivos con recursos limitados: al ejecutarse como un unico archivo ONNX con ~73 M parametros efectivos y una tabla de 32 MB, es viable en CPU y en dispositivos de gama baja sin GPU dedicada.

## Benchmarks y rendimiento

Resultados comparativos entre ml-flash-1213 y ml-flash-1222 (PyTorch fp32, tabla como PQ16):

| Tarea | ml-flash-1213 | ml-flash-1222 |
|---|---|---|
| Word choice, pinyin simplificado (4.719): sin tonos / con tonos | 90,9% / 91,6% | 91,0% / 91,9% |
| Word choice, entrada larga (1.345): sin tonos / con tonos | 87,2% / 88,5% | 86,8% / 88,7% |
| Composicion, pinyin largo (3.000), frase completa: sin tonos / todos / mitad | 60,3% / 62,6% / 55,1% | 59,7% / 64,1% / 58,3% |
| Array 30 (3.000 filas, primer candidato correcto) | 86,4% | 88,1% |
| Dayi (3.000 filas) | 88,2% | 88,1% |
| Cangjie 5 (referencia) | 94,5% | 94,4% |
| Quick 3 (referencia) | 77,8% | 78,2% |
| Word choice neutral v2 / v3 / v4 / v5 | 94,09% / 94,02% / 91,79% / 74,67% | 93,99% / 94,03% / 91,78% / 75,04% |
| Composicion re-ranked, web / chat | 55,5% / 44,6% | 56,0% / 44,8% |
| Composicion re-ranked, pinyin tradicional / Zhuyin / Jyutping | 53,1% / 78,2% / 49,5% | 53,5% / 78,4% / 49,2% |
| Next word, chino, top-1 / top-5 | 14,2% / 26,6% | 14,0% / 26,4% |
| Next unit, incluye caracteres individuales | 19,7% / 35,4% | 19,5% / 35,3% |
| Completado en chino | 55,0% / 77,4% | 54,6% / 77,5% |
| Next word, ingles | 22,4% / 41,8% | 22,6% / 42,0% |
| Next word, chino tradicional | 13,5% / 24,5% | 13,9% / 24,6% |
| Next word, japones | 14,8% / 27,0% | 14,4% / 26,7% |
| Puntuacion, vietnamita, top-1 / top-5 | 56,0% / 84,2% | 53,8% / 82,9% |

En los conjuntos completos de word choice (23 en total), 10 mejoran y 8 empeoran, ninguno en mas de 0,5 puntos. El coste computacional por fila y la velocidad son identicos a los de 1213 (mismo grafo).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo se ejecuta como un unico archivo ONNX con ~73 M parametros efectivos y una tabla de 32 MB; en fp32 los pesos rondan los 400-600 MB, y en cuantizacion int8 podria reducirse a ~150-300 MB. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no se especifican; por tamano, es viable en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU de los ultimos 8 anos.
- Opciones de despliegue: ONNX Runtime (formato principal), con conversion posible a llama.cpp u Ollama si se requiere; no se mencionan integraciones oficiales con vLLM o TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que la velocidad es identica a la de 1213 (mismo grafo), pero no publica cifras absolutas.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada. El modelo se posiciona como alternativa a motores de IME basados en diccionarios y heuristicas, y su model card lo compara unicamente con su version anterior (ml-flash-1213). No hay datos de benchmarks frente a otros modelos de IME neuronales (por ejemplo, modelos de prediccion de texto para teclados) en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zhiyi Flash-E73M (ml-flash-1222) | ~73 M efectivos / ~201 M totales | no disponible | Apache 2.0 | Hugging Face (ONNX) |
| ml-flash-1213 (version anterior) | ~73 M efectivos | no disponible | Apache 2.0 | Historial del repo |
| Otros modelos de IME | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en tareas de IME (seleccion de palabras, composicion y prediccion); no es un modelo de proposito general y no se ha evaluado en tareas como generacion libre, razonamiento o codigo.
- La model card indica que Zhiyi IME no usa esta version todavia porque su motor no puede ejecutar las capas ligeras del decodificador; la integracion en produccion requiere adaptar el motor.
- Riesgo de alucinacion en composicion de frases largas: la precision en composicion de pinyin largo es del 59,7%-64,1% (frase completa), lo que implica errores frecuentes en entradas largas.
- La prediccion de siguiente palabra en chino tiene un top-1 del 14,0% y top-5 del 26,4%, valores bajos que limitan su utilidad en produccion sin re-ranking adicional.
- El rendimiento en vietnamita para puntuacion empeoro ligeramente respecto a 1213 (56,0% -> 53,8% top-1).
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento (composicion, fuentes, posibles sesgos de dominio).
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni clausulas de atribucion mas alla de las estandar de Apache 2.0.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en entradas muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Todos los modelos Zhiyi: https://huggingface.co/zhiyi-ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
