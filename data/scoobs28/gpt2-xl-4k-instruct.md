# scoobs28/gpt2-xl-4k-instruct

## Resumen

GPT-2 XL 4K Instruct es un ajuste fino del modelo `openai-community/gpt2-xl` de OpenAI, desarrollado por el usuario scoobs28. El objetivo principal es doble: por un lado, extender la ventana de contexto original de 1.024 tokens hasta 4.096 tokens mediante interpolación lineal de los embeddings posicionales aprendidos; por otro, alinear el modelo para seguir instrucciones en conversaciones de un solo turno y multi-turno, incluyendo respuestas ancladas a contexto (RAG).

El modelo parte de la arquitectura transformer decoder-only clásica de GPT-2 XL, con 1.562.526.400 parámetros totales (aproximadamente 1,5 mil millones). Sobre esa base se aplica un pipeline de post-entrenamiento en tres fases: adaptación posicional a 4K, SFT con enmascaramiento de etiquetas de usuario y alineación por preferencias mediante DPO y SimPO.

Es relevante como ejemplo de receta completa de post-entrenamiento aplicada a un modelo pequeño y antiguo, mostrando cómo técnicas modernas (SimPO, DPO con datos anclados, contexto extendido) pueden aplicarse a arquitecturas preexistentes. No obstante, su licencia no está declarada y su adopción es prácticamente nula (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 XL) |
| Parametros totales | 1.562.526.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 XL: un transformer decoder-only con atención multi-cabeza estándar, capas pre-norm y embeddings posicionales aprendidos. La innovación principal respecto al modelo base es la adaptación posicional: los embeddings `wpe` se interpolan linealmente de 1.024 a 4.096 posiciones y se reajustan sobre bloques empaquetados de 4K tokens procedentes de `Salesforce/wikitext` (`wikitext-103-raw-v1`).

El post-entrenamiento se estructura en tres etapas. Primero, SFT con pesos completos y enmascaramiento de etiquetas de usuario (`labels = -100`) sobre `databricks/databricks-dolly-15k` y `HuggingFaceTB/smoltalk`, incluyendo hilos multi-turno normalizados. Después, alineación por preferencias con `DPOTrainer` sobre `HuggingFaceH4/ultrafeedback_binarized`, `truthfulqa/truthful_qa`, `argilla/distilabel-intel-orca-dpo-pairs`, `pminervini/HaluEval` y `rajpurkar/squad_v2`. Finalmente, una fase SimPO mediante `CPOTrainer` con `loss_type="simpo"` y normalización por longitud. El formato de prompt usa etiquetas especiales `<|system|>`, `<|context|>`, `<|user|>` y `<|assistant|>`.

## Capacidades

- Generación de texto e instrucciones en inglés con formato de prompt estructurado.
- Conversación multi-turno mediante hilos normalizados durante el SFT.
- Respuestas ancladas a contexto (RAG-grounded) usando el bloque `<|context|>`.
- Alineación de preferencias orientada a reducir respuestas dañinas o poco útiles (DPO + SimPO).
- Mayor fidelidad factual esperada por el uso de TruthfulQA, HaluEval y SQuAD v2 en la alineación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Generación de texto controlada en inglés: el modelo puede generar respuestas concisas con el formato de prompt documentado, útil para prototipos de asistentes textuales ligeros.
- Respuesta a preguntas ancladas a documentos (RAG): el bloque `<|context|>` permite inyectar texto de referencia y pedir respuestas basadas en él, adecuado para demos de QA sobre corpus pequeños.
- Conversación multi-turno de bajo coste: al haber sido ajustado sobre hilos multi-turno, puede mantener diálogos breves con contexto de hasta 4K tokens en entornos con recursos limitados.
- Experimentación académica con pipelines de alineación: sirve como caso de estudio reproducible de SFT + DPO + SimPO sobre un modelo base pequeño.
- Clasificación y extracción de información con formato: al seguir instrucciones estructuradas, puede usarse para tareas de extracción en inglés con salida controlada.
- Evaluación comparativa de técnicas de extensión de contexto: útil para medir el impacto de la interpolación posicional en modelos GPT-2.
- Generación de texto para prototipos de bajo presupuesto en CPU o GPU consumer, dado su tamaño de 1,5B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV para 4K tokens.
- En cuantización de 8 bits: en torno a 1,6 GB de pesos; en 4 bits: alrededor de 0,8 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 con contexto completo (RTX 3060, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 8 GB o más.
- Opciones de despliegue: `transformers` de Hugging Face (formato safetensors), potencialmente `vLLM` y `TGI` si se valida la compatibilidad; no se documenta conversión a GGUF ni disponibilidad en Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scoobs28/gpt2-xl-4k-instruct | 1,56B | 4.096 | no disponible | Hugging Face |
| openai-community/gpt2-xl | 1,56B | 1.024 | MIT (modelo base) | Hugging Face |
| openai-community/gpt2-large | 0,77B | 1.024 | MIT | Hugging Face |
| Modelos instruct de ~1-2B (p. ej. TinyLlama, Qwen2.5-1.5B-Instruct) | ~1-2B | 2K-32K | variable (Apache 2.0 en muchos casos) | Hugging Face |

No se dispone de datos de rendimiento comparativo del modelo frente a estas alternativas.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; el modelo base GPT-2 es MIT, pero el ajuste no especifica términos.
- El modelo solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Al ser un ajuste de GPT-2 XL, la calidad de razonamiento, matemáticas y código es sustancialmente inferior a la de modelos instruct modernos del mismo tamaño.
- Riesgo de alucinación inherente al modelo base; la alineación con TruthfulQA y HaluEval puede mitigarlo parcialmente, pero no lo elimina.
- La extensión de contexto a 4K mediante interpolación posicional puede degradar la calidad en posiciones lejanas; no se aportan métricas que lo validen.
- Sin datos de benchmarks, no es posible verificar empíricamente las mejoras declaradas por el autor.
- El modelo tiene 0 descargas y 0 likes, sin validación por parte de la comunidad.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido, lo que limita su uso en pipelines de producción modernos.
- El formato de prompt con etiquetas especiales debe respetarse estrictamente; desviarse de él puede producir respuestas degeneradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scoobs28/gpt2-xl-4k-instruct
- Modelo base: https://huggingface.co/openai-community/gpt2-xl
- Dataset Wikitext: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset UltraFeedback binarizado: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset TruthfulQA: https://huggingface.co/datasets/truthfulqa/truthful_qa
- Dataset Distilabel Intel Orca DPO: https://huggingface.co/datasets/argilla/distilabel-intel-orca-dpo-pairs
- Dataset HaluEval: https://huggingface.co/datasets/pminervini/HaluEval
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
