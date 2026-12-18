# okayuji/Qwen4-35B-A3B-coreai-4bit

## Resumen

Qwen4-35B-A3B-coreai-4bit es una exportación cuantizada a 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario okayuji para su ejecución local en Apple Silicon mediante Core AI, el stack de inferencia en dispositivo de Apple. El paquete incluye un runner escrito en Swift (producto TRQwen) y un grafo con formato propietario `tr-qwen4-1`, orientado a una tarea muy concreta: convertir un borrador de dictado en japonés en una única edición propuesta que el usuario puede aceptar o rechazar.

El modelo base es un transformer de 35 000 millones de parámetros totales con arquitectura Mixture-of-Experts y aproximadamente 3 000 millones de parámetros activos por token (de ahí el sufijo A3B). La exportación emplea cuantización de 4 bits sin signo para las proyecciones de expertos, con grupos de 32 valores para escala y offset derivados de Q4_K, y mantiene otras proyecciones en Q8_0 y BF16. El repositorio ocupa 34,9 GB y está pensado para Macs con memoria unificada muy grande: el autor lo probó en un M4 Max con 128 GiB.

Su relevancia radica en que demuestra una ruta de despliegue alternativa a llama.cpp para modelos MoE grandes en macOS, con inferencia nativa vía Core AI y Metal, y con métricas comparativas publicadas frente a la receta de Apple y frente a llama.cpp Q4_K_M. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas), grafo Core AI formato `tr-qwen4-1` |
| Parametros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (MoE, según el sufijo A3B) |
| Longitud de contexto | 12 288 tokens (contrato del grafo; chunks de hasta 512 tokens) |
| Tipos de cuantizacion | 4-bit sin signo para proyecciones de expertos (grupos de 32, derivado de Q4_K); Q8_0 y BF16 en otras proyecciones; tabla de embeddings en IQ4_NL mapeada en memoria |
| Idiomas soportados | Japonés (etiqueta `ja` en el repo); el modelo base Qwen4 probablemente multilingüe, pero no se declara en esta exportación |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafo Core AI propio (`tr-qwen4-1`) con tabla de embeddings externa; no es safetensors ni GGUF estándar |
| Tamaño del repositorio | 34,9 GB |
| Entrada/salida del grafo | `input_ids` Int32 [1, S], `position_ids` Int32 [1, T], `ple_rows` Float16 [1, S, 2048]; salida Float16 [1, 1, 248320] |
| Stop IDs | 24804 (según el contrato de runtime) |
| Hardware probado | Apple M4 Max, 128 GiB de memoria unificada, macOS 27.0, Xcode 27.0 |

## Arquitectura y entrenamiento

La exportación parte del checkpoint original Qwen/Qwen4-35B-A3B (commit `c93e56b8`) y lo convierte con el código de modelos de Apple (`apple/coreai-models`, directorio `models/qwen4`) junto con las rutinas de cuantización de ggml (`llama.cpp`, `ggml-quants.c`). El grafo resultante tiene 40 capas y almacena las proyecciones de expertos con códigos de 4 bits sin signo y grupos de 32 valores para escala y offset, esquema derivado de Q4_K. Otras proyecciones usan Q8_0 y BF16. La última capa evalúa el bloque feed-forward y la proyección de salida únicamente en la posición final, un ahorro de cómputo típico en decodificación autoregresiva.

Una particularidad técnica importante es que la tabla de embeddings se almacena de forma externa en formato IQ4_NL y se mapea en memoria, cargando solo las filas seleccionadas para cada petición. Además, el grafo mantiene tres estados recurrentes o de convolución entre borradores, lo que permite restaurar prefijos y rangos KV válidos en ediciones sucesivas. El lector incluido calcula 16 índices de fila a partir de los dos últimos token IDs y el token nuevo. El autor no publica detalles sobre el dataset de entrenamiento ni sobre si el modelo base recibió RLHF o DPO; esa información corresponde al modelo original de Qwen y no está disponible en esta ficha.

## Capacidades

- Generación de texto en japonés, orientada específicamente a edición de borradores de dictado.
- Conversión de una transcripción oral con vacilaciones y autocorrecciones en una única edición propuesta y limpia.
- Capacidad de declinar una sugerencia: el runner puede devolver "sin edición" cuando la petición no es una edición válida.
- Razonamiento desactivado en las mediciones publicadas (modo "reasoning off"), con decodificación greedy.
- Soporte de contexto largo de hasta 12 288 tokens, con reutilización de prefijos y estados recurrentes entre peticiones.
- Ejecución completamente en dispositivo (on-device) en Apple Silicon mediante Core AI y Metal.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en esta exportación.

