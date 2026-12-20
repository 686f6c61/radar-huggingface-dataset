# sdkyuan/FWEM-Qwen3.5-4B-v1

## Resumen

FWEM-Qwen3.5-4B-v1 es un conjunto de pesos de memoria externa de pesos rápidos (Fast Weight External Memory, FWEM) desarrollado por sdkyuan (Samuel Yuan, Hongning Wang y Kaku Benti) para el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo de lenguaje completo, sino de un módulo de memoria neuronal de 304,1 millones de parámetros que se acopla al modelo base para ampliar su capacidad de manejo de contexto largo.

El problema que aborda es la degradación del rendimiento de los transformers cuando el contexto crece más allá de la ventana de atención nativa: en lugar de almacenar todo el historial en la KV cache, FWEM introduce pesos rápidos que actúan como memoria asociativa externa, actualizándose durante la inferencia. Esto permite mantener información de interacciones previas con un coste computacional menor que la atención completa sobre contextos muy largos.

Es relevante ahora porque los modelos de 4B parámetros se están convirtiendo en la referencia para despliegue en una sola GPU consumer, y cualquier técnica que extienda su contexto efectivo sin multiplicar la VRAM tiene impacto directo en aplicaciones de agentes, conversaciones multi-turno y análisis de documentos largos. Los pesos se publican bajo licencia MIT, mientras que el código de referencia (repositorio FWEM) se distribuye bajo AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Módulo de memoria externa de pesos rápidos (FWEM) sobre transformer Qwen3.5-4B |
| Parametros totales | 304.071.681 (pesos FWEM); el modelo base Qwen3.5-4B se carga aparte |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base Qwen3.5-4B define la ventana; FWEM la extiende, pero no se especifica cifra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); AGPL-3.0 (código del repositorio FWEM) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FWEM (Fast Weight External Memory) es una técnica de memoria neuronal externa: en lugar de depender únicamente de la atención sobre la KV cache, el modelo mantiene un conjunto de "pesos rápidos" que se actualizan dinámicamente durante el procesamiento de la secuencia y actúan como memoria asociativa recuperable. El módulo publicado contiene 304,1 millones de parámetros entrenados para acoplarse a Qwen/Qwen3.5-4B, que actúa como backbone congelado o parcialmente ajustado.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica la innovación exacta de actualización de pesos rápidos más allá de lo que indica el paper asociado (arXiv:2612.27029). El uso previsto se realiza a través del paquete `fwem` (clase `HarnessConfig` y función `load`), que carga el tokenizador y el runner del modelo base junto con los pesos FWEM.

## Capacidades

- Memoria externa de largo plazo: almacena y recupera información de interacciones previas mediante pesos rápidos actualizados en inferencia.
- Extensión de contexto efectivo sobre Qwen3.5-4B sin requerir atención completa sobre todo el historial.
- Hereda las capacidades del modelo base Qwen3.5-4B (generación de texto, razonamiento, código), aunque la model card no las enumera explícitamente.
- Integración programática mediante el paquete `fwem` (configuración `HarnessConfig`, carga con `load`).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Conversaciones multi-turno de larga duración: FWEM permite retener información de turnos anteriores sin que la KV cache crezca linealmente, útil en asistentes que mantienen sesiones extensas.
- Agentes con memoria persistente: el módulo puede almacenar observaciones y resultados de herramientas entre pasos, reduciendo la necesidad de reinyectar todo el historial en cada iteración.
- Análisis de documentos extensos: al actuar como memoria asociativa, permite consultar fragmentos procesados previamente sin recalcular la atención sobre todo el documento.
- Sistemas de preguntas y respuestas sobre historiales: recuperación de hechos mencionados cientos de turnos atrás en un diálogo o registro.
- Investigación en mecanismos de memoria neuronal: el modelo sirve como banco de pruebas reproducible (pesos MIT, paper y código públicos) para comparar FWEM frente a KV cache, RAG o attention lineal.
- Despliegue en una sola GPU consumer: al añadir solo 304M de parámetros al backbone de 4B, el conjunto cabe en GPUs de 16-24 GB con cuantización adecuada del modelo base (aunque no se publican recetas de cuantización específicas).
- Evaluación comparativa de contexto largo: el paquete `fwem.eval` facilita reproducir experimentos del paper sobre tareas de longitud de contexto extendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, el modelo base Qwen3.5-4B en FP16 requiere aproximadamente 8-9 GB solo para pesos, más la KV cache; los 304M parámetros FWEM añaden unos 0,6 GB en FP16.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el conjunto es viable en RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) y H100.
- GPU consumer: previsiblemente sí en tarjetas de 16-24 GB, siempre que el modelo base se cuantice; no hay confirmación oficial.
- Opciones de despliegue: el autor proporciona el paquete `fwem` (carga vía `HarnessConfig` y `load`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FWEM-Qwen3.5-4B-v1 | 304M (módulo) + Qwen3.5-4B | no disponible | Memoria externa de pesos rápidos | MIT (pesos) / AGPL-3.0 (código) | Hugging Face |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Transformer estándar | según Qwen | Hugging Face |
| Alternativas de memoria externa (p. ej. Memorizing Transformers, Recurrent Memory Transformer) | variable | variable | Memoria neuronal / recurrente | variable | papers y repos |

La comparación directa con otros módulos FWEM no está disponible en la información proporcionada. Frente al modelo base Qwen3.5-4B, FWEM añade 304M parámetros y una capa de memoria asociativa, con el objetivo de mejorar el rendimiento en contextos largos sin cambiar el backbone.

## Limitaciones y advertencias

- Es un módulo de memoria, no un modelo autónomo: requiere cargar Qwen/Qwen3.5-4B como base.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- La longitud de contexto efectiva y el comportamiento en contextos muy largos no están cuantificados en la model card.
- Idiomas soportados no disponibles; dependen del modelo base.
- Licencia dual: los pesos son MIT, pero el código del repositorio FWEM es AGPL-3.0, lo que puede afectar a integraciones en productos propietarios que enlacen con ese código.
- No hay recetas de cuantización publicadas; el despliegue en GPUs consumer requiere validar manualmente el formato y la precisión.
- Modelo con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte comunitario muy limitados.
- No se especifica si el backbone se congela o se ajusta parcialmente durante el entrenamiento de FWEM, lo que afecta a la reproducibilidad de resultados.

## Enlaces

- Hugging Face: https://huggingface.co/sdkyuan/FWEM-Qwen3.5-4B-v1
- Paper (arXiv): https://arxiv.org/abs/2612.27029
- Código (GitHub): https://github.com/sdkyuanpanda/FWEM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
