# Shokou1/Looped-Qwen4-35B-A3B-2x-q4

## Resumen

Looped Qwen4-35B-A3B · 2x-q4 es una modificación del modelo Qwen4-35B-A3B de Qwen (Alibaba) implementada como parche del runtime de llama.cpp por el autor independiente Shokou1. La innovación consiste en ejecutar dos veces el bloque de cuatro capas intermedias (índices 20-23, numeración desde cero) compartiendo los mismos pesos entre ambas pasadas, de modo que el grafo ejecuta 44 pasos de capa pero solo almacena las 40 capas de parámetros originales. Cada pasada adicional mantiene cachés de atención QSA (clave/valor e indexador) y estados recurrentes y de convolución de Gated DeltaNet independientes.

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, con 55.518.065.792 parámetros totales según los safetensors del repositorio, de los cuales se activa un subconjunto por token (la nomenclatura A3B sugiere aproximadamente 3.000 millones de parámetros activos). El pipeline declarado es image-text-to-text, por lo que conserva la ruta de visión del modelo original mediante el proyector oficial Qwen4.

La relevancia de esta ficha es doble: por un lado documenta una técnica de "recurrent depth" con compartición de pesos aplicada a un MoE grande; por otro, los resultados publicados por el autor son honestos y mixtos. En GPQA Diamond con razonamiento desactivado, la doble pasada a intensidad completa obtiene 65/198 frente a 81/198 de la pasada única, es decir, un descenso de precisión estadísticamente significativo (McNemar bilateral sin corregir, p = 0,040). El beneficio declarado se limita a eficiencia de tokens en una tarea de reparación de código (3,7 % menos tokens de salida en la variante 3x), no a una mejora general de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque recurrente (recurrent depth) sobre capas 20-23, atención QSA y capas Gated DeltaNet; parche de runtime llama.cpp |
| Parametros totales | 55.518.065.792 (según safetensors del repo) |
| Parametros activos | Aproximadamente 3.000 millones (denominación A3B del modelo base; no confirmado numéricamente en la información disponible) |
| Longitud de contexto | No disponible (el ejemplo de arranque usa `--context 2048`, pero no se declara el máximo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (esta variante); existen variantes 2x-q3 y 3x-q3 con Q3; cuantización con imatrix |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar MTP separado; proyector de visión en GGUF BF16 descargable aparte |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero, sino de un parche de inferencia sobre Qwen4-35B-A3B. El modelo base combina atención QSA (con caché de claves/valores e indexador propios) y capas Gated DeltaNet con estado recurrente y de convolución, organizadas en una pila de 40 capas con mezcla de expertos. El parche hace que el bloque de capas 20-23 se ejecute dos veces en total (variante 2x), compartiendo pesos entre pasadas pero manteniendo cachés y estados separados por pasada. El grafo resultante tiene 44 pasos de capa con 40 conjuntos de parámetros.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que corresponden al modelo base Qwen4-35B-A3B y no se detallan aquí. La innovación técnica destacable es la compartición de pesos con estado recurrente independiente por pasada, junto con soporte de decodificación especulativa mediante la cabeza MTP (multi-token prediction) incluida como sidecar. El paquete incluye el parche de llama.cpp, scripts de arranque (`serve.py`) y trazas de prueba; el script de descarga obtiene y verifica el GGUF Q4_K_M original del repositorio ggml-org.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de pensamiento (thinking mode): el autor reporta mejoras con `xhigh` y presupuestos de hasta 16.384 tokens de salida en las pruebas de 12 preguntas.
- Entrada de imagen y texto: conserva la ruta de visión del modelo base mediante el proyector oficial Qwen4 (lectura de números, formas y colores en imágenes renderizadas; transcripción de texto con fuente regular).
- Razonamiento multi-paso y matemáticas (evaluado en GPQA Diamond, no en GSM8K en la información disponible).
- Reparación de código: el autor documenta un caso de reparación con 6/6 tests superados.
- Decodificación especulativa mediante cabeza MTP (sidecar incluido, desactivada en las pruebas iniciales).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación sobre recurrent depth y compartición de pesos: el paquete incluye parche, scripts y trazas, lo que permite reproducir experimentos de doble y triple pasada sobre un MoE de 55.000 millones de parámetros en una sola GPU de 24 GB.
- Inferencia local en GPU de consumo: la cuantización Q4_K_M y la etiqueta 24gb-vram apuntan a despliegue en tarjetas como RTX 3090 o RTX 4090, útil para prototipado sin infraestructura de centro de datos.
- Reparación de código asistida: el caso documentado de 6/6 tests con menos tokens de salida sugiere uso en pipelines de corrección automática donde el coste por token importa.
- Procesamiento de documentos con imagen y texto: gracias a la ruta de visión y al proyector Qwen4, puede transcribir y describir imágenes renderizadas, adecuado para extracción de datos de capturas o diagramas simples.
- Evaluación comparativa de modos de razonamiento: permite medir el efecto de thinking mode y de la doble pasada sobre precisión en benchmarks como GPQA, útil para decidir configuraciones en producción.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite probar aceleración de generación en llama.cpp.
- Asistencia conversacional en inglés y chino: adecuado para prototipos bilingües, con la advertencia de que no cubre castellano.

## Benchmarks y rendimiento

| Benchmark | Configuración | Looped 2x-q4 | Pasada única Q4 |
|---|---|---|---|
| GPQA Diamond (198 preguntas, sin thinking, opciones en orden original, temp. 0) | Intensidad completa | 65/198 | 81/198 |
| GPQA Diamond (198 preguntas, sin thinking) | Intensidad media | 73/198 | No disponible |
| GPQA Diamond (12 preguntas emparejadas, sin thinking) | Intensidad media | 8/12 | 5/12 |
| GPQA Diamond (12 preguntas emparejadas, xhigh, 16.384 tokens) | Intensidad media | 9/12 | 8/12 |
| GPQA Diamond (12 preguntas, límite ampliado a 32.768 en 3 ítems) | Intensidad media | 10/12 | 11/12 |
| Reparación de código MSW (6 tests) | Variante 3x, tokens de salida | 8.557 tokens (6/6 tests) | 8.888 tokens (6/6 tests) |

En GPQA con razonamiento desactivado, el análisis emparejado del autor indica 19 preguntas que pasan de incorrectas a correctas y 35 en sentido inverso, con McNemar bilateral sin corregir p = 0,040 y dirección de empeoramiento. La comparación completa de 198 preguntas con thinking activado queda sin medir según el propio autor. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 37,3 GB e incluye pesos Q4_K_M más sidecar MTP; la etiqueta del autor indica objetivo de 24 GB de VRAM, lo que implica que los pesos del texto caben en una GPU de 24 GB con contexto corto.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para el caso de uso declarado; A100 o H100 para contexto largo o mayor paralelismo.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB según la etiqueta 24gb-vram, con contexto reducido (el ejemplo usa 2.048 tokens).
- El proyector de visión es una descarga separada; `--mmproj-cpu` permite mantenerlo en CPU si la GPU está llena.
- Opciones de despliegue: llama.cpp con el parche incluido y `serve.py` (2x-q4, 3x-q4, 2x-q3, 3x-q3); compatible con endpoints según los tags. No se documenta soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles; la doble pasada añade 4 pasos de capa sobre 40 (44 en total), lo que implica un coste computacional adicional de aproximadamente el 10 % en el grafo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2x-q4 | 55.518 millones totales, ~3.000 millones activos | No disponible | Apache 2.0 | GGUF Q4_K_M | Doble pasada sobre capas 20-23, parche llama.cpp |
| Qwen4-35B-A3B (base) | 55.518 millones totales, ~3.000 millones activos | No disponible | Apache 2.0 | Safetensors, GGUF | Pasada única; referencia de los benchmarks del autor |
| Looped Qwen4-35B-A3B 3x-q4 | 55.518 millones totales, ~3.000 millones activos | No disponible | Apache 2.0 | GGUF Q4_K_M | Triple pasada; 3,7 % menos tokens en reparación de código |

No se dispone de datos de benchmarks de los modelos base ni de alternativas externas en la información proporcionada, por lo que la comparación de rendimiento se limita a las variantes del propio autor.

## Limitaciones y advertencias

- El propio autor reporta un descenso de precisión significativo en GPQA sin thinking (65/198 frente a 81/198, p = 0,040 sin corregir); no debe asumirse una mejora general de calidad.
- El beneficio de eficiencia de tokens está documentado en un único caso de reparación de código con la variante 3x, no con esta 2x.
- La comparación completa de 198 preguntas con thinking activado está sin medir, y los protocolos de decodificación entre condiciones difieren (temperatura, formato de respuesta y presupuesto de salida), lo que limita la comparabilidad.
- Idiomas soportados: solo inglés y chino; no hay evidencia de calidad en castellano.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- La lectura de imágenes es una verificación de ruta, no una validación de OCR: dígitos de siete segmentos en baja resolución se leyeron incorrectamente (un caso devolvió `31` en todas las variantes).
- Requiere el parche de llama.cpp incluido; no funciona con el runtime estándar sin modificaciones, lo que complica el despliegue en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- Modelo de investigación con 1 like y 6.725 descargas en el momento de la ficha; sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- GGUF Q4_K_M original: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Proyector de visión: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia arXiv: arxiv:2611.05724
