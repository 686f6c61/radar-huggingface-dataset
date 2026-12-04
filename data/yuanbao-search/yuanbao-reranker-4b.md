# Yuanbao-Search/Yuanbao-Reranker-4B

## Resumen

Yuanbao-Reranker-4B es un modelo de reranking (reordenación de documentos por relevancia) desarrollado por Yuanbao-Search, construido sobre el backbone Qwen3-4B. Forma parte de una familia de tres tamaños (0.6B, 4B y 8B) y su función es recibir una instrucción de tarea, una consulta de búsqueda y un conjunto de documentos candidatos, y devolver una puntuación de relevancia fina en el rango [0, 1] para cada par consulta-documento. Está diseñado para integrarse en pipelines de recuperación aumentada por generación (RAG) y motores de búsqueda, actuando como segunda etapa tras un recuperador inicial.

El modelo cubre escenarios de recuperación en chino, inglés, multilingüe, documentos largos (hasta 8.192 tokens) y recuperación de código. Su propuesta diferencial es el entrenamiento mediante síntesis anclada en documentos y destilación de preferencias con un objetivo hinge acotado, junto con una fusión de modelos por capas (Adaptive LERP) que no añade coste de inferencia. Con 4.021.784.576 parámetros y pesos en BF16/Safetensors, se publica bajo licencia Apache 2.0.

Es relevante ahora porque ofrece un rendimiento de panel agregado (73,63 de media en cinco benchmarks) superior al de su modelo maestro Qwen3-Reranker-8B (72,68), con la mitad de parámetros, lo que lo convierte en una opción atractiva para despliegues de reranking en producción donde el coste por consulta importa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) adaptado a clasificación de relevancia |
| Parámetros totales | 4.021.784.576 (4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16; compatible con cuantización vía vLLM/llama.cpp no documentada en la model card) |
| Idiomas soportados | chino (zh), inglés (en), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 36 capas, y se adapta a la tarea de ranking mediante una formulación de decisión binaria: se construye un prompt con instrucción, consulta y documento, y se normaliza la probabilidad sobre los tokens de decisión "yes" y "no" para producir una puntuación continua en [0, 1]. El entrenamiento se apoya en 2,75 millones de grupos de ranking con proporción 1:3, generados mediante síntesis guiada por tipo de consulta y con enfoque "answer-first". Sobre esos datos se aplica un embudo de curación en tres etapas: verificación por el modelo maestro, deduplicación semántica y asignación de cuotas por fuente y longitud.

La minería de negativos se estratifica por dificultad (niveles Hard, Medium y Moderate) tras un filtrado por el maestro con umbral Δ > 1. La optimización combina entropía cruzada punto a punto sobre "yes"/"no" con un objetivo hinge pairwise unilateral acotado sobre pares positivo-negativo y negativo-negativo (destilación de preferencias con separación mínima acotada). Finalmente se aplica una fusión de modelos por capas mediante Adaptive LERP, que no introduce sobrecoste en inferencia.

## Capacidades

- Puntuación de relevancia consulta-documento en [0, 1] con granularidad fina.
- Reranking en escenarios de búsqueda web, recuperación de documentos, multilingüe y código.
- Soporte de documentos largos de hasta 8.192 tokens.
- Instrucciones de tarea configurables mediante `prompt_name` o prompt personalizado (por ejemplo, `web_search`, `code_search`).
- Integración con Sentence Transformers (CrossEncoder), Transformers standalone y vLLM.
- Capacidad multilingüe (chino, inglés y otros idiomas).
- No es un modelo generativo de propósito general: su salida es una puntuación de relevancia, no texto libre.
- Soporte de tool calling / function calling: no disponible (no aplica a la tarea de ranking).
- Modo thinking: no aplica; la model card usa etiquetas think en el prompt pero el modelo no genera razonamiento.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial por embeddings, el modelo reordena los candidatos por relevancia fina antes de pasarlos al generador, mejorando la precisión de las respuestas con contexto recuperado.
- Búsqueda web empresarial: se integra como segunda etapa de un motor de búsqueda para ordenar pasajes según la consulta del usuario, con instrucción `web_search` por defecto.
- Recuperación de código: con la instrucción `code_search`, ordena fragmentos de código o documentación técnica según su relevancia para una consulta de desarrollo, útil en asistentes de programación.
- Atención al cliente con base de conocimiento: reordena artículos de ayuda y FAQ multilingües para que el sistema conversacional recupere el fragmento correcto antes de responder.
- Búsqueda multilingüe transfronteriza: permite consultas en un idioma y documentos en otro (chino-inglés) gracias a su cobertura multilingüe.
- Recuperación sobre documentos largos: adecuado para contratos, informes o manuales de hasta 8.192 tokens por pasaje, donde la ventana amplia evita truncamientos.
- Evaluación y filtrado de datasets: puede puntuar pares consulta-documento para construir conjuntos de entrenamiento o validar la calidad de recuperadores existentes.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de cinco paneles: CMTEB-R, MMTEB-R, BEIR, MLDR y MTEB-Code):

