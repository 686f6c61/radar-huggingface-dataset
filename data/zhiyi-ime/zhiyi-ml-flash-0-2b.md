# zhiyi-ime/zhiyi-ml-flash-0.2B

## Resumen

Zhiyi Flash-E73M (ml-flash-1225) es un modelo multimodal de entrada de texto para métodos de entrada (IME) multilingüe, desarrollado por el proyecto Zhiyi IME. Resuelve tres tareas concretas dentro de un motor de teclado predictivo: elección de palabra (word choice) entre candidatos, composición de texto largo a partir de sílabas tecleadas y predicción de la siguiente palabra o signo de puntuación. Está pensado para ejecutarse localmente en el dispositivo, con un coste computacional reducido.

El modelo se construye sobre un encoder ModernBERT de 8 capas y anchura 384 derivado de `jhu-clsp/mmBERT-small`, al que se añade una tabla de memoria de n-gramas con hashing compartido (2.000.003 filas × 64 valores, almacenada como cuantización de productos, 32 MB) y un decoder de 6 capas para la tarea de composición. El cómputo efectivo es de unos 73 M de parámetros y el total ronda los 201 M contando la tabla. Soporta chino simplificado y tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30, Dayi), inglés, japonés, coreano y vietnamita.

Su relevancia actual radica en que ha mejorado notablemente la selección de candidatos largos en chino tradicional (del 55,7 % al 88,3 %) e inglés (del 69,5 % al 74,7 %) respecto a la versión anterior ml-flash-1222, manteniendo el mismo grafo y coste de cómputo, y se distribuye en un único archivo ONNX con licencia Apache 2.0, lo que facilita su integración en aplicaciones de escritorio y móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (8 capas, ancho 384) + tabla de memoria de n-gramas con hashing + decoder de 6 capas (4 con self-attention, 2 con cross-attention y bloque feed-forward) |
| Parametros totales | 105.132.145 segun metadatos del Hub; el autor indica ~201 M contando la tabla de n-gramas (~73 M efectivos + 128 M en valores de tabla) |
| Parametros activos | ~73 M efectivos (el resto de la tabla de n-gramas solo se consulta, sin apenas cómputo) |
| Longitud de contexto | No disponible (la configuración incluye ajustes de secuencia y longitud de texto tecleado, pero no se especifica el valor) |
| Tipos de cuantizacion | Matrices en F16; tabla de n-gramas en PQ16 (32 MB); distribución ONNX |
| Idiomas soportados | Chino (simplificado y tradicional: pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30, Dayi), inglés, japonés, coreano, vietnamita y yue (cantonés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (182 MB, matrices F16 + tabla PQ16) y ONNX |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, del que conserva el tokenizador (100.000 tokens) y 8 capas ModernBERT de anchura 384. Sobre ese encoder se añade una tabla de memoria de n-gramas compartida y con hashing: 2.000.003 filas de 64 valores almacenadas como cuantización de productos (32 MB), de la que se consultan unas pocas filas por posición con coste de cómputo casi nulo. Para la tarea de composición se incorpora un decoder de 6 capas: 4 con self-attention y 2 ligeras con cross-attention y bloque feed-forward, todo empaquetado en un único archivo ONNX.

En composición, el decoder genera hasta 8 frases por haz (beam 8) carácter a carácter (kana en japonés) y luego el mismo decoder, leído como modelo de lenguaje, reordena las hipótesis para seleccionar la más probable. La versión 1225 mantiene la misma estructura y coste de cómputo que 1222, con mejoras en la selección de candidatos largos en chino tradicional e inglés. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque el autor menciona FineWeb-2, C4, SODA y Tatoeba como fuentes de sus conjuntos de desarrollo.

## Capacidades

- Elección de palabra: puntúa cada candidato para chino simplificado (pinyin con o sin tonos), inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japonés, coreano y vietnamita.
- Composición de texto largo: el decoder escribe una frase token a token, un carácter por sílaba tecleada (en japonés, un kana), en chino simplificado, tradicional y japonés.
- Reordenación de hipótesis: genera 8 candidatos con beam 8 y los reordena usando el propio decoder como modelo de lenguaje.
- Predicción de la siguiente palabra: en los seis idiomas, tanto al completar una palabra como en mitad del texto (lee el texto posterior al cursor) y también caracteres sueltos cuando se solicitan.
- Predicción de signos de puntuación: marcas como `，`, `。`, `！`, `.`, `,` y el resto de marcas de cada idioma pueden predecirse como unidad siguiente.
- Clasificación de texto (`pipeline_tag: text-classification`) y compatibilidad con ONNX.
- Inferencia local en el dispositivo con un único archivo ONNX.

## Casos de uso

- Teclados predictivos en aplicaciones de escritorio y móviles: el modelo puntúa candidatos y compone frases sin salir del dispositivo, lo que permite teclear pinyin, Zhuyin, Jyutping o Cangjie con sugerencias contextuales reales.
- Entrada de chino tradicional en editores de código y herramientas ofimáticas: la mejora en candidatos largos (del 55,7 % al 88,3 %) reduce la corrección manual al escribir términos compuestos de 6 a 19 caracteres.
- Asistentes de escritura en inglés y japonés: el decoder completa palabras de 10 o más letras a partir de las primeras letras tecleadas, útil en editores con barra de predicción.
- Aplicaciones de mensajería con autocompletado de puntuación: la predicción de signos (`，`, `。`, `！`, `.`) como unidad siguiente permite insertar puntuación de forma automática tras cada cláusula.
- Sistemas de entrada multilingües para entornos de bajo recurso: al ser un modelo de ~73 M efectivos en ONNX, se puede integrar en dispositivos sin GPU dedicada, por ejemplo en teclados de Android o en aplicaciones web con ONNX Runtime.
- Generación asistida para redacción en chino y japonés: la composición con beam 8 y reordenación sirve de apoyo a usuarios con dislexia o discapacidades motoras que escriben sílaba a sílaba.
- Investigación sobre modelos ligeros con memoria de n-gramas: la arquitectura (ModernBERT + tabla hasheada PQ16 + decoder) es un caso de estudio reproducible en modelos de 200 M parámetros con licencia Apache 2.0.

## Benchmarks y rendimiento

Datos publicados por el autor en su propio conjunto de desarrollo (no es un benchmark independiente; el autor indica que aproximadamente el 20 % de las filas de chino tradicional y el 40 % de chino simplificado aparecen textualmente en sus datos de entrenamiento). Comparativa entre ml-flash-1222 y ml-flash-1225 en PyTorch fp32 con la tabla como PQ16:

| Metrica | ml-flash-1222 | ml-flash-1225 |
|---|---|---|
| Word choice, neutral v2 | 93,99 % | 93,92 % |
| Word choice, neutral v3 | 94,03 % | 93,74 % |
| Word choice, neutral v4 | 91,78 % | 91,45 % |
| Word choice, neutral v5 | 75,04 % | 75,29 % |
| Candidatos largos, chino simplificado | 78,8 % | 78,4 % |
| Candidatos largos, chino tradicional | 55,7 % | 88,3 % |
| Candidatos largos, inglés | 69,5 % | 74,7 % |
| Composición reordenada, web neutral | 56,0 % | 55,6 % |
| Composición reordenada, chat | 44,8 % | 43,6 % |
| Composición reordenada, pinyin tradicional | 53,5 % | 53,0 % |
| Composición reordenada, Zhuyin | 78,4 % | 78,0 % |
| Composición reordenada, Jyutping | 49,2 % | 49,1 % |
| Composición reordenada, kana japonés | 76,7 % | 75,7 % |
| Siguiente palabra, chino (primera / top 5) | 14,0 % / 26,4 % | 14,0 % / 25,7 % |
| Siguiente unidad, caracteres sueltos incluidos | 19,5 % / 35,3 % | 19,4 % / 35,1 % |
| Siguiente palabra, inglés | 22,6 % / 42,0 % | 22,1 % / 41,4 % |
| Siguiente palabra, japonés | 14,4 % / 26,7 % | 14,5 % / 26,7 % |
| Puntuación, chino simplificado (primera / top 5) | 49,8 % / 83,3 % | 49,8 % / 81,5 % |

En los conjuntos completos de word choice, el autor señala que 3 de 23 métricas suben y 18 bajan, la mayoría menos de 1 punto; la mayor caída es de 2,6 puntos en texto web en chino simplificado con entrada larga.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo ONNX cabe en unos pocos cientos de MB en memoria; los pesos en safetensors ocupan 182 MB (matrices F16 + tabla PQ16 de 32 MB). Con contexto largo, el consumo de activaciones es reducido dado el tamaño efectivo de 73 M.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para mayor rendimiento, cualquier GPU con soporte ONNX Runtime (por ejemplo RTX 3060 o superior) es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, e incluso en dispositivos móviles o navegadores mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato del archivo ONNX) y librerías que carguen safetensors. La información disponible no confirma soporte nativo en vLLM, llama.cpp o Ollama.
- Latencia y throughput: no disponibles. El autor indica que el cómputo por fila y la velocidad son los mismos que en ml-flash-1222 (mismo grafo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M (ml-flash-1225) | ~201 M totales (~73 M efectivos) | No disponible | Word choice 93,9 % (neutral v2); candidatos largos 88,3 % (zh tradicional) | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| Zhiyi ml-flash-1222 | Misma arquitectura | No disponible | Word choice 94,0 % (neutral v2); candidatos largos 55,7 % (zh tradicional) | Apache 2.0 | Historial del mismo repositorio |
| jhu-clsp/mmBERT-small | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

No se han encontrado otros modelos de método de entrada multilingüe comparables en la información disponible.

## Limitaciones y advertencias

- Los benchmarks publicados son del propio autor sobre un conjunto de desarrollo propio; el modelo puede mostrar sobreajuste, ya que parte de las filas aparecen en los datos de entrenamiento (20 % en chino tradicional, 40 % en simplificado).
- Regresión moderada respecto a 1222 en composición (hasta 1,2 puntos), siguiente palabra (hasta 0,7 puntos) y neutral v2-v4 (0,1-0,3 puntos). Si solo se escriben palabras y frases cortas, 1222 puede ser igual o ligeramente mejor.
- Requiere integración con el motor Zhiyi IME: los candidatos que recibe el modelo provienen de dicho motor, y no se garantiza su funcionamiento en otros entornos sin adaptación.
- No se especifica la longitud de contexto máxima; conviene validar en producción con entradas largas.
- Riesgo de alucinación en la generación de frases (composición): el decoder puede producir texto plausible pero incorrecto semánticamente.
- Solo cubre las tareas de IME descritas; no es un modelo de propósito general, ni de generación libre, ni de visión o audio.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base (`jhu-clsp/mmBERT-small`) para confirmar compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-0.2B
- Repositorio del proyecto: https://github.com/dd1000001000/zhiyi_ime
- Organización Zhiyi en Hugging Face: https://huggingface.co/zhiyi-ime
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
