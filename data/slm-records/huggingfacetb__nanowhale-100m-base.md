# SLM-Records/HuggingFaceTB__nanowhale-100m-base

## Resumen
nanowhale-100m-base es un modelo de lenguaje causal de unos 110 millones de parámetros que implementa a escala miniaturizada la arquitectura DeepSeek-V4: atención multi-cabeza latente (MLA), mezcla de expertos (MoE) dispersa, Hyper-Connections con enrutamiento Sinkhorn y predicción multi-token (MTP). Lo publica la cuenta SLM-Records en Hugging Face, con código de entrenamiento asociado al repositorio github.com/huggingface/nanowhale, y está entrenado sobre HuggingFaceFW/fineweb-edu durante 5.000 pasos (~2.600 millones de tokens) en una única NVIDIA H100 80 GB.

Su interés es fundamentalmente didáctico y de investigación: permite estudiar y experimentar con los mecanismos de DeepSeek-V4 en un tamaño que cabe en cualquier GPU de consumo, algo inviable en los modelos originales de cientos de miles de millones de parámetros. No obstante, es un modelo base sin ajuste por instrucciones y con un entrenamiento muy limitado, por lo que no está pensado para uso en producción.

Es relevante agora como referencia reproducible de una arquitectura MoE/MLA moderna y como punto de partida para pruebas de ablación, prototipado de kernels y validación de pipelines de inferencia con `custom_code`. La ventana de contexto es de 2.048 tokens, el vocabulario de 129.280 entradas (tokenizador de DeepSeek-V4) y la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MLA (q_lora_rank=160, o_groups=2, o_lora_rank=80), MoE (4 expertos enrutados + 1 compartido, top-2), Hyper-Connections (hc_mult=4, Sinkhorn con 2 iteraciones) y 1 capa MTP; hidden size 320, 8 capas, 8 cabezas de atención (1 KV head, MQA-style), head dim 96 (32 RoPE + 64 NoPE), FFN SwiGLU con intermediate_size=640 |
| Parametros totales | 110.369.621 (~110M; 41M en embeddings, 69M no-embedding) |
| Parametros activos | No disponible de forma explícita; el enrutamiento activa 2 de los 4 expertos enrutados por token más el experto compartido |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; la model card recomienda fp32 y advierte de NaN en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), carga mediante transformers con trust_remote_code=True |

## Arquitectura y entrenamiento
El modelo reproduce los componentes característicos de DeepSeek-V4 a escala reducida. Usa Multi-head Latent Attention, que comprime la caché KV mediante proyecciones latentes (q_lora_rank=160, o_groups=2, o_lora_rank=80) y emplea 8 cabezas de consulta con una sola cabeza KV. Las capas de mezcla de expertos combinan 4 expertos enrutados y 1 compartido con enrutamiento top-2, puntuación sqrtsoftplus y método noaux_tc, y FFN SwiGLU de dimensión intermedia 640. Como novedad frente a un transformer convencional, incorpora Hyper-Connections: copias múltiples del estado oculto (hc_mult=4) con enrutamiento Sinkhorn aprendido (2 iteraciones) en lugar de conexiones residuales simples, además de una capa de predicción del siguiente token (MTP). El vocabulario es de 129.280 entradas con el tokenizador de DeepSeek-V4.

El entrenamiento se realizó sobre streaming de HuggingFaceFW/fineweb-edu durante 5.000 pasos, con 2.600 millones de tokens vistos, batch efectivo 32 (8 × 4 de acumulación), longitud de secuencia 2.048, tasa de aprendizaje 6e-4 con planificador coseno y 3% de warmup, optimizador AdamW (β1=0.9, β2=0.95, weight_decay=0.1) y precisión mixta bf16 en una sola NVIDIA H100 80 GB. Las métricas finales reportadas son pérdida de entropía cruzada ~5,3, entropía 3,77 y precisión de token 33,8%. No se indica uso de RLHF, DPO ni ajuste por instrucciones: es exclusivamente un modelo preentrenado.

## Capacidades
- Generación de texto causal (completado de secuencias) en inglés.
- Modelo base preentrenado: no está ajustado para seguir instrucciones ni para mantener conversaciones; la model card lo describe como completado de lenguaje.
- Razonamiento y código no documentados de forma específica; su escala y nivel de entrenamiento limitan estas capacidades.
- Soporte multilingüe limitado al inglés declarado en las etiquetas.
- Implementación de mecanismos DeepSeek-V4: MLA, MoE top-2, Hyper-Connections, SwiGLU y MTP, orientados a experimentación arquitectónica.
- No se documentan tool calling, function calling, uso como agente, visión, audio ni modos de razonamiento extendido.

