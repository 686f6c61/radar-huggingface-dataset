# RheinIndustries/Qwen4-35B-A3B-MemoryCitation-LoRA

## Resumen

Qwen4-35B-A3B-MemoryCitation-LoRA es un conjunto de adaptadores LoRA de investigación publicados por Rhein Industries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador no modifica el modelo base: es un "drop-in" de 22,3 MB en formato PEFT (idéntico en GGUF para llama.cpp y en mlx-lm para Apple Silicon) que se aplica en tiempo de inferencia para inyectar memoria factual de largo plazo y citación literal de URLs web.

El problema que aborda es la tendencia de los LLM a alucinar URLs y fechas cuando se les pregunta por hechos recientes: en el modelo base sin adaptador, la tasa de URL verbatim exacta es del 2,67 % y la tasa de "fake-404" (URL inventada que devuelve 404) del 20 %. El adaptador M6_Soup35 eleva la citación verbatim exacta al 61,33 % y reduce la tasa de fake-404 al 0 % (40/40 abstenciones correctas), manteniendo el rendimiento general en el 91,67 % frente al 95,83 % del base.

La relevancia es doble: por un lado, demuestra que un adaptador de apenas 22 MB puede modificar de forma medible el comportamiento de citación de un MoE de 35B sin reentrenar el modelo; por otro, publica un benchmark reproducible de 278 hechos públicos de 2026 (releases de SDK en GitHub, noticias de Wikipedia bajo CC BY-SA 4.0 y documentación sintética del SDK RheinForge v4.2) junto con un estudio de ablación de 7 brazos. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) sobre Qwen4-35B-A3B; adaptador LoRA con rsLoRA |
| Parámetros totales | 35B en el modelo base; 11.698.176 parámetros en el adaptador (safetensors) |
| Parámetros activos | 3B (modelo base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | El adaptador se distribuye en f16 (GGUF) y bf16/f16 en PEFT y MLX; el base admite UD-Q4_K_M, Q8_0 y BF16 según la model card |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp LoRA), MLX (mlx-lm) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen4-35B-A3B, un MoE de 35B totales y 3B activos. La receta M2_Shared_Peak_DropIn aplica LoRA con rsLoRA (rank-stabilized LoRA) sobre las capas 12 a 39 con r=48, más adaptadores Mid-QSA en las capas 11, 15, 19 y 23 con r=16, entrenados con SFT de 7 vistas. No se usan `modules_to_save`, de modo que el adaptador es puramente aditivo y compatible con cualquier checkpoint del base. El adaptador M6_Soup35 se obtiene por "rewarded soup": una combinación lineal 0,65×M2 + 0,35×M6_AbstentionCPO, donde el segundo componente se entrena con CPO (contrastive preference optimization) para forzar la abstención cuando el hecho no está en el contexto recuperado.

El entrenamiento se orienta a dos objetivos acoplados: recuperar hechos no vistos (Unseen Fact %) y emitir la URL literal exacta (Exact Verbatim URL %). El estudio asociado incluye un perfilador de gradientes de 40 capas que compara `fact_tokens` frente a `url_tokens`, y un perfilador de router frío sobre 256 expertos. El brazo M4_ColdMoE_Router, que solo desbloquea 2 expertos sin hits por capa en L16–31, alcanza el 72,67 % de URL verbatim exacta con 0 % de fake-404 y sin olvido (95,83 %, 0,00 pp), y se presenta como la mejor arquitectura global del estudio, aunque no se distribuye como adaptador drop-in en este repositorio.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen4-35B-A3B.
- Memoria factual de largo plazo: recupera fechas de release, cambios principales y enlaces de documentación de hechos de 2026 no vistos durante el entrenamiento.
- Citación verbatim de URLs: emite la URL exacta (no parafraseada) con una tasa del 61,33 % en el benchmark propio.
- Abstención calibrada: 40/40 abstenciones correctas cuando el hecho no está disponible (tasa fake-404 del 0 %).
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma específica en la model card).
- Capacidades de agente y razonamiento multi-paso heredadas del base (no verificadas en la model card).
- Capacidades multilingües limitadas al inglés según la declaración del autor.
- Compatibilidad con llama.cpp, mlx-lm, Transformers/PEFT, vLLM y SGLang.

## Casos de uso

