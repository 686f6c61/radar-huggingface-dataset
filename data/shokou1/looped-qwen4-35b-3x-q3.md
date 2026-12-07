# Shokou1/looped-qwen4-35b-3x-q3

## Resumen

Looped Qwen4-35B-A3B · 3x-q3 es una distribución cuantizada en GGUF del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario Shokou1. No se trata de un modelo entrenado desde cero, sino de un parche de runtime para llama.cpp que ejecuta el bloque de capas intermedias 20–23 (indexadas desde cero) tres veces en total, compartiendo los pesos originales entre pasadas pero manteniendo cachés de atención y estados recurrentes independientes. El objetivo es explorar la eficiencia de tokens mediante un transformer "looped" o con reciclado de capas, una técnica de investigación que busca mejorar el razonamiento sin aumentar el número de parámetros.

El modelo base es un Mixture-of-Experts (MoE) con 56.376.690.560 parámetros totales (según los safetensors del modelo original) y aproximadamente 35B de parámetros activos, de ahí la denominación A3B. La versión publicada aquí emplea cuantización UD-Q3_K_XL, lo que reduce el peso del repositorio a 30,9 GB y permite su ejecución en GPUs de consumo con 24 GB de VRAM, como una RTX 5090 Laptop. El autor reporta pruebas de humo en las que el modelo responde correctamente a preguntas simples en inglés y chino, y conserva la ruta de entrada de imagen del modelo original mediante un proyector visual separado.

La relevancia de esta ficha radica en que documenta un experimento de investigación sobre eficiencia computacional en inferencia local, no un modelo listo para producción. El autor advierte explícitamente que las pruebas realizadas solo cubren la corrección del runtime y la reutilización de caché, y que no existen evaluaciones pareadas de capacidad que demuestren una mejora de calidad significativa. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con reciclado de capas (looped transformer), parche de runtime sobre llama.cpp |
| Parametros totales | 56.376.690.560 (modelo base); el GGUF cuantizado ocupa 30,9 GB |
| Parametros activos | Aproximadamente 35B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible (las pruebas de humo usan 1.024 tokens; el modelo base soporta contexto mayor, pero no se especifica) |
| Tipos de cuantizacion | UD-Q3_K_XL (Q3_K_XL de Unsloth); existen variantes 2x-q4, 3x-q4 y 2x-q3 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el proyector visual es un archivo mmproj separado en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56.376 millones de parámetros totales y aproximadamente 35B activos por token. La innovación de esta distribución no reside en el entrenamiento, sino en el runtime: el parche de llama.cpp hace que las capas 20 a 23 (indexadas desde cero) se ejecuten tres veces en lugar de una. El grafo resultante ejecuta 48 pasos de capa, pero solo almacena los 40 conjuntos de pesos originales. Cada pasada adicional dispone de su propia caché QSA de claves/valores y de índice, así como de su propio estado recurrente y de convolución de Gated DeltaNet.

Los pesos permanecen congelados durante todo el experimento; no hay fine-tuning ni RLHF adicional. La inferencia es solo de texto en las pruebas realizadas, con decodificación especulativa MTP desactivada (el archivo Q3 contiene un bloque MTP auxiliar que el runtime omite al cargar). El autor reporta que en una prueba de reparación de código con Q4, la variante 3x generó un 3,7% menos de tokens de salida (8.557 frente a 8.888) pasando las mismas 6 de 6 pruebas, lo que sugiere una posible ganancia de eficiencia, aunque sin evidencia de mejora en calidad.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de múltiples pasos mediante el reciclado de capas intermedias, orientado a eficiencia de tokens.
- Entrada de imagen y texto: el runtime conserva la ruta visual del modelo base, aunque el proyector debe descargarse por separado.
- Soporte de tool calling y function calling heredado del modelo base Qwen4 (no verificado en esta distribución).
- Capacidades de agente y razonamiento multi-step (no evaluadas en esta versión).
- Modo de pensamiento (thinking) del modelo base, aunque el autor indica que el Q3 no ha sido evaluado con pares de capacidad con el modo activado y desactivado.
- Reutilización de caché de prompt entre peticiones, verificada en las pruebas de humo.

## Casos de uso

