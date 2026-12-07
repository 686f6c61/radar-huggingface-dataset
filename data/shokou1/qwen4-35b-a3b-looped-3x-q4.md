# Shokou1/Qwen4-35B-A3B-Looped-3x-Q4

## Resumen

Looped Qwen4-35B-A3B 3x-q4 es una modificación de inferencia sobre el modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Shokou1. No se trata de un modelo reentrenado, sino de un parche de runtime para llama.cpp que ejecuta el bloque de cuatro capas centrales (índices 20 a 23, base cero) tres veces en total, compartiendo los pesos originales congelados y manteniendo cachés de atención y estados recurrentes independientes para cada pasada. El grafo ejecuta así 48 pasos de capa sobre los 40 conjuntos de pesos originales.

La propuesta se inspira en la técnica de repetición de capas intermedias descrita en el informe técnico de GLM-5.4 de Z.ai, adaptada aquí a la arquitectura híbrida de Qwen4, que combina atención QSA y capas Gated DeltaNet. El objetivo declarado es mejorar la eficiencia de tokens en tareas de razonamiento y reparación de código sin reentrenar el modelo base. Es relevante ahora porque demuestra que se puede exprimir capacidad adicional en un MoE cuantizado a Q4_K_M que cabe en 24 GB de VRAM, un umbral crítico para GPUs de consumo.

El paquete se distribuye como GGUF cuantizado Q4_K_M con pesos de texto completos, parche de runtime, lanzadores y trazas de prueba. La evidencia publicada es limitada: un único caso de reparación de código y un subconjunto parcial de GPQA Diamond.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención QSA + Gated DeltaNet) con bucle de runtime sobre capas 20-23 |
| Parametros totales | 55.518.065.792 (según safetensors del modelo base) |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (variantes publicadas: 2x-q4, 3x-q4, 2x-q3, 3x-q3) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con cabecera MTP incluida |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 55.5 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, que combina mecanismos de atención QSA con capas Gated DeltaNet (estado recurrente y convolución). Sobre esa arquitectura, este paquete no reentrena nada: aplica un parche a llama.cpp que repite el bloque de capas 20 a 23 tres veces, compartiendo los pesos congelados del modelo original. Cada pasada adicional mantiene su propia caché de clave/valor e índice de QSA, así como su propio estado recurrente y de convolución de Gated DeltaNet, de modo que las pasadas no comparten estado interno aunque sí pesos.

La innovación es puramente de inferencia: un bucle de profundidad recurrente con pesos compartidos, inspirado en el enfoque de GLM-5.4, que en aquel caso sí implicó entrenamiento continuado con compuertas de escritura por token. Aquí, al no haber entrenamiento, la variante 3x aplica las tres pasadas a plena intensidad sin compuerta de escritura aprendida; la variante 2x ofrece un coeficiente de escritura fijo. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO para el modelo base en la información proporcionada. El paquete incluye una cabecera MTP (multi-token prediction) reutilizable, aunque la configuración 3x desactiva la decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) heredado del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con capacidades de visión.
- Generación y reparación de código, con evidencia limitada en un caso de corrección de bug en JavaScript (MSW).
- Razonamiento matemático y de preguntas de conocimiento (evaluado parcialmente en GPQA Diamond).
- Compatibilidad con endpoints y con el ecosistema llama.cpp.
- Decodificación especulativa MTP disponible en el paquete, aunque desactivada en la configuración 3x.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Reparación de código en producción: el modelo puede recibir un fallo de test y fragmentos de código, y proponer un parche. La evidencia del autor muestra una reducción del 3.7% en tokens generados frente a la pasada única en un caso de MSW, lo que resulta útil en pipelines donde el coste por token importa.
- Asistencia a desarrolladores en local: al caber en 24 GB de VRAM en Q4_K_M, permite desplegar un MoE de 55B en una estación de trabajo con GPU de consumo para tareas de autocompletado y revisión de código.
- Razonamiento con modo de pensamiento: adecuado para problemas que requieren cadena de razonamiento larga, aunque el bucle 3x mostró un rendimiento inferior al de una pasada en GPQA Diamond sin modo de pensamiento (54 frente a 66 aciertos sobre 156 preguntas emparejadas).
- Análisis de documentos con imagen: gracias al pipeline image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto a texto, en inglés o chino.
- Investigación sobre eficiencia de inferencia: sirve como banco de pruebas para estudiar el efecto del bucle de profundidad recurrente con pesos congelados en modelos MoE cuantizados.
- Despliegue en entornos con restricciones de hardware: la cuantización Q4_K_M y el soporte de llama.cpp permiten ejecución en GPUs de 24 GB sin necesidad de infraestructura de centro de datos.
- Experimentación académica: el paquete incluye trazas, hashes de pesos y datos de verificación que facilitan la reproducibilidad de estudios sobre repetición de capas.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor se refieren a un caso de reparación de código y a un subconjunto de GPQA Diamond. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

