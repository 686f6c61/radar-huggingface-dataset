# Shokou1/looped-qwen4-35b-3x-q4

## Resumen

Looped Qwen4-35B-A3B 3x-q4 es una variante experimental del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario independiente Shokou1. No se trata de un modelo nuevo entrenado desde cero, sino de una modificación del grafo de ejecución sobre los pesos originales cuantizados a Q4_K_M: las capas 20 a 23 (numeración desde cero) se ejecutan tres veces en lugar de una, compartiendo los mismos pesos y manteniendo cachés de atención y estados recurrentes independientes por pasada. El grafo resultante ejecuta 48 pasos de capa sobre los 40 conjuntos de parámetros originales.

La propuesta se enmarca en la línea de investigación de "looped transformers" o recurrent-depth, inspirada en el informe técnico de GLM-5.4 de Z.ai, que describe la repetición de 28 capas intermedias con aprendizaje de puertas de escritura por token. Aquí, en cambio, los pesos de Qwen4 permanecen congelados y la repetición se aplica solo en tiempo de inferencia mediante un parche para llama.cpp. El modelo base es un MoE con arquitectura híbrida (atención QSA más Gated DeltaNet), 55.518.065.792 parámetros totales y un subconjunto activo de aproximadamente 3B por token.

La relevancia del artefacto es doble: por un lado, explora si el cómputo recurrente adicional en capas intermedias mejora la eficiencia de tokens en tareas de razonamiento y código; por otro, empaqueta todo el entorno necesario (pesos, parche, lanzadores y trazas de prueba) para ejecutarlo en GPUs de consumo con 24 GB de VRAM. Los resultados publicados son preliminares y mixtos: una mejora del 3,7 % en tokens generados en una reparación de código, pero un rendimiento inferior al modelo de una sola pasada en GPQA Diamond sin modo de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención QSA + Gated DeltaNet) con bucle de profundidad recurrente en capas 20-23 |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 3B por token (MoE, variante A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (principal); variantes Q3 en otros repositorios del autor |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención QSA (con caché de claves/valores e índice propios) y capas Gated DeltaNet con estado recurrente y convolucional. Sobre esa base, el parche de Shokou1 introduce una recurrencia de profundidad: el bloque de cuatro capas en los índices 20 a 23 se ejecuta tres veces, de modo que el grafo completo realiza 48 pasos de capa mientras conserva los 40 conjuntos de parámetros originales. Cada pasada adicional mantiene su propia caché de atención QSA y su propio estado recurrente de Gated DeltaNet, evitando la sobrescritura directa de estados ocultos que, según el informe de GLM-5.4, puede amplificar las normas de activación.

No hay entrenamiento adicional: los pesos de Qwen4 se congelan y la modificación es puramente de inferencia. La variante 2x incorpora un coeficiente de escritura fija, mientras que la 3x ejecuta el bloque a plena intensidad tres veces. El paquete incluye una cabeza MTP (multi-token prediction) del modelo original, aunque la configuración 3x desactiva la decodificación especulativa y usa decodificación convencional. El autor referencia el artículo "Give the Drafter a Second Chance to Guess" (arXiv:2611.05724) como línea de trabajo futuro sobre reconsideración paralela de candidatos.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think), desactivable para respuestas directas.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base multimodal.
- Generación y reparación de código, con trazas de prueba sobre un caso real de corrección de bugs en MSW.
- Razonamiento matemático y de sentido común, evaluado en GPQA Diamond en la documentación del autor.
- Soporte de decodificación especulativa mediante cabeza MTP, disponible pero desactivada en la configuración 3x publicada.
- Inferencia local en llama.cpp con parche específico y scripts de lanzamiento incluidos.

## Casos de uso

