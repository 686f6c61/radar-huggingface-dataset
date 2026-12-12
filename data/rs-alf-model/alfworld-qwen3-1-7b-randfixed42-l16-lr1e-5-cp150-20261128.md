# RS-ALF-Model/alfworld-qwen3-1.7b-randfixed42-l16-lr1e-5-cp150-20261128

## Resumen

El modelo `alfworld-qwen3-1.7b-randfixed42-l16-lr1e-5-cp150-20261128` es un ajuste fino (fine-tuning) del modelo base Qwen3-1.7B, desarrollado por el usuario RS-ALF-Model y publicado en Hugging Face bajo licencia Apache 2.0. El entrenamiento se ha realizado sobre el entorno ALFWorld, un benchmark de agentes que requiere que el modelo ejecute tareas de manipulación de objetos y navegación en un mundo textual simulado mediante comandos en lenguaje natural. Se trata, por tanto, de un modelo especializado en razonamiento secuencial y planificación de acciones dentro de ese entorno concreto, no de un modelo de propósito general.

El ajuste se ha llevado a cabo mediante una técnica de actualización selectiva de capas: solo se entrenan las proyecciones descendentes (*down-projection*) de un subconjunto de capas del transformer, identificadas en la model card como las capas 1, 4, 5 y 12 (en numeración basada en uno). El resto de los pesos permanecen congelados en FP32 y se reconstruyen a partir del checkpoint base compartido, lo que explica el reducido tamaño del repositorio (0,2 GB) frente a los aproximadamente 3,4 GB que ocuparían los pesos completos en FP16.

El nombre del modelo codifica los hiperparámetros del experimento: semilla fija 42, alcance de 16 capas candidatas, tasa de aprendizaje de 1e-5 y checkpoint final en el paso 150. Es relevante ahora como artefacto de investigación reproducible para estudiar cómo el ajuste selectivo de capas afecta al rendimiento en tareas de agentes, aunque su alcance práctico queda limitado al dominio ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste selectivo de proyecciones down en capas 1, 4, 5 y 12 |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens de prompt y 512 de respuesta (configuracion de evaluacion) |
| Tipos de cuantizacion | No disponible (pesos almacenados en FP32 para las capas entrenadas) |
| Idiomas soportados | No disponible (el modelo base Qwen3 soporta multiples idiomas, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores FP32 retenidos y reconstruccion del base compartido; carga con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parametros. El ajuste fino no actualiza la totalidad de los pesos: se seleccionan 16 capas candidatas y, dentro de ellas, solo se entrenan las proyecciones descendentes de las capas 1, 4, 5 y 12. El resto de los tensores se mantiene congelado en FP32 y se reconstruye exactamente a partir del checkpoint base `RS-ALF-Model/base-alfworld-qwen3-1.7b-cp10`, verificado por hash. Esta estrategia reduce drásticamente el coste de almacenamiento y de cómputo del entrenamiento.

El entrenamiento se realizó en dos fases: pasos 1 a 10 con una tasa de aprendizaje de 1e-6 (calentamiento) y pasos 11 a 150 con 1e-5 (fase dispersa). La evaluación se llevó a cabo en modo *thinking* con decodificación TP2, semillas de generación 42, 43 y 44, sobre los conjuntos seen140 y unseen134 de ALFWorld, con temperatura 0,4, horizonte de 50 pasos e historial de 2 turnos. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá del entorno ALFWorld.

## Capacidades

- Razonamiento secuencial y planificación de acciones en el entorno ALFWorld: el modelo genera comandos de navegación y manipulación de objetos para completar tareas.
- Generación de texto en modo *thinking* (etiquetas think), tal como se emplea en la evaluación.
- Ejecución de tareas multi-paso con historial de 2 turnos y horizonte de 50 acciones.
- Ajuste especializado en un subconjunto de capas, lo que permite estudiar el efecto del entrenamiento selectivo.
- No se documentan capacidades de tool calling, visión, audio ni agentes generales fuera de ALFWorld.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste selectivo de capas: permite analizar cómo la actualización de solo cuatro proyecciones descendentes afecta al rendimiento en tareas de agentes, comparando con el modelo base y con ajustes completos.
- Reproducción de experimentos de agentes en ALFWorld: el checkpoint final en el paso 150 y las semillas fijas permiten replicar los resultados de evaluación publicados en el repositorio.
- Evaluación de estrategias de entrenamiento con tasas de aprendizaje escalonadas: el esquema de calentamiento (1e-6) y fase dispersa (1e-5) sirve como referencia para diseñar experimentos similares.
- Estudio de eficiencia de almacenamiento: al retener solo tensores FP32 de capas seleccionadas y reconstruir el base por hash, el modelo es útil para investigar técnicas de compresión y reconstrucción de checkpoints.
- Benchmarking de agentes en entornos textuales: puede emplearse como línea base especializada en ALFWorld para comparar con otros ajustes del mismo entorno.
- Docencia y experimentación con modelos pequeños: su tamaño de 1,7B y su licencia Apache 2.0 facilitan su uso en entornos académicos con recursos limitados para estudiar fine-tuning selectivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los resultados y los registros por pregunta se encuentran en el directorio `evaluation/` del repositorio, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1,7B, en FP16 requiere aproximadamente 3,4 GB; en cuantización de 8 bits, unos 1,7 GB; en 4 bits, alrededor de 1 GB. No se dispone de datos específicos de cuantización para este checkpoint.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo en FP16; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento o evaluación con lotes grandes se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: el checkpoint requiere reconstrucción del base compartido y carga con `torch.load(..., weights_only=True)`; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI. Para inferencia estándar puede exportarse a safetensors una vez reconstruido.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld-qwen3-1.7b-randfixed42-l16-lr1e-5-cp150-20261128 | 1,7B | 2048 prompt / 512 respuesta | No disponible | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,7B | No disponible en la informacion | No disponible | Apache 2.0 | Hugging Face |
| Modelos especializados en ALFWorld de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en el entorno ALFWorld; su rendimiento fuera de ese dominio no está documentado y probablemente sea limitado.
- Al entrenarse solo las proyecciones descendentes de cuatro capas, la capacidad de adaptación es restringida en comparación con un ajuste completo.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en la generación de comandos de acción no válidos en el entorno.
- No se documentan sesgos conocidos, pero el modelo base Qwen3 puede presentar sesgos heredados.
- Limitaciones de idioma: la model card no especifica idiomas soportados; el entrenamiento en ALFWorld se realiza en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B puede tener sus propias condiciones que deben verificarse.
- El repositorio no incluye los pesos completos: requiere reconstruir el modelo a partir del checkpoint base compartido y verificar el hash, lo que añade complejidad al despliegue en producción.
- No se han publicado métricas de rendimiento en la información disponible, lo que impide evaluar su calidad relativa frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/RS-ALF-Model/alfworld-qwen3-1.7b-randfixed42-l16-lr1e-5-cp150-20261128
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint base compartido: https://huggingface.co/RS-ALF-Model/base-alfworld-qwen3-1.7b-cp10
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
