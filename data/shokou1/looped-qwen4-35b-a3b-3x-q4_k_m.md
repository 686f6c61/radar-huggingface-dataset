# Shokou1/LOOPED-Qwen4-35B-A3B-3X-Q4_K_M

## Resumen
LOOPED-Qwen4-35B-A3B-3X-Q4_K_M es una modificación de inferencia, no un modelo entrenado desde cero, publicada por el usuario Shokou1 sobre el modelo base Qwen/Qwen4-35B-A3B. Consiste en un parche del runtime de llama.cpp que ejecuta el bloque de cuatro capas situado en los índices 20-23 (numeración desde cero) tres veces en total, compartiendo los pesos originales entre pasadas y manteniendo cachés de atención y estados recurrentes independientes por cada pasada. El grafo resultante ejecuta 48 pasos de capa aunque solo almacena los 40 niveles de parámetros originales.

El interés de esta variante reside en la hipótesis de que reutilizar un subconjunto de capas intermedias con pesos congelados puede mejorar la eficiencia de tokens en tareas de razonamiento y reparación de código, inspirada en el enfoque de capas recurrentes descrito en el informe técnico de GLM-5.4. El autor reporta una reducción del 3,7 % en tokens generados (8.557 frente a 8.888) en un único caso de reparación de código, manteniendo 6/6 tests superados, aunque en GPQA Diamond sin modo pensamiento el resultado empeora (54 aciertos frente a 66 sobre 156 preguntas emparejadas).

Se distribuye como GGUF Q4_K_M con cuantización imatrix, pensado para inferencia local en GPUs de 24 GB de VRAM, con licencia Apache 2.0 heredada del modelo base. Es relevante como experimento reproducible de investigación sobre recurrent-depth y compartición de pesos, no como sustituto listo para producción del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), parche de runtime con recurrencia en capas 20-23 (3 pasadas), atención QSA y capas Gated DeltaNet |
| Parametros totales | 55.518.065.792 (según safetensors del modelo base) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | 128K tokens (según la model card) |
| Tipos de cuantizacion | Q4_K_M con imatrix (esta variante); existen variantes 2× Q4, 2× Q3 y 3× Q3 |
| Idiomas soportados | en, zh (según model card); el modelo base Qwen declara habitualmente más idiomas, no confirmado aquí |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE con 55.500 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con 40 capas de parámetros. Esta variante no entrena pesos nuevos: aplica un parche al grafo de llama.cpp para que el bloque de capas 20-23 se ejecute tres veces, compartiendo los mismos pesos entre pasadas. Cada pasada adicional dispone de caché de clave/valor e índice QSA propios, así como estado recurrente y convolucional independiente en las capas Gated DeltaNet. El resultado son 48 pasos de capa ejecutados sobre 40 niveles de parámetros almacenados.

No se documenta en la información disponible ningún proceso de entrenamiento adicional, ajuste fino, RLHF o DPO para esta variante; los pesos permanecen congelados. La inspiración declarada es el informe técnico de GLM-5.4, que repite 28 capas intermedias con compuertas de escritura por token aprendidas; en esta implementación no hay compuerta aprendida, sino escritura directa de estados ocultos entre pasadas. También se cita como referencia el paper arXiv:2611.05724 sobre reconsideración paralela en decodificación especulativa. El paquete incluye un parche de llama.cpp, scripts de lanzamiento (serve.py con perfil 3x-q4), la cabeza MTP del modelo base (desactivada en esta configuración 3×) y trazas de verificación.

## Capacidades
- Generación de texto conversacional multi-turno con ventana de 128K tokens.
- Razonamiento con modo pensamiento (thinking) configurable y presupuesto de tokens de razonamiento.
- Generación y reparación de código, con soporte de tool calling heredado del modelo base.
- Capacidades de visión (pipeline image-text-to-text en el modelo base; las pruebas documentadas son solo de texto).
- Capacidades multilingües en inglés y chino, según la model card.
- Decodificación especulativa mediante la cabeza MTP del modelo base (desactivada por defecto en el perfil 3×; disponible para reutilización).
- Ejecución local en llama.cpp con cuantización Q4_K_M.

