# SLM-Records/glossia__Rambley-V3-10M

## Resumen
Rambley-V3-10M es un modelo de lenguaje de 9.584.280 parámetros (aproximadamente 10M) desarrollado por SLM-Records, entrenado desde cero sobre una mezcla de unos 36.000 millones de tokens (36B) de datos web filtrados, matemáticas y datos de elicitación de aprendizaje en contexto. Se distribuye en formato safetensors con código de modelado propio (arquitectura `rambley_v2`) y licencia CC-BY-SA-4.0.

La relevancia de este modelo es ante todo experimental: es un ejercicio de preentrenamiento de escala muy pequeña con dos genes técnicos poco habituales para su tamaño, como son la atención con cabezas de consulta virtuales y el preentrenamiento a nivel de parches durante el 60% del presupuesto de tokens. Su autor declara explícitamente que no está pensado para uso práctico ("This is not really useful for anything") y que el proyecto nació como desvío temporal del trabajo de post-entrenamiento.

Con 10M de parámetros y una longitud de contexto nativa de 2048 tokens, el modelo encaja en la categoría de *tiny language models* de investigación, útil para estudiar dinámicas de entrenamiento, inicializaciones, optimizadores y esquemas de atención, no para despliegues de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo decoder-only, variante `rambley_v2` (código propio, `custom_code`) con atención híbrida SWA/SWA/GQA, SwiGLU, Virtual Head Attention, cabezas con gating *headwise*, *attention sinks* aprendidos, HoPE e *Identity Hyperconnections* |
| Parámetros totales | 9.584.280 (aproximadamente 10M) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 2048 tokens nativos; ventana deslizante de 128 tokens en las capas SWA |
| Tipos de cuantización | No disponible (tags del repo: safetensors, rambley_v2, custom_code) |
| Idiomas soportados | No disponibles |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (entrenado nativamente en BF16) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de aproximadamente 10M de parámetros entrenado nativamente en BF16. Combina SwiGLU en los MLP con un esquema de atención híbrido SWA:SWA:GQA en el que la última capa se fuerza a GQA, con ventana deslizante de 128 tokens y *attention sinks* aprendidos en cada cabeza. Sobre esa base se añaden *Virtual Head Attention* con 12 cabezas de consulta virtuales y 6 físicas, *headwise gated attention* (elegida frente a la variante *elementwise* para ahorrar parámetros en familias pequeñas), *HoPE* como embedding posicional tanto en capas SWA como en GQA, e *Identity Hyperconnections*. Según el autor, el 60% del presupuesto de tokens se entrenó con preentrenamiento a nivel de parches.

El corpus de preentrenamiento suma aproximadamente 36B de tokens y procede de HuggingFaceTB/dclm-edu, common-pile/libretexts_filtered, common-pile/youtube_filtered, OpenBMB/UltraData-Math, gvlassis/ClimbMix (solo los clústeres 2, 6, 12 y 15, lo que excluye el clúster de matemáticas y la mayor parte de los de STEM), IFM/TxT360-v2 (solo el subconjunto `web-high-nltk-qa`) y glossia/picl-text. El autor afirma que, hasta donde sabe, no se introdujo datos sintéticos generados por LLM en el corpus final, salvo posible contaminación procedente de los datasets fuente.

El optimizador es dual: Muon con LR 0.02 y restricciones de norma de pesos *Hyperball* para las matrices, y AdamW con LR 0.002 para embeddings, vectores y normas, sin *weight decay* ni *Hyperball*. El planificador de LR es AIR. El código de preentrenamiento está publicado en el repositorio del autor.

## Capacidades
- Generación de texto autocompletado y continuaciones cortas; no dispone de fine-tuning de instrucciones ni de chat.
- Modelado de lenguaje autorregresivo de contexto reducido (2048 tokens).
- Capacidad mínima de razonamiento y respuesta a preguntas: las métricas de ARC, HellaSwag y PIQA están en torno al azar o ligeramente por encima.
- No hay soporte documentado de *tool calling*, agentes, visión, audio ni modo de razonamiento explícito.
- Idiomas soportados: no disponibles; el corpus fuente es predominantemente inglés, pero el autor no especifica la cobertura lingüística final.
- Capacidad reseñable de carácter experimental: preentrenamiento a nivel de parches y esquemas de atención con cabezas virtuales, que pueden ser de interés para reproducir resultados de investigación.

## Casos de uso
- Investigación de optimizadores y esquemas de atención: el modelo permite reproducir de extremo a extremo una receta con Muon + Hyperball, AIR y atención SWA/GQA con cabezas virtuales en un coste de cómputo muy bajo.
- Estudio de inicializaciones e *Identity Hyperconnections*: al ser tan pequeño, sirve como banco de pruebas para comparar variantes de inicialización y conexiones residuales con presupuestos de cálculo modestos.
- Validación de pipelines de preentrenamiento: el repositorio de código del autor permite probar flujos de datos, tokenizadores y utilidades de evaluación en escalas manejables antes de pasar a modelos mayores.
- Experimentos de preentrenamiento a nivel de parches: el modelo documenta el uso de esta técnica durante el 60% de los tokens, por lo que puede compararse con modelos de la misma escala entrenados a nivel de token.
- Análisis de elicitación de aprendizaje en contexto: el corpus incluye el dataset glossia/picl-text, lo que permite estudiar cómo se comporta la elicitación de ICL en modelos de 10M.
- Estudio de contaminación y sesgos en datos web filtrados: al componerse de dclm-edu, libretexts y youtube filtrados, sirve para analizar qué patrones aprenden los modelos pequeños a partir de subconjuntos específicos.
- Benchmarking académico de referencia: sus resultados ARC, HellaSwag y PIQA publicados pueden utilizarse como línea base de modelos de esta escala.