## Casos de uso

- Edición de dictado en japonés en macOS: el runner TRQwen recibe una transcripción con vacilaciones ("えっと、更新のボタンは右上、いや左上にして...") y devuelve una única edición limpia ("更新のボタンは左上にして。大きさは変えないで。"). El autor mantiene visible el original para que la persona decida.
- Asistentes de escritura locales con privacidad: al ejecutarse íntegramente en dispositivo, el texto del usuario no sale del Mac, lo que encaja en flujos de trabajo con datos sensibles o entornos sin conexión.
- Corrección de instrucciones dictadas en herramientas de accesibilidad: personas que dictan comandos sobre interfaces (mover botones, cambiar tamaños) pueden obtener una propuesta de edición estructurada antes de aplicarla.
- Evaluación de stacks de inferencia en Apple Silicon: el repositorio sirve como referencia reproducible para comparar Core AI frente a llama.cpp en modelos MoE grandes, con métricas de latencia, memoria y calidad publicadas.
- Integración en editores de texto nativos de macOS mediante Swift Package Manager: el paquete Swift expone el producto TRQwen y puede enlazarse en aplicaciones que necesiten una capa de reescritura local.
- Reutilización de prefijos en ediciones repetidas: con un prefijo compartido de 168 tokens (instrucciones y dos ejemplos), el editor logra medianas de 0,692 s y p95 de 0,738 s en peticiones cortas, adecuado para edición interactiva.
- Procesamiento por lotes de borradores: el contrato de runtime admite batch uno con chunks de hasta 512 tokens, lo que permite procesar transcripciones largas por segmentos manteniendo el rango KV válido.

## Benchmarks y rendimiento

El autor publica mediciones comparativas en un M4 Max con 128 GiB, macOS 27.0 y Xcode 27.0, con batch uno, decodificación greedy, razonamiento desactivado y tope de 384 tokens (incluido el token de parada). Los tiempos excluyen tokenización y decodificación de texto; cada longitud tuvo un calentamiento y 20 repeticiones, con p95 como la observación 19 ordenada.

| Metrica | Receta Apple con PR 628 | Esta exportacion | llama.cpp Q4_K_M |
|---|---:|---:|---:|
| Primera preparacion (s) | 182,572 | 109,737 | 5,310 |
| 125 tokens de entrada, mediana / p95 (s) | 1,032 / 1,058 | 0,956 / 1,005 | 0,335 / 0,341 |
| 2 052 tokens de entrada, mediana / p95 (s) | 5,199 / 5,551 | 4,008 / 4,045 | 2,134 / 2,182 |
| Memoria residente pico (GB) | 68,57 | 47,48 | 21,98 |
| Huella de memoria pico (GB) | 7,39 | 11,53 | 0,59 |
| Posicion final retenida en 14 colocaciones | 9/14 | 14/14 | 14/14 |
| Ediciones que pasan las mismas comprobaciones con las instrucciones originales | 46/48 | 45/48 | 45/48 |

Reutilizando los primeros 94 de los mismos 125 tokens, la mediana baja a 0,478 s y el p95 a 0,499 s para esta exportación (las otras columnas no se probaron con esa política). Con el editor japonés incluido (instrucciones distintas, dos ejemplos y prefijo compartido de 168 tokens), la verificación inicial, carga y preparación del prefijo tardaron 18,64 s en una ejecución con caché; en ese proceso, el borrador corto tuvo mediana de 0,692 s y p95 de 0,738 s, y 48 borradores distintos dieron mediana de 0,896 s y p95 de 1,144 s.

En calidad, un evaluador de IA comprobó ejemplos sintéticos frente a expectativas por caso: el editor pasó los 48 ejemplos de desarrollo y devolvió los mismos resultados en orden inverso. De 36 ejemplos adicionales, una edición cambió el alcance de un permiso y una comprobación posterior la retuvo. En 24 desafíos extra, 22 pasaron, una propuesta se retuvo y otra mantuvo una instrucción antigua y una nueva. El autor advierte que estas evaluaciones no estiman la precisión sobre dictado real.

## Requisitos de hardware

