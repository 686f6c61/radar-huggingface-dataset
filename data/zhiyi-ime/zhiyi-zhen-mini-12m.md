# zhiyi-ime/zhiyi-zhen-mini-12M

## Resumen

Zhiyi Zhen Mini 12M es un modelo de clasificación de texto diseñado específicamente como motor de método de entrada (IME, *input method editor*) para chino y inglés en teléfonos móviles. Lo desarrolla el proyecto Zhiyi IME y se construye sobre el modelo base jhu-clsp/mmBERT-small, del que hereda la arquitectura ModernBERT. El modelo resuelve tres tareas concretas de teclado: elección de palabra entre candidatos (pinyin simplificado con o sin tonos, inglés y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), composición de frases completas a partir de sílabas tecleadas y predicción de la siguiente palabra.

Su relevancia radica en la eficiencia: con unos 12,6 millones de parámetros de pesos y un tamaño de repositorio de 0,5 GB, cabe en un teléfono. La arquitectura es un encoder ModernBERT de 4 capas y anchura 256 que se ejecuta dos veces con los mismos pesos (encoder en bucle), con una ventana de contexto de 32 tokens, un vocabulario de 32.000 tokens y una tabla de memoria de n-gramas con hash compartida (250.007 filas × 64, almacenada como cuantización de producto de 4 bits, 4 MB). El autor estima unos 15 millones de parámetros efectivos en la red que se ejecuta y unos 31 millones contando la tabla de memoria.

La versión 1222 añade tonos tecleados en pinyin simplificado y dos códigos de forma para chino tradicional (Array 30 y Dayi), manteniendo idénticos los ficheros y las entradas/salidas del grafo ONNX respecto a la versión 1212.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (base jhu-clsp/mmBERT-small), 4 capas, anchura 256, ejecutado dos veces con los mismos pesos (looped encoder) |
| Parametros totales | 12.578.433 (metadatos del Hub); ~15 M efectivos en la red que se ejecuta; ~31 M contando la tabla de memoria de n-gramas de 16 M valores |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | Pesos en 4 bits; tabla de n-gramas en cuantizacion de producto PQ16 (4 bits); también etiquetas de 8 bits en el repositorio |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small y lo reduce a un encoder ModernBERT de 4 capas y anchura 256 que se aplica dos veces con los mismos pesos, un esquema de encoder en bucle que permite profundidad efectiva con la mitad de parámetros. La entrada es de 32 tokens sobre un vocabulario de 32.000 tokens. Además de la red, el modelo incluye una tabla de memoria de n-gramas con hash compartida de 250.007 filas por 64 valores, almacenada como cuantización de producto de 4 bits (4 MB), que se consulta por posición con muy poco coste de cómputo. El decodificador de predicción de siguiente palabra tiene 2 capas y un segundo vector de inicio que, cuando se activa, lee las sílabas codificadas y escribe la frase token a token sobre el mismo vocabulario de 32.000 tokens, restringiendo cada sílaba a los caracteres que permite para garantizar que la salida coincide con la entrada tecleada.

El entrenamiento de la versión 1222 consistió en una ronda adicional sobre la mezcla propia de 1212 más las filas nuevas (tonos de pinyin simplificado, Array 30 y Dayi), seguida de un promediado de pesos 0,7 / 0,3 con la versión 1212, y el almacenamiento de la tabla de n-gramas como PQ16. No se dispone en la información proporcionada del número total de tokens de entrenamiento ni de la composición detallada del dataset, ni de si se aplicó RLHF o DPO. Como innovación destacable, el modelo integra la composición de frases dentro del decodificador de siguiente palabra (sin cabeza de composición separada) y reordena las frases generadas como modelo de lenguaje.

## Capacidades

- Elección de palabra: una puntuación por candidato para chino simplificado (pinyin completo con o sin tonos tecleados), inglés y chino tradicional con pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi.
- Composición de frases: a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping) el decodificador escribe la frase completa y luego la reordena como modelo de lenguaje.
- Predicción de siguiente palabra: propone palabras siguientes tras confirmar una palabra (palabras en chino en modo chino, palabras en inglés en modo inglés), caracteres individuales cuando se solicita y signos de puntuación cuando se solicitan.
- Completado de palabras chinas cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también el texto posterior al cursor.
- Soporte de tonos en pinyin simplificado (tono 1-4 o 5 para el tono neutro) mediante identificador de unidad de sílaba + 3833 × tono.
- Códigos de forma para chino tradicional marcados en el texto tecleado (`array:` y `dayi:`), mientras que Cangjie y Quick no llevan marca.
- Capacidades multilingües limitadas a chino, inglés y cantonés.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso; el modelo es de clasificación de texto, no un asistente conversacional.

## Casos de uso

