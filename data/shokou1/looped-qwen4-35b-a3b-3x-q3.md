# Shokou1/Looped-Qwen4-35B-A3B-3x-q3

## Resumen

Looped Qwen4-35B-A3B 3x-q3 es una distribución cuantizada y modificada en tiempo de ejecución del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario independiente Shokou1. No se trata de un modelo entrenado desde cero, sino de un parche de runtime para llama.cpp que hace que el bloque de capas 20 a 23 (indexación desde cero) se ejecute tres veces en lugar de una, compartiendo los pesos originales pero manteniendo cachés de atención y estados recurrentes independientes por pasada. El grafo ejecuta así 48 pasos de capa sobre los 40 conjuntos de pesos originales.

El modelo base es un Mixture-of-Experts con capacidades de imagen y texto, y esta variante conserva la ruta de visión mediante el proyector multimodal oficial de Qwen4. La cuantización empleada es UD-Q3_K_XL, orientada a inferencia local en GPUs de consumo con 24 GB de VRAM. El paquete incluye los pesos GGUF completos, el parche de runtime, lanzadores y trazas de prueba.

La relevancia de esta ficha es doble: por un lado documenta una técnica experimental de "looping" de capas que busca mejorar la eficiencia de tokens sin reentrenar; por otro, advierte de que las pruebas publicadas solo cubren corrección de ejecución y reutilización de caché, no calidad ni rendimiento sostenido. El autor reconoce explícitamente que no hay evaluaciones pareadas que demuestren mejoras de calidad frente al modelo de una sola pasada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención QSA, capas Gated DeltaNet y mezcla de expertos (MoE); runtime con bucle 3x sobre capas 20-23 |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (las pruebas se hicieron con 1.024 y 2.048 tokens) |
| Tipos de cuantizacion | UD-Q3_K_XL (Q3); existen variantes 2x-q3, 2x-q4 y 3x-q4 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con bloque MTP auxiliar incluido pero omitido en carga |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención QSA (con caché de clave/valor e indexador propios) y capas Gated DeltaNet con estado recurrente y convolucional. Esta variante no entrena pesos nuevos: congela los pesos originales y modifica el grafo de ejecución en llama.cpp para repetir el bloque de cuatro capas (índices 20 a 23) tres veces. Cada pasada adicional mantiene su propia caché QSA y su propio estado Gated DeltaNet, de modo que el grafo total ejecuta 48 pasos de capa sobre 40 conjuntos de parámetros.

El paquete descarga y verifica el GGUF original UD-Q3_K_XL de unsloth y aplica el parche de runtime. La experimentación se realizó con pesos congelados, inferencia solo de texto y decodificación especulativa MTP desactivada (el bloque MTP incluido en el archivo Q3 se omite al cargar). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO para esta variante, ya que no implica entrenamiento. La innovación técnica es exclusivamente de runtime: reutilización de pesos con estados separados por pasada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de varios pasos mediante modo de pensamiento del modelo base (etiquetas think).
- Entrada de imagen y texto a través del proyector multimodal oficial de Qwen4 (descarga separada).
- Soporte de tool calling y function calling heredado del modelo base (no verificado en esta variante).
- Capacidades de agente y razonamiento multi-paso (no evaluadas en esta variante).
- Reutilización de caché de prompt entre peticiones, verificada en las pruebas de humo.
- Ejecución local en GPU de consumo con 24 GB de VRAM.
- Capacidad de visión limitada: lectura de dígitos renderizados y formas/colores; no es un OCR fiable.

## Casos de uso

