# zhiyi-ime/zhiyi-ml-pumpkin-E92M

## Resumen

Zhiyi pumpkin-E92M (también denominado ml-pumpkin-1222) es un modelo neuronal de método de entrada (IME, *input method editor*) desarrollado por zhiyi-ime, la organización detrás del proyecto Zhiyi IME. Resuelve el problema de la conversión de pulsaciones de teclado en texto en sistemas de escritura sin espacio entre palabras y de gran alfabetismo: pinyin simplificado y tradicional, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi, kana japonés, hangul coreano y vietnamita. Su tarea no es generar texto libre, sino puntuar candidatos (word choice), componer frases largas (composition) y predecir la siguiente palabra o unidad.

Arquitectura: un codificador de 16 capas ModernBERT de anchura 384 con el tokenizador de jhu-clsp/mmBERT-small (100.000 tokens conservados), una ventana de contexto de 256 tokens, una tabla de memoria de n-gramas con hash compartida (2.000.003 filas × 64, cuantizada con product quantization, 32 MB) y un decodificador de 8 capas: 4 con self-attention y 4 ligeras solo con atención cruzada coseno y bloque feed-forward. Todo empaquetado en un único archivo ONNX.

La nomenclatura E92M sigue el criterio de "parámetros efectivos" de Gemma 3n: unos 92 millones de parámetros efectivos en la red que se ejecuta, más una tabla de memoria de n-gramas de 128 millones de valores que solo se consulta (unos 220 millones en total; los metadatos del Hub informan de 124.022.665 parámetros en los pesos). Es relevante ahora porque sustituye a ml-pumpkin-1214 con cambios retrocompatibles en las entradas y salidas del archivo ONNX, añade tonos escritos en pinyin simplificado y dos códigos de forma adicionales para chino tradicional (Array 30 y Dayi), y porque una ventana de 256 tokens en un modelo de este tamaño permite componer frases completas en lugar de convertir sílaba a sílaba.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT (16 capas, anchura 384) + tabla de memoria de n-gramas con hash compartida (2.000.003 filas × 64, product quantization) + decodificador de 8 capas (4 con self-attention y 4 con atención cruzada coseno y FFN) |
| Parámetros totales | 124.022.665 en los pesos (metadatos del Hub); ~220 M contando la tabla de n-gramas; ~92 M efectivos |
| Parámetros activos | No disponible (no es un MoE; la distinción relevante es la de parámetros efectivos de la red que se ejecuta) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | La tabla de n-gramas se almacena como product quantization PQ16; el conjunto se distribuye en safetensors y en un archivo ONNX. No se detallan otras cuantizaciones |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue (cantonés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (archivo único) y safetensors; tamaño del repositorio 2,1 GB |

## Arquitectura y entrenamiento

El modelo es un sistema híbrido de dos bloques conectados. El codificador es un ModernBERT de 16 capas y anchura 384 con 100.000 tokens del tokenizador de mmBERT-small. Sobre él se aplica una tabla de memoria de n-gramas con hash compartida de 2.000.003 filas por 64 valores, almacenada en product quantization (32 MB) y consultada por pocas filas por posición, de modo que añade memoria sin añadir cómputo apreciable. La salida del codificador alimenta un decodificador de 8 capas: 4 capas con self-attention y 4 capas ligeras que solo llevan atención cruzada coseno y bloque feed-forward, es decir, sin self-attention. Todo el grafo se exporta en un único archivo ONNX.

Respecto al entrenamiento, la model card indica que ml-pumpkin-1222 parte de ml-pumpkin-1214: se entrenó una ronda corta adicional con la mezcla propia del modelo anterior más las filas nuevas (tonos en pinyin simplificado, Array 30 y Dayi), se promediaron los pesos 0,7/0,3 entre el modelo nuevo y 1214 y la tabla de n-gramas se re-almacenó como PQ16. No se especifica el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO. La innovación técnica destacable es la combinación de una tabla de memoria de n-gramas con product quantization y una atención cruzada coseno en las capas ligeras del decodificador; además, el mismo decodificador, leído como modelo de lenguaje, se emplea para re-puntuar las 8 frases generadas con beam 8 (whispering/reranking interno).

## Capacidades

- Selección de palabras (word choice): una puntuación por candidato en chino simplificado (pinyin completo con y sin tonos escritos), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita.
- Composición de frases largas: el decodificador escribe una frase token a token, un carácter por sílaba tecleada (en japonés, por kana), en chino simplificado, chino tradicional y japonés; genera 8 frases con beam 8 y el mismo decodificador las re-ordena.
- Predicción de la siguiente palabra: completar palabra, predicción a mitad de texto (leyendo también el texto posterior al cursor), caracteres sueltos cuando se pide y signos de puntuación (`，`, `。`, `！`, `.`, `,` y el resto de marcas de cada idioma) como unidades independientes.
- Tonos en pinyin simplificado: las sílabas pueden llevar tono 1 a 4 o 5 (neutro), codificado como identificador de unidad + 3833 × tono (campo `ml.tones` de `config.json`).
- Códigos de forma para chino tradicional: Cangjie y Quick sin marca, Array 30 con prefijo `array:` y Dayi con prefijo `dayi:` (campo `ml.shape_marks` de `config.json`).
- Clasificación de texto (pipeline `text-classification` en el Hub) y etiquetado como `input-method`, `ime`, `pinyin`, `zhuyin`, `jyutping`, `cangjie`, `japanese-ime`, `word-choice`, `next-word-prediction`.
- Multilingüe en seis variedades: zh, en, ja, ko, vi y yue.
- Retrocompatibilidad de interfaz: el archivo ONNX mantiene las entradas y salidas de 1214; los tonos y los dos códigos nuevos son valores nuevos de las mismas entradas.

## Casos de uso

- Teclado de escritorio en Linux: integración del archivo ONNX como motor de IME, con consulta de puntuaciones de candidatos para word choice y de la siguiente unidad al confirmar una palabra. El tamaño reducido (~92 M efectivos) permite inference en CPU sin GPU dedicada.
- Teclado de móvil para chino simplificado con tonos: los usuarios que teclean pinyin con tonos y puntos de forma (`shi4 jian4` → 事件, `shi2 jian1` → 时间) obtienen selección de palabra con precisión comparable a Zhuyin; útil en aplicaciones de mensajería.
- Escritura en chino tradicional con teclados de código de forma: integración de Cangjie, Quick, Array 30 y Dayi en un único motor, con prefijos explícitos (`array:ozrx'`, `dayi:abb`), para usuarios de Taiwán y Hong Kong.
- Composición de frases largas en buscadores y asistentes: al componer con beam 8 sobre un contexto de 256 tokens, el usuario escribe una frase completa en pinyin o kana y obtiene 8 frases candidatas re-ordenadas; útil en barras de búsqueda y campos de chat.
- Autocompletado en aplicaciones de escritura: predicción de siguiente palabra en chino, inglés, japonés, coreano, vietnamita y cantonés, incluyendo la lectura del texto posterior al cursor para completar a mitad de frase.
- Entrada japonesa por kana: composición por kana en lugar de por carácter, con 77,6% de composición re-ordenada en kana según los datos de la model card, adecuado para teclados japoneses ligados a kana.
- Pruebas de regresión en pipelines CI: como las entradas y salidas del ONNX son las de 1214, un sistema ya integrado puede actualizar el modelo sin reescribir al llamante; los tests de precisión pueden ejecutarse con las tablas de referencia de la model card.
- Evaluación de IME en investigación: modelo pequeño, de licencia Apache 2.0 y en un solo archivo ONNX, útil como línea base reproducible para comparar estrategias de word choice, composición y predicción multilingüe.

## Benchmarks y rendimiento

Resultados publicados en la model card (PyTorch fp32, tabla como PQ16; ml-pumpkin-1214 frente a ml-pumpkin-1222):

| Pinyin simplificado completo, PyTorch | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|
| Word choice, palabras y pares de palabras (4.719), sin tonos / todas las sílabas con tono | 91,5 / 92,2% | 91,6 / 92,9% |
| Word choice, entrada larga (1.345), sin tonos / todas las sílabas con tono | 86,4 / 89,6% | 86,5 / 90,0% |
| Composición, pinyin largo (3.000), frase completa: sin tonos / todas / mitad | 62,8 / 66,3 / 62,3% | 62,7 / 67,1 / 63,3% |

| Word choice, 3.000 filas cada una, PyTorch | Orden de la tabla de códigos | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|---|
| Array 30 (行列 30) | 54,9% | 83,2% | 88,0% |
| Dayi (大易) | 57,6% | 85,0% | 88,6% |
| Cangjie 5 (comparación) | 67,4% | 95,5% | 95,4% |
| Quick 3 (comparación) | 39,1% | 79,4% | 79,3% |

| PyTorch, tabla como PQ16 | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|
| Word choice, neutral v2 / v3 / v4 / v5 | 94,97 / 94,53 / 91,92 / 76,88% | 94,82 / 94,50 / 92,08 / 76,86% |
| Composición re-ordenada, web neutro / chat | 58,6 / 46,5% | 57,8 / 46,3% |
| Composición re-ordenada, pinyin tradicional / Zhuyin / Jyutping | 56,1 / 79,8 / 51,2% | 56,1 / 79,3 / 52,0% |
| Composición re-ordenada, kana japonés | 77,8% | 77,6% |
| Siguiente palabra, chino, primera / en el top 5 | 15,6 / 27,8% | 15,7 / 28,0% |
| Siguiente unidad, incluyendo caracteres sueltos | 20,8 / 36,8% | 20,4 / 36,9% |
| Siguiente palabra, inglés | 24,0 / 43,9% | 24,5 / 44,1% |
| Completado en inglés | 27,9 / 38,0% | 26,4 / 39,5% |
| Completado en japonés | 53,0 / 75,2% | 52,0 / 75,2% |

Sobre los conjuntos completos de word choice, la model card indica que 10 de 23 métricas suben y 12 bajan, ninguna en más de 0,5 puntos. No se publican MMLU, HumanEval ni GSM8K: la tarea es IME, no generación general.

## Requisitos de hardware

- VRAM estimada: los metadatos informan de 124 millones de parámetros; en fp32 serían unos 0,5 GB de pesos, en fp16 unos 0,25 GB, más 32 MB de la tabla de n-gramas en PQ16. No se detalla el uso de memoria activada en la model card.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, cualquier GPU con más de 1 GB de VRAM es suficiente en fp32, incluyendo GTX 1050 Ti, RTX 3050 y superiores; modelos como A100 o H100 no aportan ventaja dado el tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de las tarjetas actuales y también en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (el artefacto principal es un único archivo ONNX), además de servidores compatibles con safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI; no disponibles para este modelo en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función de IME | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ml-pumpkin-E92M (1222) | ~124 M en pesos; ~92 M efectivos; ~220 M con tabla | 256 tokens | Word choice, composición y siguiente palabra en 6 idiomas; tonos en pinyin simplificado; Array 30 y Dayi | Apache 2.0 | ONNX + safetensors en el Hub |
| zhiyi-ml-pumpkin-1214 | No disponible | No disponible | Word choice y composición; sin tonos en pinyin simplificado ni marcas Array 30/Dayi | Apache 2.0 | En el historial del repositorio |
| zhiyi-ml-flash-E73M (Flash 1222) | ~73 M efectivos (según el nombre) | Mitad de contexto que pumpkin | Word choice y composición; decodificador de 2 capas ligeras | No disponible en la información dada | En el Hub de zhiyi-ime |
| jhu-clsp/mmBERT-small (modelo base) | No disponible | No disponible como IME | Codificador multilingüe general, no específico de IME | No disponible en la información dada | Hub de Hugging Face |

## Limitaciones y advertencias

- Ventana de contexto de 256 tokens: la composición de entradas largas se trunca o pierde información más allá de ese límite.
- El modelo está especializado en IME y clasificación de texto; no es un generador de texto general ni un modelo de razonamiento, por lo que no debe evaluarse con benchmarks como MMLU o HumanEval.
- Riesgo de alucinación en el sentido de candidatos plausibles pero incorrectos: la composición re-ordena 8 frases y en conjuntos web neutros la precisión de frase completa es del 57,8% (1222), de modo que la corrección por el usuario sigue siendo necesaria.
- Precisión desigual entre códigos: Cangjie 5 (95,4%) y Quick 3 (79,3%) están muy por encima de Array 30 (88,0%) y Dayi (88,6%), y la precisión de siguiente palabra es moderada (15,7% en la primera posición, 28,0% en el top 5 en chino).
- Idiomas: la model card lista zh, en, ja, ko, vi y yue; otras lenguas no están soportadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los términos del modelo base jhu-clsp/mmBERT-small, cuya licencia no se detalla en la información proporcionada.
- No se documentan sesgos específicos ni datos demográficos del entrenamiento; tampoco el número de tokens de entrenamiento ni la composición del dataset, lo que limita la reproducibilidad.
- La tabla de n-gramas se almacena en product quantization PQ16, cuantización con pérdida que puede afectar ligeramente a la precisión respecto a la versión en fp32.
- La ficha se creó el 23 de noviembre de 2026 y se actualizó el 25 de diciembre de 2026; el modelo tiene 198 descargas y ningún "me gusta" en el Hub, por lo que las métricas de terceros son escasas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-E92M
- Proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo relacionado Zhiyi ml-flash-E73M: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Colección de todos los modelos Zhiyi: https://huggingface.co/zhiyi-ime
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
