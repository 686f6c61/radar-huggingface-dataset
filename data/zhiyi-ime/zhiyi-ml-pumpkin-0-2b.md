# zhiyi-ime/zhiyi-ml-pumpkin-0.2B

## Resumen

Zhiyi ml-pumpkin-0.2B (nombre interno "pumpkin-E88M", versión ml-pumpkin-1202) es un modelo especializado en métodos de entrada (IME) desarrollado por el proyecto Zhiyi IME. No es un modelo de lenguaje generativo al uso, sino un clasificador y predictor de texto diseñado para asistir la escritura en teclados de entrada: selección de candidatos (word choice), composición de frases a partir de sílabas tecleadas y predicción de siguientes palabras. Está construido sobre el modelo base jhu-clsp/mmBERT-small, un encoder multilingüe de la familia ModernBERT.

El modelo combina un encoder de 16 capas ModernBERT de anchura 384 (con el tokenizador de mmBERT reducido a 100.000 tokens) que procesa hasta 256 tokens de contexto, una tabla de memoria compartida de n-gramas con 2.000.003 filas almacenadas como product quantization (32 MB) y un decodificador de 4 capas para predicción de siguiente palabra, todo empaquetado en un único grafo ONNX. El autor lo describe como "E88M": unos 88 millones de parámetros efectivos más una tabla de memoria consultada de 128 millones de valores, sumando aproximadamente 216 millones en total. El dato real de safetensors es de 120.315.196 parámetros.

Es relevante para desarrolladores que construyen motores de IME multilingües, porque cubre seis lenguas (chino simplificado y tradicional, inglés, japonés, coreano y vietnamita) con soporte para pinyin, zhuyin, jyutping, cangjie y japonés, y sustituye a la versión anterior ML-pumpkin-1103 mejorando la precisión en la mayoría de conjuntos de evaluación a costa de mayor tamaño (131 MB en cuantización w8) y latencia (unas 1,8 veces la de su predecesor por pulsación). Se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (16 capas, anchura 384) + tabla de memoria de n-gramas con product quantization + decodificador de 4 capas para siguiente palabra; grafo único ONNX |
| Parametros totales | 120.315.196 (safetensors); el autor describe ~88 M efectivos + ~128 M de tabla de memoria = ~216 M en total |
| Parametros activos | No aplica (no es MoE); ~88 M efectivos en el paso de red |
| Longitud de contexto | 256 tokens (word choice); 282 tokens (composición, incluyendo prefijo) |
| Tipos de cuantizacion | Q8_0 (pesos cuantizados al cargar); tabla de n-gramas como PQ16 (códigos + codebooks); variantes w8 (131 MB) y slim (106 MB) |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), y referencia en Rust con candle 0.11 |

## Arquitectura y entrenamiento

El modelo se construye sobre mmBERT-small, un encoder tipo ModernBERT multilingüe. La versión pumpkin emplea 16 capas de anchura 384, tomadas de un modelo de 22 capas de la misma familia (capas 0-4, 6, 8, 9, 11, 13, 14, 16 y 18-21) y reentrenadas para selección de palabras y composición con contextos de hasta 256 tokens (frente a los 128 de la versión 1103). El tokenizador es el de mmBERT (vocabulario Gemma de 256.000 tokens), sin modificar, con un mapeo (`vocab_remap`) a las 100.000 filas del vocabulario efectivo, que corrige la falta de palabras vietnamitas con mayúscula en la versión anterior.

La innovación principal es la tabla compartida de memoria de n-gramas: 2.000.003 filas de 64 valores almacenadas como product quantization (32 MB). El encoder suma las filas de bigramas/trigramas de cada token y las filas de cada sílaba tecleada a su entrada, y el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional, todo desde la misma tabla. El modelo realiza tres tareas en un solo grafo: puntuación de candidatos (word choice), composición de frases (un carácter por sílaba tecleada) y predicción de siguientes palabras, incluyendo predicción en mitad del texto (leyendo también el texto posterior al cursor). Se incluyen vectores de prueba (`test_vectors.safetensors`) con salidas del modelo PyTorch para validar implementaciones, y una referencia en Rust con candle 0.11. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Selección de palabras (word choice): una puntuación por candidato en chino simplificado, inglés, chino tradicional (pinyin, zhuyin, jyutping, cangjie, Quick), japonés, coreano y vietnamita.
- Composición: escritura de entrada larga como frase, un carácter por sílaba tecleada (`char_logits`), en chino simplificado, chino tradicional y japonés.
- Predicción de siguientes palabras en las seis lenguas: completar palabras a partir de sus primeros caracteres o piezas, predicción en mitad del texto (leyendo el texto posterior al cursor) y, cuando se solicita, caracteres sueltos.
- Procesamiento de contexto de hasta 256 tokens para selección y 282 para composición.
- Soporte multilingüe real para zh, en, ja, ko, vi y yue.
- Salida de clasificación/puntuación (pipeline text-classification), no generación libre de texto.
- Exportación a ONNX int8 y referencia de inferencia en Rust (candle).

## Casos de uso

