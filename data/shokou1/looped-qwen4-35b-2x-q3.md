# Shokou1/looped-qwen4-35b-2x-q3

## Resumen

Looped Qwen4-35B-A3B 2x-q3 es una distribución cuantizada en GGUF del modelo Qwen4-35B-A3B de Alibaba, modificada mediante un parche de runtime para llama.cpp que repite dos veces el bloque de capas intermedias 20 a 23 (numeración desde cero). El autor de la ficha y del parche es el usuario independiente Shokou1, que publica esta variante como material de investigación sobre eficiencia de tokens en transformadores con bucles. El modelo base es un MoE de Qwen con 56.376.690.560 parámetros totales almacenados y 35B de parámetros activos por token, según la nomenclatura A3B del nombre.

La innovación no reside en un reentrenamiento, sino en la ejecución: los pesos permanecen congelados y el grafo computacional pasa de 40 pasos de capa a 44, reutilizando las mismas matrices en las capas 20 a 23 pero manteniendo cachés de atención QSA (clave/valor e indexador) y estados recurrentes Gated DeltaNet independientes por cada pasada. El paquete incluye los pesos cuantizados UD-Q3_K_XL, el parche de runtime, scripts de arranque y trazas de prueba; el proyector visual se descarga por separado.

Es relevante ahora porque explora una vía poco habitual para mejorar la eficiencia de razonamiento sin aumentar el número de parámetros: reutilizar cómputo en profundidad. El autor reporta una reducción del 3,7 % en tokens generados (8.557 frente a 8.888, incluyendo razonamiento) en una prueba de reparación de código con la variante 3x-q4, manteniendo 6 de 6 tests superados. No obstante, la propia model card advierte de que los registros actuales solo cubren corrección de ejecución y no demuestran una mejora de calidad significativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE), atención QSA y capas Gated DeltaNet; runtime con bucle 2x sobre capas 20-23 |
| Parámetros totales | 56.376.690.560 |
| Parámetros activos | 35B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (las pruebas se hicieron con 1.024 y 2.048 tokens) |
| Tipos de cuantización | UD-Q3_K_XL (GGUF); existen variantes 2x-q4 y 3x-q4 del mismo autor |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos fragmentos), más sidecar MTP auxiliar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que combina atención QSA con capas Gated DeltaNet (un mecanismo de estado recurrente lineal). Sobre esa base, el parche de Shokou1 no entrena nada: congela los pesos y modifica el grafo de ejecución para que el bloque de cuatro capas en los índices 20 a 23 se ejecute dos veces. El grafo resultante tiene 44 pasos de capa pero sigue almacenando las 40 capas de parámetros originales. Cada pasada adicional mantiene su propia caché de clave/valor e indexador QSA, así como su propio estado recurrente y de convolución Gated DeltaNet, lo que incrementa el consumo de memoria de estado en aproximadamente 2,5 MiB de caché QSA y 6,3 MiB de estado GDN por pasada adicional.

No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO, ya que la model card de esta variante no los detalla. El experimento se realizó con inferencia solo de texto y decodificación especulativa MTP desactivada; el bloque MTP auxiliar incluido en el archivo Q3 se omite al cargar. La innovación técnica destacable es precisamente el bucle en runtime con cachés separadas por pasada, que permite reutilizar pesos sin duplicarlos en memoria.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), aunque la variante Q3 no ha sido evaluada en conmutación de modo pensamiento.
- Entrada de imagen y texto: el runtime conserva la ruta visual del modelo base mediante el proyector oficial Qwen4, descargable por separado.
- Reparación y generación de código, con pruebas registradas de reparación de código MSW.
- Reutilización de caché de prompt, verificada con coincidencia token a token en repeticiones.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre eficiencia de tokens: el modelo sirve como banco de pruebas para medir si repetir capas intermedias reduce la longitud de salida en tareas de razonamiento, comparando contra la pasada única del modelo base.
- Reparación de código en local: con 24 GB de VRAM cabe en una GPU de consumo y puede ejecutar tareas de corrección de tests, como demuestra la prueba de reparación MSW con 6 de 6 tests superados.
- Inferencia en estaciones de trabajo con GPU de 24 GB: el tag 24gb-vram y las pruebas en RTX 5090 Laptop indican que está pensado para equipos de gama alta de consumo, útil para prototipado sin infraestructura de servidor.
- Experimentos de visión con proyector separado: permite probar descripción de imágenes y lectura de contenido renderizado en local, cargando el mmproj oficial junto al servidor.
- Evaluación de caché de prompt en servidores conversacionales: la verificación de reutilización de caché con prompts repetidos lo hace adecuado para estudiar latencia en diálogos multi-turno con contexto corto.
- Docencia y reproducción de experimentos: al incluir parche, scripts y trazas (evidence.json, package-verification.json), es útil para cursos o artículos que expliquen transformadores con bucles y cuantización GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son pruebas internas del autor:

