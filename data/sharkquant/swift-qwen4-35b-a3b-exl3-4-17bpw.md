# SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw

## Resumen

Swift-Qwen4-35B-A3B-EXL3-4.17bpw es una cuantización EXL3 de 4,17 bits por peso (bpw) del modelo Swift-Qwen4-35B-A3B de UkisAI, que a su vez es un fine-tune de Qwen4-35B-A3B. La publica SharkQuant y está pensada para servir el modelo en una única GPU de 32 GB, concretamente en una Intel Arc Pro B70 (arquitectura Battlemage), mediante el motor de inferencia xe-serve con decodificación especulativa Glimpse.

El modelo es un transformer MoE (mixture of experts) con una rama de visión y capacidad de tool calling, orientado a cargas de trabajo conversacionales multi-cliente. La cuantización híbrida asigna 4 bits a los expertos enrutados, 8 bits al backbone de atención y expertos compartidos, y 5 bits a la cabeza del modelo de lenguaje, con una media de 4,16868 bpw en el decodificador. No se realizó entrenamiento adicional durante la cuantización.

Su relevancia radica en que demuestra que un MoE de este tamaño puede servir 16 flujos concurrentes en una sola GPU de consumo profesional de 32 GB, alcanzando 670,7 tokens/s combinados y 42,2 tokens/s para el cliente mediano, con cero errores en 164 lotes cronometrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Gated DeltaNet, rama de visión y cabeza de lenguaje |
| Parametros totales | 10.090.264.192 (según metadatos del Hub) |
| Parametros activos | No disponible (el nombre indica A3B, pero no se detalla el número exacto de parámetros activos) |
| Longitud de contexto | 524.288 tokens compartidos en el pool de contexto durante las pruebas de serving; contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 híbrida: 4 bits en expertos enrutados, 8 bits en atención y expertos compartidos, 5 bits en la cabeza LM; media de 4,16868 bpw en el decodificador |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mixture of experts. Swift-Qwen4-35B-A3B es un fine-tune de UkisAI sobre ese base, y esta versión es una conversión directa de los pesos BF16 de Swift a EXL3 mediante ExLlamaV3, sin entrenamiento adicional. La arquitectura incluye capas Gated DeltaNet, que en la serie Mako de SharkQuant se sustituyen por variantes propias, lo que confirma que forman parte del diseño original.

La cuantización emplea una asignación de precisión diferenciada por componente: 4 bits para los expertos enrutados (la mayor parte del peso), 8 bits para el backbone de atención y los expertos compartidos, y 5 bits para la cabeza del modelo de lenguaje. El resultado es una media de 4,16868 bits por peso en el decodificador. El modelo incluye una rama de visión (pipeline image-text-to-text) y soporte de tool calling. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imágenes y texto (pipeline image-text-to-text, rama de visión).
- Tool calling y function calling: la model card reporta que ambas builds pasaron el 100% de las comprobaciones de herramientas simuladas en dos turnos.
- Razonamiento multi-paso y uso como agente, con modo de pensamiento desactivable (las pruebas de serving se hicieron con thinking off).
- Decodificación especulativa mediante Glimpse v1 con drafting adaptativo de hasta 7 tokens.
- Capacidades multilingües: no disponible.
- Capacidades de código y matemáticas: no disponibles en la información proporcionada.

## Casos de uso

