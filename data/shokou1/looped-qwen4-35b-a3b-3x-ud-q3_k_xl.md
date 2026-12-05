# Shokou1/LOOPED-Qwen4-35B-A3B-3X-UD-Q3_K_XL

## Resumen

LOOPED Qwen4-35B-A3B 3X UD-Q3_K_XL es una distribución experimental del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Shokou1, que aplica una modificación de tipo *looped transformer* sobre la arquitectura original. La idea central es reutilizar el bloque de capas 20 a 23 (indexadas desde cero) ejecutándolo tres veces en lugar de una, compartiendo los pesos originales pero manteniendo cachés de atención y estados recurrentes independientes por pasada. El grafo resultante ejecuta 48 pasos de capa sobre los 40 niveles de parámetros originales.

El paquete se distribuye como GGUF cuantizado en formato UD-Q3_K_XL (unsoth dynamic), junto con un parche de runtime para llama.cpp, scripts de lanzamiento y trazas de verificación. Está pensado para inferencia local en GPU de consumo, concretamente en tarjetas con 24 GB de VRAM como la RTX 5090 Laptop empleada en las pruebas del autor. El modelo base es un MoE con 56.376.690.560 parámetros totales y arquitectura híbrida que combina atención QSA con capas Gated DeltaNet.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación sobre eficiencia de tokens, no de un modelo listo para producción. El propio autor reconoce que las pruebas realizadas solo cubren corrección de ejecución y reutilización de caché, sin evaluaciones pareadas de calidad ni de rendimiento en contexto largo. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con bloque looped (QSA + Gated DeltaNet), parche de runtime sobre llama.cpp |
| Parámetros totales | 56.376.690.560 |
| Parámetros activos | No disponible (el modelo base es A3B, pero el dato exacto de activos no se especifica) |
| Longitud de contexto | No disponible (las pruebas usan 1.024 tokens) |
| Tipos de cuantización | UD-Q3_K_XL (unsoth dynamic Q3_K_XL) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos fragmentos), con bloque MTP auxiliar incluido pero omitido en carga |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con atención QSA (Qwen Sparse Attention) e indexador, más capas Gated DeltaNet con estado recurrente y convolucional. Sobre esta base, el parche looped hace que el bloque de cuatro capas en los índices 20 a 23 se ejecute tres veces en total. Cada pasada adicional dispone de su propia caché de clave/valor e índice QSA, así como de su propio estado recurrente y de convolución de Gated DeltaNet. El grafo ejecuta 48 pasos de capa pero solo almacena los 40 niveles de parámetros originales, por lo que el coste en memoria de pesos no crece con las pasadas.

No hay entrenamiento adicional: los pesos están congelados y el experimento es puramente de inferencia. Se desactiva la decodificación especulativa MTP y se opera solo con texto. El autor reporta una prueba de reparación de código en la que la variante 3× Q4 y el modelo de una pasada pasan 6/6 tests, con una reducción del 3,7 % en tokens generados (8.557 frente a 8.888, incluyendo razonamiento). No se documentan datos de preentrenamiento, composición del dataset ni fases de RLHF/DPO para esta distribución, ya que hereda los del modelo base sin modificarlos.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think) heredado del modelo base, aunque el autor indica que la versión Q3 no ha sido evaluada con pares de capacidades con y sin thinking.
- Reparación y generación de código, con una prueba empírica de 6/6 tests superados en un caso de reparación.
- Soporte arquitectónico de entrada imagen-texto, pero sin proyector visual incluido ni pruebas de inferencia con imágenes en este paquete.
- Reutilización de caché de prompt verificada en las pruebas de humo.
- No se documenta soporte de tool calling ni de flujos de agente multi-paso en la información disponible.
- Capacidades multilingües limitadas a en y zh según la model card.

## Casos de uso

