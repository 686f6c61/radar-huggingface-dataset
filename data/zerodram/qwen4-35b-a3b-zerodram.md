# zerodram/Qwen4-35B-A3B-ZeroDRAM

## Resumen

Qwen4-35B-A3B-ZeroDRAM es una reformulación del modelo Qwen/Qwen4-35B-A3B de Alibaba, adaptada por zerodram para su propio motor de inferencia ZeroDRAM. El archivo resultante ocupa 17,8 GB frente a los 114 GB de los pesos originales, y permite ejecutar un modelo MoE de 35.000 millones de parámetros con 3.000 millones activos en equipos sin GPU con límites de memoria tan bajos como 1-4 GB, recurriendo a offload de expertos desde SSD.

La arquitectura subyacente es MoE con 40 capas y 256 expertos por capa, de los que se activan 8 por token, combinada con capas de memoria de tamaño fijo (el autor indica que tres de cada cuatro capas usan memoria de tamaño fijo en lugar de atención estándar), lo que hace que los textos largos penalicen poco la velocidad. El modelo está orientado a razonamiento y chat, con soporte multilingüe (inglés, chino, italiano, francés, alemán y español) y licencia Apache-2.0.

Su relevancia actual reside en que demuestra una vía alternativa a GGUF/llama.cpp para ejecutar modelos MoE grandes en hardware de consumo: sacrifica divergencia en la distribución de probabilidades (0,213 frente a los pesos originales) y algo de precisión en tareas concretas (112/120 programas correctos frente a 118/120 del GGUF UD-IQ2_XXS) a cambio de un uso de memoria drásticamente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (256 expertos por capa, 8 activos por token, 40 capas); tres de cada cuatro capas con memoria de tamaño fijo en lugar de atención estándar |
| Parametros totales | 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato propio del compresor ZeroDRAM (pesos redondeados y reajustados); no compatible con cuantizaciones GGUF estándar |
| Idiomas soportados | en, zh, it, fr, de, es |
| Licencia | apache-2.0 |
| Formato de pesos | Formato propio `.zdram` (un único archivo de 17,8 GB); solo compatible con ZeroDRAM 3.0 o superior |

## Arquitectura y entrenamiento

El modelo es una reformulación cuantizada del Qwen/Qwen4-35B-A3B original de Alibaba, no un entrenamiento nuevo. El compresor de ZeroDRAM redondea y reajusta los pesos del MoE original para producir un archivo único de 17,8 GB. En cada token se activan 8 de los 256 expertos de cada una de las 40 capas, y solo unas pocas filas de la tabla para las dos o tres últimas palabras permanecen en memoria; el resto de expertos vive en SSD hasta que se necesita. Tres de cada cuatro capas incorporan un mecanismo de memoria de tamaño fijo en lugar de atención, lo que reduce el coste incremental de contextos largos.

Los datos de entrenamiento del modelo base no están detallados en la información disponible (número de tokens, composición del corpus, uso de RLHF/DPO). El autor sí documenta cómo se construyó esta versión: redondeo y reajuste de pesos mediante el compresor de ZeroDRAM, sin datos adicionales de entrenamiento. Las partes de visión y de generación especulativa (predicción de varios tokens) no se incluyen en el archivo principal, sino en archivos auxiliares separados (`qwen4-35b.eyes`, 287 MB, para visión; `qwen4-35b.scout`, 240 MB, predicción del siguiente token; `qwen4-35b.sieve`, 98 MB, filtrado de vocabulario). El autor advierte explícitamente que el archivo no está hecho ni revisado por Alibaba ni por el equipo de Qwen.

## Capacidades

