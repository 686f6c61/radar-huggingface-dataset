# Shokou1/Looped-Qwen4-35B-A3B-3x-q4

## Resumen

Looped Qwen4-35B-A3B-3x-q4 es una variante experimental del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario Shokou1. No se trata de un modelo reentrenado, sino de un parche de runtime para llama.cpp que ejecuta el bloque de cuatro capas centrales (índices 20 a 23, base cero) tres veces en total, compartiendo los pesos originales congelados y manteniendo cachés de atención y estados recurrentes independientes por cada pasada. El objetivo es explorar si la profundidad efectiva ganada mediante reciclado de capas mejora la eficiencia de tokens sin reentrenar.

El modelo base es un transformer híbrido con mezcla de expertos (MoE) que combina atención QSA y capas Gated DeltaNet, con 55.518.065.792 parámetros totales y aproximadamente 35B activos (según la nomenclatura A3B del nombre). Esta edición concreta ejecuta 48 pasos de capa sobre 40 capas de parámetros almacenadas, y se distribuye en formato GGUF con cuantización Q4_K_M para inferencia local en GPUs de 24 GB de VRAM.

Es relevante ahora porque propone una vía de bajo coste para aumentar la capacidad de razonamiento en inferencia sin reentrenar, siguiendo la línea de investigación de reciclado de capas intermedias descrita en el informe técnico de GLM-5.4. La evidencia publicada es preliminar y se limita a pruebas puntuales de reparación de código y GPQA Diamond, por lo que debe considerarse material de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención QSA y capas Gated DeltaNet; parche de runtime con reciclado de capas (bloque 20-23 ejecutado 3 veces) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 35B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 128K tokens (según la prueba de código documentada) |
| Tipos de cuantizacion | Q4_K_M (esta edición); variantes del autor en Q3 y Q4 con 2x y 3x |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con parche de runtime para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que integra atención QSA y capas Gated DeltaNet, un diseño híbrido que combina atención clásica con mecanismos recurrentes de estado. Esta edición no reentrena: parte de los pesos Q4_K_M originales congelados y aplica un parche de runtime que hace que el bloque de capas 20 a 23 se ejecute tres veces, compartiendo pesos pero con cachés de clave/valor, índices de atención y estados recurrentes (delta y convolución) independientes por pasada. El grafo resultante ejecuta 48 pasos de capa sobre 40 capas de parámetros almacenadas.

La innovación se inspira en el informe técnico de GLM-5.4, que describe el reciclado de 28 capas intermedias con compuertas de escritura aprendidas por token para evitar la amplificación de normas de activación. En esta variante de Qwen4 no se aprenden compuertas: la versión 3x ejecuta el bloque a plena intensidad y la 2x aplica un coeficiente de escritura fijo. El paquete incluye un parche para llama.cpp, scripts de lanzamiento, una cabeza MTP (desactivada en esta configuración 3x) y trazas de prueba. No se dispone de información sobre el volumen o composición del dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en esta ficha.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con ventana de contexto de 128K tokens.
- Razonamiento con modo de pensamiento (etiquetas think) y presupuesto de razonamiento configurable (8.192 tokens en las pruebas documentadas).
- Reparación y generación de código: la model card documenta un caso de corrección de un bug en MSW v2.11.0 con parche ejecutable de una línea.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Soporte multilingüe limitado a inglés y chino.
- Inferencia local en llama.cpp con cuantización Q4_K_M.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Decodificación especulativa MTP disponible en el paquete, aunque desactivada en la configuración 3x.
- No se documenta soporte explícito de tool calling ni de flujos de agentes en la información disponible.

## Casos de uso

- Reparación de código asistida: el modelo puede recibir fragmentos de código, aserciones fallidas y contexto de parches previos para proponer correcciones; la prueba documentada sobre MSW v2.11.0 muestra que genera parches válidos que pasan la suite de tests con menos tokens que la versión de una pasada.
- Investigación sobre eficiencia de inferencia: sirve para estudiar el efecto del reciclado de capas en la tasa de decodificación y el consumo de tokens, comparando las variantes 2x y 3x frente al modelo original.
- Evaluación comparativa de razonamiento: permite medir el impacto de la profundidad efectiva en benchmarks como GPQA Diamond con y sin modo de pensamiento, aunque los resultados publicados son preliminares.
- Despliegue local en estaciones de trabajo: con cuantización Q4_K_M y 24 GB de VRAM, puede ejecutarse en GPUs de consumo alto para tareas de asistencia a la programación sin conexión.
- Procesamiento de documentos con imagen y texto: al heredar el pipeline image-text-to-text del modelo base, puede emplearse para tareas que combinen capturas, diagramas o documentación escaneada con texto en inglés o chino.
- Prototipado de pipelines de CI/CD con análisis de fallos: el modelo puede integrarse en un flujo que reciba logs de tests fallidos y proponga parches, dado su comportamiento documentado en reparación de código.
- Estudio de arquitecturas híbridas: útil para investigadores que quieran analizar el comportamiento de atención QSA y Gated DeltaNet bajo ejecución repetida de capas.

