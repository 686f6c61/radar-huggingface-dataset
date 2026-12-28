# Tonykip/of-qwen3-30b-lora-smoke-fp8

## Resumen

of-qwen3-30b-lora-smoke-fp8 es un checkpoint experimental publicado por el usuario Tonykip en Hugging Face, derivado de Qwen/Qwen3-30B-A3B-Instruct-2507. Se trata de una prueba de humo de despliegue (serving path) sobre Nebius Token Factory: un LoRA de atención de rango 8 entrenado durante una época sobre 32 ejemplos de matemáticas, ciencia, Python y respuestas sintéticas con evidencia (OpenFrontier), fusionado en las proyecciones BF16 originales y convertido a FP8 en bloques de 128 × 128. El autor declara explícitamente que no reivindica mejoras de calidad ni de honestidad y que no debe usarse para decisiones en producción.

El modelo conserva la arquitectura Qwen3 MoE del base: 30.532.122.624 parámetros totales según los metadatos del Hub, formato safetensors y licencia Apache 2.0. El repo ocupa 31,2 GB, coherente con el checkpoint FP8 del modelo original. No hay descargas ni likes en el momento de la consulta (0/0), lo que refuerza su carácter de artefacto de prueba más que de release utilizable.

Su relevancia es limitada: sirve como referencia de cómo se integra un adaptador LoRA de atención en un MoE cuantizado a FP8 y cómo se publica un checkpoint con `endpoints_compatible`, pero no aporta capacidades nuevas frente al modelo base. Para casos reales, el punto de partida recomendado sigue siendo Qwen3-30B-A3B-Instruct-2507.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (transformer con mezcla de expertos), según tag `qwen3_moe` |
| Parámetros totales | 30.532.122.624 |
| Parámetros activos | no disponible en la información proporcionada |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | FP8 (bloques 128 × 128 en las proyecciones fusionadas; resto de tensores con valores FP8 del upstream) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-generation |
| Librería | transformers |
| Modelo base | Qwen/Qwen3-30B-A3B-Instruct-2507 |
| Tamaño del repo | 31,2 GB |
| Compatibilidad | `endpoints_compatible` |
| Fecha de creación / actualización | 2026-12-28 / 2026-12-28 |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-30B-A3B-Instruct-2507, un modelo de mezcla de expertos con 30.532.122.624 parámetros totales y el sufijo A3B, que en la nomenclatura de Qwen indica aproximadamente 3.000 millones de parámetros activos por token (dato no desglosado en los metadatos del Hub). Sobre esa base se añadió un adaptador LoRA de atención de rango 8, entrenado durante una sola época con 32 ejemplos seleccionados de matemáticas, ciencia, Python y respuestas sintéticas con evidencia (curated OpenFrontier). El autor indica que la muestra excluyó todos los casos de validación y de benchmarks finales.

El adaptador se fusionó en las proyecciones BF16 originales y se convirtió a FP8 en bloques de 128 × 128; el resto de tensores mantiene los valores FP8 del checkpoint upstream. Las revisiones de origen citadas por el autor son 0d7cf23991f47feeb3a57ecb4c9cee8ea4a17bfe para el modelo original y 5a5a776300a41aaa681dd7ff0106608ef2bc90db para el modelo FP8. No se documentan fases de RLHF, DPO, datos de entrenamiento del base ni innovaciones técnicas propias más allá de la integración del LoRA y el formato FP8.

## Capacidades

- Generación de texto conversacional en tareas generales, heredada del modelo base Qwen3-30B-A3B-Instruct-2507.
- Razonamiento, matemáticas y ciencia parcialmente alineados con los 32 ejemplos usados en el LoRA (sin evidencia cuantitativa de mejora).
- Generación de código, con sesgo hacia Python según los ejemplos de entrenamiento citados.
- Capacidad de respuesta "grounded" en evidencias, según el autor, a partir de respuestas sintéticas de entrenamiento; no hay evaluación que lo respalde.
- No hay documentación de soporte de tool calling, function calling, agentes, modo de razonamiento explícito (etiquetas think) ni multilingüismo en este checkpoint; dependen de lo que ofrezca el base y no se detallan aquí.

## Casos de uso

