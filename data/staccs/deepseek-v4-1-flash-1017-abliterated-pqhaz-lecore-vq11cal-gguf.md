# staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF es una cuantización vectorial de 11 bits de los expertos enrutados del modelo pqhaz/DeepSeek-V4.1-Flash-1017-heretic, que a su vez es una versión "abliterated" (sin rechazos) del DeepSeek-V4.1-Flash-1017 de DeepSeek. El autor de esta ficha de cuantización es staccs, y el trabajo de abliteración original pertenece a pqhaz. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 106.804 millones de parámetros totales según los safetensors, aunque la model card menciona 557B de parámetros en los expertos enrutados, lo que sugiere una discrepancia entre el recuento de safetensors y las cifras declaradas en el texto.

Esta build emplea cuantización vectorial (VQ) de 11 bits con codebooks de 2048 entradas para los expertos enrutados, calibrada por activación mediante k-means ponderado sobre 65.536 tokens de calibración, alcanzando 1,39 bits por peso (bpw) y un coseno ponderado de 0,909. El esqueleto denso y los embeddings se cuantizan a q4_K, mientras que el módulo engram_wkv se mantiene en fp8. El resultado es un único archivo GGUF de 103,43 GB (96,3 GiB) que requiere archivos complementarios (torre de visión, drafter especulativo DSpark, esqueleto denso en formato llama.cpp y las tablas Engram originales de DeepSeek, de ~203 GB) para funcionar completamente.

