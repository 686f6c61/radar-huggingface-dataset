# zhiyi-ime/zhiyi-ml-flash

## Resumen

Zhiyi Flash-E73M (ml-flash-1225) es un modelo multilingüe de método de entrada (IME) desarrollado por Zhiyi IME, construido sobre el modelo base jhu-clsp/mmBERT-small. Resuelve tres tareas propias de un teclado inteligente: selección de candidatos (word choice), composición de frases largas a partir de sílabas o kana escritos, y predicción de la siguiente palabra o unidad, incluyendo signos de puntuación. Cubre chino simplificado, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), inglés, japonés, coreano y vietnamita.

Arquitectura híbrida: un codificador de 8 capas ModernBERT de anchura 384 con tokenizador mmBERT-small (100.000 tokens), una tabla de memoria de n-gramas compartida con hash de 2.000.003 filas × 64 valores almacenada en cuantización de producto (32 MB) y un decodificador de 6 capas (4 con auto-atención y 2 ligeras con atención cruzada y bloque feed-forward). Todo se empaqueta en un único archivo ONNX.

Es relevante porque demuestra un diseño con parámetros efectivos (~73 M) separados de una tabla de memoria de 128 M valores que solo se consulta, lo que reduce el cómputo por pulsación en un escenario de bajada latencia como es un IME. La versión 1225 sustituye a ml-flash-1222 manteniendo la misma interfaz de entrada y salida, con mejoras notables en candidatos largos de chino tradicional (55,7% → 88,3%) e inglés (69,5% → 74,7%), a costa de pequeñas regresiones de 0,1 a 1,2 puntos en composición y predicción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador ModernBERT de 8 capas (anchura 384) + tabla de memoria de n-gramas con hash + decodificador de 6 capas (4 con auto-atención, 2 con atención cruzada y feed-forward) |
| Parametros totales | ~201 M (E73M: ~73 M efectivos + tabla de n-gramas de 128 M valores; metadatos del Hub: 105.132.145) |
| Parametros activos | ~73 M efectivos (no es MoE en sentido estricto; la tabla es de solo consulta) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Tabla de n-gramas en cuantización de producto PQ16; matrices en F16 en safetensors; distribución ONNX |
| Idiomas soportados | zh, en, ja, ko, vi, yue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 182 MB) y ONNX (archivo único) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small y conserva su tokenizador con 100.000 tokens. El codificador tiene 8 capas ModernBERT de anchura 384. Sobre él se añade una tabla de memoria de n-gramas compartida con hash de 2.000.003 filas × 64 valores, almacenada en cuantización de producto (32 MB): en cada posición solo se consultan unas pocas filas, por lo que el coste de cómputo es mínimo. El decodificador de 6 capas escribe la composición token a token y, leído como modelo de lenguaje, reordena las 8 hipótesis generadas con haz (beam 8) mediante re-ranking.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. El autor señala que los resultados de "long candidates" provienen de un conjunto de desarrollo propio, no de un benchmark independiente, y que en aproximadamente un 20% de las filas de chino tradicional, 19% de inglés y 40% de chino simplificado (con al menos cuatro caracteres de contexto previo) el final del contexto más la respuesta aparece literalmente en el texto de entrenamiento.

## Capacidades

- Selección de candidatos (word choice): una puntuación por candidato en chino simplificado (pinyin completo con o sin tonos), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita.
- Composición de frases: el decodificador escribe una frase token a token, un carácter por sílaba tecleada (en japonés, por kana), en chino simplificado, chino tradicional y japonés, generando 8 hipótesis con haz y reordenándolas.
- Predicción de la siguiente palabra o unidad en los seis idiomas: al finalizar una palabra, a mitad de texto (lee también el texto posterior al cursor), caracteres sueltos cuando se solicitan y signos de puntuación como unidades independientes.
- Clasificación de texto (pipeline declarado: text-classification) y soporte ONNX.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no indicado en la información disponible (el modelo es un clasificador/generador específico de IME).

## Casos de uso

- Integración en un teclado IME de escritorio o móvil: el modelo puntúa candidatos en tiempo real para pinyin, Zhuyin, Jyutping, Cangjie, Array 30 y Dayi; su diseño de 73 M parámetros efectivos y una sola pasada ONNX encaja con la latencia exigida por pulsación.
- Composición de frases largas en chino simplificado y tradicional: cuando el usuario teclea una secuencia de sílabas sin segmentar, el decodificador genera 8 hipótesis y las reordena; la mejora a 88,3% en candidatos largos de chino tradicional lo hace adecuado para ese idioma.
- Predicción de siguiente palabra para acelerar la escritura: útil en mensajería y edición de documentos, donde el modelo sugiere la siguiente unidad (palabra o signo de puntuación) tanto en chino como en inglés, japonés, coreano y vietnamita.
- Teclado japonés con entrada por kana: el modelo genera composición por kana (75,7% de frases completas reordenadas en la prueba interna) y predicción de siguiente palabra (14,5% en primera posición).
- Entrada multilingüe en sistemas que alternan idiomas: un mismo modelo cubre seis idiomas con etiquetas de idioma en `config.json`, lo que simplifica despliegues en dispositivos con memoria limitada (182 MB de pesos).
- Aplicaciones de accesibilidad y edición asistida: la predicción de signos de puntuación (49,8% de acierto en primera posición en chino simplificado) y de unidades tras el cursor ayuda a usuarios con dificultades motoras o de tecleo.
- Sistemas empotrados con ONNX Runtime: el archivo único ONNX permite ejecutar la inferencia sin GPU y con un grafo idéntico al de la versión 1222, facilitando actualizaciones sin cambios en el código llamante.

