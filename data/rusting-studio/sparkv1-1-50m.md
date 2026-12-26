# rusting-studio/SparkV1.1-50M

## Resumen
SparkV1.1-50M es un modelo de lenguaje conversacional en inglés desarrollado por rusting-studio, con 50,02 M de parámetros "core" y 30,01 M de valores de lookup aprendidos (80,03 M en total según los metadatos del Hub). Emplea una arquitectura propia denominada "mixture-of-recursions", combinada con tablas de memoria n-gram, y fue entrenado íntegramente en una única RTX 3060 sobre 2.024 millones de posiciones de token, seguido de dos fases de post-entrenamiento con 95.957 ejemplos.

El modelo se distribuye en formato GGUF con la arquitectura personalizada `spark11` y se ejecuta mediante RustingStrata, el runtime en Rust del propio autor, por lo que no es compatible con llama.cpp, vLLM u otros motores estándar. Incluye en cada fichero el tokenizador, la plantilla de chat, los umbrales de routing y las tablas n-gram, con cuatro codificaciones disponibles (F32, F8, Q6_K, Q4_K) de entre 64 y 322 MB.

Su relevancia radica en dos aspectos: sirve como demostración reproducible de un pipeline de entrenamiento completo de bajo presupuesto (27,3 horas de cómputo de pasos, 711 PFLOP estimados) y permite el despliegue en hardware muy modesto. No obstante, sus resultados de evaluación sitúan su nivel de forma aproximada al de GPT-2 124M, con solapamiento en el intervalo de confianza, lo que lo posiciona como herramienta de experimentación más que como modelo con capacidad práctica general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con "mixture-of-recursions" (4 bloques compartidos recorridos repetidamente mediante un router con objetivo de repetición del 50%) y memoria n-gram con tablas congeladas en post-entrenamiento |
| Parametros totales | 80.031.424 (50.021.280 core + 30.010.144 valores de lookup) |
| Parametros activos | No disponible: la información indica un objetivo de repetición del 50% en el router, no un número de parámetros activos por token |
| Longitud de contexto | 512 tokens (longitud de secuencia usada en post-entrenamiento; no se indica una ventana mayor) |
| Tipos de cuantizacion | F32 (original), F8 (E4M3FN escalado), Q6_K, Q4_K (bloques K mixtos en 6 y 4 bits con punto flotante) |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (arquitectura personalizada `spark11`), tokenizador y plantilla de chat embebidos |

## Arquitectura y entrenamiento
El modelo se basa en una arquitectura propietaria que el autor denomina "mixture-of-recursions". El núcleo consta de 50.021.280 parámetros, de los cuales 16.535.824 pertenecen a cuatro bloques compartidos que se recorren repetidamente: el router apunta a una repetición en el 50% de las posiciones, de modo que esos bloques procesan dos pasadas en la mitad de la secuencia. A esto se añaden 30.010.144 valores de lookup aprendidos en tablas n-gram que actúan como memoria; dichas tablas se congelaron durante las dos fases de post-entrenamiento.

El entrenamiento se repartió en cuatro etapas ejecutadas en una RTX 3060: preentrenamiento inicial con 1.000.001.536 posiciones de token (244.141 actualizaciones, 349,7 PFLOP estimados), preentrenamiento continuado con 1.024.000.000 posiciones (250.000 actualizaciones, 358,1 PFLOP), post-entrenamiento en primera pasada con 6.757.015 posiciones (4.679 actualizaciones) y post-entrenamiento final con 2.574.999 posiciones (1.319 actualizaciones). En total, 500.139 actualizaciones y unas 27,3 horas de tiempo de pasos. La estimación de 711 PFLOP se calculó con la aproximación de 6 operaciones por peso y posición, sin medir contadores de FLOP del hardware.