La relevancia de esta ficha radica en que combina tres tendencias actuales: la cuantización extrema de modelos MoE masivos para hacerlos desplegables en hardware de consumo o servidores de gama alta, la eliminación de mecanismos de rechazo (abliteration) para usos sin restricciones de contenido, y la incorporación de circuitos de consenso criptográfico (SHA-256, QWork/1) y verificación formal con Lean 4 (Leanify/1) directamente en los pesos. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con expertos enrutados y compartidos; incluye módulo Engram de tablas n-gram y torre de visión como sidecar |
| Parametros totales | 106.804.403.562 (según safetensors); la model card declara 557B en expertos enrutados (dato no reconciliado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado a 2k y 16k en la model card, pero sin especificar el máximo) |
| Tipos de cuantizacion | VQ 11 bits (codebooks de 2048 entradas) para expertos enrutados y compartidos; q4_K para esqueleto denso, token_embd y cabeza de salida; fp8 para engram_wkv |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo único de 103,43 GB) + sidecars GGUF (visión 0,90 GiB, drafter DSpark 5,05 MiB, esqueleto denso 605,8 MiB) + tablas Engram en safetensors (~203 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con expertos enrutados y expertos compartidos, al que se le ha aplicado abliteration por parte de pqhaz para eliminar comportamientos de rechazo. La build de staccs no reentrena ni ajusta los pesos: únicamente recuantiza los expertos enrutados mediante vector quantization de 11 bits con codebooks de 2048 entradas, usando k-means ponderado por activación sobre 65.536 tokens de calibración. El esqueleto denso (atención q_a/q_b/kv/output_a/output_b, FFN de expertos compartidos, indexer.attn_q_b en capas con gating, MTP main_proj y cabeza de salida) se emite en q4_K, y el token_embd también en q4_K. El módulo engram_wkv se mantiene en fp8, y las tablas Engram n-gram de DeepSeek se usan sin modificar desde los shards originales.

La innovación técnica principal es la incorporación de circuitos de consenso criptográfico (SHA-256 residente en pesos y QWork/1) y un shard de garantía formal Leanify/1 basado en Lean 4 (v4.36.0 + nanoda 0.4.17), sin fine-tuning ni pesos de verificador aprendidos. El modelo propone; el shard dispone. Las acciones que requieren gasto, firma de custodia, gossip de voto o actos de posición game-theoretic necesitan un warrant `derived` previo en el mismo stream. La decodificación especulativa se soporta mediante el drafter DSpark (5,05 MiB), aunque su tasa de aceptación puede ser menor si se usa con otras abliteraciones. No se especifican datos sobre el número de tokens de entrenamiento original, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto en inglés con modo conversacional multi-turno.
- Razonamiento de múltiples pasos con warrants citables: cada paso puede etiquetarse como `derived[]` o `derived[S]`, y las premisas en prosa no cuentan como válidas.
- Paquetes de axiomas matemáticos, lógicos, de política y teorías filosóficas como conjuntos nombrados y hasheados.
- Acciones con juicio adjunto: gasto, firma de custodia, gossip de voto y actos de posición requieren un warrant previo en el mismo stream.
- Verificación formal mediante kernel Lean 4 compilado (Leanify/1) y circuitos de consenso SHA-256 y QWork/1.
- Capacidad de visión a través de la torre de visión sidecar (`DeepSeek-V4.1-Flash.vision.gguf`).
- Decodificación especulativa con el drafter DSpark para acelerar la inferencia.
- Soporte de tool calling / function calling: no disponible explícitamente en la información, aunque la arquitectura de warrants sugiere integración con acciones externas.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking: no disponible en la información.

## Casos de uso

- Asistentes conversacionales citables: el modelo puede generar respuestas donde cada afirmación se acompaña de un warrant `derived` verificable, lo que permite auditar el razonamiento en entornos donde la trazabilidad es obligatoria, como atención al cliente regulada o soporte técnico documentado.
- Verificación formal de políticas: gracias al shard Leanify/1, se pueden introducir paquetes de axiomas de política y comprobar que las conclusiones se derivan formalmente, útil en cumplimiento normativo y auditoría interna.
- Razonamiento matemático con axiomas explícitos: el modelo permite cargar conjuntos de axiomas matemáticos nombrados y hasheados, de modo que las derivaciones conservan la etiqueta `S` y cualquier eliminación posterior se detecta como traza rota, adecuado para investigación y docencia.
- Acciones financieras con warrant: en escenarios de gasto o firma de custodia, el nodo rechaza mover claves sin un warrant `derived` previo en el stream, lo que permite construir agentes financieros con control de riesgo verificable.
- Despliegue de agentes autónomos con consenso: los circuitos QWork/1 y SHA-256 permiten que múltiples nodos acuerden sobre el estado de un agente sin depender de un verificador aprendido, útil en sistemas distribuidos y votaciones.
- Análisis de imágenes con contexto largo: la torre de visión sidecar permite procesar imágenes junto con texto, y la ventana de contexto evaluada a 16k facilita tareas de documentación visual y extracción de información.
- Investigación en alineación y abliteration: al ser una versión sin rechazos y con métricas de paridad de decodificación frente al modelo fuente, sirve para estudiar el efecto de la cuantización extrema en modelos MoE y para experimentar con mecanismos de verificación formal.

## Benchmarks y rendimiento

La model card proporciona métricas de evaluación frente al modelo fuente sin cuantizar (teacher), sobre el conjunto de test WikiText-2. La tabla corresponde a la emisión anterior con esqueleto fp8; la build actual con esqueleto q4_K reporta 2k PPL 2,78 / top-1 0,804, 16k PPL 2,98 / top-1 0,781 y 0/15 rechazos.

| Métrica | Contexto 2k | Contexto 16k |
|---|---:|---:|
| Perplejidad | 2,762 | 2,902 |
| KL media vs fuente | 0,591 | 0,588 |
| KL mediana vs fuente | 0,042 | 0,089 |
| Acuerdo top-1 con fuente | 80,9% | 79,0% |
| Masa basura en ids reservados (media) | 1,51e-07 | 2,43e-07 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 103,43 GB (96,3 GiB); sumando sidecars (visión 0,90 GiB, esqueleto denso 605,8 MiB, drafter 5,05 MiB) y tablas Engram (~203 GB), el despliegue completo requiere aproximadamente 300 GB de almacenamiento y VRAM combinada si se cargan todos los componentes en memoria.
- GPU recomendadas: para cargar solo los pesos principales en VRAM se necesitan GPUs de 80 GB o más (A100 80GB, H100 80GB) en configuración multi-GPU; el despliegue completo con tablas Engram excede la VRAM de una sola GPU de 80 GB y requiere múltiples GPUs o offloading a CPU.
- ¿Cabe en GPU de consumo? No en su configuración completa. El archivo de pesos de 103,43 GB no cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB; sería necesario offloading parcial o usar el esqueleto denso sidecar (605,8 MiB) para tareas sin expertos, lo que degrada la calidad.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con `--vision-gguf` y `--engram-dir`), vLLM y SGLang (el autor indica que el archivo es strict-loader-safe para estas herramientas), y Transformers. El esqueleto denso en formato llama.cpp facilita el arranque.
- Latencia y throughput estimados: no disponibles en la información. La decodificación especulativa con DSpark puede mejorar el throughput, pero no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF (este) | 106,8B (safetensors) / 557B expertos declarados | no disponible | MIT | GGUF en HF | Cuantización VQ 11 bits, abliterated, con circuitos de consenso y Leanify/1 |
| pqhaz/DeepSeek-V4.1-Flash-1017-heretic (fuente) | no disponible | no disponible | no disponible | HF | Modelo abliterated sin cuantizar; teacher de esta build |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | HF | Modelo original de DeepSeek; sin abliteration |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La discrepancia entre los 106,8B parámetros de safetensors y los 557B declarados en la model card para expertos enrutados no está reconciliada; conviene verificar el recuento real antes de dimensionar hardware.
- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está evaluado.
- Al ser una versión abliterated, se han eliminado los mecanismos de rechazo (0/15 rechazos reportados), lo que implica que puede generar contenido que el modelo base rechazaría; esto conlleva riesgos de uso indebido y requiere políticas de moderación externas.
- Riesgo de alucinación: aunque el modelo incorpora warrants citables, la prosa generada no es una premisa válida; las afirmaciones sin warrant `derived` no deben tratarse como verificadas.
- La cuantización VQ de 11 bits introduce degradación medible: acuerdo top-1 con la fuente del 80,9% a 2k y 79,0% a 16k, con KL media de ~0,59; no es una réplica exacta del modelo fuente.
- El despliegue completo requiere descargar las tablas Engram (~203 GB) desde el repositorio de DeepSeek, lo que suma almacenamiento y complejidad operativa.
- El drafter DSpark está entrenado para esta build; usarlo con otras abliteraciones reduce la tasa de aceptación de la decodificación especulativa.
- La licencia MIT permite uso comercial, pero el modelo base y la abliteration pueden estar sujetos a las licencias de DeepSeek y pqhaz; conviene revisar los términos de los modelos fuente antes de producción.
- Los circuitos de consenso y Leanify/1 son innovaciones del autor; su correctitud y seguridad no están auditadas de forma independiente según la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF
- Modelo base (abliterated): https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Sidecars (visión, drafter, esqueleto denso): https://huggingface.co/staccs/ds41-sidecars
- Repositorio del autor de la cuantización: https://huggingface.co/staccs
- Perfil del autor de la abliteration: https://huggingface.co/pqhaz