## Casos de uso
- Investigación arquitectónica sobre MoE y MLA: permite reproducir y modificar un DeepSeek-V4 en miniatura en una sola GPU, comparando variantes de enrutamiento Sinkhorn o número de expertos con coste computacional bajo.
- Docencia y prototipado de transformers: el tamaño de 110M con hidden size 320 facilita trazar activaciones, inspeccionar la caché KV comprimida de MLA y analizar el equilibrio de carga entre expertos en cuadernos interactivos.
- Validación de pipelines de inferencia con código personalizado: sirve para probar integraciones de `trust_remote_code=True`, carga manual de safetensors y servidores compatibles con endpoints (por ejemplo, despliegues ligeros con atención a la compatibilidad de `custom_code`).
- Pruebas de cuantización y de precisión numérica: al documumentarse explícitamente la aparición de NaN en bf16 por Hyper-Connections, es un banco de pruebas útil para evaluar fp32 frente a precisiones reducidas y detectar inestabilidades numéricas.
- Desarrollo de kernels y operadores: la combinación MLA + enrutamiento Sinkhorn + MTP permite testear implementaciones optimizadas de atención latente y de proyecciones agrupadas en hardware modesto.
- Generación de completados exploratoria sobre dominio educativo: al entrenarse con fineweb-edu, puede emplearse para inspeccionar distribuciones de texto en estilo educativo y para análisis de perplejidad en tareas de continuidad de texto en inglés.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` del autor está vacío (`results: []`). Las únicas métricas reportadas son de entrenamiento: pérdida final ~5,3 (entropía cruzada), entropía 3,77 y precisión de token 33,8%.

## Requisitos de hardware
- VRAM estimada: alrededor de 0,5 GB en fp32 para los ~110M de parámetros (más el estado de la caché KV, pequeña por usar MLA y 2.048 tokens de contexto); el repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU moderna con más de 1-2 GB de VRAM es suficiente; el entrenamiento original se hizo en 1× NVIDIA H100 80 GB, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4070, RTX 4090 y GPUs integradas con memoria unificada; también en CPU para pruebas.
- Opciones de despliegue: carga directa con transformers y `trust_remote_code=True` (carga manual de safetensors recomendada por el autor); el uso de vLLM, TGI, llama.cpp u Ollama no está documentado para esta arquitectura personalizada y dependería de soporte explícito para DeepSeek-V4 y Hyper-Connections.
- Precisión: se recomienda fp32; la model card advierte de que bf16 produce NaN en esta escala por el rango de los valores en Hyper-Connections.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| nanowhale-100m-base | ~110M | 2.048 | DeepSeek-V4 mini (MLA, MoE, Hyper-Connections, MTP) | Apache-2.0 | Modelo base preentrenado, ~2,6B tokens, en inglés |
| GPT-2 small (referencia) | 124M | 1.024 | Transformer estándar | MIT | Ampliamente soportado por herramientas; sin MoE ni MLA |
| SmolLM2-135M | 135M | 8.192 | Transformer estándar | Apache-2.0 | Entrenado con más tokens y con instrucciones; contexto mayor |
| Pythia-160M | 160M | 2.048 | Transformer estándar | Apache-2.0 | Enfoque de estudio de escalado; contexto comparable |

La comparativa se basa en tamaño de parámetros y categoría (SLM preentrenados en inglés); no hay datos de benchmarks de nanowhale-100m-base para contrastar rendimiento.

## Limitaciones y advertencias
- Modelo muy pequeño (110M) y con vocabulario sobredimensionado (129.280 entradas): aproximadamente el 37% de los parámetros está en embeddings, lo que reduce la capacidad efectiva del modelo.
- Entrenamiento muy limitado (5.000 pasos, ~2,6B tokens); está significativamente subentrenado frente a modelos de producción.
- Solo preentrenado: no sigue instrucciones ni mantiene diálogos; los resultados son completados de lenguaje.
- Inestabilidad numérica en bf16: la arquitectura Hyper-Connections produce valores que desbordan el rango de bf16 a esta escala; debe usarse fp32.
- Arquitectura personalizada: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y complica el soporte en servidores y herramientas estándar.
- Idioma único (inglés) y contexto corto (2.048 tokens), insuficientes para tareas largas o multilingües.
- Riesgo de alucinación y de texto incoherente dado el nivel de entrenamiento; no debe usarse en aplicaciones de cara al público.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de ajuste y de evaluaciones desaconseja producción.
- Sesgos no evaluados: no hay información sobre filtrado de contenido ni análisis de sesgos en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/HuggingFaceTB__nanowhale-100m-base
- Versión SFT/chat referenciada: https://huggingface.co/HuggingFaceTB/nanowhale-100m
- Código de entrenamiento: https://github.com/huggingface/nanowhale
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
