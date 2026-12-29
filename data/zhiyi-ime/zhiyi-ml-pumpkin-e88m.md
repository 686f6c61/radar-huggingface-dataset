# zhiyi-ime/zhiyi-ml-pumpkin-E88M

## Resumen

Zhiyi pumpkin-E88M (también identificado como `ml-pumpkin-1225`) es un modelo ONNX de clasificación de texto y predicción de siguiente unidad desarrollado por zhiyi-ime para su motor de métodos de entrada (IME) multilingüe Zhiyi. Parte de `jhu-clsp/mmBERT-small` como base y está orientado a tres tareas concretas dentro de un IME: elección de palabra (word choice) entre candidatos, composición de texto a partir de sílabas o kanas tecleadas, y predicción del siguiente elemento (palabra, carácter o signo de puntuación). Se destaca por cubrir pinyin simplificado, zhuyin, jyutping, cangjie, Quick, Array 30, Dayi, japonés y coreano en un único grafo ONNX.

La arquitectura combina 16 capas de encoder tipo ModernBERT (ancho 384, vocabulario de 100.000 tokens de mmBERT-small) con 256 tokens de contexto, una tabla compartida de memoria de n-gramas con hash (2.000.003 filas × 64, almacenada con product quantization en 32 MB) y un decoder de 8 capas (4 con self-attention y 4 ligeras con cross-attention coseno más feed-forward). El modelo declara unos 92 M de parámetros efectivos más la tabla de memoria, totalizando aproximadamente 220 M.

Su relevancia ahora radica en que sustituye a `ml-pumpkin-1222` manteniendo el mismo grafo y la misma interfaz de entrada/salida, pero mejorando la elección de candidatos largos (en chino tradicional del 76,0 % al 89,2 %, en inglés del 72,4 % al 78,4 %) y el set neutral v5 (del 76,86 % al 78,10 %). El repositorio ocupa 2,5 GB y los pesos completos en safetensors suman unos 220 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT de 16 capas (ancho 384, 100.000 tokens de vocabulario mmBERT-small), contexto de 256 tokens, tabla compartida de memoria de n-gramas con hash (product quantization, 32 MB) y decoder de 8 capas (4 con self-attention + 4 ligeras con cross-attention coseno y feed-forward), exportado a un único ONNX |
| Parametros totales | 124.022.665 según metadatos del Hub; el autor declara ~92 M efectivos de red más una tabla de memoria de 128 M valores (entre 220 y 250 M en conjunto), ~220 MB en safetensors |
| Parametros activos | No es MoE; la tabla de n-gramas solo se consulta por filas |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Matrices en F16 (safetensors); tabla de n-gramas como códigos PQ16; exportación ONNX |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (F16) y ONNX |

## Arquitectura y entrenamiento

El componente principal es un encoder estilo ModernBERT de 16 capas y dimensión 384 que procesa hasta 256 tokens de contexto. Comparte una tabla de memoria de n-gramas de 2.000.003 filas × 64 valores con hash y cuantización de producto (PQ16, 32 MB), de modo que cada posición consulta solo unas pocas filas con coste computacional mínimo. Un decoder de 8 capas opera sobre ella: 4 capas con self-attention y 4 capas ligeras que sustituyen la self-attention por cross-attention coseno más un bloque feed-forward. El conjunto se exporta en un único archivo ONNX.

El modelo se entrena partiendo de `jhu-clsp/mmBERT-small` y está diseñado para tres tareas: elección de palabra entre candidatos del motor IME, composición generativa (el decoder escribe 8 oraciones con beam 8 y luego el mismo decoder, reinterpretado como modelo de lenguaje, las reordena) y predicción de la siguiente palabra, carácter o signo de puntuación. El autor indica que el coste de cómputo por fila y la velocidad son los mismos que en `ml-pumpkin-1222` porque el grafo es idéntico. No se han publicado detalles sobre volumen total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Elección de palabra entre candidatos para chino simplificado (pinyin con o sin tonos), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita.
- Composición generativa: entrada larga convertida en una oración escrita token a token por el decoder (un carácter por sílaba tecleada, o por kana en japonés) en chino simplificado, tradicional y japonés, con beam de 8 oraciones y reordenación por el propio decoder.
- Predicción de la siguiente palabra en las seis lenguas, incluyendo finalización de palabra a media escritura, lectura del texto posterior al cursor y caracteres sueltos cuando se solicita.
- Predicción de signos de puntuación como unidad propia (`,` `。` `！` `.` y el resto de marcas de cada lengua).
- Soporte de candidatos largos: selección de span completo en chino tradicional, inglés y simplificado.
- Clasificación de texto (pipeline `text-classification`) y etiquetas de método de entrada (pinyin, zhuyin, jyutping, cangjie, japanese-ime).
- No se mencionan tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Integración en un IME multilingüe de escritorio: el modelo puntúa los candidatos del motor para pinyin, zhuyin, jyutping, cangjie, japonés kana, coreano y vietnamita, permitiendo elegir la palabra completa en vez de solo el primer carácter.
- Escritura rápida de chino simplificado con pinyin: el encoder de 16 capas y 256 tokens de contexto mantiene coherencia sobre varias frases seguidas, lo que se traduce en una precisión del 94,86 % en el set neutral v2 según el autor.
- Composición de oraciones en chino tradicional: con candidatos de 6 a 19 caracteres tecleados como pinyin, zhuyin o jyutping, el modelo selecciona el span entero con un 89,2 % de acierto en el conjunto de desarrollo del autor.
- Autocompletado de texto en inglés: finalización de palabras de 10 o más letras a partir de las primeras letras tecleadas, con 78,4 % de acierto en span completo.
- Predicción contextual de palabras y puntuación en japonés, coreano y vietnamita: el modelo predice la siguiente unidad tras confirmar una palabra, incluyendo signos de puntuación adecuados al idioma.
- Corrección de segmentación en entrada china con Array 30 o Dayi: al soportar múltiples esquemas de tecleado tradicional, el modelo elige entre candidatos ambiguos manteniendo el mismo grafo ONNX.
- Empaquetado en aplicaciones cliente sin GPU: el ONNX de unos 2,5 GB con pesos de 220 MB cabe en dispositivos de consumo y se evalúa por filas de n-gramas, lo que reduce el coste por pulsación.