| Modelo | Parámetros | Media cinco paneles |
|---|---|---|
| Yuanbao-Reranker-0.6B | 0,6B | 70,96 |
| Yuanbao-Reranker-4B | 4B | 73,63 |
| Yuanbao-Reranker-8B | 8B | 74,21 |
| Qwen3-Reranker-4B | 4B | 72,13 |
| Qwen3-Reranker-8B (maestro) | 8B | 72,68 |
| KaLM-Reranker-Large-R2 | no disponible | 69,73 |

El modelo supera a Qwen3-Reranker-4B en 1,50 puntos, a KaLM-Reranker-Large-R2 en 3,90 puntos y al maestro Qwen3-Reranker-8B en 0,95 puntos. No se han publicado en la información disponible resultados desglosados por benchmark individual (MMLU, HumanEval, GSM8K u otros), que además no aplican a una tarea de ranking.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos, más overhead de activaciones y KV cache según la longitud de los documentos (hasta 8.192 tokens).
- En cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits: alrededor de 2,5-3 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090 (24 GB) para servir en BF16 con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 12 GB o más en cuantización.
- Opciones de despliegue: vLLM (soportado explícitamente), Sentence Transformers (CrossEncoder), Transformers standalone y el paquete `yuanbao-reranker`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media cinco paneles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuanbao-Reranker-4B | 4B | 8.192 | 73,63 | Apache 2.0 | Hugging Face |
| Qwen3-Reranker-4B | 4B | no disponible | 72,13 | no disponible | Hugging Face |
| Qwen3-Reranker-8B | 8B | no disponible | 72,68 | no disponible | Hugging Face |
| KaLM-Reranker-Large-R2 | no disponible | no disponible | 69,73 | no disponible | Hugging Face |
| Yuanbao-Reranker-8B | 8B | 8.192 | 74,21 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de ranking, no un generador: no debe usarse para producir texto libre ni respuestas; su salida es una probabilidad de relevancia.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede asignar puntuaciones altas a documentos semánticamente próximos pero factualmente incorrectos.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3-4B puede heredar sesgos de su corpus de entrenamiento.
- Cobertura idiomática declarada limitada a chino, inglés y multilingüe genérico; el rendimiento en idiomas distintos del chino e inglés no está cuantificado.
- Límite de contexto de 8.192 tokens por par consulta-documento; documentos más largos requieren troceado previo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B.
- El modelo tiene pocas descargas (689) y un solo "like" en el momento de la ficha, lo que indica adopción temprana y poca validación externa.
- Para producción, se recomienda validar el rendimiento en el dominio concreto, ya que los benchmarks publicados son agregados y pueden no reflejar casos de nicho.

## Enlaces

- Hugging Face: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-4B
- Repositorio GitHub: https://github.com/Yuanbao-Search/Yuanbao-Reranker
- Colección Hugging Face: https://huggingface.co/collections/Yuanbao-Search/yuanbao-reranker-6aeda9e8d327ee5c9b20c9d6
- Modelo 0.6B: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B
- Modelo 8B: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
