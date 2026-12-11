# pilipalalala/loop_gdn_dsa_mla_300m

## Resumen

LoopHybridLM-300M es un modelo de lenguaje de aproximadamente 298,7 millones de parámetros publicado por el usuario pilipalalala en Hugging Face. Se trata de un modelo experimental de investigación que combina atención lineal (Gated DeltaNet), atención dispersa (DSA, con índice de bloques tipo Lightning Indexer) y atención completa con Multi-head Latent Attention (MLA) en una arquitectura de dos etapas con bucles recurrentes sobre las capas. El modelo está diseñado para ser totalmente compatible con `transformers` mediante `trust_remote_code=True`, incluyendo `Trainer`, `generate()` y `save_pretrained()`.

La propuesta técnica es relevante porque explora una vía híbrida para reducir el coste computacional del contexto largo: el 75% de las capas del bloque frontal usan Gated DeltaNet (atención lineal con estado recurrente), un 25% usan MLA con atención dispersa, y solo la etapa final (4 capas) emplea MLA completa para el refinamiento global. Además, el bloque frontal se ejecuta dos veces con pesos compartidos pero estados de caché independientes por vuelta, una técnica de "looped transformer" que aumenta la profundidad efectiva sin incrementar el número de parámetros.

El modelo no dispone de información publicada sobre datos de entrenamiento, idiomas soportados ni resultados de benchmarks, y cuenta con cero descargas y cero "likes" en el momento de redactar esta ficha, lo que lo sitúa como un artefacto de investigación muy reciente y sin validación externa conocida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con bucles: etapa frontal (GDN + DSA sobre MLA) ejecutada 2 veces + etapa final de MLA completa |
| Parámetros totales | 298.717.636 (≈298,5 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; se podría cuantizar con herramientas externas, pero no se documenta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

La arquitectura se divide en dos etapas. La etapa frontal consta de 12 capas físicas que se ejecutan dos veces (24 capas virtuales): 9 capas de `GatedDeltaNetAttention` (75%) y 3 capas de `MLAAttention` con `use_sparse_attention=True`, es decir, MLA con indexación dispersa por bloques mediante un Lightning Indexer. Antes de cada vuelta se inyecta un `loop_emb` aprendido que distingue explícitamente la primera de la segunda iteración. Cada capa mantiene sus propios `RMSNorm` por índice de bucle (`input_layernorms`, `post_attention_layernorms`, y también los `o_norms` internos de GDN y los `q_a_layernorms`/`kv_a_layernorms` de DSA), lo que evita la deriva de distribución entre vueltas. El estado recurrente se gestiona con `LoopHybridCache`: los pesos se comparten entre vueltas, pero cada bucle mantiene cachés independientes de estado recursivo y convolucional de GDN, caché KV comprimida de MLA e índices dispersos de DSA (`dsa_idx_k`).

La etapa posterior consta de 4 capas físicas ejecutadas una sola vez, todas con `MLAAttention(use_sparse_attention=False)`, es decir, MLA completa que realiza una recuperación global sin pérdida sobre la caché KV comprimida y refina la representación final. En total hay 16 capas físicas que producen 28 capas virtuales de profundidad. No se dispone de información sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva mediante `generate()` de `transformers`, con soporte de `AutoModelForCausalLM(..., trust_remote_code=True)`.
- Compatibilidad con el ecosistema `transformers`: `Trainer`, `save_pretrained()` y `push_to_hub()`.
- Atención lineal con estado recurrente (Gated DeltaNet) orientada a eficiencia en secuencias largas.
- Atención dispersa por bloques con Lightning Indexer (DSA) para reducir el coste de atención en la etapa frontal.
- Recuperación global con MLA completa en la etapa final, pensada para refinar representaciones.
- Soporte de caché híbrida por bucle (`LoopHybridCache`) con estados separados por iteración.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en arquitecturas híbridas de atención: el modelo sirve como banco de pruebas reproducible para comparar Gated DeltaNet, MLA dispersa y MLA completa dentro de un mismo modelo, gracias a su licencia Apache 2.0 y a su integración nativa con `transformers`.
- Experimentos con transformers en bucle (looped transformers): permite estudiar el efecto de compartir pesos entre vueltas manteniendo estados de caché independientes, con un script de verificación (`verify_and_save.py`) incluido en el repositorio.
- Prototipado de eficiencia en contexto largo: la combinación de atención lineal y dispersa está pensada para reducir el coste de atención; el modelo puede usarse para medir latencia y memoria en secuencias largas frente a un transformer denso del mismo tamaño.
- Fine-tuning ligero en una sola GPU de consumo: con ~300 M de parámetros y pesos en safetensors de 0,6 GB, cabe en GPUs consumer (por ejemplo, RTX 3060/4060/4090) para tareas de ajuste supervisado con `Trainer`.
- Evaluación de decodificación y caché: útil para validar el comportamiento de `LoopHybridCache` en `generate()` y para depurar la gestión de estados por bucle en pipelines de inferencia.
- Base para destilación o comparativas académicas: al ser un modelo pequeño y de licencia permisiva, puede servir como alumno o como referencia en estudios de arquitecturas eficientes.
- Docencia y divulgación: ejemplo práctico de cómo implementar atención lineal, atención dispersa y MLA en un mismo modelo compatible con Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp32/bf16): aproximadamente 1,2 GB en fp32 y 0,6 GB en bf16 para los pesos; el estado de caché híbrida por bucle añade memoria adicional no cuantificada en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en bf16/fp16; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no se documentan requisitos oficiales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la naturaleza de código personalizado (`custom_code`) probablemente requiera adaptaciones para estos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopHybridLM-300M (este modelo) | ≈298,5 M | no disponible | Híbrido GDN + DSA + MLA con bucles | Apache 2.0 | Hugging Face, código personalizado |
| Qwen2.5-0.5B | ≈494 M | 32 768 tokens | Transformer denso | Apache 2.0 | Hugging Face, ampliamente validado |
| SmolLM2-360M | ≈362 M | 8 192 tokens (ampliable) | Transformer denso | Apache 2.0 | Hugging Face, ampliamente validado |
| Phi-3-mini (3,8B) | ≈3,8 B | 4 096–128 000 tokens | Transformer denso | MIT | Hugging Face, ampliamente validado |

La comparación con alternativas consolidadas es limitada porque no hay benchmarks publicados para este modelo; los modelos de la tabla se incluyen como referencia de categoría (modelos pequeños de licencia permisiva), no como comparación de rendimiento verificada.

## Limitaciones y advertencias

- No hay información publicada sobre sesgos conocidos; al ser un modelo sin validación externa, se debe asumir riesgo de sesgos no caracterizados.
- Riesgo de alucinación: no cuantificado; sin benchmarks ni evaluación de fidelidad, no se recomienda su uso en producción para tareas sensibles.
- Limitaciones de contexto e idioma: se desconoce la longitud de contexto soportada y los idiomas de entrenamiento; no se debe asumir competencia multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de desplegarlo.
- El repositorio tiene cero descargas y cero "likes", y fue creado en diciembre de 2026; no hay evidencia de uso o validación por terceros.
- La arquitectura con código personalizado (`custom_code`) puede no funcionar con motores de inferencia estándar (vLLM, llama.cpp, TGI) sin adaptaciones.
- El estado de caché híbrida por bucle puede complicar el despliegue en producción y el batching dinámico.
- No se documentan los datos de entrenamiento, por lo que no se puede evaluar el cumplimiento de licencias de datos ni la calidad del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pilipalalala/loop_gdn_dsa_mla_300m
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
