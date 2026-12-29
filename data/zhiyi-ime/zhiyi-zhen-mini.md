# zhiyi-ime/zhiyi-zhen-mini

## Resumen

Zhiyi Mini-E15M (zhen-mini-1225) es un modelo de lenguaje encubierto para métodos de entrada (IME) en chino y anglès, desarrollado por zhiyi-ime como motor de composición y selección de candidatos para el teclado Zhiyi IME en teléfonos móviles. El modelo ocupa aproximadamente 12 MB en disco (4 bits) y combina un encoder looped de 4 capas ModernBERT de ancho 256 que se ejecuta dos veces con los mismos pesos, una tabla de memoria n-gram hasheada de 16 millones de valores (256.007 filas x 64 en cuantización de producto, 4 MB) y un decodificador de 2 capas que comparte pesos con el encoder.

Resuelve tres tareas concretas de IME: selección de palabras (word choice) entre candidatos en chino simplificado, inglés y chino tradicional con múltiples métodos de entrada (pinyin con o sin tonos, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi); composición de frases completas a partir de sílabas tecleadas; y predicción de siguientes palabras, caracteres individuales, signos de puntuación y completado de huecos intermedios en el texto. Es relevante ahora porque demuestra que un modelo de ~15 M de parámetros efectivos y contexto de 32 tokens puede sustituir a n-gramas clásicos en IME móvil con 4 bits, licencia Apache 2.0 y despliegue ONNX.

Aunque el pipeline declarado en el Hub es `text-classification`, el modelo se publica con las etiquetas `input-method`, `ime`, `pinyin`, `word-choice`, `sentence-composition` y `next-word-prediction`, y su uso declarado es la selección de candidatos y la generación de texto corto en IME.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT looped (4 capas, ancho 256, 2 pasadas con pesos compartidos) + decodificador de 2 capas + tabla de memoria n-gram hasheada |
| Parametros totales | 12.578.433 (metadatos del Hub); ~15 M efectivos en la red + 16 M valores de tabla n-gram, ~31 M en total |
| Parametros activos | No es MoE; ~15 M efectivos (la tabla n-gram solo se consulta) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantizacion | 4 bits (pesos), 8-bit (etiqueta), tabla n-gram en product quantization 4 bits (16 bits en PyTorch fp32 con PQ16) |
| Idiomas soportados | zh, en, yue (chino simplificado, chino tradicional, inglés, cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Vocabulario | 32.000 tokens |
| Modelo base | jhu-clsp/mmBERT-small |
| Tamaño del repo | 0,6 GB |
| Pipeline Hub | text-classification |
| Librería | onnx |

## Arquitectura y entrenamiento

La red es un encoder ModernBERT de 4 capas y ancho 256 que se ejecuta dos veces con los mismos pesos (looped encoder), con una ventana de contexto de 32 tokens y un vocabulario de 32.000 tokens. Además incluye una tabla de memoria n-gram hasheada compartida de 256.007 filas x 64 valores almacenada como product quantization de 4 bits (4 MB), que se consulta por posición (pocas filas por paso, coste de cómputo mínimo). El decodificador de 2 capas comparte pesos con el encoder y dispone de un segundo vector de inicio que, al arrancar, lee las sílabas codificadas y escribe la frase token a token sobre los mismos 32.000 tokens, con el estado del encoder de la sílaba actual; solo se permiten los caracteres permitidos por cada sílaba, de modo que la salida siempre coincide con la entrada tecleada.

El modelo deriva de `jhu-clsp/mmBERT-small` y se entrena específicamente para tareas de método de entrada. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. El autor documenta que el conjunto de evaluación de candidatos largos es un conjunto de desarrollo propio, con texto extraído de FineWeb-2, C4, SODA, Tatoeba y una pequeña muestra web y de diálogo, y advierte de que entre el 20 % (chino tradicional), 19 % (inglés) y 40 % (chino simplificado) de las filas comparten texto literal con el corpus de entrenamiento.

## Capacidades

- Selección de palabras (word choice) con una puntuación por candidato: chino simplificado (pinyin completo con o sin tonos), inglés y chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi).
- Composición de frases a partir de sílabas tecleadas (pinyin completo con o sin tonos, iniciales, pinyin tradicional, Zhuyin con tonos, Jyutping), con re-ranking posterior de las frases generadas como modelo de lenguaje.
- Predicción de siguientes palabras tras confirmar un término (palabras en chino simplificado o inglés según modo), incluidos caracteres individuales cuando se solicitan.
- Predicción de signos de puntuación como siguiente unidad tras una confirmación (p. ej. `，` `。` `？` `》` tras chino, `.` `,` `!` tras inglés).
- Completado de palabras chinas cuando ya se han tecleado los primeros caracteres.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, el modelo también lee lo que hay después del cursor.
- Soporte multi-método de entrada: pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30, Dayi.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso; el contexto es de 32 tokens.