## Benchmarks y rendimiento

| Tarea | Versión | Filtro | n-shot | Métrica | Valor | StdErr |
|---|---|---|---|---|---|---|
| arc_challenge | 1 | none | 0 | acc | 0.1613 | ± 0.0107 |
| arc_challenge | 1 | none | 0 | acc_norm | 0.2210 | ± 0.0121 |
| arc_easy | 1 | none | 0 | acc | 0.3872 | ± 0.0100 |
| arc_easy | 1 | none | 0 | acc_norm | 0.3641 | ± 0.0099 |
| hellaswag | 1 | none | 0 | acc | 0.2697 | ± 0.0044 |
| hellaswag | 1 | none | 0 | acc_norm | 0.2767 | ± 0.0045 |
| piqa | 1 | none | 0 | acc | 0.5751 | ± 0.0115 |
| piqa | 1 | none | 0 | acc_norm | 0.5724 | ± 0.0115 |

Adicionalmente, el autor reporta para glossa/Rambley-V3-10M:
- Exactitud de continuación bruta: 32,30%
- Exactitud normalizada por longitud: 32,20%
- Métrica primaria (acc_norm): 32,20%

## Requisitos de hardware
- VRAM estimada para inferencia: menos de 1 GB en BF16 (9,58M de parámetros ocupan unos 19 MB de pesos) y unas decenas de megabytes en cuantizaciones de 8 o 4 bits. El coste dominante es la caché KV y el runtime, no los pesos.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100, H100 ni RTX 4090. Una CPU moderna puede ejecutar el modelo con latencias bajas.
- Cabe en cualquier GPU consumer (GTX 1660, RTX 2060, RTX 3060, interfaces integradas) y en Raspberry Pi o dispositivos móviles.
- Opciones de despliegue: por el código personalizado (`rambley_v2`), el soporte en vLLM, TGI, llama.cpp u Ollama no está documentado; el uso directo de `transformers` con `trust_remote_code=True` es la vía esperada.
- Latencia y throughput estimados: no disponibles. Con 10M de parámetros y contexto de 2048 tokens, el cuello de botella será el código personalizado y la implementación de atención con ventana deslizante, no la memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rambley-V3-10M | 9,58M | 2048 | CC-BY-SA-4.0 | Arquitectura personalizada, sin post-entrenamiento |
| Modelos tipo SmolLM2-135M | 135M | 8192 | Apache 2.0 (disponible) | Mucho mayor tamaño, datos y contexto; no disponible en la información proporcionada como comparativa formal |
| Alternativas de 10M con arquitectura estándar | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se han encontrado comparativas formales con modelos del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias
- El propio autor indica que el modelo "no es realmente útil para nada"; no está destinado a uso productivo.
- Rendimiento muy bajo en benchmarks estándar: ARC-Challenge acc_norm 22,1%, HellaSwag acc_norm 27,7%, PIQA acc_norm 57,2%, prácticamente en el nivel del azar en varias tareas.
- Riesgo alto de alucinación y de generación incoherente por el tamaño reducido y la ausencia de post-entrenamiento (sin RLHF/DPO/instrucciones).
- No es un modelo conversacional; no dispone de plantillas de chat ni de formato de instrucciones documentado.
- Contexto limitado a 2048 tokens; ventana deslizante de 128 tokens en la mayoría de capas.
- Idiomas soportados no disponibles; probable sesgo hacia el inglés por la composición de los datasets.
- Licencia CC-BY-SA-4.0: obliga a atribución y a compartir obras derivadas bajo la misma licencia, lo que puede ser restrictivo en algunos contextos comerciales.
- Arquitectura personalizada con `trust_remote_code`: el repositorio carga código arbitrario al ejecutar el modelo, lo que exige auditar el código antes de ejecutarlo en entornos de producción.
- El autor advierte de posible contaminación entre datasets fuente; no se ha realizado una evaluación exhaustiva de datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay señales de mantenimiento o soporte activo.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/glossia__Rambley-V3-10M
- Repositorio de preentrenamiento: https://code.allura.moe/fizz/lobotomy
- Virtual Head Attention: https://arxiv.org/abs/2610.17959v1
- Headwise gated attention: https://arxiv.org/abs/2505.06708v1
- Attention sinks (OpenAI): https://arxiv.org/abs/2508.10925
- Attention sinks (LLM-Core Xiaomi): https://arxiv.org/abs/2601.02780
- Ventana deslizante: https://arxiv.org/abs/2606.15378
- HoPE: http://arxiv.org/abs/2410.21216v2
- Preentrenamiento a nivel de parches: https://arxiv.org/abs/2407.12665v3
- Preentrenamiento a nivel de parches (Peng et al.): https://arxiv.org/abs/2605.06546
- Muon con Hyperball: https://arxiv.org/abs/2606.16899v1
- AIR LR scheduler: https://arxiv.org/abs/2610.40362
- Identity Hyperconnections: https://zhuanlan.zhihu.com/p/2010852389670908320
- Datasets: HuggingFaceTB/dclm-edu, common-pile/libretexts_filtered, common-pile/youtube_filtered, OpenBMB/UltraData-Math, gvlassis/ClimbMix, IFM/TxT360-v2, glossia/picl-text (todos en Hugging Face)
