# prcr98/ruslm-0.5b-moe-rag

## Resumen

RuSLM-0.5B-MoE-RAG es un modelo de lenguaje compacto de 451,4 millones de parámetros desarrollado por el usuario prcr98, especializado en tareas de generación aumentada por recuperación (RAG) y sumarización en ruso. Está construido sobre la arquitectura `Qwen2MoeForCausalLM` con una configuración híbrida que alterna capas densas y capas MoE (Mixture of Experts), con 12 expertos enrutables (top-2 por token) más un experto compartido, lo que resulta en aproximadamente 250 millones de parámetros activos por token.

El modelo ha sido sometido a un proceso de ajuste supervisado (SFT) y a una fase denominada Deep-RAG 4K, con un formato de conversación ChatML y tokens especiales para delimitar documentos (`<|doc_start|>`, `<|doc_end|>`). Su propósito principal es la extracción fiable de hechos a partir de documentos proporcionados en el contexto, la sumarización de fragmentos de hasta 3500 tokens y la reducción de alucinaciones mediante un mecanismo de rechazo explícito cuando la información no está presente en el texto fuente.

Su relevancia radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para pipelines RAG en ruso, con un tokenizador Byte-Level BPE personalizado de 32 768 tokens optimizado para ese idioma, y un contexto máximo de 4096 tokens. El modelo está diseñado para despliegues con recursos limitados, ya que su tamaño en bfloat16 es de aproximadamente 903 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2MoeForCausalLM (transformer híbrido denso/MoE con decoder_sparse_step = 2) |
| Parametros totales | 451.382.272 |
| Parametros activos | ~250M (top-2 de 12 expertos + 1 experto compartido) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en safetensors; se menciona bfloat16 como precisión de referencia) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de transformer con 22 capas de decodificador, de las cuales 11 son capas densas con SwiGLU y 11 son capas MoE. Cada capa MoE dispone de 12 expertos enrutables con selección top-2 por token y un experto compartido permanente. La atención utiliza Grouped-Query Attention con 12 cabezas de consulta y 2 cabezas de clave/valor, junto con codificación posicional RoPE con theta = 100 000. El tokenizador es un Byte-Level BPE personalizado con un vocabulario de 32 768 tokens que incluye tokens especiales de ChatML (`<|im_start|>`, `<|im_end|>`) y de marcado RAG (`<|doc_start|>`, `<|doc_end|>`).

El entrenamiento se realizó en varias etapas: ajuste supervisado (SFT) y una fase posterior denominada Deep-RAG 4K, orientada a la extracción de hechos y la sumarización. Los conjuntos de datos citados en la model card incluyen `HuggingFaceFW/fineweb-2`, `wikimedia/wikipedia`, `RussianNLP/russian_literature`, `kuznetsoffandrey/sberquad`, `IlyaGusev/gazeta`, `IlyaGusev/ru_turbo_saiga` y `Vikhrmodels/GrandMaster-PRO-MAX`. Se menciona el uso del optimizador Muon en las etiquetas del modelo, aunque no se detallan hiperparámetros ni el número total de tokens de entrenamiento. No se indica si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en ruso con formato conversacional ChatML.
- Extracción de hechos y respuesta a preguntas basada estrictamente en un documento proporcionado en el contexto (Open-Book RAG).
- Sumarización de fragmentos de texto de hasta 3500 tokens.
- Mecanismo de rechazo explícito cuando la respuesta no está contenida en el documento fuente (refusal accuracy reportada del 100 % en el conjunto de evaluación interno).
- Soporte de tokens especiales para delimitar documentos (`<|doc_start|>`, `<|doc_end|>`).
- Capacidad de reproducir números, porcentajes y plazos con precisión moderada (Number Exact Match del 57,1 % en la evaluación interna).
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Atención al cliente basada en documentación corporativa**: el modelo puede recibir un fragmento de política interna o contrato y responder preguntas concretas del usuario citando únicamente lo presente en el texto, gracias a su contexto de 4096 tokens y a su mecanismo de rechazo cuando la información no existe.
- **Sumarización de documentos legales y contractuales**: con fragmentos de hasta 3500 tokens, el modelo puede generar resúmenes estructurados de contratos, pliegos o normativas, manteniendo la fidelidad al texto original (Context Grounding reportado del 99,8 %).
- **Pipelines RAG en ruso con recursos limitados**: al ocupar aproximadamente 903 MB en bfloat16, puede desplegarse en una única GPU consumer o incluso en CPU con cuantización, integrándose en sistemas de recuperación documental para responder preguntas sobre manuales técnicos o normativas.
- **Asistencia en consultas sobre documentación técnica**: el modelo puede procesar especificaciones técnicas (por ejemplo, manuales de motores o reglamentos de TI) y responder preguntas sobre plazos, procedimientos o requisitos, con la ventaja de que rechaza preguntas cuya respuesta no esté en el documento.
- **Generación de respuestas verificables en entornos regulados**: en sectores donde las alucinaciones son críticas (legal, sanitario, industrial), el modelo permite auditar que cada afirmación esté respaldada por el documento fuente, gracias a su entrenamiento orientado a la fidelidad contextual.
- **Prototipado rápido de asistentes documentales en ruso**: su licencia Apache 2.0 y su tamaño reducido facilitan la experimentación en entornos de desarrollo sin necesidad de infraestructura de GPU de gama alta.
- **Extracción de datos estructurados de textos**: el modelo puede localizar y reproducir cifras, fechas y cláusulas específicas dentro de un documento, aunque con una precisión numérica moderada que requiere validación posterior.