- Pruebas de integración de endpoints compatibles: verificar que un artefacto con `endpoints_compatible` se sirve correctamente en Nebius Token Factory y en infraestructura compatible con la API de Hugging Face Endpoints.
- Validación de pipelines de cuantización FP8: reproducir la conversión a bloques 128 × 128 de proyecciones fusionadas tras un merge LoRA, útil como referencia técnica para equipos de MLOps.
- Estudios de fusión de adaptadores en modelos MoE: comprobar cómo se comporta el merge de un LoRA de rango 8 sobre las proyecciones de atención del Qwen3-30B-A3B antes y después de cuantizar.
- Benchmark de serving FP8 vs BF16: medir latencia y memoria en una instancia con el checkpoint FP8 (31,2 GB) frente al base en BF16, para planificar despliegues del Qwen3.
- Reproducibilidad de experimentos de bajo coste: como semilla para ampliar el conjunto de 32 ejemplos con datos propios y repetir el entrenamiento del adaptador.
- No se recomienda su uso en atención al cliente, código en producción, agentes ni tareas matemáticas o científicas reales: el autor lo desaconseja expresamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El checkpoint no incluye evaluación de MMLU, HumanEval, GSM8K ni ninguna otra métrica, y el autor declara que no reivindica mejoras de calidad respecto al modelo base.

## Requisitos de hardware

- Pesos en disco y memoria de modelo: 31,2 GB en safetensors FP8, lo que exige GPUs de 40 GB o más para cargar el modelo completo en VRAM con margen para caché KV y activaciones.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L4 no es suficiente; en consumer, solo GPUs de 48 GB o más (por ejemplo RTX A6000 o clases equivalentes) aunque su rendimiento FP8 es limitado.
- Compatibilidad con consumer GPU: no cabe en GPUs de 24 GB (RTX 3090/4090) en FP8 sin offloading o la cuantización adicional a 4 bits.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con la API de inference endpoints por la etiqueta `endpoints_compatible`; vLLM, TGI, llama.cpp y Ollama no están confirmados en la documentación disponible, y llama.cpp/Ollama requerirían conversión a GGUF no proporcionada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonykip/of-qwen3-30b-lora-smoke-fp8 | 30.532.122.624 (FP8) | no disponible | sin benchmarks publicados | Apache 2.0 | 0 descargas, 0 likes |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B totales / A3B activos | no disponible aquí | modelo de referencia del upstream, sin datos citados | Apache 2.0 | modelo base oficial |
| Qwen/Qwen3-30B-A3B FP8 (upstream) | 30B totales, FP8 | no disponible aquí | sin datos citados | Apache 2.0 | referencia FP8 de Qwen |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay otros modelos comparables documentados en la información proporcionada. Conviene señalar que este checkpoint no añade ninguna ventaja medible sobre Qwen3-30B-A3B-Instruct-2507, que es el punto de comparación natural.

## Limitaciones y advertencias

- Artefacto experimental: el autor lo describe como un "deployment test" con 32 ejemplos de entrenamiento; no está destinado a decisiones de producción.
- Sin evaluación: no hay benchmarks, ni particiones de validación, ni evidencias de mejora de calidad u honestidad.
- Sesgos conocidos: no disponible; al ser una derivación con 32 ejemplos, el ajuste puede sobrerrepresentar los estilos y contenidos de los datos OpenFrontier elegidos.
- Riesgo de alucinación: elevado en el sentido de que no hay verificación empírica del comportamiento del adaptador; el propio autor advierte sobre las respuestas "grounded" sintéticas.
- Idiomas: no disponible en los metadatos; no se documenta cobertura multilingüe.
- Contexto: la longitud de contexto no consta en la ficha del checkpoint y debe consultarse en el modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero debe respetarse además la licencia del upstream Qwen3-30B-A3B-Instruct-2507.
- Reproducibilidad: el tamaño muestral (32 ejemplos) y la fusión a FP8 bloque 128 × 128 pueden introducir diferencias de comportamiento frente al base no cuantificado.
- Despliegue: no se proporcionan formatos GGUF ni configuraciones de servidor; la cuantización FP8 exige hardware con soporte de FP8 para aprovecharla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonykip/of-qwen3-30b-lora-smoke-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Organización Tonykip: https://huggingface.co/Tonykip
- Revisión del modelo original citada: 0d7cf23991f47feeb3a57ecb4c9cee8ea4a17bfe
- Revisión del modelo FP8 citada: 5a5a776300a41aaa681dd7ff0106608ef2bc90db