## Benchmarks y rendimiento

Los datos publicados provienen del conjunto de desarrollo del propio autor; el mismo aviso advierte de que en un 20 % (tradicional), 19 % (inglés) y 40 % (simplificado) las respuestas aparecen literalmente en el texto de entrenamiento. Se presentan como comparación antes/después, no como rendimiento sobre texto no visto. Configuración: PyTorch fp32 y tabla como PQ16.

| Tarea | pumpkin 1222 | pumpkin 1225 |
|---|---|---|
| Word choice neutral v2 | 94,82 % | 94,86 % |
| Word choice neutral v3 | 94,50 % | 94,53 % |
| Word choice neutral v4 | 92,08 % | 91,87 % |
| Word choice neutral v5 | 76,86 % | 78,10 % |
| Long candidates, span completo, simplificado | 80,2 % | 79,5 % |
| Long candidates, span completo, tradicional | 76,0 % | 89,2 % |
| Long candidates, span completo, inglés | 72,4 % | 78,4 % |
| Composición reordenada, web neutral | 57,8 % | 57,4 % |
| Composición reordenada, chat neutral | 46,3 % | 45,7 % |
| Composición reordenada, pinyin tradicional / zhuyin / jyutping | 56,1 / 79,3 / 52,0 % | 55,9 / 79,7 / 51,1 % |
| Composición reordenada, japonés kana | 77,6 % | 77,0 % |
| Siguiente palabra china, primero / en top 5 | 15,7 / 28,0 % | 15,6 / 28,0 % |
| Siguiente unidad china, incluidos caracteres | 20,4 / 36,9 % | 20,5 / 36,7 % |
| Siguiente palabra inglesa, primero / top 5 | 24,5 / 44,1 % | 23,8 / 43,4 % |
| Siguiente palabra japonesa, primero / top 5 | 15,9 / 29,3 % | 15,9 / 28,6 % |
| Puntuación simplificada, primero / en top 5 | 38,5 / 70,4 % | 39,4 / 70,3 % |

En los conjuntos completos de word choice, 4 de 23 métricas suben y 16 bajan, ninguna en más de 0,9 puntos. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- El modelo es un encoder de ~92 M de parámetros efectivos más tabla de consulta (2,5 GB de repo, ~220 MB de pesos en safetensors, matriz ONNX), por lo que cabe en CPU y en GPU de consumo.
- VRAM estimada: por debajo de 1 GB en inferencia F16 con contexto de 256 tokens; la cuantización a INT8 reduciría el pico a unos cientos de MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier RTX 4090, RTX 3060 o superior es sobrada. No se requiere A100 ni H100.
- Opciones de despliegue: runtime ONNX (ONNX Runtime para CPU o CUDA), llama.cpp no aplica (no es un modelo de lenguaje generativo), vLLM no aplica, TGI no aplica.
- Latencia y throughput: el autor declara que son idénticos a los de `ml-pumpkin-1222` (mismo grafo); no se proporcionan cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

No se dispone de modelos comparables en la misma categoría (clasificador de elección de palabra y composición para IME multilingüe). El autor menciona `zhiyi-ml-flash-E73M` (Flash 1225) y `ml-pumpkin-1222` como modelos hermanos.

| Modelo | Parámetros efectivos | Contexto | Word choice neutral v5 | Long candidates, tradicional | Long candidates, inglés | Licencia |
|---|---|---|---|---|---|---|
| pumpkin 1222 | ~92 M (según E) | no disponible | 76,86 % | 76,0 % | 72,4 % | Apache 2.0 |
| Flash 1225 (E73M) | ~73 M (según E) | no disponible | no disponible | 88,3 % | 74,7 % | Apache 2.0 |
| pumpkin 1225 (E88M) | ~92 M | 256 tokens | 78,10 % | 89,2 % | 78,4 % | Apache 2.0 |

No se conocen alternativas externas directamente comparables; no disponible.

## Limitaciones y advertencias

- Los datos de benchmarks son un conjunto de desarrollo propio, con solapamiento del 19-40 % con el texto de entrenamiento; no deben interpretarse como precisión sobre texto no visto.
- Los conjuntos neutral v2-v4 se mantienen o empeoran ligeramente respecto a 1222 (v4 baja de 92,08 % a 91,87 %).
- Composición y siguientes palabras están algo por debajo de 1222: hasta 0,9 puntos en oraciones completas en composición (zhuyin sube 0,4) y 0,7 puntos en siguiente palabra en inglés.
- En el set neutral v5 el modelo puntúa 78,10 %, la métrica más baja con diferencia, señal de dificultad en dominios neutrales.
- El modelo no es un modelo de lenguaje generativo general; está diseñado exclusivamente para tareas de IME y clasificación de texto. No sirve para generación libre, código o razonamiento.
- Licencia Apache 2.0 permite uso comercial con atribución y avisos correspondientes; no se han identificado restricciones adicionales en la información disponible.
- No se publican datos sobre sesgos, tasa de alucinación (no aplica del mismo modo en clasificación), ni evaluaciones independientes sobre texto real de producción.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-E88M
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Organización en Hugging Face: https://huggingface.co/zhiyi-ime
- Modelo hermano Flash 1225: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