- Generación de texto y chat en modo directo (sin bloques de razonamiento).
- Modo razonamiento opcional activado con `--think` o mediante botón en la interfaz; en ese modo el modelo produce etiquetas think antes de la respuesta.
- Razonamiento y resolución de preguntas tipo examen (MMLU, 489 preguntas: 76,9 % de acierto sin modo razonamiento).
- Generación de código en Python, JavaScript y SQL: en la evaluación del autor, 112 de 120 programas escritos de una sola vez y sin razonamiento explícito resultaron correctos al ejecutarse.
- Cálculo numérico: 38 de 40 cálculos correctos en la misma evaluación.
- Capacidades multilingües en inglés, chino, italiano, francés, alemán y español; el autor advierte que la divergencia frente al original es mayor en textos enciclopédicos y en idiomas distintos del inglés (0,33-0,40).
- Visión por imagen solo si se añade el archivo auxiliar `qwen4-35b.eyes` (287 MB), que el motor descarga automáticamente.
- Interfaz compatible con OpenAI mediante el subcomando `serve qwen4-35b`, lo que permite integrarlo con herramientas que hablen ese protocolo.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Chat local en portátiles sin GPU dedicada: con el motor ZeroDRAM, el modelo funciona en macOS, Windows y Linux con tan solo 1-2 GB de memoria reservada, lo que permite usarlo en equipos de 16 GB o menos sin tarjeta gráfica.
- Procesamiento de documentos largos en máquinas modestas: el diseño con memoria de tamaño fijo en tres de cada cuatro capas evita que los textos largos degraden mucho la velocidad, adecuado para resumen y extracción sobre documentos extensos en un MacBook Air.
- Generación de código en entornos con restricciones de memoria: los 112/120 programas correctos en Python, JavaScript y SQL lo hacen utilizable para autocompletado y generación de scripts en estaciones de trabajo con poca RAM, aunque por debajo del GGUF UD-IQ2_XXS (118/120).
- Asistente multilingüe de atención al usuario: cubre inglés, chino, italiano, francés, alemán y español, con la advertencia de que la divergencia frente al original es mayor fuera del inglés (0,33-0,40).
- Servidor de inferencia local compatible con OpenAI: con `zerodram serve qwen4-35b` se expone una API estilo OpenAI para integrar el modelo en aplicaciones existentes sin reescribir clientes.
- Evaluación y docencia sobre cuantización extrema: útil para investigadores que quieran medir el impacto de compresión agresiva (divergencia 0,213; loss 2,083 frente a 2,063 del original) en tareas de examen y código.
- Razonamiento en modo think para análisis de problemas: el modo `--think` añade cadenas de razonamiento antes de responder, apropiado para preguntas de tipo MMLU cuando no importa la latencia.

## Benchmarks y rendimiento

Divergencia, loss y examen MMLU (489 preguntas, sin modo razonamiento), según el autor:

| Modelo | Tamaño | Divergencia | Loss | MMLU |
|---|---|---|---|---|
| Qwen4-35B-A3B original | 114 GB | 0 | 2,063 | 77,7 % |
| Qwen4-35B-A3B-ZeroDRAM (este archivo) | 17,8 GB | 0,213 | 2,083 | 76,9 % |
| GGUF UD-IQ2_XXS en llama.cpp | 23,9 GB | no disponible | no disponible | no disponible |

Programas y cálculos (120 programas en Python, JavaScript y SQL escritos de una vez y sin modo razonamiento; 40 cálculos):

| Modelo | Programas correctos | Cálculos correctos |
|---|---|---|
| Qwen4-35B-A3B-ZeroDRAM | 112 / 120 | 38 / 40 |
| GGUF UD-IQ2_XXS en llama.cpp | 118 / 120 | 40 / 40 |

Rendimiento en MacBook Air M4 (16 GB, sin ventilador), ZeroDRAM 4.0, mediana de 6-8 respuestas:

