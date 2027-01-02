# Xylolabs/Qwen3.5-2B-Uncensored-EXL3-4.0bpw

## Resumen

Xylolabs/Qwen3.5-2B-Uncensored-EXL3-4.0bpw es una cuantización EXL3 de 4,0 bits por peso (bpw) de un derivado "abliterated" y sin censura del modelo Qwen3.5-2B, desarrollado por el usuario Xylolabs. El modelo base es Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 de Alibaba, aquí modificado para eliminar los mecanismos de rechazo (abliteration) y redistribuido en formato EXL3 para inferencia con ExLlamaV3. La pipeline declarada es image-text-to-text, lo que indica que el modelo base conserva capacidades de visión, y el repositorio ocupa 2,5 GB con 1.263.342.400 parámetros en los metadatos del Hub.

Su relevancia es acotada pero específica: ofrece un modelo pequeño (2B de clase) con ventana de contexto amplia (heredada del base, aunque no se detalla en la información disponible), cuantizado agresivamente a 4,0 bpw para reducir el consumo de VRAM y ejecutarse en GPUs de consumo. La licencia Apache-2.0 del base se mantiene, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face. No se dispone de datos públicos de benchmarks ni de descargas (0 descargas, 0 likes en el momento de la ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, arquitectura Qwen3.5; detalles internos del base no disponibles) |
| Parametros totales | 1.263.342.400 (metadatos del Hub); el modelo base Qwen3.5-2B tiene ~2B nominales |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4.0 bpw (cuantización de 4 bits por peso en formato ExLlamaV3) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo es una cuantización EXL3 a 4,0 bits por peso de un checkpoint derivado de Qwen/Qwen3.5-2B mediante una técnica de abliteration, que modifica los pesos del modelo base para suprimir la tendencia a rechazar peticiones. La arquitectura subyacente es la de Qwen3.5-2B (transformador denso de la familia Qwen3.5), con 1.263.342.400 parámetros reportados en los metadatos del Hub. Al tratarse de un tag image-text-to-text, el modelo base incorpora un componente de visión, aunque no se detalla la arquitectura exacta del proyector multimodal en la información disponible.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO en el modelo base. La modificación por el autor (abliteration y cuantización EXL3 a 4,0 bpw) se aplicó sobre el checkpoint de Qwen/Qwen3.5-2B, pero no se documentan en la información proporcionada los detalles del procedimiento, el impacto en los pesos ni métricas de degradación respecto al modelo original. El formato EXL3 está diseñado para ejecutarse con ExLlamaV3, con kernels optimizados para cuantización de 4 bits.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas de Qwen3.5-2B.
- Capacidad de visión (pipeline image-text-to-text), presumiblemente heredada del modelo base.
- "Uncensored" / abliterated: se ha reducido la tendencia a rechazar solicitudes, según los tags del repositorio.
- Razonamiento y capacidades de lenguaje general del modelo base Qwen3.5-2B (sin datos concretos de rendimiento disponibles).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo pensamiento, audio, etc.): no disponible.

## Casos de uso

- Prototipado local en GPU de consumo: al estar cuantizado a 4,0 bpw EXL3 y pesar 2,5 GB en disco, puede cargarse en GPUs con 6-8 GB de VRAM para pruebas de generación de texto con ExLlamaV3.
- Investigación sobre abliteration: útil para estudiar cómo la eliminación de mecanismos de rechazo afecta al comportamiento del modelo en comparación con Qwen3.5-2B, siempre que se acepten las condiciones de acceso.
- Generación creativa sin restricciones: para experimentos de escritura creativa o generación de contenido donde se desea minimizar los rechazos automáticos, aceptando el riesgo de contenido no filtrado.
- Tareas de visión iniciales (image-text-to-text): si el pipeline multimodal se conserva tras la cuantización, puede emplearse para descripción de imágenes en entornos de recursos limitados, aunque no hay datos que confirmen la preservación de la capacidad de visión.
- Evaluación comparativa de cuantizaciones: como referencia para medir la degradación de calidad de EXL3 4,0 bpw frente al checkpoint base cuantizado de otra forma (GGUF, AWQ, etc.).
- Despliegue de bajo consumo en entornos con requisitos de latencia bajos: ExLlamaV3 está optimizado para inferencia local rápida; el tamaño de 2B permite throughput alto en GPUs modestas, aunque no hay cifras publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,5 GB en EXL3 4,0 bpw, por lo que se estima un uso de VRAM de ~3-4 GB incluyendo overhead de contexto y KV cache (estimación orientativa; no hay datos oficiales).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; encajan GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 y superiores. No requiere A100/H100.
- Cabe en GPU de consumo: sí, en la mayoría de GPU con 6 GB o más de VRAM, siempre que el runtime EXL3 esté soportado.
- Opciones de despliegue: ExLlamaV3 (librería declarada); formatos GGUF, llama.cpp, Ollama, vLLM o TGI no están indicados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Uncensored-EXL3-4.0bpw | 1.263.342.400 (metadatos) | no disponible | no disponible | apache-2.0 | Gated en HF |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible en esta ficha | no disponible en esta ficha | apache-2.0 | Público en HF |
| Otras cuantizaciones de Qwen3.5-2B (GGUF, AWQ) | ~2B | no disponible | no disponible | apache-2.0 | No verificado |

No se dispone de datos de rendimiento para ninguna de las alternativas en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): el repositorio requiere aceptar condiciones en Hugging Face antes de descargar.
- Al ser un modelo abliterated, se eliminan mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o dañino sin filtrado; no se recomienda su uso en aplicaciones orientadas al público sin capas de seguridad adicionales.
- Riesgo de alucinación propio de un modelo de 2B, potencialmente acentuado por la cuantización EXL3 a 4,0 bpw.
- No hay datos sobre idiomas soportados, contexto ni benchmarks; cualquier decisión en producción debe validarse empíricamente.
- Licencia Apache-2.0 del base, pero las modificaciones de abliteration pueden tener implicaciones éticas y legales según el uso previsto.
- Un tamaño cuantizado de 4,0 bpw puede degradar la calidad frente al modelo base en tareas de razonamiento y matemáticas; no se han publicado métricas de degradación.
- Sin datos de descargas ni de uso comunitario (0 descargas, 0 likes en el momento de la ficha), sin validación externa aparente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Uncensored-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Librería ExLlamaV3: no disponible en la información proporcionada