## Casos de uso

- Teclado IME en teléfono móvil: selección del candidato correcto entre los propuestos por el motor para chino simplificado, inglés y chino tradicional, con 4 bits y ~12 MB, lo que permite ejecutarlo en dispositivo sin conexión.
- Composición asistida de frases en pinyin sin tonos: el usuario teclea iniciales o sílabas (`qu gong yuan san bu`, `w m ming tian jian`) y el modelo produce la frase completa (`去公园散步`, `我们明天见`), útil en teclados de entrada rápida.
- Entrada en chino tradicional con métodos no alfabéticos: soporte de Zhuyin, Cangjie, Quick, Array 30 y Dayi para usuarios de Taiwán y Hong Kong, con selección de candidatos y composición de frase.
- Entrada en cantonés: composición y predicción con Jyutping (`nei hou maa` → `你好嗎`) para comunidades de habla cantonosa, uno de los pocos IME con esta combinación en un modelo de 15 M.
- Predicción de siguiente palabra y puntuación en mensajería: tras confirmar una palabra, el modelo sugiere palabras, caracteres o signos de puntuación, acelerando la escritura en chats.
- Completado de huecos y edición intermedia: rellenar una palabra a medio escribir o insertar texto en mitad de una frase (`你的作业｜了吗` → `了`), útil en correcciones y edición de mensajes.
- Integración en sistemas de IME para escritorio o Android mediante ONNX: el grafo exportado a ONNX permite desplegar el modelo en runtime sin unidad de procesamiento gráfico, con ~12 MB de peso.

## Benchmarks y rendimiento

Los resultados publicados por el autor proceden de conjuntos de desarrollo propios (no benchmarks independientes) y comparan zhen-mini-1225 con su predecesor zhen-mini-1222 en PyTorch fp32 con la tabla en PQ16:

| Benchmark | zhen-mini-1222 | zhen-mini-1225 |
|---|---|---|
| Word choice neutral v2 (%) | 93,40 | 93,19 |
| Word choice neutral v3 (%) | 93,37 | 93,24 |
| Word choice neutral v4 (%) | 92,30 | 92,21 |
| Word choice neutral v5 (%) | 71,25 | 73,43 |
| Candidatos largos, span completo, simplificado (%) | 78,5 | 78,5 |
| Candidatos largos, span completo, tradicional (%) | 60,0 | 80,6 |
| Candidatos largos, span completo, inglés (%) | 63,2 | 71,8 |
| Composición re-ranked, web neutral (%) | 47,3 | 47,7 |
| Composición re-ranked, chat neutro (%) | 38,7 | 38,4 |
| Composición re-ranked, pinyin tradicional (%) | 42,5 | 43,0 |
| Composición re-ranked, Zhuyin (%) | 70,1 | 70,3 |
| Composición re-ranked, Jyutping (%) | 39,4 | 38,8 |
| Siguiente palabra, chino, primera / en el top 5 (%) | 10,4 / 20,0 | 10,6 / 20,0 |
| Siguiente unidad, caracteres incluidos (3.548) (%) | 16,4 / 31,4 | 16,3 / 30,8 |
| Completado chino, primera / top 5 (%) | 45,7 / 68,1 | 45,2 / 67,6 |
| Siguiente palabra, inglés, primera / top 5 (%) | 19,3 / 36,4 | 19,1 / 36,0 |
| Puntuación, texto web, primera / top 5 (2.191) (%) | 49,0 / 82,2 | 48,7 / 81,3 |

