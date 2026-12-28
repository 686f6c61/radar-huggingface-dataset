# ryusuke8318/Ruri-Reranker-JRAG-rr1

## Resumen

Ruri-Reranker-JRAG-rr1 es un modelo de reordenación (reranking) de documentos para pipelines de generación aumentada por recuperación (RAG) en japonés, desarrollado por el usuario ryusuke8318. Se trata de un ajuste fino del modelo cl-nagoya/ruri-v3-reranker-310m, que a su vez emplea la arquitectura ModernBERT, y está especializado en tareas de JRAG (Japanese RAG) sobre Wikipedia en japonés.

El problema que resuelve es la fase de reordenación dentro de un pipeline RAG: dado un conjunto de candidatos recuperados, el modelo puntúa cada par pregunta-pasaje y prioriza los más relevantes. Según la model card del autor, en un conjunto de evaluación propio la precisión en el top-1 para JSQuAD ascendió de 0,82 a 0,86 tras el ajuste fino, lo que supone una mejora de 4 puntos porcentuales.

El modelo está orientado a un único idioma (japonés) y una única tarea (clasificación de texto en formato reranking). Lo relevante ahora es que demuestra el uso de grupos de negativos difíciles (softmax sobre grupos con 1 positivo y 7 negativos) para afinar rerankers de tamaño compacto (~315 millones de parámetros) sin necesidad de modelos mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder de clasificación de texto) |
| Parametros totales | 315.203.329 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en coma flotante, sin cuantizaciones publicadas en el repo) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer optimizado para eficiencia y contextos largos, heredado de cl-nagoya/ruri-v3-reranker-310m. Al ser un modelo de clasificación de texto (text-classification), produce una puntuación de relevancia por cada par pregunta-pasaje, no texto generativo.

El entrenamiento consistió en un ajuste fino adicional sobre el reranker base de Ruri v3. Los datos de entrenamiento proceden de las particiones de entrenamiento de JSQuAD (JGLUE) y JEMHopQA, ambas bajo licencia CC BY-SA 4.0. Para cada pregunta se construyen grupos con 1 ejemplo positivo y 7 negativos difíciles obtenidos de los resultados de búsqueda del top-k, y se optimiza con una función de pérdida de softmax sobre grupos. El autor indica que el procesamiento de datos fue mecánico (conversión al formato de entrenamiento y combinación con el contexto de los resultados de búsqueda), sin corrección manual del contenido.

## Capacidades

- Reranking de documentos: puntúa pares pregunta-pasaje para reordenar candidatos recuperados en pipelines RAG.
- Clasificación de texto binaria o de relevancia (pipeline text-classification).
- Especialización en japonés y dominio Wikipedia japonesa para tareas de JRAG.
- Soporte de tool calling: no disponible (modelo de encoder clasificador, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al japonés; no se declaran otros idiomas.
- Capacidades especiales: no se declaran modos de razonamiento ni soporte multimodal.

## Casos de uso

- Reordenación de resultados en búsqueda documental interna: el modelo se sitúa como segunda etapa tras un retriever (BM25 o embeddings) para reordenar los top-k candidatos según su relevancia respecto a la pregunta del usuario, aprovechando su entrenamiento específico con negativos difíciles.
- Aplicaciones de preguntas y respuestas sobre Wikipedia en japonés: integrado en un pipeline RAG, mejora la precisión del top-1 de documentos recuperados, lo que reduce respuestas incorrectas en sistemas de QA.
- Asistentes virtuales en japonés con búsqueda sobre corpus propio: el reranker filtra pasajes irrelevantes antes de pasarlos al modelo generador, disminuyendo el coste de contexto y las alucinaciones derivadas de contexto ruidoso.
- Búsqueda jurídica, médica o técnica en japonés: aunque el ajuste se hizo sobre Wikipedia, la arquitectura ModernBERT y el dominio del japonés permiten un uso potencial como reranker genérico tras evaluación adicional con datos del dominio específico.
- Sistemas de soporte técnico con base de conocimientos: combinar el retriever con este reranker para priorizar artículos de manuales o documentación antes de la generación de respuestas.
- Evaluación de recuperación en pipelines de investigación (IR): el modelo sirve como scorer para comparar estrategias de chunking, representaciones o retrievers sobre conjuntos de evaluación japoneses.

## Benchmarks y rendimiento

El autor únicamente reporta un dato en su conjunto de evaluación propio: la precisión en el top-1 sobre JSQuAD pasa de 0,82 (modelo base) a 0,86 (modelo ajustado). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Base (cl-nagoya/ruri-v3-reranker-310m) | Ruri-Reranker-JRAG-rr1 |
|---|---|---|
| JSQuAD top-1 (eval propia del autor) | 0,82 | 0,86 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): ~1,26 GB por los 315 M de parámetros; en fp16/bf16 aproximadamente 0,63 GB; con cuantización a 8 bits en torno a 0,32 GB; a 4 bits en torno a 0,16 GB (estimaciones derivadas del número de parámetros, no datos publicados).
- Cabe holgadamente en cualquier GPU consumer, incluidas RTX 3060, RTX 4070 y RTX 4090, así como en inferencia en CPU.
- GPU de datacenter recomendadas para alto throughput: A100, H100 o L4 si se despliega como servicio con lotes grandes.
- Opciones de despliegue: transformers con pipeline text-classification, vLLM (soporte de modelos ModernBERT según versión), TGI no disponible confirmado, llama.cpp y Ollama no disponibles confirmados para este formato de clasificación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea / especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ruri-Reranker-JRAG-rr1 | 315 M | no disponible | Reranker japonés para RAG sobre Wikipedia | Apache 2.0 | HF (ryusuke8318) |
| cl-nagoya/ruri-v3-reranker-310m | ~310 M | no disponible | Reranker japonés genérico (base) | no disponible | HF |
| bge-reranker-v2-m3 | ~568 M | no disponible | Reranker multilingüe | MIT | HF (BAAI) |

## Limitaciones y advertencias

- El ajuste fino se realizó sobre JSQuAD y JEMHopQA (dominio Wikipedia japonesa); el rendimiento fuera de ese dominio no está evaluado y puede degradarse.
- Modelo monolingüe en japonés: las entradas en otros idiomas no están soportadas de forma declarada.
- No es un modelo generativo: no produce texto ni responde preguntas directamente, solo puntúa pares pregunta-pasaje.
- La mejora de 0,82 a 0,86 procede de un conjunto de evaluación propio del autor no publicado, por lo que no es replicable ni comparable directamente.
- Riesgo de sesgo: dado que los datos de entrenamiento provienen de Wikipedia y de los conjuntos JSQuAD y JEMHopQA, pueden heredarse sesgos de esas fuentes.
- La licencia del modelo base (cl-nagoya/ruri-v3-reranker-310m) condiciona el uso; el autor remite a la licencia del modelo base. La model card no detalla restricciones adicionales más allá de Apache 2.0.
- Los datos de entrenamiento derivados de JSQuAD, JEMHopQA y las particiones de Wikipedia están bajo CC BY-SA 4.0, lo que implica obligaciones de atribución y compartición igual si se redistribuyen derivados de los datos.
- Repositorio con pocas descargas (38) y sin validaciones independientes: el soporte comunitario es nulo.

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/Ruri-Reranker-JRAG-rr1
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