## Benchmarks y rendimiento

Los datos publicados corresponden a pruebas internas del autor (PyTorch fp32, tabla en PQ16), comparando ml-flash-1222 con ml-flash-1225. No son benchmarks independientes.

| Prueba (PyTorch, tabla PQ16) | ml-flash-1222 | ml-flash-1225 |
|---|---|---|
| Word choice, neutral v2 / v3 / v4 / v5 | 93,99 / 94,03 / 91,78 / 75,04% | 93,92 / 93,74 / 91,45 / 75,29% |
| Candidatos largos, span completo: simplificado / tradicional / inglés | 78,8 / 55,7 / 69,5% | 78,4 / 88,3 / 74,7% |
| Composición reordenada, web / chat | 56,0 / 44,8% | 55,6 / 43,6% |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 53,5 / 78,4 / 49,2% | 53,0 / 78,0 / 49,1% |
| Composición reordenada, kana japonés | 76,7% | 75,7% |
| Siguiente palabra, chino, primera / en el top 5 | 14,0 / 26,4% | 14,0 / 25,7% |
| Siguiente unidad, incluyendo caracteres sueltos | 19,5 / 35,3% | 19,4 / 35,1% |
| Siguiente palabra, inglés | 22,6 / 42,0% | 22,1 / 41,4% |
| Siguiente palabra, japonés | 14,4 / 26,7% | 14,5 / 26,7% |
| Puntuación, simplificado: primero / en el top 5 | 49,8 / 83,3% | 49,8 / 81,5% |

En los conjuntos completos de word choice, 3 de 23 métricas suben y 18 bajan, en su mayoría menos de 1 punto; la mayor caída es texto web en chino simplificado con entrada larga (2,6 puntos). El autor indica que el cómputo por fila y la velocidad son iguales a los de 1222 (mismo grafo).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos safetensors ocupa 182 MB y la tabla de n-gramas 32 MB en PQ16; no se dispone de cifras de VRAM concretas en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada (el modelo se publica en ONNX y está pensado para ejecución ligera, incluida CPU).
- Uso en GPU de consumo: el tamaño de pesos (182 MB) sugiere que cabe en cualquier GPU de consumo actual, aunque el autor no publica requisitos explícitos.
- Opciones de despliegue: ONNX Runtime (formato principal, archivo único ONNX) y safetensors con PyTorch para la versión de referencia; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que el cómputo por fila y la velocidad son los mismos que en 1222.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M (ml-flash-1225) | ~73 M efectivos (~201 M con la tabla) | No disponible | Pruebas internas del autor (ver tabla) | Apache 2.0 | Hugging Face, ONNX y safetensors |
| Zhiyi ml-flash-1222 | Mismo grafo y tamaño | No disponible | Ligeramente superior en composición y siguiente palabra; muy inferior en candidatos largos de chino tradicional e inglés | Apache 2.0 (según el repo) | Historial del repositorio |
| jhu-clsp/mmBERT-small | No disponible en la información proporcionada | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

No se dispone de datos sobre otros modelos de IME comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de "long candidates" se midieron en un conjunto de desarrollo propio, con solapamiento estimado entre el texto de entrenamiento y el de prueba (20% en chino tradicional, 19% en inglés, 40% en chino simplificado); no deben interpretarse como precisión en texto no visto.
- La versión 1225 presenta ligeras regresiones frente a 1222 en composición (hasta 1,2 puntos), siguiente palabra (hasta 0,7) y neutral v2-v4 (0,1-0,3); el autor recomienda 1222 si solo se escriben palabras cortas y frases.
- La mayor caída en word choice se da en texto web en chino simplificado con entrada larga (2,6 puntos).
- Sesgos conocidos: no se documentan sesgos en la información disponible.
- Riesgo de alucinación: no documentado; el modelo es clasificador/generador de candidatos de IME, no un asistente generalista.
- Licencia Apache 2.0: permite uso comercial con atribución; no se indican restricciones adicionales.
- La longitud de contexto y los detalles de entrenamiento no están disponibles, lo que limita la evaluación de su comportamiento con entradas muy largas fuera del dominio previsto.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash
- Organización Zhiyi IME en Hugging Face: https://huggingface.co/zhiyi-ime
- Repositorio GitHub de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