El autor declara que en los 17 conjuntos completos de word choice, 3 suben y 13 bajan, ninguno más de 0,7 puntos, y que la red continúa la estructura y entradas/salidas de 1222. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: ~12 MB de pesos en 4 bits más la tabla n-gram en PQ (4 MB), lo que permite ejecución en CPU de móvil sin GPU.
- GPU recomendadas: no disponibles; el modelo no está orientado a GPU. En cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) cabría sobradamente, pero no es su uso declarado.
- Cabe en cualquier GPU consumer, incluso en memoria compartida, y en dispositivos ARM de móvil mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime, inferencia en CPU, ejecutable dentro del motor Zhiyi IME; la librería declarada es onnx. vLLM, llama.cpp, Ollama y TGI no son aplicables a un modelo de 15 M con contexto de 32 tokens.
- Latencia y throughput: no disponibles en la información proporcionada; el autor destaca el bajo coste de cómputo de la tabla n-gram (solo se consultan pocas filas por posición).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zhiyi-zhen-mini (1225) | ~15 M efectivos + 16 M tabla n-gram | 32 tokens | Apache 2.0 | Hugging Face (ONNX, safetensors) |
| zhen-mini-1222 | ~15 M efectivos (misma estructura) | 32 tokens | Apache 2.0 | Sustituido en el mismo repositorio |
| jhu-clsp/mmBERT-small (base) | ~15 M | Variable según configuración | Apache 2.0 | Hugging Face |
| IME n-gram clásicos | No aplica | Variable | Propietaria según fabricante | Integrados en teclados del sistema |

No se dispone de comparación con modelos de IME alternativos de código abierto; no disponible.

## Limitaciones y advertencias

- Contexto muy corto (32 tokens): las tareas de relleno de huecos y predicción dependen solo de las últimas decenas de tokens, no de párrafos completos.
- Los benchmarks publicados son conjuntos de desarrollo propios del autor, con un solapamiento del 19-40 % con el texto de entrenamiento; no deben leerse como precisión sobre texto no visto.
- No es un modelo generativo generalista: la composición está restringida a los caracteres permitidos por cada sílaba y al vocabulario de 32.000 tokens, y el pipeline declarado en el Hub es text-classification.
- No se documentan mecanismos de mitigación de sesgos; el sesgo en lenguajes de entrada de Taiwán y Hong Kong (Zhuyin, Cangjie, Array 30, Dayi, Jyutping) depende de la cobertura de los datos.
- Riesgo de alucinación en la composición de frases: el decoder puede proponer frases gramaticalmente coherentes pero no deseadas, y el re-ranking posterior las puntúa como modelo de lenguaje, no como traductor.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se registran restricciones adicionales en la información disponible.
- El modelo sustituye a zhen-mini-1222 en el mismo repositorio con los mismos archivos e interfaces; los usuarios que dependan de 1222 deben revisar los cambios de precisión en word choice neutral v2-v4 (pérdidas de 0,09-0,21 puntos).
- Tamaño del repositorio de 0,6 GB frente a los ~12 MB declarados de pesos: el repositorio incluye el grafo ONNX exportado y otros archivos, no solo los pesos en 4 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- No se han encontrado en la búsqueda otros enlaces (papers, blogs técnicos o demos) distintos de los anteriores.
