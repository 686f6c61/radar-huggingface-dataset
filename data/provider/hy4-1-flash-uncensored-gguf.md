# Provider/Hy4.1-flash-Uncensored-GGUF

## Resumen

Hy4.1-flash-Uncensored-GGUF es una cuantización GGUF del modelo `tencent/Hy4.1-flash` (aproximadamente 220.000 millones de parámetros totales) realizada por el usuario Provider, que combina una abliteración quirúrgica con preservación de norma y una cuantización MXFP4_MOE. El modelo pertenece a la familia Hunyuan de Tencent y emplea una arquitectura MoE (mixture of experts) con aproximadamente 12.000 millones de parámetros activos, atención MLA (multi-head latent attention), conexiones Hyper-Connections de 4 flujos, una tabla Engram de 64B y una ventana de contexto nativa de 1 millón de tokens, además de visión nativa.

La relevancia de esta variante radica en dos factores: por un lado, la abliteración se aplica únicamente sobre 72 proyecciones densas de escritura residual (capas 16–39), dejando intactos los 512 expertos MoE enrutados por capa y la tabla Engram; por otro, el formato MXFP4_MOE reduce el peso total a 143,32 GiB (5,62 BPW), lo que permite ejecutarlo en llama.cpp con una sola GPU de gama profesional. La abliteración busca reducir rechazos falsos positivos en escritura creativa, narración oscura, sátira y discusiones de seguridad defensiva, manteniendo ciertas barreras de cumplimiento regulatorio y histórico de la región del modelo base.