## Benchmarks y rendimiento

Los datos publicados por el autor son limitados y no constituyen un conjunto de benchmarks estandarizado. Se presentan a continuación las mediciones disponibles.

| Prueba | Original 1x | Fixed 3x |
|---|---|---|
| Tests Vitest pasados (reparación MSW) | 6/6 | 6/6 |
| Tokens generados (incluye razonamiento) | 8.888 | 8.557 |
| Tiempo de generación | 88,25 s | 87,76 s |
| Velocidad de decodificación | 100,7 token/s | 97,5 token/s |
| GPQA Diamond, respuesta directa sin modo pensamiento (156 de 198 preguntas) | 66 aciertos | 54 aciertos |

Las mediciones se realizaron en una RTX 5090 Laptop GPU con 24 GB, pesos Q4_K_M, entrada de 1.056 tokens, ventana de 128K, decodificación greedy y presupuesto de razonamiento de 8.192 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB para la cuantización Q4_K_M, según el propio tag del repositorio y la prueba documentada.
- GPU recomendadas: RTX 5090 Laptop (24 GB) es la configuración validada por el autor; GPUs de escritorio con 24 GB o más (RTX 4090, RTX 5090, A6000) deberían ser suficientes para la cuantización Q4_K_M.
- En GPUs de consumo: cabe en tarjetas de 24 GB; en 16 GB o menos no se recomienda esta cuantización.
- Opciones de despliegue: llama.cpp con el parche de runtime incluido, scripts `serve.py` y lanzadores del paquete; no se documenta soporte para vLLM, TGI ni Ollama.
- Rendimiento observado: 97,5 token/s de decodificación en la RTX 5090 Laptop con la configuración 3x y decodificación regular; la variante original alcanza 100,7 token/s en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Reciclado de capas | Licencia | Formato |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B-3x-q4 | 55,5B totales / ~35B activos | 128K | Sí, bloque 20-23 a 3x | Apache 2.0 | GGUF Q4_K_M |
| Qwen4-35B-A3B (base) | 55,5B totales / ~35B activos | 128K | No | Apache 2.0 | Safetensors, GGUF |
| Looped Qwen4-35B-A3B-2x-q4 | 55,5B totales / ~35B activos | 128K | Sí, bloque 20-23 a 2x | Apache 2.0 | GGUF Q4 |
| GLM-5.4 (referencia de investigación) | No disponible | No disponible | Sí, 28 capas intermedias con compuertas aprendidas | No disponible | No disponible |

La comparativa con GLM-5.4 es solo conceptual, ya que se trata de una arquitectura y escala distintas. No se dispone de datos de rendimiento comparables entre estas variantes más allá de las mediciones puntuales recogidas en la sección anterior.

## Limitaciones y advertencias

- La evidencia empírica es muy limitada: una única prueba de reparación de código y una evaluación parcial de GPQA Diamond (156 de 198 preguntas) sin modo de pensamiento.
- En GPQA Diamond, la variante 3x obtuvo 54 aciertos frente a 66 del modelo original, lo que sugiere un posible deterioro del razonamiento directo que el autor aún no ha caracterizado con modo de pensamiento activado.
- El reciclado de capas sin compuertas de escritura aprendidas puede amplificar las normas de activación, un riesgo identificado en el informe de GLM-5.4 que esta variante no aborda con aprendizaje.
- El modelo solo soporta inglés y chino; no hay evidencia de calidad en castellano ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el parche de runtime y los scripts incluidos deben revisarse por separado; el modelo base conserva su propia licencia.
- Requiere un parche específico de llama.cpp incluido en el paquete; no es compatible con despliegues estándar sin ese parche.
- La cabeza MTP está desactivada en la configuración 3x; el rendimiento con decodificación especulativa no está validado.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de sesgo ni de robustez.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria prácticamente nula.
- No debe considerarse un modelo listo para producción sin una evaluación independiente adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x Q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 2x Q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 3x Q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Informe técnico de GLM-5.4: https://z.ai/blog/glm-5.4?lang=en
- Paper de referencia (Parallel Reconsideration): https://arxiv.org/abs/2611.05724
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