- Investigación sobre eficiencia de tokens: el modelo sirve para reproducir el experimento de reparación de código y medir la reducción de tokens de salida con el bloque looped, comparando contra el modelo de una pasada en el mismo hardware.
- Evaluación de arquitecturas looped en local: permite a un investigador probar el parche de llama.cpp en una GPU de 24 GB y analizar el comportamiento de las cachés QSA y Gated DeltaNet con distintas configuraciones de pasadas.
- Reparación de código asistida en entornos con VRAM limitada: el paquete cabe en 24 GB y puede ejecutar tareas de corrección de tests unitarios, como demuestra la prueba de 6/6, aunque sin garantías de calidad general.
- Experimentos de reutilización de caché: útil para estudiar cómo se comporta la caché de prompt al alternar peticiones en inglés y chino, un escenario ya validado en las pruebas de humo.
- Docencia y divulgación técnica: sirve como ejemplo práctico de transformer looped con pesos compartidos y estados separados por pasada, con scripts de verificación incluidos.
- Pruebas de compatibilidad de runtime: útil para validar el parche sobre revisiones concretas de llama.cpp y comprobar la carga del bloque MTP auxiliar omitido.
- No es adecuado para atención al cliente, agentes autónomos ni producción multilingüe amplia, dado que no hay evaluaciones de calidad ni soporte documentado de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una prueba de humo y una prueba de reparación de código:

| Prueba | Resultado |
|---|---|
| Reparación de código (3× Q4 frente a 1×) | 6/6 tests en ambos; 8.557 frente a 8.888 tokens generados (−3,7 %) |
| Prueba de humo, batch 1, contexto 1.024, RTX 5090 Laptop 24 GB | Respuestas correctas de capitales (Tokio, Pekín) en tres ejecuciones; salidas inglesas idénticas token a token tras reutilizar caché |
| Pasos de capa | 40 (1×), 44 (2×), 48 (3×) |
| Caché QSA KV + indexer | 25,00 MiB (1×), 27,50 MiB (2×), 30,00 MiB (3×) |
| Estado GDN | 63,09 MiB (1×), 69,38 MiB (2×), 75,66 MiB (3×) |

## Requisitos de hardware

- VRAM estimada: el autor apunta a 24 GB de VRAM para la variante Q3; los pesos ocupan 28,8 GiB en disco y el runtime coloca los búferes principales del modelo en GPU con lecturas bajo demanda para los embeddings por capa.
- GPU recomendadas: RTX 5090 Laptop (24 GB) validada en las pruebas; se asume compatibilidad con otras GPU de 24 GB o más, aunque no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo de 24 GB; no hay datos para tarjetas de 16 GB o menos.
- Opciones de despliegue: llama.cpp con el parche incluido (`llama-qwen4-loop.patch`), scripts `serve.py` y `verify.py`, y Docker con acceso a GPU NVIDIA. Se requiere Python 3.11+, Git y Docker; el recipe apunta por defecto a SM 120.
- Latencia y throughput: no disponibles. Las pruebas se limitan a batch 1 y contexto 1.024, sin mediciones de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOOPED Qwen4-35B-A3B 3X UD-Q3_K_XL | 56.376.690.560 | No disponible | UD-Q3_K_XL | Apache 2.0 | GGUF + parche de runtime |
| Qwen4-35B-A3B (base) | 56.376.690.560 | No disponible | Múltiples (incl. UD-Q3_K_XL) | Apache 2.0 | GGUF en unsoth |
| Variantes looped 2× Q4, 3× Q4, 2× Q3 | Mismo base | No disponible | Q4 / Q3 | Apache 2.0 | Repos del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la prueba de reparación de código citada.

## Limitaciones y advertencias

- No hay evaluaciones pareadas de calidad que demuestren mejora frente al modelo de una pasada; el autor lo indica explícitamente.
- La reducción de tokens del 3,7 % procede de un único ejemplo de reparación de código y no es generalizable.
- El paquete no incluye el proyector visual (`mmproj`); la inferencia con imágenes no está probada aunque la etiqueta indique image-text-to-text.
- Solo se soportan inglés y chino; no hay cobertura multilingüe adicional.
- El bloque MTP auxiliar se incluye en el GGUF pero se omite en carga, y la decodificación especulativa está desactivada.
- Requiere aplicar un parche a una revisión concreta de llama.cpp (commit 59b7165), lo que limita la portabilidad y el mantenimiento.
- Riesgo de alucinación y sesgos heredados del modelo base, no evaluados en esta distribución.
- Uso comercial permitido por Apache 2.0, pero sin garantías de calidad para producción; conviene tratar el paquete como material de investigación.
- El contexto probado es de solo 1.024 tokens; el comportamiento en contexto largo no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/Shokou1/LOOPED-Qwen4-35B-A3B-3X-UD-Q3_K_XL
- Variante 2× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b
- Variante 3× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q4
- Variante 2× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-2x-q3
- Variante 3× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q3
- GGUF original UD-Q3_K_XL (unsoth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Proyector visual Qwen4: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