- Motor de teclado pinyin para chino simplificado: el modelo puntúa los candidatos de cada sílaba tecleada y elige la palabra correcta, con una precisión del 89,1 % en palabras en chino simplificado y 85,6 % en entrada larga, adecuado para integrarse en un IME de escritorio o móvil.
- Teclado zhuyin y cangjie para chino tradicional: soporta pinyin tradicional (87,8 %), Quick 3 (81,9 %) y cangjie, lo que permite ofrecer métodos de entrada taiwaneses y de Hong Kong en una sola pieza.
- Entrada por jyutping para cantonés: con una precisión del 90,7 % en el conjunto de jyutping, sirve para teclados en cantonés romanizado.
- IME japonés: predicción de palabras en japonés (86,4 %) y composición de frases completas (93,0 % en el conjunto de frase completa), útil para teclados japoneses con conversión kana-kanji.
- Teclado vietnamita: selección de palabras con las primeras letras (75,6 %) y corrección del vocabulario con mayúsculas (Việt, Hà, Nguyễn), adecuado para teclados Telex/VNI.
- Predicción de siguiente palabra en mitad del texto: al escribir con el cursor en medio de una frase, el modelo lee el texto posterior y sugiere la palabra que encaja, lo que permite autocompletado contextual en cualquier editor.
- Autocompletado de caracteres sueltos: tras confirmar una palabra, ofrece caracteres frecuentes (就, 要, 的) como hacen los teclados de móvil, útil para acelerar la escritura en chino y japonés.

## Benchmarks y rendimiento

Resultados de precisión reportados por el autor (word choice neutro y otras tareas), comparando pumpkin (1202) con ML-pumpkin-1103 y con Flash 1130:

| Conjunto | pumpkin (1202) | 1103 | Flash 1130 |
|---|---|---|---|
| Word choice neutro v2 | 94,90 % | 93,53 % | inferior |
| Word choice neutro v3 | 94,22 % | 93,84 % | inferior |
| Word choice neutro v4 | 92,03 % | 90,89 % | inferior |
| Word choice neutro v5 | 76,48 % | 72,47 % | +3,0 pts sobre Flash |
| Chino simplificado (palabras) | 89,1 % | 88,5 % | hasta +1,7 pts |
| Entrada larga (chino simplificado) | 85,6 % | 85,1 % | no disponible |
| Pinyin tradicional | 87,8 % | 86,4 % | no disponible |
| Quick 3 | 81,9 % | 79,5 % | no disponible |
| Japonés (predicción) | 86,4 % | 85,5 % | no disponible |
| Vietnamita (primeras letras) | 75,6 % | 73,4 % | no disponible |
| Composición (4 conjuntos) | +0,7 a +2,9 pts | referencia | +1,9 a +4,3 pts |
| Inglés (completado) | 85,6 % | 87,1 % | 29,5 % (vs 31,8 %) |
| Texto web chino simplificado largo | 90,7 % | 91,0 % | no disponible |
| Jyutping | 90,7 % | 91,0 % | no disponible |
| Japonés (frase completa) | 93,0 % | 93,3 % | no disponible |
| Siguiente palabra chino simplificado | 14,9 % | no disponible | 14,3 % |
| Siguiente palabra japonés | 15,2 % | no disponible | 14,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no es un LLM generativo sino un clasificador de IME.

## Requisitos de hardware

- VRAM estimada: muy baja; el archivo w8 ocupa 131 MB y el slim 106 MB (32 MB de cada uno son la tabla), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para inferencia en tiempo real de teclado. Cualquier GPU moderna (RTX 3060 en adelante, A100, H100) sobra para lotes grandes.
- Cabe en GPU consumer: sí, en todas; el cuello de botella es la latencia por pulsación, no la memoria.
- Opciones de despliegue: ONNX Runtime (formato int8 incluido), candle 0.11 (referencia en Rust), y el propio motor Zhiyi IME. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el autor indica que tarda unas 1,8 veces el tiempo de Flash 1130 por pulsación; no se proporcionan cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ml-pumpkin-0.2B | ~120 M (88 M efectivos + tabla) | 256 / 282 tokens | IME: word choice, composición, siguiente palabra | Apache 2.0 | Hugging Face, ONNX |
| zhiyi-ml-pumpkin-1103 | no disponible (12 capas) | 128 tokens | IME: word choice, composición | Apache 2.0 | Historial del repo y release en GitHub |
| zhiyi-ml-flash-E73M | ~73 M efectivos | no disponible | IME: mismas tareas | Apache 2.0 | Hugging Face |
| jhu-clsp/mmBERT-small | no disponible (modelo base) | no disponible | Encoder multilingüe general | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no produce texto libre ni razona; solo puntúa candidatos, compone y predice palabras dentro de su tarea de IME.
- Precisión limitada en algunos conjuntos: el word choice neutro v5 cae al 76,48 %, y el completado en inglés (85,6 %) y el texto web chino largo (90,7 %) empeoran respecto a 1103.
- Mayor coste que su predecesor: 131 MB frente a 83 MB y unas 1,8 veces más tiempo por pulsación que Flash, lo que puede afectar a la fluidez en dispositivos de gama baja.
- Cobertura lingüística acotada a seis lenguas; no soporta otras sin reentrenamiento.
- El vocabulario efectivo se reduce a 100.000 filas mediante `vocab_remap`, lo que puede limitar la cobertura de términos poco frecuentes.
- Riesgo de sugerencias incorrectas en contextos ambiguos o dominios especializados (nombres propios, jerga técnica), inherente a un modelo de predicción.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base mmBERT-small y del tokenizador Gemma subyacente.
- El modelo es una vista previa: el propio autor indica que Zhiyi IME todavía no lo utiliza.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-0.2B
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de ML-pumpkin-1103: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-pumpkin-1103
- Modelo hermano Flash: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