Los datos de preentrenamiento inicial incluyeron texto web y prosa sintética generada con DeepSeek; tras superar los mil millones de tokens se cambió a una mezcla de FineWeb-Edu, "lessons", otra prosa y datos de replay. Ese cambio provocó que la pérdida de validación media subiera de 2,931 a 3,060 en 51,2 M de posiciones; al aumentar el replay y reducir la tasa de aprendizaje se recuperó hasta cerrar en 2,849. La primera pasada de post-entrenamiento combinó 74.858 ejemplos de ranking y chat, y la final 21.099 ejemplos de selección de respuesta, lectura, gramática, aritmética y conversaciones cortas. Cada fase usó una época con lote efectivo de 16 y hasta 512 tokens por secuencia.

## Capacidades
- Generación de texto en inglés con formato conversacional y plantilla de chat incluida en el GGUF.
- Modo de respuesta razonada: el prefijo ` /think ` del usuario activa una respuesta desarrollada paso a paso.
- Selección de respuesta entre candidatas, tarea específicamente cubierta en la segunda fase de post-entrenamiento.
- Tareas de lectura y comprensión, gramática y aritmética básica, según la composición del conjunto de refinamiento final.
- Conversaciones cortas de longitud acotada al contexto de 512 tokens.
- Memoria n-gram integrada en el propio fichero de pesos, lo que permite recuperar continuaciones de secuencias frecuentes sin consultar fuentes externas.
- No se documentan soporte de tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso
- Experimentación sobre arquitecturas híbridas de recursión: el código de entrenamiento está publicado y el modelo sirve como caso aislado para medir el efecto de las recursiones y de las tablas n-gram, con datos de pérdida de validación trazables en 75 evaluaciones.
- Despliegue embebido en Rust: mediante RustingStrata y el GGUF de 64 MB (Q4_K) se puede integrar un chat en un binario sin dependencias de Python, útil para aplicaciones de escritorio o herramientas de línea de comandos.
- Evaluación de pipelines de cuantización: al existir cuatro codificaciones con sumas de verificación SHA-256 públicas (y con F32 reproduciendo exactamente los tensores originales), resulta un banco de pruebas para validar conversores GGUF y medir degradación de calidad.
- Docencia sobre escalado y presupuesto de cómputo: el desglose por etapas (posiciones de token, actualizaciones, tiempo de paso, PFLOP y la fórmula de conteo incluida en la model card) permite ilustrar cómo se estima el coste de entrenamiento sin contadores de hardware.
- Generación de respuestas cortas para tareas de lectura y gramática en inglés, como ejemplo de modelo de 50 M entrenado con datos educativos de FineWeb-Edu y ejemplos específicos de comprensión.
- Sustituto local de GPT-2 124M en pruebas unitarias de infraestructura de inferencia: su rendimiento ajustado (17,69) queda dentro del margen de incertidumbre frente a GPT-2 (16,48), por lo que puede ocupar el mismo papel con una huella ocho veces menor.

## Benchmarks y rendimiento
| Concepto | SparkV1.1-50M | GPT-2 124M |
|---|---:|---:|
| Puntos ajustados (3.860 ítems, 13 tareas) | 17,69 | 16,48 |
| Diferencia con el comparador | +1,20 puntos | — |
| Intervalo bootstrap del 95% (emparejado) | −1,98 a +4,31 | — |