- Reparación de código en producción: el modelo puede recibir fragmentos de código, aserciones fallidas y trazas de error para proponer parches ejecutables, como demuestra el caso de MSW v2.11.0 donde generó una línea correctiva (`this.resolverIterator.return?.()`) validada con Vitest.
- Asistencia a desarrolladores en local: al caber en 24 GB de VRAM con cuantización Q4_K_M, permite desplegar un MoE de 55B en estaciones de trabajo con una sola GPU de consumo, sin depender de servicios en la nube.
- Investigación sobre eficiencia de cómputo: sirve como banco de pruebas para estudiar si el cómputo recurrente en capas intermedias reduce el número de tokens necesarios en tareas de razonamiento, con trazas y hashes de verificación publicados.
- Evaluación comparativa de arquitecturas híbridas: útil para equipos que investigan atención lineal, Gated DeltaNet y recurrencia de profundidad frente a transformers densos convencionales.
- Procesamiento multimodal local: el pipeline image-text-to-text permite tareas de descripción de imágenes o respuesta a preguntas visuales en entornos sin conectividad.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite probar técnicas de aceleración de inferencia sobre un modelo MoE cuantizado.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor corresponden a dos evaluaciones concretas, no a benchmarks estándar completos.

| Evaluacion | 1x (original) | 3x (bucle) | Notas |
|---|---:|---:|---|
| Reparación de código MSW (tests Vitest) | 6/6 | 6/6 | Mismo resultado en ambos |
| Tokens generados en reparación (con razonamiento) | 8.888 | 8.557 | Reducción del 3,7 % (331 tokens) |
| Tiempo de generación en reparación | 88,25 s | 87,76 s | Prácticamente idéntico |
| Velocidad de decodificación | 100,7 tok/s | No disponible | Medido en el caso 1x |
| GPQA Diamond directo, sin pensamiento (156 de 198 preguntas emparejadas) | 66 aciertos | 54 aciertos | El bucle 3x rinde peor |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. El propio autor indica que las pruebas con modo de pensamiento largo en GPQA están pendientes.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB para la cuantización Q4_K_M, según la etiqueta `24gb-vram` del repositorio y un tamaño de repo de 37,3 GB (incluye pesos, parche y utilidades).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100. Cabe en GPUs de consumo de gama alta con 24 GB.
- Despliegue: llama.cpp con el parche incluido en el paquete; no es compatible con vLLM, TGI u Ollama sin adaptación, dado que requiere el parche de recurrencia.
- Throughput observado: 100,7 tokens/s en decodificación durante la prueba de reparación de código en el runtime local del autor (hardware no especificado).
- La configuración 3x desactiva la decodificación especulativa MTP; el rendimiento con MTP activo no está documentado para esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 3x-q4 | 55,5B totales, ~3B activos | No disponible | Apache 2.0 | GGUF Q4_K_M | Bucle recurrente en capas 20-23, parche llama.cpp |
| Qwen4-35B-A3B (original) | 55,5B totales, ~3B activos | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo base sin modificar; referencia 1x |
| Looped Qwen4-35B-A3B 2x-q4 | 55,5B totales, ~3B activos | No disponible | Apache 2.0 | GGUF Q4_K_M | Variante con dos pasadas y coeficiente de escritura fija |
| GLM-5.4 (referencia metodológica) | No disponible | No disponible | No disponible | No disponible | Repite 28 capas intermedias con entrenamiento continuo y puertas por token |

## Limitaciones y advertencias

- Resultados preliminares y de un único caso: la mejora del 3,7 % en tokens proviene de una sola reparación de código, sin significación estadística publicada.
- Rendimiento inferior en GPQA Diamond sin pensamiento: 54 aciertos frente a 66 del modelo 1x en 156 preguntas emparejadas, lo que sugiere que el bucle puede degradar el razonamiento directo.
- Pesos congelados: no hay entrenamiento de las pasadas adicionales, a diferencia de GLM-5.4, que aprende puertas de escritura por token; esto limita la ganancia potencial.
- Requiere un parche específico de llama.cpp: no funciona con runtimes estándar sin modificación, lo que complica el despliegue en producción.
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano.
- Contexto máximo no documentado en la información disponible.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente en esta variante.
- La cabeza MTP incluida no se usa en la configuración 3x publicada; su comportamiento con decodificación especulativa está sin verificar.
- Licencia Apache 2.0 permite uso comercial, pero el parche y los scripts son de un autor independiente sin garantías de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q4
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Informe técnico GLM-5.4 (referencia): https://z.ai/blog/glm-5.4?lang=en
- Artículo "Give the Drafter a Second Chance to Guess": https://arxiv.org/abs/2611.05724