- Teclados móviles en chino simplificado: el modelo puntúa candidatos de pinyin completo con o sin tonos tecleados, con una precisión del 90,0-90,2 % en el conjunto de prueba de palabras y pares de palabras, lo que permite ordenar la barra de candidatos en tiempo real con un modelo de 12 MB.
- Teclados móviles en chino tradicional: cubre pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi, con precisiones del 86,5 % (Array 30), 87,1 % (Dayi), 93,4 % (Cangjie 5) y 74,1 % (Quick 3) en las pruebas de 3.000 filas.
- Composición de frases por sílabas: convierte secuencias como `qu gong yuan san bu` en `去公园散步` o `nei hou maa` en `你好嗎`, y reordena las frases candidatas como modelo de lenguaje; adecuado para teclados que ofrecen composición de frase completa además de palabra a palabra.
- Predicción de siguiente palabra y puntuación: tras confirmar una palabra, el decodificador de 2 capas propone palabras siguientes, caracteres individuales o signos de puntuación según el modo, lo que acelera la escritura en teclados de teléfono.
- Inserción en mitad de texto: con el cursor dentro de un texto ya escrito, el modelo lee el contexto posterior al cursor (por ejemplo `你的作业｜了吗`) para completar huecos, útil en editores de texto móviles.
- Despliegue en dispositivos con recursos limitados: al ejecutarse en ONNX con pesos en 4 bits y un tamaño de repositorio de 0,5 GB, es apto para integrarse en aplicaciones de teclado en teléfonos sin GPU dedicada.
- Investigación sobre IME eficiente: sirve como referencia reproducible de un encoder en bucle con memoria de n-gramas cuantizada para tareas de clasificación de texto en dispositivos.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan zhen-mini-1222 con zhen-mini-1212 en PyTorch fp32 con la tabla en PQ16:

| Prueba (PyTorch) | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|
| Elección de palabra, palabras y pares (4.719), pinyin simplificado sin tonos / con todos los tonos | 89,6 / 89,8 % | 90,0 / 90,2 % |
| Elección de palabra, entrada larga (1.345), sin tonos / con tonos | 83,9 / 85,0 % | 83,6 / 84,5 % |
| Elección de palabra, entrada larga con filtro de lectura, sin tonos / con tonos | 87,1 / 88,4 % | 87,0 / 87,5 % |
| Composición, pinyin largo (3.000), frase completa: sin tonos / todos los tonos / mitad de tonos | 50,3 / 55,9 / 52,5 % | 50,2 / 57,0 / 53,5 % |
| Elección de palabra, neutral v2 / v3 / v4 / v5 | 93,32 / 93,39 / 92,33 / 70,84 % | 93,40 / 93,37 / 92,30 / 71,25 % |
| Composición reordenada, web neutral / chat | 47,2 / 38,7 % | 47,3 / 38,7 % |

Códigos de forma, 3.000 filas cada uno, primer candidato correcto:

| Código | Orden de la tabla de códigos | zhen-mini-1212 | zhen-mini-1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54,9 % | 82,0 % | 86,5 % |
| Dayi (大易) | 57,6 % | 84,7 % | 87,1 % |
| Cangjie 5 (comparación) | 67,4 % | 92,6 % | 93,4 % |
| Quick 3 (comparación) | 39,1 % | 72,1 % | 74,1 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 12,6 M de parámetros en 4 bits y una tabla de memoria de 4 MB, el peso en memoria es del orden de decenas de MB, apto para ejecución en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para teléfonos y ejecución en ONNX, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, con margen amplio; cualquier GPU de consumo puede ejecutarlo, aunque el diseño apunta a CPU móvil.
- Opciones de despliegue: ONNX (librería declarada en el Hub) y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-mini-12M (1222) | 12,6 M (≈15 M efectivos) | 32 tokens | IME: elección de palabra, composición, siguiente palabra | Apache 2.0 | Hugging Face, ONNX y safetensors |
| zhiyi-zhen-mini-1212 | Misma estructura | 32 tokens | Igual, sin tonos en pinyin simplificado ni Array 30/Dayi | Apache 2.0 | Misma familia, reemplazado por 1222 |
| jhu-clsp/mmBERT-small | No disponible en la información | No disponible | Modelo base multilingüe de encoder | No disponible en la información | Hugging Face |

No se dispone de datos de otros modelos de IME comparables en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta (32 tokens): no apta para tareas de comprensión de texto largo ni conversaciones multi-turno.
- Es un modelo de clasificación de texto para IME, no un modelo generativo general; no debe esperarse razonamiento, código ni matemáticas.
- Cobertura lingüística limitada a chino, inglés y cantonés; no se mencionan otros idiomas.
- En composición de pinyin largo, la precisión de frase completa es del 50,2 % sin tonos y del 57,0 % con todos los tonos, y baja al 38,7 % en el conjunto de chat reordenado; el riesgo de composiciones incorrectas es apreciable.
- En elección de palabra con entrada larga la precisión ronda el 83,6-84,5 %, inferior a la de palabras y pares (90,0-90,2 %).
- El modelo lee los tonos de pinyin simplificado con menos aprovechamiento que la variante Feather del proyecto, según la propia model card.
- Riesgo de alucinación en el sentido de proponer candidatos o palabras siguientes no deseadas; no se documentan sesgos específicos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base jhu-clsp/mmBERT-small tiene su propia licencia no detallada en la información proporcionada; conviene verificarla antes de producción.
- El modelo está orientado a ejecución en dispositivo; no se documentan latencias ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-12M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
