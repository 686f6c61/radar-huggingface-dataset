# Shokou1/Qwen4-35B-A3B-Looped-2x-Q4

## Resumen

Looped Qwen4-35B-A3B 2x-q4 es una modificación de inferencia, no un reentrenamiento, del modelo Qwen4-35B-A3B de Alibaba Qwen. El autor, Shokou1, publica un parche de runtime para llama.cpp que ejecuta el bloque de capas 20 a 23 (indexación desde cero) dos veces en total, compartiendo los pesos originales entre pasadas y manteniendo cachés de atención y estados recurrentes independientes por pasada. El grafo resultante ejecuta 44 pasos de capa sobre los 40 conjuntos de pesos originales.

El modelo base es un transformer híbrido con mezcla de expertos (MoE) y atención lineal Gated DeltaNet combinada con atención QSA, con 55.518.065.792 parámetros totales y aproximadamente 3.000 millones activos por token (denominación A3B). El paquete se distribuye en GGUF Q4_K_M, ocupa 37,3 GB en el repositorio y está pensado para inferencia local en GPU de 24 GB de VRAM. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

La relevancia de esta variante es experimental: el autor documenta que el doble paso reduce la generación de tokens en una tarea de reparación de código (8.557 frente a 8.888 tokens, un 3,7% menos) con los mismos 6/6 tests superados, pero también publica una caída de precisión en GPQA Diamond con el modo de razonamiento desactivado (65/198 frente a 81/198 del modelo de una sola pasada). Es, por tanto, una pieza de investigación sobre eficiencia de tokens y profundidad recurrente, no una mejora consolidada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE, atención QSA y Gated DeltaNet (recurrente lineal), con bloque de capas 20-23 ejecutado 2 veces (runtime looped) |
| Parámetros totales | 55.518.065.792 (según safetensors del modelo base) |
| Parámetros activos | aproximadamente 3.000 millones (denominación A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--context 2048`) |
| Tipos de cuantización | Q4_K_M (imatrix); existen variantes 2x-q3 y 3x-q4/3x-q3 en la colección del autor |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con cabecera MTP separada y proyector visual mmproj en BF16 descargable aparte |

## Arquitectura y entrenamiento

El modelo no introduce entrenamiento nuevo: reutiliza los pesos del Qwen4-35B-A3B original, un transformer híbrido que combina atención QSA (con caché de clave/valor e índice propios) y capas recurrentes lineales Gated DeltaNet (con estado recurrente y de convolución). El parche de llama.cpp hace que el bloque de cuatro capas en los índices 20 a 23 se ejecute dos veces; cada pasada adicional mantiene su propia caché de atención y su propio estado recurrente, de modo que la segunda pasada no reutiliza el estado de la primera. El grafo ejecuta 44 pasos de capa mientras se almacenan los 40 conjuntos de pesos originales, lo que reduce el coste de memoria frente a un modelo de 44 capas reales.

El paquete incluye la cabecera MTP (multi-token prediction) para decodificación especulativa, aunque la prueba de humo documentada la desactiva y usa solo el tronco de texto con pesos congelados. La cuantización es Q4_K_M con imatrix, verificada contra el GGUF original de ggml-org mediante un script de descarga con comprobación de hashes. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, ya que el modelo base no se ha reentrenado en esta publicación.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento de varios pasos con modo de pensamiento (etiquetas think) activable; el autor reporta mejoras en 12 preguntas de GPQA Diamond con razonamiento `xhigh` a 16.384 tokens de salida.
- Entrada de imagen y texto: el runtime conserva la ruta visual del modelo base cargando el proyector oficial `mmproj-Qwen4-35B-A3B-BF16.gguf`; las pruebas del autor leen el número 42, identifican formas y colores y transcriben texto renderizado con fuente regular.
- Reparación y generación de código: la prueba documentada resuelve 6/6 tests en un caso de reparación de código MSW.
- Decodificación especulativa mediante cabecera MTP incluida en el paquete (desactivada en las pruebas publicadas).
- Compatibilidad con endpoints de llama.cpp (`endpoints_compatible`), lo que permite exponerlo como API compatible con OpenAI.
- No se documentan capacidades de audio, tool calling explícito ni soporte de agentes multi-paso más allá de lo que herede el modelo base.

## Casos de uso

- Investigación sobre profundidad recurrente y eficiencia de tokens: comparar el mismo modelo con una, dos y tres pasadas sobre tareas de código y razonamiento para medir el ahorro de tokens de salida, como hace el autor con el caso de reparación de código.
- Reparación de código en local: ejecutar el modelo en una GPU de 24 GB con llama.cpp para corregir funciones que fallan tests, aprovechando el soporte de contexto de código y la cabecera MTP para acelerar la generación.
- Asistente de imagen a texto en escritorio: cargar el proyector visual y responder preguntas sobre capturas, diagramas o documentos renderizados, útil para prototipos de accesibilidad o extracción de información de figuras.
- Despliegue de bajo coste en una sola GPU consumer: el GGUF Q4_K_M de 37,3 GB con pesos compartidos en el bloque repetido permite servir un MoE de 55.000 millones de parámetros en hardware de gama alta de consumo, frente a los requisitos de un modelo denso equivalente.
- Evaluación comparativa de protocolos de razonamiento: usar los scripts y trazas publicados (GPQA con y sin modo de pensamiento, distintos presupuestos de tokens) como base para estudiar cómo afecta el razonamiento largo a la precisión.
- Servicio conversacional bilingüe inglés-chino: exponer el modelo mediante el servidor de llama.cpp incluido para aplicaciones de chat que requieran ambos idiomas con contexto moderado.
- Pruebas de decodificación especulativa: activar la cabecera MTP en producción para medir el impacto en latencia frente a la inferencia sin MTP documentada por el autor.

## Benchmarks y rendimiento

| Prueba | Configuración | Resultado |
|---|---|---|
| GPQA Diamond (198 preguntas, opción fija, sin pensamiento, temperatura 0, máx. 3 tokens) | Una pasada Q4 | 81/198 |
| GPQA Diamond (mismas condiciones) | Doble pasada Q4, intensidad completa | 65/198 (p no corregida = 0,040, McNemar bilateral; 19 pasan de incorrectas a correctas, 35 al revés) |
| GPQA Diamond (mismas condiciones) | Doble pasada Q4, media intensidad | 73/198 |
| GPQA Diamond, 12 preguntas seleccionadas, sin pensamiento | Una pasada Q4 | 5/12 |
| GPQA Diamond, 12 preguntas seleccionadas, sin pensamiento | Doble pasada Q4, media intensidad | 8/12 |
| GPQA Diamond, 12 preguntas, razonamiento `xhigh` a 16.384 tokens | Una pasada Q4 | 8/12 |
| GPQA Diamond, 12 preguntas, razonamiento `xhigh` a 16.384 tokens | Doble pasada Q4, media intensidad | 9/12 |
| GPQA Diamond, 12 preguntas, tras reintentar 3 ítems con límite de 32.768 tokens | Una pasada Q4 | 11/12 |
| GPQA Diamond, 12 preguntas, tras reintentar 3 ítems con límite de 32.768 tokens | Doble pasada Q4, media intensidad | 10/12 |
| Reparación de código MSW (6 tests) | Una pasada Q4 | 6/6 tests, 8.888 tokens generados con razonamiento |
| Reparación de código MSW (6 tests) | Triple pasada Q4 (variante 3x) | 6/6 tests, 8.557 tokens generados con razonamiento (3,7% menos) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de la comparación completa de 198 preguntas con razonamiento `xhigh` en la información disponible. El autor indica explícitamente que esa comparación está pendiente de medir.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 37,3 GB, pero la etiqueta del autor apunta a inferencia en 24 GB de VRAM; el bloque de capas repetido comparte pesos, lo que reduce el coste frente a un modelo de 44 capas reales.
- GPU recomendadas: tarjetas de 24 GB como RTX 3090, RTX 4090 o RTX A5000 para el GGUF Q4_K_M; para mayor contexto o la variante 3x-q4 conviene una A100 40/80 GB o H100. No se especifican requisitos oficiales por modelo.
- Cabe en GPU consumer: sí, según la etiqueta `24gb-vram` del autor, con contexto reducido (el ejemplo de despliegue usa 2.048 tokens).
- Opciones de despliegue: llama.cpp con el parche incluido en el paquete (`serve.py 2x-q4`), servidor compatible con endpoints de OpenAI; no se documentan soportes de vLLM, TGI ni Ollama para esta variante looped.
- El proyector visual puede mantenerse en CPU con `--mmproj-cpu` cuando la GPU está llena.
- Latencia y throughput: no disponible; el autor solo reporta diferencias de tokens generados, no tiempos por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2x-q4 (este) | 55.518.065.792 totales, ~3.000 M activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Bloque 20-23 ejecutado 2 veces; 44 pasos de capa sobre 40 conjuntos de pesos |
| Qwen4-35B-A3B (base, una pasada) | 55.518.065.792 totales, ~3.000 M activos | no disponible | Apache 2.0 | safetensors, GGUF | Referencia de precisión: 81/198 en GPQA sin pensamiento frente a 65/198 del looped |
| Looped Qwen4-35B-A3B 3x-q4 | mismos pesos base | no disponible | Apache 2.0 | GGUF Q4_K_M | Tres pasadas del bloque; 3,7% menos tokens en reparación de código |
| Looped Qwen4-35B-A3B 2x-q3 / 3x-q3 | mismos pesos base | no disponible | Apache 2.0 | GGUF Q3 | Variantes de menor precisión de la misma colección |

No se dispone de datos de benchmarks ni de especificaciones de contexto de modelos externos comparables en la información proporcionada, por lo que la comparación se limita a las variantes del propio autor y al modelo base.

## Limitaciones y advertencias

- La doble pasada degrada la precisión en GPQA Diamond sin modo de pensamiento: 65/198 frente a 81/198 del modelo de una pasada, con diferencia estadísticamente significativa (p no corregida = 0,040). No debe asumirse una mejora general.
- El ahorro de tokens documentado es de un solo caso de reparación de código (3,7%) y no se ha replicado en otras tareas.
- La comparación completa de 198 preguntas con razonamiento `xhigh` está pendiente; los resultados de 12 preguntas usan protocolos de decodificación distintos entre condiciones, lo que limita la comparabilidad.
- El paquete solo incluye el GGUF de texto y la cabecera MTP; el proyector visual es una descarga separada y las pruebas de imagen del autor no miden precisión de OCR (un dígito de siete segmentos se leyó como 31 en todas las variantes).
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y el GGUF original de ggml-org tienen sus propias condiciones que deben verificarse por separado.
- Es un parche de runtime de investigación: requiere el llama.cpp modificado incluido, no funciona con llama.cpp estándar, y no se documenta soporte en vLLM, TGI u Ollama.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta publicación; no hay datos de sesgo ni de robustez.
- El contexto de ejemplo es de 2.048 tokens; no se especifica la ventana máxima soportada en la variante looped.
- La prueba de humo usa pesos congelados, solo texto y MTP desactivado, por lo que el rendimiento en producción con MTP e imagen no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Qwen4-35B-A3B-Looped-2x-Q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección Looped Qwen4-35B-A3B: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Proyector visual oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
