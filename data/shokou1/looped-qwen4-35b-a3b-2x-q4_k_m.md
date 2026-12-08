# Shokou1/LOOPED-Qwen4-35B-A3B-2X-Q4_K_M

## Resumen

Looped Qwen4-35B-A3B 2x-q4 es una compilación experimental en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente Shokou1. No se trata de un modelo nuevo entrenado desde cero, sino de un parche de ejecución para llama.cpp que hace que el bloque de capas 20 a 23 (indexadas desde cero) se ejecute dos veces en cada pasada hacia delante, compartiendo los pesos originales pero manteniendo cachés de atención y estados recurrentes separados. El grafo resultante ejecuta 44 pasos de capa sobre los 40 conjuntos de pesos originales.

El modelo base es un transformer híbrido con mezcla de expertos (MoE) que combina atención QSA con capas Gated DeltaNet, e incluye una cabeza MTP para decodificación especulativa. La compilación cuantizada Q4_K_M ocupa unos 37,3 GB en el repositorio y está pensada para inferencia local en GPUs de 24 GB de VRAM, según indica la propia model card.

La relevancia de esta ficha es doble: por un lado documenta una técnica de "looping" o profundidad recurrente aplicada a un MoE grande; por otro, los resultados publicados por el autor son honestos y muestran que el doble paso degrada la precisión en GPQA Diamond cuando se desactiva el modo thinking (65/198 frente a 81/198 del modelo de una sola pasada), aunque mejora en algunos escenarios con razonamiento largo. Es material de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención QSA y capas Gated DeltaNet; parche de profundidad recurrente (looping) sobre capas 20-23 |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | 35B-A3B indica aproximadamente 3 mil millones activos por token (dato del nombre del modelo base, no confirmado en la model card) |
| Longitud de contexto | No disponible (el ejemplo de arranque usa `--context 2048`) |
| Tipos de cuantizacion | Q4_K_M (esta variante); existen variantes 2x-q3, 3x-q3 y 3x-q4 en la misma colección |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con cabeza MTP auxiliar y proyector de visión separado en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que intercala capas de atención QSA (con caché de clave/valor e indexador propios) y capas Gated DeltaNet con estado recurrente y convolucional. Esta compilación no reentrena pesos: aplica un parche de runtime en llama.cpp que ejecuta el bloque de cuatro capas (índices 20 a 23) dos veces en total, de modo que el grafo realiza 44 pasos de capa mientras conserva los 40 conjuntos de parámetros originales. Cada pasada adicional mantiene su propia caché QSA y su propio estado Gated DeltaNet, lo que evita contaminación entre iteraciones.

El paquete incluye los pesos de texto cuantizados, el parche de runtime, scripts de arranque y las trazas de las pruebas realizadas. La descarga verifica el GGUF Q4_K_M original del repositorio ggml-org. El autor documenta un estudio de entrenamiento previo sobre un modelo de 4B ("Sparse-Loop Hybrid") que sirve de base metodológica para esta aplicación a escala 35B. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Entrada de imágenes y texto (pipeline image-text-to-text); el proyector de visión oficial se descarga por separado y se carga con `--mmproj`.
- Modo thinking con niveles de esfuerzo (la model card menciona `xhigh` con hasta 16.384 tokens de salida por pregunta).
- Decodificación especulativa mediante cabeza MTP incluida en el paquete (desactivada en las pruebas de humo publicadas).
- Lectura de imágenes renderizadas: los builds 2x y 3x identificaron el número 42 y nombraron formas y colores en pruebas cualitativas.
- Soporte de conversación multi-turno (tag `conversational`).
- No se documenta soporte explícito de tool calling ni de flujos de agentes en la información disponible.

## Casos de uso

- Investigación sobre profundidad recurrente: el modelo permite reproducir y extender los experimentos del autor sobre looping de capas en un MoE grande, comparando 2x y 3x con el modelo de una sola pasada en tareas controladas.
- Reparación de código asistida: la model card reporta un ejemplo de reparación de código MSW donde el build 3x pasó 6/6 tests con un 3,7% menos de tokens generados (8.557 frente a 8.888) que el modelo de una pasada; útil para evaluar eficiencia de tokens en pipelines de generación de parches.
- Evaluación comparativa de razonamiento: el conjunto de resultados en GPQA Diamond (198 preguntas, opciones fijas, temperatura 0) sirve como banco de pruebas reproducible para estudiar el efecto del looping con y sin thinking.
- Inferencia local en 24 GB de VRAM: la cuantización Q4_K_M y el tag `24gb-vram` apuntan a despliegues en una sola GPU de consumo alta, adecuado para prototipado en estación de trabajo.
- Procesamiento de documentos con imagen y texto: gracias al proyector de visión oficial, puede transcribir texto renderizado en imágenes (la model card cita "QWEN4 37" transcrito exactamente) y responder preguntas sobre figuras simples.
- Estudio de eficiencia de decodificación especulativa: la cabeza MTP incluida permite medir el impacto de la decodificación especulativa en latencia y tokens por segundo en un modelo MoE cuantizado.
- Docencia y divulgación técnica: como ejemplo didáctico de parcheo de runtime en llama.cpp sin reentrenamiento, con trazas y hashes de verificación publicados.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de GPQA Diamond (198 preguntas, orden de opciones fijo, temperatura 0, respuesta limitada a A-D, thinking desactivado):