## Casos de uso
- Reparación de código asistida: el caso documentado (fallo en resetHandlers de MSW v2.11.0) muestra que el modelo identifica la causa raíz y propone un parche de una línea; útil en pipelines de revisión automática donde la eficiencia de tokens importa.
- Investigación sobre recurrent-depth: permite reproducir experimentos de compartición de pesos y bucles en capas intermedias sin reentrenar, comparando 1×, 2× y 3× pasadas sobre el mismo checkpoint.
- Inferencia local en estación de trabajo con 24 GB de VRAM: el formato Q4_K_M y el perfil 3x-q4 están pensados para GPUs de consumo alto (RTX 5090 Laptop, 24 GB), sin necesidad de clúster.
- Evaluación comparativa de eficiencia de tokens: útil para medir si la recurrencia reduce la longitud de las respuestas en tareas de razonamiento acotado, con presupuesto de pensamiento controlado.
- Asistente de código en IDE con contexto largo: los 128K tokens permiten incluir varios ficheros y trazas de error en una sola consulta.
- Prototipado de agentes con tool calling: el modelo base soporta llamadas a funciones, y el runtime de llama.cpp permite integrarlo en servidores compatibles con endpoints.
- Docencia y divulgación técnica: sirve como ejemplo práctico de parcheo de grafos en llama.cpp y de los compromisos entre profundidad efectiva y coste computacional.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son los de un caso de reparación de código y una evaluación parcial de GPQA Diamond. No hay resultados de MMLU, HumanEval ni GSM8K.

| Medida | Original 1× | Fijado 3× |
|---|---:|---:|
| Tests Vitest superados (caso MSW) | 6/6 | 6/6 |
| Tokens generados (incluye razonamiento) | 8.888 | 8.557 |
| Tiempo de generación | 88,25 s | 87,76 s |
| Velocidad de decodificación | 100,7 tok/s | 97,5 tok/s |

| Medida | Original 1× | Fijado 3× |
|---|---:|---:|
| GPQA Diamond, sin modo pensamiento (156 preguntas emparejadas de 198) | 66 aciertos | 54 aciertos |

Condiciones del test de código: una ejecución por modelo, RTX 5090 Laptop (24 GB), mismos pesos Q4_K_M, entrada de 1.056 tokens, contexto de 128K, decodificación greedy, presupuesto de razonamiento de 8.192 tokens y MTP con profundidad 2 activado. El tiempo excluye el procesamiento del prompt. La evaluación con pensamiento largo en el conjunto 3× está pendiente según el autor.

## Requisitos de hardware
- VRAM estimada: aproximadamente 24 GB para Q4_K_M con contexto de 128K; el autor valida una RTX 5090 Laptop de 24 GB.
- GPU recomendadas: RTX 5090 (escritorio o portátil), RTX 4090 24 GB, A100 40/80 GB, H100 para mayor contexto o concurrencia.
- Cabe en GPU de consumo de gama alta con 24 GB; en tarjetas de 16 GB sería necesario reducir contexto o usar variantes Q3.
- Despliegue: llama.cpp con el parche incluido y el script serve.py (perfil 3x-q4); el paquete descarga y verifica el GGUF Q4_K_M original desde ggml-org/Qwen4-35B-A3B-GGUF-old.
- Throughput observado: 97,5 tok/s en decodificación con MTP profundidad 2 en RTX 5090 Laptop; el tiempo de generación en el caso documentado fue de 87,76 s para 8.557 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOOPED-Qwen4-35B-A3B-3X-Q4_K_M | 55,5B totales, 3B activos | 128K | 3,7 % menos tokens en un caso de código; peor en GPQA sin pensamiento | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 55,5B totales, 3B activos | 128K | Línea base de la comparación anterior | Apache 2.0 | Pesos originales y GGUF |
| Variante 2× Q4 del mismo autor | 55,5B totales, 3B activos | 128K | No disponible | Apache 2.0 | GGUF en Hugging Face |
| GLM-5.4 (referencia metodológica) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un parche de runtime, no un modelo reentrenado: los pesos son los de Qwen4-35B-A3B y la recurrencia añade cómputo sin aprendizaje asociado.
- La evidencia empírica es muy limitada: un único caso de reparación de código y una evaluación parcial de GPQA Diamond con resultado peor en el modo 3×.
- En GPQA Diamond sin pensamiento, el 3× acierta 54 de 156 frente a 66 del 1×, lo que sugiere degradación del razonamiento directo.
- El perfil 3× desactiva la cabeza MTP; la decodificación especulativa usada en las mediciones se hizo con el runtime local y no con el lanzador empaquetado.
- Riesgo de alucinación y sesgos heredado del modelo base Qwen4, no evaluado de forma específica en esta variante.
- Idiomas declarados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Requiere aplicar el parche de llama.cpp y usar los scripts incluidos; no es compatible con despliegues estándar sin ese paso.
- Las pruebas documentadas son solo de texto; las capacidades de visión del modelo base no se han validado en esta variante.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del parche desaconseja su uso en producción sin validación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Shokou1/LOOPED-Qwen4-35B-A3B-3X-Q4_K_M
- Repositorio de la variante 3× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q4
- Variante 2× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b
- Variante 2× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-2x-q3
- Variante 3× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Informe técnico de GLM-5.4: https://z.ai/blog/glm-5.4?lang=en
- Paper de reconsideración paralela: https://arxiv.org/abs/2611.05724