- Serving multi-cliente en una sola GPU de 32 GB: con xe-serve y Glimpse, el modelo atiende 16 flujos concurrentes con 670,7 tokens/s combinados y 42,2 tokens/s para el cliente mediano, lo que lo hace adecuado para endpoints de chat con varios usuarios simultáneos en hardware de gama profesional.
- Atención al cliente automatizada: el pool de contexto compartido de 524.288 tokens permite mantener conversaciones largas y multi-turno entre muchos clientes sin recargar el modelo, con la rama de visión para adjuntos de imagen.
- Asistentes con tool calling en producción: el modelo pasa el 100% de las comprobaciones de herramientas simuladas en dos turnos, por lo que puede integrarse en flujos que consultan APIs externas o ejecutan funciones.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer información de capturas, formularios o diagramas junto con texto en un mismo pipeline conversacional.
- Despliegue en entornos con GPU Intel Arc: es una de las pocas cuantizaciones EXL3 optimizadas y verificadas para Intel Arc Pro B70 (Battlemage), lo que permite servir MoE de 35B en hardware Intel sin GPU NVIDIA.
- Inferencia de baja latencia para un solo usuario: un cliente único alcanza 211,5 tokens/s con 1.024 tokens de salida, adecuado para aplicaciones interactivas donde prima la respuesta rápida.
- Evaluación de cuantizaciones y motores: sirve como baseline Swift para comparar con las variantes Mako Pro y Mako Speed de la misma colección, útil para decidir qué checkpoint desplegar.

## Benchmarks y rendimiento

Rendimiento de serving medido en una Intel Arc Pro B70 (32 GB) con xe-serve y Glimpse v1, 1.024 tokens por cliente, thinking off, KV en INT8 y pool de contexto compartido de 524.288 tokens (15 de diciembre de 2026):

| Clientes | v0.15.0 combinado (tok/s) | RC4 combinado (tok/s) | v0.15.0 mediana por flujo (tok/s) | v0.15.0 placa (J/token) |
|---:|---:|---:|---:|---:|
| 1 | 211,5 | 222,0 | 211,7 | 1,074 |
| 2 | 243,1 | 244,0 | 130,7 | 1,036 |
| 4 | 404,5 | 402,8 | 111,2 | 0,637 |
| 8 | 534,5 | 540,5 | 69,7 | 0,482 |
| 9 | 496,1 | 496,5 | 55,4 | 0,517 |
| 12 | 581,2 | 580,7 | 48,7 | 0,453 |
| 16 | 670,7 | 669,8 | 42,2 | 0,396 |

