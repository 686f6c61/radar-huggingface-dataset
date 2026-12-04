# Vrandan/SpyRL-Qwen3-4B-Writing-tiiny

## Resumen

SpyRL-Qwen3-4B-Writing-tiiny es una copia técnica del modelo SpyRL/SpyRL-Qwen3-4B-Writing, un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 orientado a tareas de escritura. El autor de esta réplica, Vrandan, no introduce ningún cambio en los pesos: únicamente elimina el tensor `lm_head.weight` porque era idéntico byte a byte a `model.embed_tokens.weight` y la configuración ya declara `tie_word_embeddings: true`. El resultado es un modelo funcionalmente idéntico al original, pero con un archivo de pesos más ligero (repo de 8,1 GB frente al original).

El modelo resuelve el mismo problema que el original: generación de texto conversacional con especial énfasis en tareas de redacción, sobre una base Qwen3 de 4.022 millones de parámetros y licencia Apache-2.0. La relevancia de esta copia concreta es logística: está pensada como importación temporal a un dispositivo Tiiny, no como una versión mejorada ni distinta del modelo SpyRL.

Al tratarse de una réplica sin modificación de pesos, todas las capacidades, limitaciones y comportamiento del modelo son las del SpyRL-Qwen3-4B-Writing original, que a su vez hereda la arquitectura y el entrenamiento de Qwen3-4B-Instruct-2507. No hay información pública adicional sobre el proceso de ajuste fino de SpyRL en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; se asume compatibilidad con cuantizaciones estándar de la familia Qwen3, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3 en su variante de 4B parámetros, un transformer decoder-only denso (sin mezcla de expertos). El modelo base es Qwen/Qwen3-4B-Instruct-2507, que aporta el preentrenamiento y el ajuste por instrucciones; sobre él, el equipo SpyRL aplicó un ajuste fino orientado a escritura cuyo detalle (número de tokens, composición del dataset, uso de RLHF/DPO o de las etiquetas think) no está documentado en la información disponible.

La única intervención técnica documentada en esta copia es la eliminación del tensor duplicado `lm_head.weight`, posible porque `tie_word_embeddings: true` hace que la cabeza de salida comparta pesos con los embeddings de entrada. No hay innovaciones adicionales de decodificación, atención lineal ni decodificación especulativa descritas en la model card.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen3-4B-Instruct-2507.
- Redacción y tareas de escritura, objetivo declarado del ajuste fino SpyRL.
- Razonamiento y matemáticas básicas: capacidad esperable por la base Qwen3, aunque no verificada en esta copia.
- Generación de código: capacidad esperable por la base Qwen3, no confirmada específicamente para este ajuste.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas no están listados.
- Modo thinking con etiquetas think: no documentado para este ajuste.
- Visión y audio: no soportados (modelo de solo texto).

## Casos de uso

- Redacción asistida de contenido: el ajuste fino SpyRL está orientado a escritura, por lo que encaja en generación de borradores, reescritura y adaptación de tono en flujos editoriales.
- Asistencia conversacional en producto: al ser un modelo de 4B con licencia Apache-2.0, puede desplegarse en entornos con requisitos de coste y latencia moderados para chat multi-turno.
- Prototipado rápido en investigación: su tamaño permite iterar en una sola GPU consumer, útil para experimentos de evaluación de calidad de escritura.
- Generación de variantes de texto para A/B testing: el modelo puede producir múltiples versiones de un mismo mensaje (marketing, emails, copys) para comparar métricas.
- Resumen y reformulación de documentos: tarea estándar de un modelo instruct de 4B, aplicable a pipelines de preprocesado de contenido.
- Importación en dispositivos Tiiny: este es el propósito explícito de esta copia; sirve como artefacto de despliegue en ese hardware concreto.
- Fine-tuning posterior: al ser Apache-2.0 y estar en safetensors, puede servir de punto de partida para ajustes adicionales en tareas de escritura específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en FP16/BF16 (4.022 millones de parámetros), y en torno a 2,5-3 GB en cuantización de 4 bits (estimación estándar para un modelo de este tamaño, no confirmada por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción en precisión completa; RTX 4090, RTX 3090 o RTX 4080 para FP16 en una sola tarjeta.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8-10 GB de VRAM en FP16; en cuantización de 4 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), y por compatibilidad con safetensors estándar, vLLM y llama.cpp/Ollama previa conversión a GGUF (no confirmado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SpyRL-Qwen3-4B-Writing-tiiny | 4.022 M | no disponible | Apache-2.0 | Copia sin cambios de pesos del SpyRL original |
| SpyRL-Qwen3-4B-Writing | 4.022 M | no disponible | Apache-2.0 | Modelo original; esta copia elimina un tensor duplicado |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | no disponible | Apache-2.0 | Modelo base sin el ajuste de escritura de SpyRL |
| Qwen3-4B (variantes instruct) | ~4.000 M | no disponible | Apache-2.0 | Familia base con capacidades generales de razonamiento y código |

La diferencia práctica entre esta copia y el SpyRL original es únicamente de empaquetado (un tensor menos); en calidad de salida son idénticos. Frente a Qwen3-4B-Instruct-2507, el ajuste SpyRL está especializado en escritura, pero no hay benchmarks que cuantifiquen la mejora.

## Limitaciones y advertencias

- Es una copia temporal para importación en un dispositivo Tiiny; el autor no garantiza mantenimiento ni actualizaciones.
- No hay información sobre sesgos del ajuste fino SpyRL; se heredan los del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinación inherente a un modelo de 4B: menor fiabilidad factual que modelos de mayor tamaño en tareas de conocimiento.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no documentada; no debe asumirse la del Qwen3 original sin confirmación.
- Licencia Apache-2.0 permite uso comercial, pero al ser una réplica de un modelo de terceros conviene conservar la atribución a los autores SpyRL.
- No hay benchmarks publicados que permitan validar el rendimiento en producción.
- El tag `endpoints_compatible` sugiere compatibilidad con inference endpoints, pero no se detalla en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vrandan/SpyRL-Qwen3-4B-Writing-tiiny
- Modelo original SpyRL: https://huggingface.co/SpyRL/SpyRL-Qwen3-4B-Writing
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
