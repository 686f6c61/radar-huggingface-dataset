# zhiyi-ime/zhiyi-ml-flash-0.2B

## Resumen

Zhiyi Flash-E73M (también identificado como ml-flash-1222) es un modelo especializado en métodos de entrada (IME) multilingüe desarrollado por zhiyi-ime, el equipo detrás del motor Zhiyi IME. No es un modelo de propósito general: resuelve tres tareas concretas de escritura —selección de palabra (word choice), composición de frases largas y predicción de siguiente palabra o unidad— en chino simplificado, chino tradicional, inglés, japonés, coreano y vietnamita.

Técnicamente es un modelo híbrido construido sobre jhu-clsp/mmBERT-small: 8 capas de encoder con ancho 384, una tabla de memoria de n-gramas con hash compartida (2.000.003 filas × 64, almacenada en cuantización de producto de 32 MB) y un decodificador de 6 capas (4 con self-attention y 2 ligeras con cross-attention y bloque feed-forward). El modelo declara unos 73 M de parámetros efectivos (la red que se ejecuta) y unos 201 M contando la tabla de n-gramas, que solo se consulta por filas y casi no consume cómputo.

Su relevancia actual radica en que cubre códigos de entrada poco habituales en modelos de este tipo —pinyin con tonos escritos, Zhuyin, Jyutping, Cangjie, Quick, y desde esta versión Array 30 y Dayi— y se distribuye como un único archivo ONNX con licencia Apache 2.0, lo que facilita integrarlo en motores de IME de escritorio y móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: encoder tipo ModernBERT (8 capas, ancho 384) + tabla de n-gramas con hash (2.000.003 × 64, cuantización de producto PQ16) + decodificador de 6 capas (4 con self-attention, 2 con cross-attention y feed-forward) |
| Parametros totales | ~201 M (73 M efectivos en la red + tabla de n-gramas de 128 M valores) |
| Parametros activos | No aplica (no es MoE); ~73 M efectivos por inferencia |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tabla de n-gramas en PQ16; pesos en ONNX (fp32 en las evaluaciones PyTorch); cuantizaciones adicionales no disponibles |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo único) y safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, del que conserva el tokenizador (100.000 tokens) y 8 capas de encoder de 384 dimensiones. Sobre esa base añade una tabla de memoria de n-gramas con hash compartida entre todas las tareas: 2.000.003 filas de 64 valores almacenadas como cuantización de producto (32 MB), que se consulta por unas pocas filas por posición. La cabeza de selección de palabra puntúa cada candidato, mientras que el decodificador de 6 capas genera la composición token a token (un carácter por sílaba escrita; en japonés, un carácter por kana) con beam 8, y el mismo decodificador, leído como modelo de lenguaje, reordena las 8 hipótesis.

La versión 1222 se entrenó con una ronda corta adicional sobre la mezcla propia del modelo 1213 más las filas nuevas (tonos en pinyin simplificado, Array 30 y Dayi), y después se promediaron los pesos 0,7 / 0,3 con 1213. La tabla de n-gramas se volvió a almacenar como PQ16. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Selección de palabra (word choice) con una puntuación por candidato en chino simplificado (pinyin completo con o sin tonos escritos), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita.
- Composición de frases largas: el decodificador escribe la oración token a token, un carácter por sílaba escrita (o por kana en japonés), en chino simplificado, chino tradicional y japonés, con beam 8 y reordenación mediante el propio decodificador como modelo de lenguaje.
- Predicción de siguiente palabra en los seis idiomas, incluyendo completado de palabras, predicción a mitad de texto (lee también el texto posterior al cursor), caracteres sueltos cuando se solicitan y signos de puntuación como unidad propia.
- Lectura de tonos escritos en pinyin completo, en todas las sílabas o solo en algunas, mediante identificador de unidad + 3833 × tono (tonos 1-4 y 5 para el neutro).
- Códigos de forma tradicional Array 30 y Dayi introducidos tras su marca (`array:`, `dayi:`), del mismo modo que Cangjie y Quick.
- Clasificación de texto (pipeline `text-classification` en el Hub).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Motor de IME de escritorio y móvil: el modelo puntúa candidatos de selección de palabra para pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi en un único archivo ONNX, lo que permite sustituir heurísticas y tablas de frecuencias por un modelo neuronal con 73 M de parámetros efectivos.
- Composición de pinyin largo en chino simplificado y tradicional: convierte una secuencia de sílabas en una oración completa mediante beam 8 y reordenación, adecuado para usuarios que escriben frases enteras sin seleccionar palabra a palabra.
- Entrada de japonés por kana: la composición genera un carácter por kana y la predicción de siguiente palabra funciona en japonés, lo que cubre el flujo de tecleo de un IME japonés.
- Predicción de siguiente palabra y puntuación en vietnamita, coreano e inglés: el modelo predice la siguiente unidad y los signos de puntuación propios de cada idioma, útil para acelerar la escritura en teclados de estos idiomas.
- Integración en aplicaciones con requisito de latencia baja: al ser un único grafo ONNX de ~73 M de parámetros efectivos y una tabla de consulta de 32 MB, puede ejecutarse en CPU sin GPU dedicada en equipos de escritorio.
- Sustitución directa de ml-flash-1213: las entradas y salidas del archivo son las de 1213 (los tonos y los dos códigos nuevos son valores nuevos de las mismas entradas), por lo que un cliente escrito para 1213 funciona sin cambios.

