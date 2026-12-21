# tahamajs/bert-minimal-nova-sst2

## Resumen

`bert-minimal-nova-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 millones de parámetros) en el que el autor, Taha Majlesi (Hoosha AI), ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `minimal_nova` de su librería NeuralOps, con complejidad efectiva O(N) u O(N log N) frente a la O(N²) de la multi-head attention estándar. El modelo se ha destilado con el protocolo de destilación por representaciones cacheadas de NeuralOps sobre la tarea SST-2 del benchmark GLUE, partiendo de un estudiante inicialmente sin calibrar (51,38 % de precisión) hasta alcanzar un 90,02 % en el split de validación.

El interés práctico del repositorio es doble: por un lado, demuestra que es posible recuperar casi todo el rendimiento del profesor (91,63 %) con atención subcuadrática y solo 268 pasos de optimización; por otro, introduce un formato de serialización modular que almacena únicamente los pesos de atención y la cabeza de clasificación en FP16 (aproximadamente 55 MB en `attention_weights.safetensors`), reconstruyendo los pesos congelados de BERT-Base en tiempo de carga mediante código remoto.

Se trata de un artefacto de investigación con licencia MIT, librería `neuralops`, 54 descargas y 0 likes en el momento de la consulta. No es un modelo generativo: es un clasificador binario de frases en inglés pensado para validar la arquitectura de atención, no para despliegues de chat o razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `minimal_nova` (subcuadrática) en las 12 capas |
| Parámetros totales | 110 M (base BERT-Base); ~55 MB de pesos de atención y cabeza en FP16 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de BERT-Base, típicamente 512 tokens) |
| Tipos de cuantización | FP16 (formato de serialización `attention_only_fp16`); no se documentan otras |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (solo atención + cabeza); pesos base cargados desde `bert-base-uncased` |
| Librería | `neuralops` (requiere `trust_remote_code=True` en Transformers) |
| Tarea | Clasificación de texto (sentimiento binario, SST-2) |
| Tamaño del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 millones de parámetros. En cada capa, los bloques de self-attention softmax cuadrática se reemplazan por el mecanismo `minimal_nova`, que según la model card ofrece una complejidad operativa efectiva de O(N) u O(N log N). No se detallan en la información disponible las operaciones concretas del mecanismo (kernel, low-rank, linealización o híbrido), por lo que ese nivel de detalle queda como no disponible.

El entrenamiento se realizó con el protocolo de destilación por representaciones cacheadas de NeuralOps, que evita reservar VRAM para el profesor almacenando las representaciones offline. El proceso se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB y constó de dos etapas: alineamiento de subespacio oculto y, después, KL sobre logits más entropía cruzada de la tarea. En total fueron 268 pasos de optimización en 49,8 segundos, con un throughput efectivo de 44.098,4 tokens por segundo y un pico de VRAM de 23.021 MB. El estudiante previo a la destilación obtenía un 51,38 % de precisión en SST-2 (prácticamente azar), y tras la destilación alcanzó el 90,02 %, frente al 91,63 % del profesor `bert-base-uncased`.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en frases en inglés, con salida de logits de dos clases.
- Extracción de representaciones contextuales de frases mediante el encoder BERT subyacente.
- Atención subcuadrática que, en teoría, permite procesar secuencias más largas con menor coste que la atención cuadrática estándar.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Multilingüismo: solo inglés; no se documenta soporte para otros idiomas.
- Carga modular: los pesos de atención se aplican sobre los pesos congelados de `bert-base-uncased` en tiempo de carga.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica frases cortas en inglés con un 90,02 % de precisión en SST-2 y un footprint de 55 MB, lo que permite desplegarlo en contenedores pequeños para filtrar opiniones antes de un pipeline de analítica.
- Moderación de comentarios en foros en inglés: como clasificador binario de polaridad, puede marcar mensajes negativos o potencialmente tóxicos en una primera pasada de bajo coste, dejando la decisión final a un modelo mayor.
- Investigación en atención subcuadrática: sirve como punto de partida reproducible para comparar `minimal_nova` con atención cuadrática en tareas GLUE y medir la degradación real al sustituir el mecanismo.
- Destilación sobre hardware de consumo: el protocolo de representaciones cacheadas permite reproducir el entrenamiento en una RTX 3090 con 24 GB, útil para laboratorios con presupuesto limitado que quieran validar técnicas de destilación.
- Evaluación de formatos modulares de pesos: el repositorio demuestra un esquema de serialización `attention_only_fp16` que reduce el artefacto a ~55 MB, útil para estudiar distribución eficiente de checkpoints en hubs.
- Clasificación de polaridad en pipelines de monitorización de marca: integrado como paso previo en un sistema de alertas que procesa menciones en inglés y decide qué casos escalar a revisión humana.
- Benchmark de referencia para GLUE SST-2: al publicar métricas comparadas con el profesor, puede usarse como línea base en experimentos de eficiencia de atención.

## Benchmarks y rendimiento

Evaluación en el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`minimal_nova`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Precisión SST-2 | 91,63 % | 51,38 % | 90,02 % | +38,65 % |
| Entropía cruzada de validación | 0,2428 | Sin calibrar | 0,3186 | Convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de atención ocupa ~55 MB en FP16; los pesos base de BERT-Base (110 M de parámetros) suman alrededor de 220 MB en FP16 o 440 MB en FP32, por lo que la inferencia completa cabe en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de 23.021 MB durante la destilación (no durante la inferencia).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; la API `neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo se reporta el throughput de entrenamiento (44.098,4 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-minimal-nova-sst2` | 110 M (base) + ~55 MB de atención | No disponible | 90,02 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens (típico) | 91,63 % | Apache 2.0 (según BERT original) | Hugging Face, estándar |
| Clasificadores BERT fine-tuned en SST-2 | 110 M | 512 tokens (típico) | ~92-93 % (referencia habitual de la literatura) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de BERT-Base porque la información disponible no incluye otros modelos de atención subcuadrática con los que contrastar. El modelo destilado pierde 1,61 puntos porcentuales de precisión frente al profesor a cambio de un mecanismo de atención de menor complejidad asintótica.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en inglés; no es un modelo generativo ni un asistente conversacional.
- La evaluación se limita a 872 muestras del split de validación de SST-2; no hay resultados en otros conjuntos ni en dominios fuera de reseñas.
- La entropía cruzada del estudiante (0,3186) es peor que la del profesor (0,2428), lo que sugiere logits menos calibrados aunque la precisión sea cercana.
- El estudiante pre-destilación estaba sin calibrar (51,38 % de precisión), lo que indica que el mecanismo `minimal_nova` no funciona sin el proceso de destilación.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código remoto del autor en producción.
- El formato modular carga pesos base desde `bert-base-uncased` en tiempo de ejecución; si ese modelo base cambia o no está disponible, la carga puede fallar.
- No se documentan sesgos específicos ni riesgos de alucinación (no aplica a un clasificador), pero al heredar el vocabulario y los datos de BERT-Base puede reflejar sesgos de género, raza o dominio presentes en el corpus original.
- Licencia MIT: permite uso comercial, pero la ausencia de benchmarks adicionales y el bajo número de descargas (54) desaconsejan su uso en producción sin validación propia.
- El autor publica dos citas distintas con años 2026 y organizaciones diferentes (NeuralOps y Hoosha AI), lo que conviene verificar antes de citar en trabajos académicos.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-minimal-nova-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Cita alternativa del autor: https://huggingface.co/Hooshaai/bert-minimal-nova-sst2
