# Shokou1/looped-qwen4-35b

## Resumen

Looped Qwen4-35B-A3B 2x-q4 es una distribución cuantizada en GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente Shokou1, que incorpora un parche de runtime para llama.cpp capaz de ejecutar dos veces el bloque de capas 20-23 (indexación desde cero). El resultado es un transformer con pesos compartidos entre pasadas: el grafo ejecuta 44 pasos de capa pero solo almacena los 40 conjuntos de pesos originales, manteniendo cachés de atención QSA y estados recurrentes Gated DeltaNet independientes para cada pasada.

El modelo base es un MoE con 55.518.065.792 parámetros totales (aproximadamente 35B activos, de ahí el sufijo A3B) y capacidades multimodales de entrada imagen-texto. Esta edición se distribuye en cuantización Q4_K_M con un tamaño de repositorio de 37,3 GB, pensada para inferencia local en GPUs de 24 GB de VRAM. La propuesta del autor es explorar la eficiencia de tokens mediante profundidad recurrente: en una prueba de reparación de código, la variante 3x generó un 3,7% menos de tokens de salida (8.557 frente a 8.888) con los mismos 6/6 tests superados.

Es relevante ahora porque documenta de forma transparente un compromiso poco habitual: el bucle mejora la eficiencia de tokens en algunas tareas pero degrada la precisión en otras. En GPQA Diamond con el modo de razonamiento desactivado, la variante 2x-q4 de intensidad completa respondió correctamente 65/198 frente a 81/198 del modelo de una sola pasada, una diferencia estadísticamente significativa (McNemar bilateral, p = 0,040 sin corregir). El paquete incluye pesos, parche de runtime, scripts de arranque y trazas de evaluación verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (QSA + Gated DeltaNet) con profundidad recurrente sobre capas 20-23; 44 pasos de capa en grafo, 40 capas de parámetros |
| Parametros totales | 55.518.065.792 |
| Parametros activos | aproximadamente 35B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `--context 2048`) |
| Tipos de cuantizacion | Q4_K_M (esta edición); variantes publicadas 2x-q3, 3x-q3, 3x-q4 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con cabecera MTP auxiliar y proyector de visión separado en BF16 |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un parche de runtime sobre los pesos congelados de Qwen4-35B-A3B. La innovación consiste en reejecutar el bloque de cuatro capas en los índices 20-23 (desde cero) dos veces en total, compartiendo los pesos originales entre ambas pasadas. Cada pasada mantiene su propia caché de clave/valor e índice QSA y su propio estado recurrente y de convolución Gated DeltaNet, de modo que el estado no se contamina entre iteraciones. El grafo resultante ejecuta 44 pasos de capa mientras el almacenamiento de parámetros permanece en 40 capas, lo que constituye una forma de weight sharing con profundidad efectiva ampliada.

El autor referencia un informe técnico titulado "Sparse-Loop Hybrid: from a 4B training study to a 2×/3× Qwen4-35B-A3B runtime", lo que sugiere que el diseño se validó primero en un estudio de entrenamiento con un modelo de 4B antes de trasladarse al runtime de 35B. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. El paquete incluye decodificación especulativa mediante cabecera MTP (multi-token prediction), aunque las pruebas de humo iniciales la desactivaron. La ruta multimodal se conserva: el proyector de visión oficial de Qwen4 se carga por separado con `--mmproj`.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con modo de razonamiento extendido (`xhigh`) que permite hasta 16.384 tokens de salida por pregunta en las pruebas del autor.
- Entrada de imágenes y texto: el runtime looped mantiene la ruta visual del modelo base mediante el proyector oficial Qwen4 en BF16.
- Generación de código y reparación de código: validado en un caso de reparación sobre código MSW con 6/6 tests superados.
- Razonamiento científico y de opción múltiple: evaluado en GPQA Diamond con 198 preguntas y formato A-D.
- Decodificación especulativa mediante cabecera MTP incluida en el paquete (desactivada en las pruebas de humo publicadas).
- Inferencia local cuantizada en 24 GB de VRAM con llama.cpp.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes multi-paso en la información disponible.

## Casos de uso

