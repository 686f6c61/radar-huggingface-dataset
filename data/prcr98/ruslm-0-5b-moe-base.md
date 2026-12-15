# prcr98/ruslm-0.5b-moe-base

## Resumen

RuSLM-0.5B-MoE-Base es un modelo de lenguaje en ruso entrenado desde cero por el usuario prcr98, con una arquitectura híbrida Mixture-of-Experts (MoE) basada en `Qwen2MoeForCausalLM`. Cuenta con 451,4 millones de parámetros totales y unos 250 millones activos por token, y está diseñado como checkpoint de preentrenamiento puro (continuación de texto) para ser posteriormente ajustado mediante SFT, DPO o LoRA.

El modelo se entrenó sobre 5.010 millones de tokens de un corpus ruso equilibrado (FineWeb-2, Wikipedia, literatura y textos científico-divulgativos), empleando un optimizador híbrido Muon + AdamW, una cabeza auxiliar de Multi-Token Prediction durante el preentrenamiento y un tokenizador BPE propio con 32.768 tokens. Su relevancia radica en ser un modelo ruso nativo, pequeño y de licencia Apache 2.0, con ventana de contexto de 4.096 tokens y tokens especiales ChatML y RAG ya integrados en el vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido MoE (`Qwen2MoeForCausalLM`), 22 capas (11 densas SwiGLU + 11 MoE), GQA (12 Q / 2 KV), RoPE theta 100.000 |
| Parametros totales | 451,4 M (~451.382.272) |
| Parametros activos | ~250 M por token |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor menciona carga en bfloat16) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de decoder tipo transformer con alternancia de capas densas y MoE (`decoder_sparse_step = 2`): 11 capas densas SwiGLU y 11 capas MoE. Cada capa MoE dispone de 12 expertos enrutados con Top-2 por token más un experto compartido permanente. La atención usa Grouped-Query Attention con 12 cabezas de consulta y 2 de clave/valor, y codificación posicional RoPE con theta de 100.000. El tokenizador es un Byte-Level BPE ruso propio (vocabulario de 32.768 tokens, densidad aproximada de 1,35 tokens por palabra) con tokens especiales ChatML y de marcado RAG preinsertados en los primeros 32 slots.

El preentrenamiento cubrió 5.010 millones de tokens y 19.100 pasos sobre un corpus que combina FineWeb-2, Wikipedia en ruso, literatura rusa y textos científico-divulgativos, con una fase de annealing sobre datos académicos y de referencia. Se usó una cabeza auxiliar de Multi-Token Prediction (predicción a t+2, peso 0,3 en la pérdida) que se descarta en el checkpoint final. La optimización combina Muon (ortogonalización de gradientes por iteraciones de Newton-Schulz para matrices 2D) con AdamW (embeddings, normas y router) bajo un calendario WSD (Warmup-Stable-Cosine Decay). La perplejidad final en validación es de 14,0 a 14,8 (val loss 2,64 a 2,69).

## Capacidades

- Generación de texto en ruso por continuación autoregresiva (modelo base, no instructivo).
- Razonamiento y generación de código no verificados explícitamente; al ser un modelo base de 451 M, sus capacidades emergentes son limitadas.
- Soporte de tool calling / function calling: no disponible de forma nativa (requiere ajuste posterior).
- Soporte de agentes y razonamiento multi-paso: no disponible sin SFT.
- Capacidades multilingües: únicamente ruso; el vocabulario y el corpus están dedicados al ruso.
- Tokens especiales ChatML (`<|im_start|>`, `<|im_end|>`) y de marcado RAG (`<|doc_start|>`, `<|doc_end|>`) ya presentes en el vocabulario, listos para SFT.
- Contexto de 4.096 tokens.

## Casos de uso

- Punto de partida para SFT en ruso: el modelo sirve como base para ajuste supervisado en tareas concretas (resumen, clasificación, extracción) gracias a que los tokens ChatML ya están en el vocabulario y no requiere ampliar embeddings.
- Generación de texto creativo en ruso: continuación de relatos, artículos o descripciones con temperatura moderada (el autor sugiere 0,75 y top_p 0,9), aprovechando el corpus literario del entrenamiento.
- Investigación sobre arquitecturas MoE de bajo coste: con 451 M totales y ~250 M activos, es un banco de pruebas asequible para estudiar enrutamiento de expertos, Muon y MTP en un solo GPU.
- Base para ajuste con DPO o LoRA en dominios rusos específicos (legal, técnico, periodístico) partiendo de un checkpoint preentrenado limpio.
- Experimentos de destilación o comparación de tokenizadores: el BPE ruso propio (1,35 tokens/palabra) permite medir el impacto de la tokenización en la eficiencia de modelos pequeños.
- Preentrenamiento continuado (continued pretraining) sobre corpus rusos adicionales, usando el checkpoint como inicialización y aprovechando la ventana de 4.096 tokens para documentos largos.
- Evaluación de perplejidad y calidad lingüística en ruso: útil como referencia base (PPL ~14) para comparar técnicas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad reportado por el autor es la perplejidad de validación (PPL 14,0-14,8; val loss 2,64-2,69) sobre una muestra rusa retenida.

## Requisitos de hardware

- VRAM estimada: ~1,8 GB en float32 y ~903 MB en bfloat16 para los pesos; con overhead de activaciones y KV cache, cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es más que suficiente; también cabe en GPUs de 6-8 GB como RTX 2060 o RTX 3050.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (librería nativa, con `device_map="auto"`), compatible con endpoints de Hugging Face; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Dado el tamaño (~250 M activos), se espera una inferencia rápida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos en la información disponible. Como referencia estructural, el modelo comparte arquitectura con la familia Qwen2-MoE, pero no se dispone de resultados de benchmarks que permitan una comparación cuantitativa con alternativas rusas o multilingües de tamaño similar.

## Limitaciones y advertencias

- Es un modelo base (preentrenamiento): no sigue instrucciones ni mantiene diálogos sin un SFT previo.
- Riesgo de alucinación inherente a un modelo de 451 M entrenado con 5.010 M de tokens; la cobertura factual será limitada.
- Solo ruso: no soporta otros idiomas de forma fiable.
- Ventana de contexto limitada a 4.096 tokens.
- El autor recomienda usar la versión ajustada `prcr98/ruslm-0.5b-moe-rag` para tareas de RAG, resumen y diálogo en formato ChatML.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo no incluye garantías de calidad para producción sin ajuste.
- Al ser un checkpoint de investigación con 0 descargas y 0 likes, no existe validación externa de su comportamiento.
- El autor indica desactivar `output_router_logits` durante la generación para evitar salidas auxiliares del router.

## Enlaces

- Hugging Face: https://huggingface.co/prcr98/ruslm-0.5b-moe-base
- Versión ajustada para RAG y diálogo: https://huggingface.co/prcr98/ruslm-0.5b-moe-rag (enlace mencionado en la model card)
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/RussianNLP/russian_literature, https://huggingface.co/datasets/PleIAs/common_corpus
