# sajimechan/qwen3.5-0.8b-rag-sft-v2

## Resumen

sajimechan/qwen3.5-0.8b-rag-sft-v2 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario sajimechan en el contexto del curso "LLM講座2 2026" (asignatura final). El modelo parte del checkpoint Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) y aplica un LoRA entrenado que posteriormente se fusiona con los pesos originales, de modo que la arquitectura resultante es idéntica a la del modelo base.

El objetivo del ajuste es especializar un modelo pequeño (873 millones de parámetros) en tareas de generación aumentada por recuperación (RAG) sobre documentación en japonés, empleando contextos construidos mediante un pipeline de recuperación en dos etapas. El entrenamiento se realizó en dos fases: una primera versión (SFT v1) y esta segunda (SFT v2) que continúa el aprendizaje desde los pesos LoRA de la v1.

La relevancia de esta ficha radica en que documenta un caso de ajuste fino de bajo coste sobre un modelo denso de menos de mil millones de parámetros, con licencia Apache-2.0 y pesos en safetensors, orientado a responder preguntas sobre contextos recuperados en japonés. Es un ejemplo típico de modelo de nicho, con pocas descargas (29) y sin métricas de benchmarks publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-0.8B); no se detalla en la model card |
| Parametros totales | 873.438.784 (dato real de safetensors) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible de forma explicita; el entrenamiento y los datos son en japones |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 873 millones de parámetros. El ajuste se realizó mediante LoRA sobre el checkpoint indicado y, posteriormente, la diferencia aprendida se sumó a los pesos originales, por lo que la estructura final es idéntica a la del modelo base. No se especifican en la información disponible detalles sobre atención, número de capas o dimensión oculta.

El entrenamiento consistió en un SFT con 655 ejemplos de continuación (155 actualizaciones de pesos), partiendo de los pesos LoRA de la versión anterior (sajimechan/qwen3.5-0.8b-rag-sft-v1, revision 61c2ce28da112f8d6f7bc20ff187478cb64673e8). Los contextos de entrenamiento se construyeron con un pipeline de recuperación en dos etapas: BM25 más Ruri, fusión RRF, reranking con Ruri y una segunda etapa de coincidencia por cadena del título del artículo. Los datos provienen de JEMHopQA y JSQuAD/JGLUE (ambos CC BY-SA 4.0, filtrados y reformateados), con contextos tomados de un conjunto de chunks distribuido derivado de Wikipedia en japonés (CC BY-SA 4.0). No se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y respuesta a preguntas sobre contextos recuperados (RAG) en japonés.
- Respuesta extractiva y de razonamiento multi-salto, dado que JEMHopQA incluye preguntas de varios saltos.
- Comprensión lectora sobre pasajes: el modelo está entrenado para localizar y sintetizar información presente en el contexto proporcionado.
- Trabajo con contextos construidos por pipelines de recuperación (BM25, Ruri, RRF, reranking).
- Capacidades multilingües: no documentadas; el ajuste se centra en japonés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Atención al cliente sobre base documental en japonés: el modelo puede recibir pasajes recuperados de una base de conocimiento y redactar respuestas fundamentadas; su tamaño reducido permite desplegarlo en infraestructura modesta.
- Sistemas de preguntas y respuestas sobre Wikipedia japonesa: encaja directamente con el dominio de entrenamiento (JEMHopQA y JSQuAD), por lo que es adecuado para responder consultas factuales y multi-salto sobre artículos.
- Asistente interno de documentación técnica: integrado tras un recuperador BM25 o denso, el modelo sintetiza fragmentos recuperados en respuestas concisas para equipos internos.
- Evaluación de pipelines RAG: sirve como modelo de referencia de bajo coste para medir la calidad de la recuperación y del reranking en experimentos académicos.
- Prototipado rápido en entornos con GPU de consumo: sus 873 millones de parámetros permiten iterar sobre prompts y contextos sin grandes presupuestos de cómputo.
- Filtrado y resumen de pasajes recuperados: puede condensar contextos largos recuperados por el pipeline en respuestas breves antes de pasarlas a un modelo mayor.
- Educación e investigación: reproduce un caso completo de SFT con LoRA sobre un modelo pequeño, útil para cursos y talleres de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,7 GB solo para pesos (873 M parámetros × 2 bytes); en int8, en torno a 0,9 GB; en int4, alrededor de 0,5 GB, más overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, siendo las de gama alta sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más; también es viable en CPU con cuantización.
- Opciones de despliegue: transformers con safetensors; llama.cpp, Ollama o vLLM si se generan pesos GGUF o se adapta el modelo (no se documentan conversiones oficiales).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sajimechan/qwen3.5-0.8b-rag-sft-v2 | 873 M | No disponible | Apache-2.0 | Hugging Face | Ajuste SFT para RAG en japonés |
| Qwen/Qwen3.5-0.8B (base) | ~873 M | No disponible | Apache-2.0 | Hugging Face | Modelo generalista sin ajuste RAG |
| sajimechan/qwen3.5-0.8b-rag-sft-v1 | ~873 M | No disponible | Apache-2.0 | Hugging Face | Versión previa del SFT, punto de partida de la v2 |
| Modelos comparables de ~1B en japonés | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de benchmarks para comparar rendimiento |

## Limitaciones y advertencias

- Modelo de nicho con muy pocas descargas (29) y sin validación externa publicada; su calidad real no está contrastada.
- Entrenado con solo 655 ejemplos y 155 actualizaciones de pesos, lo que limita la generalización y aumenta el riesgo de sobreajuste al formato de los datos.
- Riesgo de alucinación: al ser un modelo pequeño ajustado para responder sobre contextos, puede inventar datos cuando el contexto recuperado no contiene la respuesta.
- Sesgos: los datos provienen de Wikipedia en japonés (CC BY-SA 4.0), por lo que hereda los sesgos de esa fuente y de JEMHopQA/JSQuAD.
- Limitaciones de idioma: el ajuste se centra en japonés; el rendimiento en castellano u otros idiomas no está documentado.
- Restricciones de licencia: el modelo se distribuye como Apache-2.0, pero los datos de entrenamiento son CC BY-SA 4.0 (JEMHopQA, JSQuAD/JGLUE y Wikipedia japonesa), lo que conviene revisar antes de un uso comercial.
- No se documentan longitudes de contexto, cuantizaciones oficiales ni soporte de tool calling, lo que dificulta planificar su integración en producción.
- Para producción se recomienda validar con un conjunto propio y considerar un modelo mayor si se requiere robustez multi-idioma o razonamiento complejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajimechan/qwen3.5-0.8b-rag-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Versión anterior (SFT v1): https://huggingface.co/sajimechan/qwen3.5-0.8b-rag-sft-v1
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
