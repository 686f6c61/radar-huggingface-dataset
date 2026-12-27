# subdiox/genmai-ios-palette4

## Resumen

Genmai iOS Palette 4 es una compresión experimental del modelo Genmai 90M v2.1.2 publicada por subdiox, empaquetada en Core ML y orientada a la extensión de teclado de iOS 18 o superior para conversión kana-kanji (IME japonés). El modelo hereda del Genmai 90M original de 90 millones de parámetros y combina dos funciones: un generador y un clasificador de candidatos, ambos comprimidos con una paleta compartida de 4 bits por elemento. El repositorio ocupa 0,2 GB e incluye dos variantes de empaquetado (Shared y Pair) con tamaños muy similares: 89,06 MB y 89,05 MB, respectivamente.

El propósito del proyecto es reducir el consumo de memoria y la latencia de un IME japonés basado en red neuronal en dispositivos iOS, donde el presupuesto de memoria de la extensión de teclado es muy ajustado. El autor fija como objetivo un pico de memoria relacionado con el modelo por debajo de 50 MB y un tiempo medio inferior a 30 ms hasta la decisión del primer candidato, incluyendo la búsqueda en el diccionario estático. La ficha es relevante ahora porque muestra una técnica de cuantización muy agresiva (4,28 bits por elemento) con paletas y correcciones de valores atípicos, aplicada a un modelo pequeño de conversión de japonés.