| Benchmark | Original 1x | Looped 3x |
|---|---|---|
| Reparación de código MSW (tests Vitest) | 6/6 | 6/6 |
| Tokens generados (incluye razonamiento) | 8.888 | 8.557 |
| Tiempo de generación | 88,25 s | 87,76 s |
| Velocidad de decodificación | 100,7 token/s | no disponible |
| GPQA Diamond (sin modo de pensamiento, 156 de 198 preguntas emparejadas) | 66 aciertos | 54 aciertos |

El autor indica que las pruebas de GPQA con modo de pensamiento largo en la configuración 3x están pendientes. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el tag del repositorio indica 24 GB de VRAM para la cuantización Q4_K_M, con un tamaño de repo de 37,3 GB que incluye pesos, parche y artefactos auxiliares.
- GPU recomendadas: RTX 4090 (24 GB) para la configuración Q4_K_M; A100 o H100 para mayor margen y contextos más largos; GPUs de 24 GB en general.
- Cabe en GPU de consumo: sí, en RTX 4090 y modelos con 24 GB o más. Las variantes q3 reducen el requisito y podrían caber en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp con el parche incluido en el paquete (obligatorio para activar el bucle), scripts `serve.py` y lanzadores proporcionados. No se documenta soporte nativo en vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: en el caso de prueba publicado, 100,7 token/s de decodificación en la pasada única; el tiempo de generación del bucle 3x fue de 87,76 s frente a 88,25 s del original, prácticamente idéntico.
- Requiere descargar y verificar el GGUF Q4_K_M original desde el repositorio de ggml-org mediante el script incluido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 3x-q4 | 55,5B totales / 3B activos | no disponible | Apache 2.0 | GGUF en HF | Bucle de runtime sobre capas 20-23 |
| Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | no disponible | Apache 2.0 | HF, GGUF | Referencia de una pasada |
| Looped Qwen4-35B-A3B 2x-q4 | 55,5B totales / 3B activos | no disponible | Apache 2.0 | GGUF en HF | Bucle de dos pasadas con escritura fija |
| GLM-5.4 | no disponible | no disponible | no disponible | no disponible | Repite 28 capas intermedias con entrenamiento y compuertas por token |

No se dispone de datos de rendimiento comparables entre estas variantes más allá del caso de reparación de código y el subconjunto de GPQA descritos. La comparación con GLM-5.4 es conceptual, ya que este último entrena el bucle mientras que el presente paquete solo lo aplica en inferencia.

## Limitaciones y advertencias

- La evidencia empírica es muy limitada: un único caso de reparación de código y un subconjunto parcial de GPQA Diamond (156 de 198 preguntas), sin resultados con modo de pensamiento largo.
- En GPQA sin modo de pensamiento, el bucle 3x obtuvo 54 aciertos frente a 66 del modelo de una pasada, lo que sugiere un posible deterioro del razonamiento en ciertas tareas.
- Al no haber entrenamiento del bucle, no existe compuerta de escritura aprendida por token como en GLM-5.4; el autor advierte que sobrescribir estados ocultos entre pasadas puede amplificar las normas de activación.
- El bucle requiere el parche de llama.cpp incluido; no funciona con el runtime estándar ni con otras herramientas de inferencia sin adaptación.
- La decodificación especulativa MTP está desactivada en la configuración 3x, por lo que no se aprovecha esa aceleración.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación inherente al modelo base, no evaluado en la información disponible.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos originales deben verificarse por separado.
- El paquete depende de un GGUF externo alojado en ggml-org, lo que introduce un punto de fallo en la reproducibilidad si ese repositorio cambia.
- No se documenta longitud de contexto ni comportamiento en ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Shokou1/Qwen4-35B-A3B-Looped-3x-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Variante 2x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- Colección: https://huggingface.co/collections/Shokou1/looped-qwen4-35b-a3b-6b14dcff7612721c640595b9
- Página del proyecto (Space): https://huggingface.co/spaces/Shokou1/Looped-Qwen4
- Informe técnico de GLM-5.4: https://z.ai/blog/glm-5.4?lang=en
- Paper Parallel Reconsideration: https://arxiv.org/abs/2611.05724