- Memoria: los archivos del modelo ocupan 34,86 GB; el autor probó con 128 GiB de memoria unificada en un M4 Max y señala que la memoria mínima utilizable es desconocida. La memoria residente pico medida fue de 47,48 GB y la huella pico de 11,53 GB (métricas distintas que no se suman).
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada amplia; el único hardware validado públicamente es el M4 Max de 128 GiB. No hay datos para M1, M2, M3 ni configuraciones de 64 GiB o menos.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090, etc.) porque el formato es un grafo Core AI para Apple Silicon, no un GGUF portable.
- Despliegue: Core AI con el runner Swift incluido (producto TRQwen, compilado con Swift Package Manager y `--force-resolved-versions`). Requiere Xcode con el SDK de macOS 27 y el toolchain de Metal. No se usa vLLM, TGI, Ollama ni llama.cpp para ejecutar esta exportación; llama.cpp Q4_K_M aparece solo como comparación independiente.
- Latencia: primera preparación de 109,737 s; 0,956 s de mediana para 125 tokens de entrada y 4,008 s para 2 052 tokens; reutilizando prefijo, 0,478 s de mediana. El ejemplo de la guía rápida tardó 46,79 s de lanzamiento a salida con el modelo preparado, incluyendo verificación completa de archivos; reutilizar el mismo proceso es mucho más rápido.
- Almacenamiento: 34,86 GB de archivos más espacio de compilación, archivos temporales y una copia preparada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-coreai-4bit (esta exportacion) | 35B totales, ~3B activos | 12 288 tokens | Grafo Core AI `tr-qwen4-1`, runner Swift | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, ~3B activos | No disponible en esta ficha | Pesos originales (safetensors presumiblemente) | No disponible en esta ficha | Hugging Face (commit `c93e56b8`) |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | No disponible en esta ficha | GGUF, ejecutable con llama.cpp | No disponible en esta ficha | Hugging Face (commit `3491e7cd`) |
| Receta Apple con PR 628 (Core AI) | 35B totales, ~3B activos | No disponible en esta ficha | Grafo Core AI | No disponible en esta ficha | Repositorio apple/coreai-models |

La comparación de rendimiento entre estas variantes aparece en la sección de benchmarks: llama.cpp Q4_K_M es más rápido en preparación y latencia, pero consume menos memoria residente y tiene una huella mucho menor; esta exportación retiene la posición final en 14/14 colocaciones frente a 9/14 de la receta Apple con PR 628.

## Limitaciones y advertencias

- El runner incluido solo soporta edición de texto; no es un chat general ni un modelo de instrucciones genérico.
- El grafo requiere un lector específico para su tabla de embeddings externa: un cargador estándar de modelos de lenguaje de dos entradas no puede ejecutarlo.
- El formato `tr-qwen4-1` no es portable: no funciona en Linux, Windows ni GPUs NVIDIA/AMD.
- La memoria mínima utilizable no está determinada; el único hardware validado es un M4 Max de 128 GiB, lo que deja fuera a la mayoría de Macs.
- Riesgo de alucinación y de ediciones incorrectas: en las evaluaciones sintéticas del autor, una edición cambió el alcance de un permiso y otra mantuvo una instrucción antigua y una nueva; estas cifras no estiman la precisión sobre dictado real.
- El idioma declarado es únicamente japonés; no hay evidencia publicada de calidad en castellano u otros idiomas para esta exportación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 18 de diciembre de 2026: es una publicación muy reciente y sin validación comunitaria.
- Las mediciones de calidad provienen de un único evaluador de IA sobre ejemplos sintéticos, no de benchmarks estándar ni de usuarios reales.
- El proceso de compilación requiere acceso a red para dependencias fijadas de Swift Package Manager y el SDK de macOS 27 con toolchain de Metal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/okayuji/Qwen4-35B-A3B-coreai-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Código de modelos Core AI de Apple: https://github.com/apple/coreai-models/tree/6b4677fb05ff10d5d3c48ed9d4fa807cf37b89be/models/qwen4
- Rutinas de cuantización ggml: https://github.com/ggml-org/llama.cpp/blob/b8d32bd4fb5af838843a6616776b9a44dc3ac0b3/ggml/src/ggml-quants.c
- GGUF de comparación: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/3491e7cd686ae33d406931faf76db98fc6cb9c06
- Mediciones de referencia: https://github.com/oka-yuji/coreai-samples/issues/771#issuecomment-7807688238
- Resultados de conversión: https://github.com/oka-yuji/coreai-samples/issues/771#issuecomment-7814261420
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