| Configuracion | Aciertos | Notas |
|---|---:|---|
| Single-pass Q4 | 81/198 | Referencia de una sola pasada |
| Doble paso, intensidad completa, sin thinking | 65/198 | 19 preguntas pasan de fallo a acierto y 35 de acierto a fallo; McNemar bilateral sin corregir p = 0,040 |
| Doble paso, media intensidad, sin thinking | 73/198 | Mismo protocolo |

Subconjunto de 12 preguntas de GPQA Diamond con y sin thinking:

| Configuracion | Sin thinking | xhigh (máx. 16.384 tokens) | Recuento tras reejecutar 3 ítems a 32.768 tokens |
|---|---:|---:|---:|
| Single-pass Q4 | 5/12 | 8/12 | 11/12 |
| Doble paso, media intensidad | 8/12 | 9/12 | 10/12 |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estándar en la información disponible. El autor advierte que los protocolos de decodificación difieren entre las dos tablas y que la comparación completa de las 198 preguntas con thinking sigue sin medirse.

## Requisitos de hardware

- VRAM estimada: el tag `24gb-vram` y el tamaño del repositorio (37,3 GB) sugieren que el modelo Q4_K_M requiere alrededor de 24 GB de VRAM para los pesos de texto, más el proyector de visión si se usa (BF16, descarga aparte).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para el build Q4_K_M; A100 40/80 GB y H100 para mayor contexto o para mantener el proyector en GPU.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con la cuantización Q4_K_M, según la propia model card.
- Despliegue: llama.cpp con el parche incluido; el script `serve.py 2x-q4` arranca el servidor. Opción `--mmproj-cpu` para mantener el proyector en CPU si la GPU está llena. No se mencionan integraciones con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La cabeza MTP está incluida pero desactivada en las pruebas de humo publicadas, por lo que no hay cifras de decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2x-q4 | 55,5B totales | No disponible | Apache 2.0 | Parche de runtime con doble paso en capas 20-23; GGUF Q4_K_M |
| Qwen4-35B-A3B (base) | 55,5B totales | No disponible | Apache 2.0 | Modelo original sin looping; referencia de una sola pasada en GPQA |
| Looped Qwen4-35B-A3B 3x-q4 | 55,5B totales | No disponible | Apache 2.0 | Variante de la misma colección con tres pasos; reporta 3,7% menos tokens en un caso de reparación de código |
| Looped Qwen4-35B-A3B 2x-q3 | 55,5B totales | No disponible | Apache 2.0 | Variante con cuantización Q3, menor huella de VRAM |

No se dispone de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El doble paso degrada la precisión en GPQA Diamond sin thinking (65/198 frente a 81/198), con un cambio de dirección estadísticamente significativo al nivel p = 0,040 sin corrección; no debe asumirse una mejora general de razonamiento.
- Los resultados de las 12 preguntas con thinking usan protocolos de decodificación distintos entre filas, por lo que no son directamente comparables; el autor lo advierte explícitamente.
- El modelo solo declara soporte de inglés y chino; el rendimiento en castellano no está evaluado.
- La lectura de imágenes es cualitativa: dígitos de siete segmentos en baja resolución se leyeron mal (una imagen devolvió "31" en todos los builds); no es una herramienta de OCR fiable.
- Es material de investigación: requiere aplicar un parche a llama.cpp y usar los scripts incluidos; no es un despliegue estándar de un GGUF corriente.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el parche y los scripts del autor deben revisarse por separado antes de integrarlos en producción.
- El contexto máximo no está documentado; el ejemplo de arranque usa solo 2.048 tokens, muy por debajo de lo habitual en modelos de este tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/LOOPED-Qwen4-35B-A3B-2X-Q4_K_M
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Proyector de visión oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
- Referencia arXiv citada en los tags: arxiv:2611.05724