La información disponible no indica que el modelo haya sido validado en iPhone. El autor indica explícitamente que la compilación en el dispositivo, el despliegue en Neural Engine, la precisión, el pico de memoria y la velocidad no están verificados. Los únicos datos de rendimiento son evaluaciones aproximadas en PC con CUDA y FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Genmai 90M; empaquetado Core ML con funciones separadas para generación y clasificación) |
| Parametros totales | 90 millones (nombre heredado del modelo base; 166.405.632 elementos de paleta tras deduplicación) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Generación: hasta 1024 tokens por fila; clasificación: hasta 64 tokens de longitud y 32 candidatos; sin caché KV persistente |
| Tipos de cuantizacion | 4 bits para 96 matrices de proyección y embeddings de caracteres del clasificador; 6 bits para embeddings compartidos entrada/salida y posicionales de generación; paletas compartidas normalizadas con escalas de 8 bits cada 64 elementos (proyecciones) o 32 elementos (embeddings); 14.072 correcciones de valores atípicos con convoluciones 1×1 |
| Idiomas soportados | Japonés (etiqueta `ja`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Core ML (`.mlpackage` / `.mlmodelc`) con `lex.safetensors`, `Tokens.bin`, `Rank.bin`, `combiner.json` |

## Arquitectura y entrenamiento

El modelo es una compresión del Genmai 90M v2.1.2, un transformer pequeño para conversión de texto japonés, adaptado a Core ML. El empaquetado divide la red en dos tareas: un generador (que produce tokens de kanji a partir de la lectura y el contexto) y un clasificador (que puntúa una lista de candidatos). Cada tarea se expone mediante funciones de Core ML independientes. En la variante Shared, cada modelo se divide en dos funciones de 6 capas para reducir picos de memoria; en la variante Pair se ejecutan las 12 capas de una sola vez, reutilizando el mismo modelo entre llamadas consecutivas.

La cuantización usa paletas compartidas por matriz: 96 matrices de proyección y los embeddings de caracteres del clasificador se codifican con índices de 4 bits, mientras que los embeddings compartidos de entrada/salida y los posicionales del generador usan índices de 6 bits. La paleta normalizada se comparte por toda la matriz, con escalas de 8 bits cada 64 elementos en proyecciones y cada 32 en embeddings. Además, se aplican 14.072 correcciones de valores atípicos mediante convoluciones 1×1. El tamaño final de las dos funciones de Shared es de 4,28 bits por elemento (4,94 bits si se incluyen los ficheros auxiliares de diccionario y combinación). No hubo entrenamiento adicional: la paleta y los multiplicadores se derivaron de los pesos originales. La evaluación se hizo en CUDA con FP16, con épsilon de LayerNorm de 1e-7 para el clasificador y 1e-5 para el generador. El autor reconoce que el proceso de comparación de métodos de compresión consultó los resultados agregados de los benchmarks públicos, por lo que la evaluación no es ciega.

## Capacidades

- Conversión de lecturas kana a kanji (kana-kanji conversion) con puntuación de candidatos.
- Generación condicionada al contexto previo de la frase (por ejemplo, el contexto de escritura del IME).
- Clasificación y ordenación de hasta 32 candidatos por lectura.
- Generación de hasta 8 filas con longitud de hasta 1024 tokens y posiciones hasta 87.
- No incluye búsqueda en diccionario ni exploración de candidatos: el diccionario estático y la enumeración de candidatos los aporta el IME anfitrión.
- No se anuncia soporte de tool calling, razonamiento multi-paso, visión, audio ni otros idiomas distintos del japonés.

## Casos de uso

- Extensión de teclado en iOS: integración del par Gen y Rank en una extensión de teclado de iOS 18 para sugerir conversiones kana-kanji a partir de la lectura actual, combinando la salida del modelo con la búsqueda en el diccionario estático aportado por la aplicación.
- Ordenación de candidatos en IME: uso del clasificador con hasta 32 candidatos y 64 tokens para reordenar las propuestas del diccionario y elegir el primer candidato en función de un contexto previo, reduciendo las correcciones manuales del usuario.
- Generación de kanji en contextos de lectura larga: la variante de generación admite lecturas de más de 20 caracteres (los benchmarks reportan precisión específica para ese subconjunto), útil en frases de más de 20 kana donde los modelos pequeños suelen fallar.
- Aplicaciones de escritura en dispositivos con memoria muy limitada: el empaquetado de 4,28 bits por elemento y el límite de 89 MB totales permiten integrar inferencia local en extensiones de iOS con presupuesto de memoria reducido, sin depender de la nube.
- Evaluación y prototipado de cuantización en Core ML: el repositorio incluye `audit.json` con todas las matrices, paletas y escalas, y un flujo reproducible de comprobación en macOS 15 o posterior con coremltools 9.0 (`check_mac.py`), útil para equipos que quieran validar el método de cuantización con paletas de 4 bits.
- Búsqueda y recuperación con diccionario en el host: el módulo C++ `GenmaiLex.cpp` (C++17) y `lex.safetensors` permiten abrir la tabla léxica y consultar claves UInt64 con salida Float en el dispositivo, con un índice de aproximadamente 0,67 MB.
- Evaluación de rendimiento en extensiones de teclado: `KeyboardBench.swift` permite medir latencia media, p95 y tiempo para lecturas largas, así como muestrear el `phys_footprint` de la extensión cada milisegundo.

## Benchmarks y rendimiento

Resultados aproximados en PC con CUDA y FP16, con el diccionario, búsqueda y fusión de v2.1.2:

| Conjunto | Resultado | Metrica |
|---|---:|---|
| HardBench | 334/400 (83,50%) | `fair_exact` oficial |
| AJIMEE | 189/200 (94,50%) | primer candidato exacto entre los aceptables |
| ime_v1/test | 464/512 (90,63%) | primer candidato exacto entre los aceptables |
| ime_v1/test, lecturas de 20 o más caracteres | 209/239 (87,45%) | subconjunto del anterior |

Estos resultados se obtuvieron sin CUDA Graph y con ajustes de épsilon de LayerNorm por tarea (1e-7 en el clasificador, 1e-5 en el generador), y excluyendo cadenas vacías y puntuaciones no finitas. El autor indica que los resultados reales en Core ML pueden diferir según el orden de cálculo y la configuración de búsqueda del IME. No hay benchmarks en iPhone.

## Requisitos de hardware

- Pico de memoria objetivo relacionado con el modelo: por debajo de 50 MB, en medición del modelo y sus tablas (alcanzando el objetivo si bien no verificado en dispositivo).
- Tamaño de los pesos por función: máximo de 26,66 MB antes de dividir en funciones en la variante Shared; el tamaño total del paquete Shared con ficheros de utilidades es de 101.974.398 bytes, y con los cuatro bin y `combiner.json`, 102.823.965 bytes.
- Destino: iPhone con iOS 18 o posterior y Neural Engine, ejecutable como extensión de teclado en Core ML.
- No hay cifras publicadas de VRAM ni de uso en GPU de consumo: el modelo está pensado para Core ML (CPU y Neural Engine).
- Opciones de despliegue: Core ML en Xcode como `.mlpackage`/`.mlmodelc`; el empaquetado Pair permite reutilizar el modelo entre llamadas seguidas; el integrador debe llamar a `trim()` al recibir avisos de memoria o cerrar la extensión.
- Latencia: objetivo de 30 ms de media hasta el primer candidato incluyendo la búsqueda en el diccionario, no verificado en dispositivo. No hay publicados datos de throughput.
- Se recomienda en iOS primero Shared sobre Pair, por lo que el autor indica de ahorro de memoria.
- En macOS 15 o posterior con coremltools 9.0 se puede comprobar la conversión con `python3 Tools/check_mac.py --layout Shared` o `--layout Pair`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Genmai iOS Palette 4 | 90 M (paleta de 4,28 bits/elemento) | hasta 1024 tokens de generación; clasificación de hasta 32 candidatos | CC-BY-SA-4.0 | Hugging Face, Core ML |
| Genmai 90M v2.1.2 | 90 M | no disponible | no disponible | Hugging Face |
| Otros modelos de kana-kanji en Core ML | no disponible | no disponible | no disponible | no disponible |

Los dos modelos Genmai son la única comparativa directa documentada: Palette 4 es una compresión del Genmai 90M v2.1.2 sin entrenamiento adicional, y el autor indica que la compresión reproduce casi exactamente los resultados del original en HardBench, AJIMEE e ime_v1/test según la evaluación FP16 en PC. No se han identificado otros modelos equivalentes de conversión kana-kanji para iOS en la información proporcionada.

## Limitaciones y advertencias

- La compilación en iPhone, el despliegue en Neural Engine, la precisión, el pico de memoria y la velocidad no se han verificado. Los datos de rendimiento son de PC con CUDA y FP16, no de Core ML.
- No todas las operaciones se ejecutan necesariamente en Neural Engine: el autor señala `gather`, `scatter`, atención de longitud variable y la recarga al dividir como puntos a medir.
- La evaluación no es ciega: durante la comparación de métodos de compresión se consultaron los resultados agregados de los benchmarks públicos. El autor reconoce este sesgo.
- El repositorio no incluye la búsqueda en diccionario ni la enumeración de candidatos; sin un diccionario estático y una implementación de búsqueda del anfitrión, el modelo no puede funcionar como IME completo.
- Licencia CC-BY-SA-4.0: exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede afectar la distribución comercial de la aplicación que la integre.
- El nombre "90M" proviene de un modelo con pesos compartidos; los pesos efectivos son 166.405.632 elementos de paleta y no reflejan un transformer de 90 M convencional.
- Las punciones multilingües, capacidades generativas generales, tool calling y razonamiento multi-paso no forman parte de las capacidades declaradas; es un modelo de conversión kana-kanji específico del japonés.
- Las limitaciones de contexto son estrictas en el clasificador: 32 candidatos y 64 tokens. En generación, la longitud es de hasta 1024 tokens, con 8 filas y 87 posiciones, y no hay caché KV persistente.
- El empaquetado Core ML incluye la advertencia de que las sucesivas Divisiones de funciones pueden hacer que el sistema operativo cargue todos los pesos, por lo que el tamaño máximo de cada función (26,66 MB) no debe usarse como límite de memoria.
- El repositorio está marcado como experimental y no está incluido en las actualizaciones automáticas del IME Genmai para macOS.

## Enlaces

- Hugging Face: https://huggingface.co/subdiox/genmai-ios-palette4
- Modelo base: https://huggingface.co/subdiox/genmai-90M
- Modelo base v2.1.2: https://huggingface.co/subdiox/genmai-90M/tree/v2.1.2
- Auditoría de datos del modelo base: https://huggingface.co/subdiox/genmai-90M/blob/v2.1.2/audit.json
- Especificación de portabilidad a Core ML: https://huggingface.co/subdiox/genmai-90M/blob/v2.1.2/COREML.md
- Implementación de referencia: https://huggingface.co/subdiox/genmai-90M/blob/v2.1.2/convert.py
- Documentación de Core ML para modelos con múltiples funciones: https://apple.github.io/coremltools/docs-guides/source/multifunction-models.html
- Analizar el rendimiento de un modelo de Core ML en Xcode: https://developer.apple.com/documentation/coreml/analyzing-a-core-ml-model-s-performance-in-xcode
- Variante Shared: https://huggingface.co/subdiox/genmai-ios-palette4/tree/main/Shared
- Variante Pair: https://huggingface.co/subdiox/genmai-ios-palette4/tree/main/Pair
- Auditoría de Shared: Shared/audit.json
- Auditoría de Pair: Pair/audit.json