Los resultados corresponden al checkpoint original, no a las tres codificaciones reducidas (F8, Q6_K, Q4_K), que solo superaron comprobaciones de generación. El intervalo de confianza incluye el cero, por lo que el propio autor indica que el orden entre ambos modelos es incierto. Las puntuaciones por ítem están publicadas en `items.csv`. No se aportan resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware
- Modelo entrenado y con inferencia validada en GPU en una sola RTX 3060, lo que sitúa su huella de memoria muy por debajo de las 12 GB de esa tarjeta.
- Tamaño de los ficheros: F32 321,8 MB, F8 81,9 MB, Q6_K 81,6 MB y Q4_K 64,0 MB; la memoria necesaria para inferencia es del orden del tamaño del fichero más el estado de atención y las tablas, sin cifras medidas publicadas.
- Cabe en cualquier GPU de consumo actual, y también en integradas o en entornos sin GPU por el tamaño reducido del checkpoint; no se detalla rendimiento en CPU.
- Motor de despliegue: exclusivamente RustingStrata, con soporte explícito de la arquitectura personalizada `spark11` (compilación desde `target/release/rustingstrata` y ejecución con `chat --model <gguf> --gpu --temp 0`). No hay compatibilidad declarada con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo informa de tiempos por paso durante el entrenamiento (13,78 h y 13,31 h por etapa de preentrenamiento) y no de métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la evaluación común | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SparkV1.1-50M | 80,03 M totales (50,02 M core) | 512 tokens en entrenamiento | 17,69 puntos ajustados | Apache-2.0 | GGUF en HF, runtime RustingStrata |
| GPT-2 124M | 124 M | 1.024 tokens | 16,48 puntos ajustados | MIT (pesos publicados por OpenAI) | Amplia, todos los motores estándar |
| spark-v1-10m-a7m | 10 M (7 M activos según el nombre) | No disponible | No disponible | No disponible en la información | Referenciado como SparkV1 en la model card |

La comparación de rendimiento solo está disponible frente a GPT-2 124M y con incertidumbre estadística; no se han publicado comparativas contra otros modelos pequeños o de embeddings.

## Limitaciones y advertencias
- La evaluación no permite afirmar que el modelo supere a GPT-2 124M: el intervalo bootstrap (−1,98 a +4,31) cruza el cero.
- La puntuación global es baja (17,69 puntos ajustados en 13 tareas), coherente con un modelo de 50 M de parámetros core; no es adecuado para tareas abiertas que requieran precisión factual.
- Solo soporta inglés, según los metadatos de idioma del Hub.
- Contexto efectivo de 512 tokens, entrenado con todo el post-entrenamiento y con una pasada de 512 tokens de máximo; no hay evidencia de generalización a ventanas mayores.
- Riesgo de alucinación alto por escala (50 M core) y por la inclusión de prosa sintética generada con DeepSeek en el preentrenamiento inicial.
- Las tablas n-gram quedaron congeladas antes del post-entrenamiento: la memoria de secuencias no se actualizó con los datos de refinamiento y puede reproducir continuaciones de la distribución de preentrenamiento.
- Las tres cuantizaciones reducidas solo pasaron comprobaciones de generación, no la evaluación de 3.860 ítems; no hay garantía de que mantengan los 17,69 puntos.
- La licencia Apache-2.0 permite uso comercial, pero el runtime necesario es un proyecto en Rust del propio autor, lo que introduce una dependencia no estándar para producción.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso, lo que descarta casos de uso de automatización compleja.

## Enlaces
- Hugging Face: https://huggingface.co/rusting-studio/SparkV1.1-50M
- Código de entrenamiento: https://github.com/RustingStudio/SparkTraining/tree/main/models/spark-v1.1-50m
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Puntuaciones por ítem: https://huggingface.co/rusting-studio/SparkV1.1-50M/resolve/main/items.csv
- Sumas de verificación SHA-256: https://huggingface.co/rusting-studio/SparkV1.1-50M/blob/main/SHA256SUMS
- Pesos F32: https://huggingface.co/rusting-studio/SparkV1.1-50M/resolve/main/SparkV1.1-50M-chat-F32.gguf
- Pesos F8: https://huggingface.co/rusting-studio/SparkV1.1-50M/resolve/main/SparkV1.1-50M-chat-F8.gguf
- Pesos Q6_K: https://huggingface.co/rusting-studio/SparkV1.1-50M/resolve/main/SparkV1.1-50M-chat-Q6_K.gguf
- Pesos Q4_K: https://huggingface.co/rusting-studio/SparkV1.1-50M/resolve/main/SparkV1.1-50M-chat-Q4_K.gguf
- Modelo predecesor SparkV1: https://huggingface.co/rusting-studio/SparkV1-10M-A7M