| Límite de memoria | Tokens/s | Primer token tras |
|---|---|---|
| Sin límite (10,9 GB usados) | 56 | 0,4 s |
| 8 GB | 42 | 0,9 s |
| 6 GB | 32 | 1,3 s |
| 4 GB | 17 | 1,6-2,1 s |
| 3 GB | 12 | 1,7 s |
| 2 GB | 5,5 | 1,7 s |
| 1 GB | 1,5 | 2,3 s |
| llama.cpp con GGUF UD-IQ2_XXS (12,7 GB) | 22 | no disponible |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; funciona en CPU con offload de expertos desde SSD. El límite de memoria configurable abarca desde 1 GB hasta 10,9 GB en el equipo de referencia (MacBook Air M4, 16 GB).
- GPU recomendadas: no se especifican; el motor ZeroDRAM está orientado a CPU en macOS, Windows y Linux (x86-64 y arm64).
- Cabe en GPU de consumo: no aplica en esta implementación; el motor descrito no usa GPU.
- Almacenamiento: imprescindible un SSD rápido interno en el que resida el archivo de 17,8 GB; el autor indica que el archivo debe estar en un SSD rápido dentro del equipo.
- Opciones de despliegue: exclusivamente ZeroDRAM 3.0 o superior (app de escritorio para macOS y Windows, binarios para Linux x86-64 y arm64, o compilación desde fuente). No es compatible con llama.cpp, Transformers ni otros motores.
- Latencia y throughput: entre 1,5 tokens/s con 1 GB de límite y 56 tokens/s sin límite en MacBook Air M4; primer token entre 0,4 s y 2,3 s según el límite. El límite de memoria afecta solo a la velocidad, nunca al contenido de la respuesta, salvo con `--prefer 1`, que cambia ligeramente las respuestas al preferir expertos ya en memoria.
- Archivos auxiliares: `qwen4-35b.eyes` (287 MB), `qwen4-35b.scout` (240 MB) y `qwen4-35b.sieve` (98 MB), descargados automáticamente por el motor.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Contexto | MMLU | Licencia | Motor |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-ZeroDRAM | 35B totales / 3B activos | 17,8 GB | no disponible | 76,9 % | Apache-2.0 | ZeroDRAM 3.0+ |
| Qwen/Qwen4-35B-A3B original | 35B / 3B | 114 GB | no disponible | 77,7 % | Apache-2.0 | Transformers y compatibles |
| Qwen4-35B-A3B GGUF UD-IQ2_XXS | 35B / 3B | 23,9 GB | no disponible | no disponible | Apache-2.0 | llama.cpp |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30B / 3B | no disponible | no disponible | no disponible | Apache-2.0 | ZeroDRAM |

El autor señala que, si se busca la copia más fiel del original, el Qwen3-30B-A3B-Instruct-2507-ZeroDRAM tiene una divergencia de 0,054 frente al 0,213 de este archivo.

## Limitaciones y advertencias

- No son los pesos originales: los pesos de Qwen/Qwen4-35B-A3B fueron redondeados y reajustados por el compresor de ZeroDRAM; las respuestas difieren del original.
- Compatibilidad restringida: solo funciona con ZeroDRAM 3.0 o superior; no es compatible con llama.cpp, Transformers ni otros programas.
- Divergencia elevada respecto al original (0,213), especialmente en textos enciclopédicos y en idiomas distintos del inglés (0,33-0,40).
- Menor precisión en código que el GGUF UD-IQ2_XXS de llama.cpp (112/120 frente a 118/120), pese a ser este último más grande.
- No está fabricado ni verificado por Alibaba ni por el equipo de Qwen; el autor de la reformulación es tercero (zerodram).
- Riesgo de alucinación: no se aportan datos de evaluación de alucinación; como modelo de 3B activos, el riesgo debe considerarse en producción.
- Dependencia de hardware específico: requiere SSD rápido interno; el rendimiento cae drásticamente con límites de memoria bajos (1,5 tokens/s con 1 GB).
- En el equipo de referencia, las respuestas largas se ralentizan porque ZeroDRAM mantiene el chip por debajo de 60 °C.
- Las partes de visión y predicción multi-token no están en el archivo principal: requieren archivos auxiliares separados que solo el motor ZeroDRAM descarga automáticamente.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: comunidad y validación externa escasas.
- Uso comercial permitido bajo Apache-2.0, con la obligación de conservar la licencia y los avisos de cambios (pesos redondeados y reajustados; partes de imagen y generación especulativa separadas).

## Enlaces

- Hugging Face: https://huggingface.co/zerodram/Qwen4-35B-A3B-ZeroDRAM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de ZeroDRAM: https://github.com/zerodram/zerodram
- Compresor de ZeroDRAM: https://github.com/zerodram/zerodram/tree/main/large
- Documentación de resultados y benchmarks: https://github.com/zerodram/zerodram/blob/main/docs/results.md
- Releases de ZeroDRAM: https://github.com/zerodram/zerodram/releases
- App macOS: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip
- Programa Windows: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip
- Binario Linux x86-64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz
- Binario Linux arm64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
- Qwen3-30B-A3B-Instruct-2507-ZeroDRAM: https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