Datos adicionales: con 256 tokens por cliente, un cliente alcanzó 177,0 tok/s en v0.15.0 y 163,9 tok/s en RC4. En 16 clientes, v0.15.0 generó 65.536 tokens en 97,71 segundos. La diferencia entre builds fue del 0,13%, menor que la variación entre lotes; RC4 logró el mejor lote individual con 679,7 tok/s frente a 677,0 en v0.15.0. Los borradores aceptados aportaron el 43,6% de la salida con 8 clientes, el 0,6% con 9 y el 0,28% con 16. En total, 164 lotes cronometrados completaron 831.488 tokens de salida con cero errores y cero tokens de prompt en caché. Una comprobación greedy inicial coincidió solo en el 18,75% de las respuestas entre builds con presupuestos de caché distintos; con ambas cachés activas, la coincidencia fue del 100% en hash de texto visible y número de tokens.

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible; los datos anteriores son de serving, no de exactitud frente al Swift BF16 original.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 41,1 GB en disco, pero el modelo está diseñado para caber en una GPU de 32 GB (Intel Arc Pro B70) gracias a la cuantización de 4,17 bpw y al pool de contexto compartido.
- GPU recomendadas: Intel Arc Pro B70 (Battlemage, 32 GB) es el hardware de referencia con resultados publicados; para GPUs NVIDIA no hay datos específicos en la información proporcionada.
- Cabe en GPU de consumo: sí, en una Arc Pro B70 de 32 GB; no hay datos sobre GPUs de consumo de 24 GB o menos.
- Opciones de despliegue: xe-serve (con Glimpse v1 para decodificación especulativa) y ExLlamaV3 como librería; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 211,5 tok/s con un cliente; 670,7 tok/s combinados con 16 clientes; 42,2 tok/s de mediana por cliente a 16 clientes; 0,396 J/token en placa a 16 clientes.
- Almacenamiento: la tabla PLE externa puede residir en ZFS; una prueba con dataset dedicado de 4 KiB sin comprimir redujo las lecturas físicas de NVMe de 57,97 GiB a 359,8 MiB (unas 165 veces menos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-EXL3-4.17bpw (este) | 10.090.264.192 (metadatos) | 524.288 en pool de serving | 670,7 tok/s combinados a 16 clientes en B70 | Apache 2.0 | Hugging Face, 216 descargas, 2 likes |
| Mako Pro Qwen4-35B-A3B EXL3 4.17bpw | No disponible | No disponible | No disponible | No disponible | Colección SharkQuant en Hugging Face |
| Mako Speed Qwen4-35B-A3B EXL3 4.17bpw | No disponible | No disponible | No disponible | No disponible | Colección SharkQuant en Hugging Face |
| Swift-Qwen4-35B-A3B (BF16, UkisAI) | No disponible | No disponible | No disponible | No disponible | Hugging Face, checkpoint base |

Las variantes Mako Pro y Mako Speed mantienen los pesos de atención y expertos de Swift y sustituyen las capas Gated DeltaNet, por lo que son la comparación natural dentro de la misma colección. No hay datos de rendimiento ni de precisión de esas variantes en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks de precisión frente al Swift BF16 original; los datos disponibles son exclusivamente de serving, por lo que la pérdida de calidad por la cuantización de 4,17 bpw no está cuantificada.
- El rendimiento medido corresponde a una Intel Arc Pro B70 con xe-serve y Glimpse; extrapolar a otras GPUs o motores no está respaldado por datos.
- La caída de rendimiento con 9 clientes (496,1 tok/s frente a 534,5 con 8) se debe a que el planificador EXL3 cambia a decodificación por lotes convencional por encima de 8 slots elegibles, reduciendo la aportación de los borradores especulativos al 0,6%.
- Una comprobación greedy inicial mostró solo un 18,75% de coincidencia entre builds con presupuestos de caché distintos; la causa de esa diferencia de arranque sigue abierta según el autor.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero se aplica sobre un fine-tune cuyo modelo base y datos de entrenamiento no están detallados en la información disponible.
- El modelo se publicó en diciembre de 2026 y tiene muy poca tracción (216 descargas, 2 likes); no hay evidencia de uso en producción fuera de las pruebas del autor.
- El tamaño del repositorio (41,1 GB) y la necesidad de una GPU de 32 GB limitan el despliegue a hardware específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/b4be5d497ee6c2ac6312aa32f88fdfead364422e
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mako Pro Qwen4-35B-A3B EXL3 4.17bpw: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw
- Mako Speed Qwen4-35B-A3B EXL3 4.17bpw: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw
- Colección SharkQuant Mako Qwen4 Fusion Series: https://huggingface.co/collections/SharkQuant/sharkquant-mako-qwen4-fusion-series-6b254d8cd4b4c1d0ded8c41c
- Glimpse v1 (drafting): https://huggingface.co/SergiioB/Glimpse-Qwen4-35B-A3B/tree/8b259dd604d7c5141ac29b0c4c860921f85565d6
- Guía de hardware de xe-serve v0.15.0: https://github.com/SergiioB/xe-serve/blob/v0.15.0/docs/HARDWARE-SETUP-GUIDE.md
- Resultados de serving en B70: benchmarks/b70/README.md (dentro del repositorio del modelo)
- CSV por lote: benchmarks/b70/batches.csv
- CSV agregado: benchmarks/b70/profiles.csv
- Prompts de prueba: benchmarks/b70/prompts.json
- Issue de xe-serve con la ejecución RC4: https://github.com/SergiioB/xe-serve/issues/163
- Issue de xe-serve sobre almacenamiento ZFS: https://github.com/SergiioB/xe-serve/issues/93
- PR de xe-serve sobre almacenamiento ZFS: https://github.com/SergiioB/xe-serve/pull/138