El repositorio está pensado para despliegues locales en llama.cpp a partir de la build b13689, con 1070 descargas y 2 likes a fecha de 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA, Hyper-Connections de 4 flujos y tabla Engram de 64B; visión nativa con mmproj |
| Parámetros totales | 218.938.353.741 (~220B) |
| Parámetros activos | ~12B (MoE) |
| Longitud de contexto | 1M tokens (contexto nativo del modelo base; ejemplo de uso con 65.536) |
| Tipos de cuantizacion | MXFP4 para expertos MoE enrutados (512 expertos/capa), Q8_0 para proyecciones densas, MLA, expertos compartidos e indexador, F32 para normas, gates y routers; mmproj en BF16; ~5,62 BPW |
| Idiomas soportados | No disponible (la metadata del Hub indica "no disponibles") |
| Licencia | tencent-hy-license (licencia "other" del Hub) |
| Formato de pesos | GGUF (5 shards MXFP4_MOE + mmproj BF16); requiere llama.cpp >= b13689 |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4.1-flash` es un transformer MoE con 218.938.353.741 parámetros totales y aproximadamente 12B activos, atención MLA (multi-head latent attention), Hyper-Connections de 4 flujos, una tabla Engram de 64B y 512 expertos MoE enrutados por capa. Incluye visión nativa mediante un proyector multimodal (mmproj). El contexto nativo declarado es de 1M tokens.

Esta variante GGUF aplica una cuantización MXFP4_MOE que coloca los expertos enrutados en MXFP4 y las proyecciones densas, atención MLA, expertos compartidos e indexador en Q8_0, con normas, gates y routers en F32. Sobre el modelo base se aplica una abliteración por ortogonalización biproyectada con preservación de norma, realizada en BF16 antes de la cuantización y limitada a 72 proyecciones densas de escritura residual (`attn_output`, `ffn_down_shexp`, `ffn_routed_up`) en las capas 16–39, con una diferencia de Frobenius relativa máxima del 2,47%. Los 512 expertos MoE enrutados por capa y la tabla Engram de 64B quedan intactos bit a bit. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional con contexto largo (hasta 1M tokens nativos).
- Razonamiento matemático y combinatorio; la model card verifica el resultado en "3/3" en problemas combinatorios.
- Generación y ejecución de código; la model card documenta un ejemplo de DLL con contenedor LRU de complejidad O(1).
- Multimodal con visión nativa mediante el proyector `mmproj-Hy4.1-flash-BF16.gguf`.
- Soporte de tool calling en paralelo (la model card verifica "parallel multi-tool calling").
- Modo "uncensored" mediante abliteración, orientado a reducir rechazos falsos positivos en ficción creativa, narración de RPG oscuro, sátira y discusión sobre seguridad defensiva.
- MoE con 512 expertos enrutados por capa y 64B deEngram para memorización estructurada.
- No se detallan capacidades específicas de otros idiomas; la metadata no indica idiomas soportados.

## Casos de uso

- Asistente conversacional de contexto largo: desplegar con llama-server usando `-c 65536` o superior para conversaciones de múltiples turnos con documentación extensa, aprovechando la ventana nativa de 1M tokens del modelo base.
- Generación de código y ejecución en local: el soporte de tool calling en paralelo permite integrarlo en pipelines de CI/CD o agentes de refactorización mediante function calling.
- Escritura creativa y narrativa sin fricción: la abliteración reduce rechazos en ficción oscura, RPG y sátira, por lo que es util para productos editoriales que requieren contenido narrativo sin falsos positivos del filtro.
- Investigación en seguridad defensiva: digests técnicos y discusiones sobre análisis de vulnerabilidades y fraude se benefician de la reducción de rechazos del modelo abliterated.
- Análisis multimodal con visión: cargar `mmproj-Hy4.1-flash-BF16.gguf` para describir y analizar imágenes en un entorno local gestionado por llama.cpp.
- Interacción por voz o visión con latencias controladas: el hardware de 143,32 GiB de pesos puede ejecutarse con cuantización MXFP4 en una sola GPU profesional o repartirse en varias consumer GPU, útil en despliegues on-premise.
- Agentes autónomos multi-paso: 512 expertos por capa y 64B Engram permiten mantener conocimiento factual estructurado en tareas agénticas con múltiples llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 154,9 GB totales, de los cuales 143,32 GiB son los 5 shards MXFP4_MOE; el mmproj suma 0,97 GiB. Estimar ~145–150 GiB de VRAM en BF16 de KV cache reducido, o 120–140 GiB con cuantización de caché y offload.
- GPU recomendadas: 1× RTX PRO 6000 Blackwell con NVFP4 (el sibling Basalt NVFP4 reporta 75–89 tok/s); en MXFP4 se requiere repartir entre varias GPU profesionales (H100 80 GB, A100 80 GB, RTX 6000 Ada) o configurar offload a CPU/RAM.
- GPU consumer: no cabe en GPUs consumer estándar (24–48 GB); con offload severo a RAM y llama.cpp podría ejecutarse, a costa de throughput drásticamente inferior.
- Despliegue: llama.cpp >= b13689 mediante `llama-server` con `-c 65536 -ngl 99 -fa on --jinja`, además del mmproj para visión.
- Latencia y throughput: la model card reporta 75–89 tok/s para el sibling NVFP4 en 1× RTX PRO 6000 Blackwell; no se reportan cifras específicas para esta variante MXFP4_MOE GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Uncensored-GGUF (este repo) | ~220B totales, ~12B activos | 1M (nativo) | MXFP4_MOE + Q8_0 + F32, mmproj BF16 | tencent-hy-license | GGUF en llama.cpp |
| Provider/Hy4.1-flash-Uncensored-Basalt | ~220B totales, ~12B activos | 1M (nativo) | Basalt NVFP4, 75–89 tok/s en RTX PRO 6000 | tencent-hy-license | GGUF/NVFP4 |
| Provider/Hy4.1-flash-GGUF (base, sin abliterar) | ~220B totales, ~12B activos | 1M (nativo) | MXFP4_MOE GGUF | tencent-hy-license | GGUF en llama.cpp |
| tencent/Hy4.1-flash (modelo base) | 218.938.353.741 totales, ~12B activos | 1M | Pesos originales BF16 | tencent-hy-license | Hugging Face |

## Limitaciones y advertencias

- La abliteración, aunque siendo quirúrgicamente mínima, puede degradar ligeramente la adherencia a instrucciones de seguridad y elevar el riesgo de contenido sensible; no es apta para entornos donde los filtros de contenido sean obligatorios por cumplimiento.
- La model card reconoce que ciertas barreras de cumplimiento histórico y regulatorio específicas del modelo base pueden permanecer activas; la abliteración no las elimina.
- Riesgo de alucinación propio de modelos MoE de gran tamaño; no se han publicado benchmarks que lo acoten.
- Contexto de 1M nativo, pero el ejemplo de despliegue usa 65.536 tokens, lo que indica que el uso a 1M requiere memoria y configuración muy superiores.
- Licencia `tencent-hy-license` (etiqueta "other" del Hub): no es una licencia permisiva; es imprescindible revisar el archivo LICENSE para cualquier uso comercial.
- Idiomas soportados no documentados en el Hub; no asumir cobertura multilingüe más allá de la que anuncie Tencent para el modelo base.
- El modelo se ejecuta únicamente en llama.cpp >= b13689 (por el formato MXFP4_MOE); versiones anteriores no cargarán los shards.
- Repositorio con solo 1070 descargas y 2 likes a fecha de la ficha: no es un despliegue con amplia validación comunitaria.
- El origen de la abliteración es un usuario externo, no el autor del modelo base; conviene validar calidad y seguridad por cuenta propia antes de producción.

## Enlaces

- Repositorio principal: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Hermano NVFP4 abliterado: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt
- GGUF base (sin abliterar): https://huggingface.co/Provider/Hy4.1-flash-GGUF
- NVFP4 base: https://huggingface.co/Provider/Hy4.1-flash-Basalt
- Documentación técnica de abliteración: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-GGUF/blob/main/ABLITERATION.md
- Scripts de extracción de direcciones de rechazo: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-GGUF/blob/main/scripts/extract_hy41_refusal_dirs.py
- Script de abliteración: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-GGUF/blob/main/scripts/abliterate_hy41_bf16.py
- Direcciones de rechazo precomputadas: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-GGUF/blob/main/hy41_refusal_dirs.npz