## Benchmarks y rendimiento

Los resultados provienen de una evaluación interna del autor sobre 15 tareas con 4 tipos de documentos rusos (spravka técnica sobre motores de combustión, contrato de obra, reglamento de TI sobre copias de seguridad y fragmentos de GOST sobre seguridad eléctrica), incluyendo 4 preguntas provocadoras sin respuesta en el texto. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

| Metrica | Valor | Descripcion |
|---|---|---|
| Answer Token F1 | 62,7 % | Intersección de tokens significativos de la respuesta con la referencia |
| Answer ROUGE-L | 58,7 % | Completitud estructural de párrafos y listas |
| Context Grounding | 99,8 % | Proporción de palabras y hechos respaldados por el documento |
| Refusal Accuracy | 100,0 % (4/4) | Rechazo correcto cuando la respuesta no está en el documento |
| Number Exact Match | 57,1 % (8/14) | Precisión en la reproducción de números, porcentajes y plazos |

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 1 GB en bfloat16 (903 MB de pesos más overhead de activaciones y caché KV). En cuantización de 8 bits o 4 bits (si se genera con herramientas externas) podría reducirse por debajo de 500 MB, aunque el autor no distribuye versiones cuantizadas.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM, incluyendo GTX 1650, RTX 3050, RTX 4060 o superiores. También es viable en CPU con llama.cpp si se convierte a GGUF.
- **Cabe en GPU consumer**: sí, en prácticamente cualquier GPU consumer moderna con 2 GB o más de VRAM.
- **Opciones de despliegue**: transformers (según el ejemplo de la model card), vLLM, llama.cpp u Ollama si se convierte a GGUF, y TGI. El modelo está marcado como `endpoints_compatible`.
- **Latencia y throughput estimados**: no disponibles. El autor recomienda generación determinista (`do_sample=False`, `repetition_penalty=1.02–1.03`) para maximizar la precisión.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia de categoría, el modelo compite con otros modelos rusos compactos como ruGPT-3 Small, ruT5 o variantes de Qwen2.5-0.5B ajustadas al ruso, pero no se han encontrado métricas comparativas en la documentación disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RuSLM-0.5B-MoE-RAG | 451,4M (~250M activos) | 4096 | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Idioma único**: el modelo está entrenado exclusivamente en ruso; no se garantiza un rendimiento aceptable en otros idiomas.
- **Contexto limitado**: la ventana máxima es de 4096 tokens, y el autor recomienda documentos de hasta 3500 tokens para sumarización.
- **Riesgo de alucinación**: aunque el mecanismo de rechazo es efectivo en el conjunto de evaluación interno, no hay garantía fuera de ese dominio; se recomienda validación humana en aplicaciones críticas.
- **Precisión numérica moderada**: el Number Exact Match del 57,1 % indica que la reproducción de cifras y plazos puede fallar en casi la mitad de los casos, por lo que requiere verificación.
- **Evaluación limitada**: los benchmarks proceden de un conjunto interno de solo 15 tareas, sin comparación con benchmarks estándar ni con modelos de referencia.
- **Licencia Apache 2.0**: permite uso comercial, pero el usuario debe cumplir las condiciones de atribución y distribución.
- **Sin soporte de herramientas**: no se documenta tool calling, function calling ni capacidades de agente, lo que limita su uso en pipelines que requieran interacción con APIs externas.
- **Formato de pesos**: solo se distribuye en safetensors; para despliegues en llama.cpp u Ollama será necesario convertir a GGUF, lo que puede afectar a la calidad si no se realiza con cuidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prcr98/ruslm-0.5b-moe-rag
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