| Prueba | Resultado |
|---|---|
| Reparación de código MSW (3x-q4) | 6/6 tests superados; 8.557 tokens generados frente a 8.888 del modelo de pasada única (-3,7 %) |
| Smoke test de capitales (2x-q3) | Respuestas correctas (Tokio, Pekín) en tres ejecuciones, contexto 1.024, RTX 5090 Laptop 24 GB |
| Reutilización de caché | Salidas idénticas token a token tras repetir prompt e intercalar petición en chino |
| Pasos de capa | 40 (1x), 44 (2x), 48 (3x) |
| Caché QSA KV + indexador | 25,00 MiB (1x), 27,50 MiB (2x), 30,00 MiB (3x) |
| Estado GDN | 63,09 MiB (1x), 69,38 MiB (2x), 75,66 MiB (3x) |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 30,9 GB en disco; con cuantización Q3_K_XL y estado adicional del bucle, se recomienda un mínimo de 24 GB de VRAM, tal como indica el tag 24gb-vram y la prueba realizada en una RTX 5090 Laptop de 24 GB.
- GPU recomendadas: RTX 5090 (incluida la versión Laptop de 24 GB), RTX 4090, y GPUs profesionales como A100 o H100 para mayor margen de contexto y throughput.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más, aunque el proyector visual puede requerir moverlo a CPU con la opción --mmproj-cpu si la GPU está llena.
- Opciones de despliegue: llama.cpp con el parche incluido y el script serve.py; no se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles; las pruebas se hicieron con lote 1 y contexto 1.024, sin mediciones de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2x-q3 | 56,4B totales / 35B activos | No disponible | Apache 2.0 | GGUF en Hugging Face | Bucle 2x sobre capas 20-23, parche de runtime |
| Qwen4-35B-A3B (base) | 56,4B totales / 35B activos | No disponible | Apache 2.0 | Pesos originales y GGUF de terceros (unsloth) | Sin bucle, referencia de comparación |
| Looped Qwen4-35B-A3B 2x-q4 / 3x-q4 | Mismos parámetros | No disponible | Apache 2.0 | GGUF en Hugging Face | Variantes con mayor precisión de cuantización y 3 pasadas |

No se dispone de datos de benchmarks que permitan comparar rendimiento real frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Los registros publicados solo verifican corrección de ejecución y reutilización de caché; no hay evaluación pareada que demuestre mejora de calidad frente al modelo de pasada única.
- La variante Q3 no ha sido evaluada en conmutación de modo pensamiento (etiquetas think).
- El reconocimiento de dígitos de baja resolución en imágenes no es fiable: una imagen de siete segmentos se leyó como "31" en todas las variantes probadas.
- El modelo solo declara soporte de inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el parche de runtime y el proyector visual son componentes separados que deben verificarse por su cuenta.
- El bucle incrementa el consumo de memoria de estado (caché QSA y GDN) y el número de pasos de cómputo, lo que puede reducir el throughput frente al modelo base.
- Requiere usar el parche de llama.cpp incluido; no es un GGUF estándar cargable en cualquier runtime sin modificaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/looped-qwen4-35b-2x-q3
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- GGUF original UD-Q3_K_XL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Proyector visual oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