- Asistentes de documentación técnica: el adaptador permite responder "¿cuál es la fecha de release y el enlace exacto de tailwindcss v4.3.3?" citando la URL literal del release de GitHub, lo que reduce la fricción de verificación manual en equipos de soporte a desarrolladores.
- Verificación de hechos con trazabilidad: en pipelines de RAG, el adaptador puede usarse como capa de citación final que transforma pasajes recuperados en referencias URL exactas, con abstención explícita cuando el pasaje no contiene la URL.
- Generación de changelogs y notas de versión: dado un conjunto de releases de SDK, el modelo produce entradas con fecha, cambio principal y enlace directo, adecuado para automatizar la publicación de notas internas.
- Atención al cliente sobre base de conocimiento cerrada: con contexto recuperado de la documentación propia, el adaptador cita la página exacta y se abstiene si el artículo no cubre la consulta, reduciendo respuestas inventadas.
- Investigación sobre memoria en LLM: el benchmark de 278 hechos de 2026 y el estudio de 7 brazos permiten reproducir experimentos de colocación de memoria y comparar recetas LoRA sobre un MoE de 35B.
- Despliegue en Apple Silicon: la variante MLX de 27,6 MB permite probar el comportamiento de citación en un Mac sin GPU dedicada, útil para prototipado y evaluación rápida.
- Auditoría de alucinación de URLs: la tasa de fake-404 del 0 % convierte al adaptador en una referencia para medir y mitigar la invención de enlaces en sistemas de generación aumentada por recuperación.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el benchmark Base-Qwen4 Knowledge-Frontier 2026 (278 hechos públicos de 2026). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Modelo | Unseen Fact % | Exact Verbatim URL % | Both Fact+URL % | Fake-404 Rate % | General Ret % |
|---|---|---|---|---|---|
| M0_Base (referencia) | 43,33 % | 2,67 % | 2,00 % | 20,00 % | 95,83 % |
| M2_Shared_Peak_DropIn | 58,00 % | 56,67 % (98 % en noticias 2026) | 55,33 % | 0,00 % (40/40) | 95,83 % (0,00 pp) |
| M6_Soup35 (mejor drop-in) | 60,67 % | 61,33 % (60 % SDK, 98 % noticias) | 59,33 % | 0,00 % (40/40) | 91,67 % |
| M4_ColdMoE_Router (no incluido como drop-in) | no disponible | 72,67 % | no disponible | 0,00 % | 95,83 % (0,00 pp) |

## Requisitos de hardware

- VRAM estimada para el modelo base: 35B en BF16 requiere aproximadamente 70 GB de VRAM; en Q8_0 unos 37 GB; en UD-Q4_K_M unos 20-22 GB.
- El adaptador en sí ocupa 22,3 MB (PEFT/GGUF) o 27,6 MB (MLX), por lo que su coste de memoria es despreciable frente al base.
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB o RTX 4090 24 GB para Q4_K_M con `-ngl 99`; en consumer, RTX 3090/4090 con cuantización Q4.
- Cabe en GPU de consumo (RTX 4090, 3090) con cuantización Q4_K_M; en Apple Silicon se ejecuta vía mlx-lm con el checkpoint de 4 bits de mlx-community.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), mlx-lm, Transformers + PEFT, vLLM y SGLang.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Citación verbatim URL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MemoryCitation-LoRA (M6_Soup35) | 35B totales / 3B activos + 11,7M adaptador | no disponible | 61,33 % | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 2,67 % | Apache 2.0 | Hugging Face |
| M4_ColdMoE_Router (mismo estudio, no drop-in) | 35B totales / 3B activos | no disponible | 72,67 % | Apache 2.0 | Solo en el repo de estudio |
| Adaptadores LoRA de memoria factual de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está caracterizado.
- El benchmark es propio del autor (278 hechos de 2026) y no ha sido validado de forma independiente; las cifras no son comparables con MMLU, HumanEval u otros benchmarks estándar.
- El rendimiento general cae del 95,83 % al 91,67 % en M6_Soup35 (4,16 pp de olvido), lo que puede afectar a tareas generales distintas de la citación.
- Riesgo de alucinación persistente: aunque la tasa de fake-404 es del 0 % en el benchmark, un 38,67 % de URLs no se emiten de forma verbatim exacta, por lo que la verificación automática de enlaces sigue siendo recomendable en producción.
- La abstención calibrada se ha medido sobre un conjunto controlado; su comportamiento ante consultas ambiguas o fuera de distribución no está documentado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación (2026-12-08) es posterior a la del modelo base; conviene verificar la disponibilidad real del checkpoint Qwen4-35B-A3B antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia, que no se detalla en la información disponible.
- No se especifica la longitud de contexto soportada, lo que impide dimensionar casos de uso con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-MemoryCitation-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de estudio (7 brazos): https://github.com/Rhein-Industries/qwen4-longterm-memory-study
- Estudio de colocación y serving N-gram PLE: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- GGUF del base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX del base (4 bits): https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