- Reparación de código asistida en local: el modelo puede recibir un fallo de test y un fragmento de código, razonar sobre la corrección y emitir un parche. El caso MSW documentado muestra 6/6 tests superados con 8.557 tokens de salida en la variante 3x, lo que lo hace viable en estaciones de trabajo con una sola GPU de 24 GB.
- Evaluación de investigación sobre profundidad recurrente: sirve como banco de pruebas reproducible para estudiar el compromiso entre eficiencia de tokens y precisión, ya que el paquete incluye trazas de evaluación, hashes de pesos y scripts de verificación.
- Análisis de imágenes técnicas en local: con el proyector de visión cargado, el modelo lee dígitos renderizados, nombra formas y transcribe texto en imágenes; útil para prototipos de inspección visual sin enviar datos a la nube.
- Prototipado multimodal en inglés y chino: adecuado para aplicaciones de documentación técnica bilingüe donde se combinan capturas de pantalla y texto.
- Inferencia en hardware de consumo: al caber en 24 GB de VRAM en Q4_K_M, permite desplegar un MoE de 55B parámetros totales en una RTX 4090 o similar para experimentación y demos internas.
- Comparación de configuraciones de bucle: las variantes 2x y 3x en q3 y q4 permiten medir el efecto de la profundidad recurrente y la cuantización sobre la calidad en tareas concretas antes de fijar una configuración de producción.
- Investigación sobre decodificación especulativa: la cabecera MTP incluida permite experimentar con aceleración de generación en llama.cpp.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| GPQA Diamond (198 preguntas, opciones en orden original, temperatura 0, máx. 3 tokens, sin razonamiento) | 2x-q4 intensidad completa | 65/198 |
| GPQA Diamond (mismo protocolo) | Una sola pasada (control) | 81/198 |
| GPQA Diamond (mismo protocolo) | 2x-q4 intensidad media | 73/198 |
| GPQA Diamond (12 preguntas emparejadas, respuesta directa) | Una sola pasada Q4 | 5/12 |
| GPQA Diamond (12 preguntas emparejadas, respuesta directa) | 2x-q4 intensidad media | 8/12 |
| GPQA Diamond (12 preguntas emparejadas, `xhigh`, máx. 16.384 tokens) | Una sola pasada Q4 | 8/12 |
| GPQA Diamond (12 preguntas emparejadas, `xhigh`, máx. 16.384 tokens) | 2x-q4 intensidad media | 9/12 |
| GPQA Diamond (12 preguntas, 3 con tope de presupuesto reejecutadas a 32.768 tokens) | Una sola pasada Q4 | 11/12 |
| GPQA Diamond (12 preguntas, 3 con tope reejecutadas a 32.768 tokens) | 2x-q4 intensidad media | 10/12 |
| Reparación de código MSW (6 tests) | 3x-q4 | 6/6 tests, 8.557 tokens de salida |
| Reparación de código MSW (6 tests) | Una sola pasada | 6/6 tests, 8.888 tokens de salida |

En el análisis por pares de las 198 preguntas de GPQA, 19 pasaron de incorrectas a correctas y 35 de correctas a incorrectas con el bucle de intensidad completa. El autor señala que la comparación completa con razonamiento `xhigh` sobre las 198 preguntas sigue sin medirse y que la causa de la degradación global no se ha aislado. Las 12 preguntas emparejadas usan protocolos de decodificación distintos entre condiciones, por lo que los resultados no son directamente equiparables.

## Requisitos de hardware

- VRAM estimada: el autor etiqueta el modelo para 24 GB de VRAM en Q4_K_M; el repositorio pesa 37,3 GB, por lo que se recomienda almacenamiento local holgado y, si la GPU se llena, mantener el proyector de visión en CPU con `--mmproj-cpu`.
- GPUs recomendadas: RTX 4090 (24 GB) o RTX 3090 para la configuración objetivo; A100 y H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con la cuantización Q4_K_M; las variantes q3 reducen aún más el requisito.
- Opciones de despliegue: llama.cpp con el parche incluido en el paquete, lanzadores `serve.py 2x-q4` y `serve.py 3x-q4`, y compatibilidad con endpoints. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El bucle incrementa el número de pasos de capa (44 frente a 40), lo que previsiblemente aumenta el coste por token, pero no se publican cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2x-q4 | 55,5B totales, ~35B activos | no disponible | GPQA sin razonamiento 65/198; 6/6 en reparación de código | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (una pasada, Q4_K_M) | 55,5B totales, ~35B activos | no disponible | GPQA sin razonamiento 81/198; 6/6 en reparación de código | Apache 2.0 | GGUF original en ggml-org |
| Looped Qwen4-35B-A3B 3x-q4 | 55,5B totales, ~35B activos | no disponible | 6/6 en reparación de código con 3,7% menos tokens | Apache 2.0 | GGUF en Hugging Face |
| Looped Qwen4-35B-A3B 2x-q3 | 55,5B totales, ~35B activos | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |

La comparación más directa es contra el propio Qwen4-35B-A3B de una sola pasada: el bucle no mejora la precisión en GPQA sin razonamiento y sí reduce ligeramente los tokens de salida en la tarea de código. No se dispone de datos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Degradación de precisión documentada: en GPQA Diamond sin razonamiento, el bucle de intensidad completa baja de 81/198 a 65/198, con 35 preguntas que pasan de correctas a incorrectas frente a 19 en sentido contrario.
- Efecto dependiente del protocolo: los resultados con y sin razonamiento usan muestreo, formato de respuesta y presupuestos de salida distintos, por lo que no son directamente comparables; el autor reconoce que la comparación completa con `xhigh` sobre 198 preguntas sigue pendiente.
- Idiomas limitados: solo inglés y chino; no hay evidencia de calidad en castellano.
- OCR poco fiable: los dígitos de siete segmentos en baja resolución no siempre se leen correctamente; una imagen de prueba devolvió `31` en todas las variantes. Las pruebas visuales validan la ruta de imagen, no la precisión de OCR.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es un modelo generativo de propósito general sin datos de calibración publicados.
- Sesgos: no documentados en la información disponible.
- Dependencia de un parche de runtime: requiere el llama.cpp modificado incluido en el paquete; no funciona con llama.cpp estándar sin aplicar el parche.
- Pesos congelados: al no haber entrenamiento, el bucle no adapta los pesos a la tarea; el comportamiento depende enteramente del modelo base.
- Modelo de investigación: el autor lo etiqueta como `research`, con 1 like y 2.527 descargas en el momento de la consulta, lo que indica validación comunitaria escasa.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del GGUF original de ggml-org de los que depende la descarga.
- Contexto de ejemplo reducido: el script de arranque documentado usa `--context 2048`, lo que puede ser insuficiente para tareas de código o documentos largos si no se ajusta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/looped-qwen4-35b
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Proyector de visión oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
- Referencia arXiv citada en las etiquetas: arxiv:2611.05724 (no verificada en la información disponible)
