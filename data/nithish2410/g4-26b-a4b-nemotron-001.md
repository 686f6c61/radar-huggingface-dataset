# Nithish2410/G4-26B-A4B-NEMOTRON-001

## Resumen

G4-26B-A4B-NEMOTRON-001 es un ajuste fino (fine-tune) del modelo `google/gemma-4-26B-A4B-it`, publicado por el usuario Nithish2410 en Hugging Face. El nombre interno que aparece en la model card es `12k_msm_parallelai_nemotron_stock_recall_ndcg_001`, lo que sugiere que el entrenamiento se ha orientado a tareas de recuperación de información (retrieval) evaluadas con métricas de recall y NDCG, dentro de un proyecto de RL para retrieval.

El modelo se ha entrenado con GRPO (Group Relative Policy Optimization), la técnica de aprendizaje por refuerzo introducida en DeepSeekMath, usando la librería TRL de Hugging Face. Esto indica un proceso de optimización por recompensa sobre el modelo base, no un simple SFT. El modelo base, Gemma 4 26B A4B IT, es una variante instruction-tuned de la familia Gemma 4 de Google con arquitectura Mixture of Experts (MoE), según se deduce de la nomenclatura "26B-A4B" (26 mil millones de parámetros totales, 4 mil millones activos).

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, sin idiomas especificados y sin benchmarks publicados. Es útil como referencia de un pipeline de RL con GRPO sobre Gemma 4, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (derivada del base Gemma 4 26B A4B IT; no confirmado en la model card) |
| Parametros totales | 26B (según nomenclatura del modelo base) |
| Parametros activos | 4B (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, 3.7 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin concretar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un modelo de la familia Gemma 4 de Google. La nomenclatura "26B-A4B" indica una arquitectura Mixture of Experts con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, aunque la model card no detalla la configuración de expertos ni el mecanismo de enrutamiento. El tamaño del repositorio (3.7 GB) es llamativamente pequeño para un modelo de 26B en safetensors, lo que sugiere que los pesos publicados podrían estar en precisión reducida o que el repo contiene solo una parte de los artefactos; no hay información que lo confirme.

El entrenamiento se realizó con GRPO mediante TRL 1.19.0, Transformers 5.22.2, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3. El nombre del run (`12k_msm_parallelai_nemotron_stock_recall_ndcg_001`) apunta a un conjunto de datos de 12 mil ejemplos orientado a retrieval, con recompensas basadas en recall y NDCG, dentro de un proyecto de RL para recuperación de información. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases previas de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 4 26B A4B IT.
- Ajuste específico orientado a tareas de recuperación de información (retrieval), según el nombre del run y las métricas de recompensa (recall, NDCG).
- Soporte de tool calling y function calling: no confirmado en la información disponible; probablemente heredado del base instruction-tuned, pero sin verificación.
- Razonamiento multi-paso y uso como agente: no confirmado para este fine-tune.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Reordenación (reranking) de resultados de búsqueda: el ajuste con recompensas de NDCG sugiere que el modelo puede puntuar y reordenar candidatos recuperados por un motor de búsqueda, usando la señal de relevancia aprendida durante el RL.
- Evaluación de relevancia en sistemas RAG: dado un par consulta-documento, el modelo puede estimar la utilidad del documento para la consulta, integrándose como etapa de filtrado antes de la generación.
- Recuperación iterativa en pipelines de agentes: el modelo puede decidir si la información recuperada es suficiente o si debe reformular la consulta, aunque esta capacidad no está verificada en la model card.
- Investigación en RL para retrieval: sirve como referencia reproducible de un pipeline GRPO + TRL para experimentar con funciones de recompensa basadas en recall y NDCG.
- Generación de texto general: al derivar de un modelo instruction-tuned, puede usarse para tareas conversacionales, aunque el ajuste específico puede haber degradado capacidades generales (riesgo de olvido catastrófico no evaluado).
- Prototipado de asistentes con acceso a herramientas: si el base conserva tool calling, podría emplearse en flujos de consulta a APIs, pero requiere validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación, y el enlace a Weights & Biases apunta a un run de entrenamiento, no a una comparativa de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 26B en FP16 se necesitarían aproximadamente 52 GB solo para pesos; en cuantización de 8 bits, unos 26 GB; en 4 bits, unos 13-15 GB. Estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantización 8 bits, A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 (24 GB) podría ser suficiente en teoría.
- Compatibilidad con GPU de consumo: posible en RTX 4090/3090 solo con cuantización agresiva (4 bits) y verificando que el repo contiene los pesos completos.
- Opciones de despliegue: transformers (librería declarada), y potencialmente vLLM, TGI o llama.cpp si se generan pesos GGUF, aunque no hay artefactos de cuantización publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| G4-26B-A4B-NEMOTRON-001 | 26B totales / 4B activos | no disponible | no disponible | Hugging Face, 0 descargas | Fine-tune GRPO para retrieval |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Gemma (términos de Google) | Hugging Face, modelo base oficial | Modelo base instruction-tuned |
| DeepSeekMath (referencia GRPO) | no disponible | no disponible | no disponible | Hugging Face | Origen del algoritmo GRPO citado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada de forma explícita: la model card indica "licence: license" sin especificar términos, lo que impide determinar si el uso comercial está permitido. Además, al derivar de Gemma, probablemente herede los términos de uso de Google, pero no está confirmado.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad ni de que el modelo funcione correctamente.
- Tamaño del repo (3.7 GB) inconsistente con un modelo de 26B en safetensors: posible que los pesos estén incompletos, en cuantización no declarada o que el repo contenga solo adaptadores. Debe verificarse antes de usarlo.
- Riesgo de olvido catastrófico: el ajuste con GRPO sobre una tarea específica de retrieval puede degradar capacidades generales de conversación y razonamiento del modelo base.
- Sin benchmarks ni evaluación publicada: no hay forma de verificar la calidad del fine-tune ni compararlo con alternativas.
- Idiomas no declarados: no se puede garantizar un rendimiento multilingüe adecuado.
- Riesgo de alucinación: inherente a los modelos generativos; el ajuste a retrieval no elimina este comportamiento en tareas abiertas.
- La model card contiene un ejemplo de código con `model="None"`, lo que indica que no está lista para uso directo sin corrección.

## Enlaces

- [Hugging Face: Nithish2410/G4-26B-A4B-NEMOTRON-001](https://huggingface.co/Nithish2410/G4-26B-A4B-NEMOTRON-001)
- [Modelo base: google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it)
- [Paper GRPO: DeepSeekMath](https://huggingface.co/papers/2402.03300)
- [Repositorio TRL](https://github.com/huggingface/trl)
- [Run de entrenamiento en Weights & Biases](https://wandb.ai/typesense/RL%20Retrieval/runs/12k_msm_parallelai_nemotron_stock_recall_ndcg_001)
