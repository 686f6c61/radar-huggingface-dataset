# s2naito/qwen3.5-0.8b-rag-sft-v4j-p2-dpo-b30

## Resumen

El modelo `s2naito/qwen3.5-0.8b-rag-sft-v4j-p2-dpo-b30` es un ajuste fino de tipo DPO (Direct Preference Optimization) construido sobre el checkpoint SFT `s2naito/qwen3.5-0.8b-rag-sft-v4j-p2`, que a su vez deriva del modelo base `Qwen/Qwen3.5-0.8B` de Alibaba. Lo desarrolla el usuario independiente s2naito y está orientado específicamente a tareas de generación aumentada por recuperación (RAG) en japonés. El modelo cuenta con 873.438.784 parámetros reales según los pesos en safetensors, lo que lo sitúa en la franja sub-1B.

La relevancia de este checkpoint reside en su metodología de entrenamiento: el DPO se ha realizado con pares de preferencia on-policy, es decir, generados por el propio modelo sobre los contextos de recuperación de producción (K=7) y evaluados mecánicamente contra las respuestas del dataset. Esto lo convierte en un ejemplo práctico de alineación de un modelo pequeño para una tarea concreta de respuesta a preguntas sobre documentos, en lugar de un ajuste genérico de instrucciones.

El modelo se distribuye bajo licencia Apache-2.0, con un tamaño de repositorio de 1,8 GB y un pipeline no especificado en la información disponible. Está pensado para entornos donde se necesita un modelo compacto que consuma contextos recuperados y produzca respuestas fundamentadas en japonés, con un coste de inferencia bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), según el modelo base; detalles específicos no disponibles |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.5-0.8B`, un transformer decoder-only de la familia Qwen3.5. La información proporcionada no detalla la configuración interna (número de capas, dimensiones ocultas, mecanismo de atención ni longitud de contexto nativa), por lo que esos datos deben consultarse en la model card del modelo base. El checkpoint que nos ocupa es el resultado de una cadena de dos etapas: primero un SFT (`qwen3.5-0.8b-rag-sft-v4j-p2`, revisión `59ae41f4`) y después un DPO sobre este.

La etapa DPO utiliza RPO (Reward-aware Preference Optimization) con un término auxiliar de NLL, con beta 0,3, `rpo_alpha` 0,5, learning rate 2e-05, una época y LoRA con rango r=16. Los pares de preferencia son on-policy: las respuestas se generan con el propio modelo sobre los contextos de recuperación de producción (K=7) para las preguntas del conjunto de entrenamiento, y se puntúan mecánicamente contra las respuestas del dataset. La respuesta elegida es una muestra correcta del propio modelo o la respuesta del dataset junto con su fragmento de evidencia; la rechazada es una respuesta incorrecta generada por el modelo. Los datos de entrenamiento provienen de JEMHopQA, JSQuAD/JGLUE, NIILC QA y fragmentos de Wikipedia japonesa (todos bajo CC BY-SA 4.0), filtrados y reformateados para el entrenamiento.

## Capacidades

- Generación de respuestas fundamentadas en contextos recuperados (RAG) en japonés, con énfasis en responder a partir de la evidencia proporcionada.
- Respuesta a preguntas sobre documentos, incluyendo preguntas de múltiples saltos (el dataset JEMHopQA es de tipo multi-hop).
- Extracción y síntesis de información a partir de fragmentos de Wikipedia y corpus de QA japoneses.
- Generación de texto en japonés; no se documenta soporte multilingüe más allá del japonés.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.
- No se documenta capacidad de agentes o razonamiento multi-paso más allá del multi-hop de QA.

## Casos de uso

- Atención al cliente sobre base documental en japonés: el modelo recibe los fragmentos recuperados por el sistema de búsqueda y genera una respuesta extractiva fundamentada, adecuada para FAQs y manuales internos.
- Búsqueda aumentada en corpus corporativos: dado un pipeline RAG con K fragmentos recuperados, el modelo sintetiza la respuesta citando la evidencia, lo que encaja con su entrenamiento sobre contextos de producción con K=7.
- Preguntas multi-hop sobre documentación: al haberse entrenado con JEMHopQA, puede encadenar información de varios fragmentos para responder preguntas que requieren combinar hechos.
- Asistente de consulta sobre Wikipedia japonesa: útil para prototipos de QA abierto donde el contexto se recupera de fragmentos de Wikipedia.
- Moderación y verificación de respuestas: al ser un modelo pequeño, puede desplegarse como generador de borradores que luego se validan contra la evidencia recuperada.
- Despliegue en entornos con recursos limitados: con menos de 900 millones de parámetros, es viable en CPU o GPU de gama baja para tareas de RAG de bajo volumen.
- Evaluación de pipelines de recuperación: sirve como componente generador controlado para medir la calidad de la recuperación en experimentos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 1,7-1,8 GB solo para pesos; en fp32, unos 3,5 GB. Con cuantización de 8 bits, alrededor de 0,9 GB; en 4 bits, unos 0,5 GB (estimaciones a partir del número de parámetros, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar el modelo en fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 no son necesarias dado el tamaño, pero permiten mayor paralelismo de peticiones.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU para volúmenes bajos.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan conversiones a GGUF (no publicadas en el repo); el formato disponible es safetensors, por lo que se requiere un runtime que lo soporte (transformers, vLLM, TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| s2naito/qwen3.5-0.8b-rag-sft-v4j-p2-dpo-b30 | 873 M | no disponible | ja | Apache-2.0 | Ajuste DPO específico para RAG en japonés |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingüe | Apache-2.0 | Modelo base sin ajuste de tarea |
| s2naito/qwen3.5-0.8b-rag-sft-v4j-p2 | ~0,8 B | no disponible | ja | Apache-2.0 | Etapa SFT previa al DPO |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para japonés; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Al ser un ajuste DPO sobre un modelo de 0,8 B, la capacidad de razonamiento y el conocimiento factual están acotados por el tamaño; es propenso a alucinaciones cuando la evidencia recuperada es insuficiente o irrelevante.
- El entrenamiento se ha realizado con contextos de recuperación de producción con K=7; un número de fragmentos muy distinto puede degradar el comportamiento.
- No se documentan evaluaciones de sesgo; los corpus de entrenamiento (Wikipedia, JEMHopQA, JSQuAD, NIILC QA) pueden introducir sesgos propios de sus fuentes.
- La licencia Apache-2.0 permite uso comercial, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-igual sobre datos derivados; conviene revisar la compatibilidad antes de un uso comercial.
- No se publican conversiones cuantizadas ni formato GGUF, lo que limita el despliegue directo en llama.cpp/Ollama sin conversión previa.
- El pipeline no está especificado en la información disponible, por lo que la integración requiere configurar manualmente la tarea de generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-sft-v4j-p2-dpo-b30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint SFT previo: https://huggingface.co/s2naito/qwen3.5-0.8b-rag-sft-v4j-p2
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