- Investigación sobre eficiencia de tokens: el modelo sirve como banco de pruebas para medir si el reciclado de capas reduce el número de tokens generados en tareas de razonamiento y reparación de código, comparando las variantes 1x, 2x y 3x con los mismos pesos.
- Inferencia local en GPU de consumo: con 30,9 GB de pesos en Q3 y un presupuesto de 24 GB de VRAM, puede ejecutarse en una RTX 5090 Laptop o en una RTX 4090 con offloading parcial, lo que lo hace adecuado para experimentación en estaciones de trabajo sin GPUs de datacenter.
- Reparación de código asistida: el autor documenta un caso de reparación de código MSW con 6 pruebas superadas y una reducción del 3,7% en tokens de salida, un escenario realista para pipelines de CI/CD que necesiten parches automáticos con verificación de tests.
- Procesamiento de imágenes con preguntas en lenguaje natural: gracias a la ruta visual heredada, puede transcribir texto renderizado y describir formas y colores en imágenes, útil para prototipos de accesibilidad o verificación de capturas.
- Evaluación comparativa de técnicas de reciclado: investigadores pueden usar las cuatro variantes publicadas (2x-q4, 3x-q4, 2x-q3, 3x-q3) para estudiar el compromiso entre pasadas adicionales, uso de VRAM y calidad de salida.
- Docencia y divulgación sobre arquitecturas MoE y looped transformers: el paquete incluye el parche de runtime, los scripts de lanzamiento y las trazas de prueba, lo que facilita reproducir el experimento en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta pruebas de humo y un experimento de reparación de código:

| Prueba | Resultado |
|---|---|
| Preguntas de capitales (inglés y chino) | Correctas en las tres pasadas (1x, 2x, 3x) |
| Reutilización de caché de prompt | 43 / 47 tokens cacheados en las tres configuraciones |
| Reparación de código MSW (Q4) | 6/6 pruebas superadas; 8.557 tokens generados (3x) frente a 8.888 (1x), un 3,7% menos |
| Lectura de imagen (Q4, 2x y 3x) | Leyó el número 42 y nombró tres formas y colores correctamente |
| Transcripción de texto renderizado | "QWEN4 37" transcrito exactamente |
| Dígitos de siete segmentos de baja resolución | Fallo: devolvió 31 en todas las variantes probadas |

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 30,9 GB en Q3_K_XL; con overhead de contexto y cachés, se recomienda al menos 24 GB de VRAM para carga completa, o bien offloading parcial a RAM del sistema.
- GPU recomendadas: RTX 5090 (24 GB o más), RTX 4090 (24 GB), A100 40 GB, H100 80 GB. El autor probó con una RTX 5090 Laptop de 24 GB y CUDA 12.8.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 con cuantización Q3; en GPUs de 16 GB requeriría offloading o cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: llama.cpp con el parche incluido en el repositorio; el script `serve.py` acepta argumentos `--models`, `--context` y `--mmproj`. No se menciona soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. Las pruebas de humo se realizaron con batch 1 y contexto de 1.024 tokens, sin mediciones de velocidad publicadas.
- El proyector visual (`mmproj-Qwen4-35B-A3B-BF16.gguf`) es una descarga separada; existe la opción `--mmproj-cpu` para mantenerlo en CPU cuando la GPU está llena.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 3x-q3 | 56,4B totales / ~35B activos | No disponible | Apache 2.0 | GGUF | Reciclado de capas 20–23 tres veces; experimental |
| Qwen4-35B-A3B (base) | 56,4B totales / ~35B activos | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo original sin reciclado; referencia de comparación |
| Looped Qwen4-35B-A3B 2x-q4 | 56,4B totales / ~35B activos | No disponible | Apache 2.0 | GGUF | Variante con dos pasadas y cuantización Q4 |
| Looped Qwen4-35B-A3B 3x-q4 | 56,4B totales / ~35B activos | No disponible | Apache 2.0 | GGUF | Variante con tres pasadas y cuantización Q4; usada en el experimento de reparación de código |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: el autor indica explícitamente que no hay evaluaciones pareadas de capacidad que demuestren una mejora de calidad significativa frente al modelo de una sola pasada.
- Solo se han verificado pruebas de humo y corrección del runtime; el comportamiento en contexto largo, throughput y calidad general requieren evaluación independiente.
- El modo de pensamiento (thinking) no ha sido evaluado en esta versión Q3 con pares de capacidad.
- La ruta de imagen está verificada solo como prueba de funcionamiento, no como precisión OCR: los dígitos de siete segmentos de baja resolución se leen incorrectamente.
- Idiomas limitados a inglés y chino; no se reporta soporte para castellano ni otros idiomas.
- La decodificación especulativa MTP está desactivada y el bloque MTP auxiliar del archivo Q3 se omite al cargar, por lo que no se aprovecha esa aceleración.
- El proyector visual no está incluido en el repositorio y debe descargarse por separado.
- Licencia Apache 2.0 permite uso comercial, pero al ser un parche de runtime sobre llama.cpp, la estabilidad en producción no está garantizada.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta distribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- Proyector visual: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