## Benchmarks y rendimiento

Resultados publicados en la model card (PyTorch fp32, tabla como PQ16). La comparación es contra ml-flash-1213:

| Prueba | ml-flash-1213 | ml-flash-1222 |
|---|---|---|
| Selección de palabra, palabras y pares (4.719), sin tonos / con todos los tonos | 90,9 / 91,6 % | 91,0 / 91,9 % |
| Selección de palabra, entrada larga (1.345), sin tonos / con todos los tonos | 87,2 / 88,5 % | 86,8 / 88,7 % |
| Composición, pinyin largo (3.000), oración completa: sin tonos / todos / mitad | 60,3 / 62,6 / 55,1 % | 59,7 / 64,1 / 58,3 % |
| Array 30 (3.000 filas, primer candidato correcto) | 86,4 % | 88,1 % |
| Dayi (3.000 filas, primer candidato correcto) | 88,2 % | 88,1 % |
| Cangjie 5 (comparación) | 94,5 % | 94,4 % |
| Quick 3 (comparación) | 77,8 % | 78,2 % |
| Selección de palabra, neutral v2 / v3 / v4 / v5 | 94,09 / 94,02 / 91,79 / 74,67 % | 93,99 / 94,03 / 91,78 / 75,04 % |
| Composición reordenada, web / chat | 55,5 / 44,6 % | 56,0 / 44,8 % |
| Composición reordenada, pinyin tradicional / Zhuyin / Jyutping | 53,1 / 78,2 / 49,5 % | 53,5 / 78,4 / 49,2 % |
| Siguiente palabra, chino, primera / en las 5 | 14,2 / 26,6 % | 14,0 / 26,4 % |
| Siguiente unidad, incluidos caracteres sueltos | 19,7 / 35,4 % | 19,5 / 35,3 % |
| Completado en chino | 55,0 / 77,4 % | 54,6 / 77,5 % |
| Siguiente palabra, inglés | 22,4 / 41,8 % | 22,6 / 42,0 % |
| Siguiente palabra, chino tradicional | 13,5 / 24,5 % | 13,9 / 24,6 % |
| Siguiente palabra, japonés | 14,8 / 27,0 % | 14,4 / 26,7 % |
| Puntuación, vietnamita: la marca primero / en las 5 | 56,0 / 84,2 % | 53,8 / 82,9 % |

En los conjuntos completos de selección de palabra, 10 de 23 métricas suben y 8 bajan, ninguna en más de 0,5 puntos. El cómputo por fila y la velocidad son los de 1213 (mismo grafo).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~73 M de parámetros efectivos en fp32 serían del orden de unos 0,3 GB de pesos, más la tabla de n-gramas de 32 MB.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada, y el diseño está pensado para ejecutarse en CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo), llama.cpp, Ollama y TGI no están confirmados para este modelo; no disponible.
- Latencia y throughput: no se publican cifras concretas; la model card indica que el cómputo por fila y la velocidad son idénticos a los de ml-flash-1213.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados con las mismas tareas de IME multilingüe. La única comparación interna disponible es contra su predecesor ml-flash-1213, cuyos resultados figuran en la tabla de benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zhiyi-ml-flash-0.2B (1222) | ~201 M totales, ~73 M efectivos | No disponible | Apache 2.0 | Hugging Face (ONNX, safetensors) |
| ml-flash-1213 | Misma arquitectura | No disponible | Apache 2.0 | Historial del mismo repo |
| Modelos de IME comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en tareas de IME (selección de palabra, composición y siguiente palabra); no es un modelo de chat ni de generación de texto general.
- La precisión en predicción de siguiente palabra es baja en términos absolutos: 14,0 % para la primera opción en chino y 13,9 % en chino tradicional, con 22,6 % en inglés.
- La composición en pinyin largo sin tonos ronda el 60 % de oraciones completas correctas, y baja al 44,8 % en el conjunto de chat.
- La model card advierte de que el motor de Zhiyi IME todavía no puede ejecutar las capas ligeras del decodificador, por lo que el propio producto no usa aún esta versión.
- La selección de palabra en Jyutping (49,2 %) y en chino tradicional con pinyin (53,5 %) es notablemente inferior a la de chino simplificado.
- No se han publicado datos sobre sesgos, riesgo de alucinación, longitud de contexto ni composición del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-0.2B
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Todos los modelos de Zhiyi: https://huggingface.co/zhiyi-ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