- Investigación sobre eficiencia de tokens: comparar el número de tokens generados entre la variante con bucle y el modelo de una sola pasada en tareas de reparación de código, como el ejemplo del autor con 8.557 frente a 8.888 tokens (3,7 % menos).
- Despliegue local en estaciones de trabajo con RTX 5090 Laptop de 24 GB: el paquete está dimensionado para caber en esa VRAM con cuantización Q3 y contexto moderado.
- Experimentación con arquitecturas de bucle de capas: sirve como banco de pruebas para estudiar el efecto de repetir bloques intermedios sin reentrenar.
- Prototipado de asistentes conversacionales bilingües inglés-chino en entornos con recursos limitados.
- Pruebas de pipelines multimodales ligeros: lectura de imágenes renderizadas con texto o formas mediante el proyector oficial.
- Validación de reutilización de caché en servidores llama.cpp: las trazas incluidas permiten comprobar el comportamiento de caché entre peticiones con y sin inserción de consultas en otro idioma.
- Evaluación comparativa de latencia y estado de memoria entre 1x, 2x y 3x para decidir si el bucle compensa en un caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta únicamente pruebas de humo y un ejemplo de reparación de código:

| Prueba | Resultado |
|---|---|
| Reparación de código MSW (3x Q4) | 6/6 tests superados; 8.557 tokens generados frente a 8.888 del modelo de una pasada (-3,7 %) |
| Prueba de humo de capitales (3x Q3) | Respuestas correctas Tokio y Pekín en tres ejecuciones |
| Reutilización de caché | Salidas idénticas token a token tras reutilizar caché e intercalar una petición en chino |
| Memoria QSA KV + indexer | 25,00 MiB (1x), 27,50 MiB (2x), 30,00 MiB (3x) |
| Estado GDN | 63,09 MiB (1x), 69,38 MiB (2x), 75,66 MiB (3x) |

El autor indica que estos datos solo verifican corrección de ejecución y no calidad, throughput ni comportamiento en contexto largo.

## Requisitos de hardware

- VRAM estimada: el paquete está pensado para 24 GB; el repositorio ocupa 30,9 GB en disco y el archivo Q3 se carga en una GPU de 24 GB en las pruebas del autor.
- GPU probada: RTX 5090 Laptop GPU (24 GB) con CUDA 12.8.
- GPU recomendadas: cualquier GPU con 24 GB o más (RTX 4090, RTX 5090, A100, H100); en GPUs con menos VRAM habría que reducir contexto o usar el proyector en CPU.
- Cabe en GPU de consumo de 24 GB; no se documenta funcionamiento en GPUs de 16 GB o menos.
- Despliegue: llama.cpp con el parche incluido y el script `serve.py`; opciones `--context` y `--mmproj` para el proyector; `--mmproj-cpu` para mantener el proyector en CPU.
- Latencia y throughput: no disponibles; las pruebas se hicieron con lote 1 y contexto de 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 3x-q3 | 56,4B totales / 3B activos | No disponible | Apache 2.0 | GGUF Q3 | Runtime con bucle 3x sobre capas 20-23 |
| Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo original sin bucle |
| Looped Qwen4-35B-A3B 2x-q3 / 2x-q4 / 3x-q4 | Igual | No disponible | Apache 2.0 | GGUF | Variantes del mismo autor con distinto número de pasadas y cuantización |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá del ejemplo de reparación de código citado.

## Limitaciones y advertencias

- No hay evaluaciones pareadas que demuestren mejora de calidad frente al modelo de una sola pasada; el autor lo indica explícitamente.
- Las pruebas publicadas solo cubren corrección de ejecución, respuestas cortas y reutilización de caché.
- El modo de pensamiento no se ha evaluado en esta variante Q3.
- La lectura de imágenes no es fiable como OCR: dígitos de siete segmentos en baja resolución pueden devolver resultados erróneos (el autor cita un caso en el que todas las variantes devolvieron `31`).
- Solo se documentan inglés y chino; no hay garantías para otros idiomas.
- El bloque MTP auxiliar incluido en el archivo Q3 se omite al cargar, por lo que no hay decodificación especulativa.
- El proyector multimodal es una descarga separada y debe cargarse explícitamente.
- El parche de runtime es específico de llama.cpp y de las capas 20-23; no es portable a otros motores sin adaptación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el proyector deben respetar sus propias condiciones.
- Riesgo de alucinación inherente al modelo base; no se documentan sesgos específicos de esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- GGUF original UD-Q3_K_XL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Proyector de visión oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
