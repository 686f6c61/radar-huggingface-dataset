# ThakiCloud/Qwen3.8-27B-Human-KO-NVFP4

## Resumen

Qwen3.8-27B-Human-KO-NVFP4 es una versión cuantizada en NVFP4 del modelo ThakiCloud/Qwen3.8-27B-Human-KO, desarrollado por ThakiCloud. Se trata de un modelo de lenguaje de gran escala orientado a la generación de texto en coreano, con ajuste de estilo conversacional (style alignment) sobre una base Qwen3.8 de 27B de parámetros nominales (18.800.348.400 parámetros reales según los metadatos del Hub). Su pipeline declarado es text-generation, aunque los tags incluyen también image-text-to-text, lo que sugiere que la arquitectura base Qwen3.8 incorpora capacidad multimodal.

La cuantización NVFP4 reduce los pesos a W4A4 en las capas lineales con FP8 dinámico en la atención, empleando llm-compressor con GPTQ y el formato compressed-tensors, de modo que vLLM lo reconoce automáticamente. El repositorio ocupa 22,9 GB y está pensado para servirse con ventana nativa de 262.144 tokens (256k) en una única GPU Blackwell B200, aprovechando los kernels FP4 nativos de SM100+.

Su relevancia actual radica en dos aspectos: por un lado, demostrar que la cuantización a 4 bits apenas altera el comportamiento estilístico y la precisión en coreano (deltas emparejados no distinguibles en KMMLU y HAE-RAE con muestras de 500 y 199 ítems); por otro, que acompaña al paper arXiv:2609.11291 sobre efectos colaterales del ajuste de estilo de respuesta en un modelo coreano de 27B, en el que se documentan cambios no previstos en la tasa de abstención y en la divulgación no solicitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8 (transformer decoder-only, familia Qwen3.5/3.8; tag `qwen3_5`) |
| Parametros totales | 18.800.348.400 (27B nominales en el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (ventana nativa); 256k servidos en una B200 |
| Tipos de cuantizacion | NVFP4: W4A4 en capas lineales, FP8 dinámico en atención; GPTQ con llm-compressor; formato compressed-tensors |
| Idiomas soportados | Coreano (`ko`); multilingüe de la base Qwen3.8 no detallado en la ficha |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con `transformers` y vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint ThakiCloud/Qwen3.8-27B-Human-KO, que a su vez deriva de la familia Qwen3.8 (tag de arquitectura `qwen3_5`). La base es un transformer decoder-only de 27B nominales con ventana de contexto nativa de 262.144 tokens; el pipeline incluye `image-text-to-text`, lo que indica soporte multimodal heredado de la arquitectura Qwen3.8, aunque la model card solo describe capacidades de texto. El proceso de cuantización emplea llm-compressor con el algoritmo GPTQ en formato NVFP4: pesos y activaciones a 4 bits en las capas lineales y FP8 dinámico en la atención, empaquetado como compressed-tensors para que vLLM lo cargue directamente.

El ajuste de estilo que da nombre al modelo base (Human-KO) se documenta en el paper arXiv:2609.11291, "Off-Target Effects of Response-Style Alignment in a Korean 27B Language Model". Según el resumen del autor, el ajuste movió dos comportamientos no entrenados explícitamente: la abstención ante preguntas sociales ambiguas (evaluada con KoBBQ) y la divulgación no solicitada en orientación sobre valores. Ambos cambios operaron a través de la política de emisión (frecuencia con la que responde y extensión de la respuesta) más que en el contenido de las respuestas. El experimento controlado con seis semillas (tres de estilo y tres neutras), fijando prompts, receta, volumen de datos y servicio, mostró rangos de tasa de respuesta que no se solapan. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Las mediciones del autor sobre la cuantización (comparación emparejada frente al original bf16, 2026-09-02) indican: respuesta ancla a T=0 idéntica; tasa de viñetas en generación libre del 2,0% en ambos (n=200); longitud mediana 220 caracteres en bf16 frente a 249 en NVFP4; KMMLU delta emparejado de −1,0 pp (8 frente a 13 ítems, n=500, z=1,09); HAE-RAE delta emparejado de +1,0 pp (13 frente a 11 ítems, n=199, z=0,41). El autor corrige cifras anteriores (−2,4 pp y +4,9 pp) que comparaban recuentos de ítems distintos.

## Capacidades

- Generación de texto conversacional en coreano con registro cortés y control estilístico.
- Razonamiento y respuesta a preguntas en coreano (evaluado en KMMLU y HAE-RAE frente al original bf16).
- Capacidad multimodal heredada de la arquitectura Qwen3.8 (tag `image-text-to-text`), aunque no documentada en la model card.
- Ventana de contexto muy larga: 262.144 tokens nativos, con caché KV de 2.143.277 tokens medida en una B200 con vLLM 0.28.
- Concurrencia: 8,18x de concurrencia máxima en peticiones de 262.144 tokens.
- Comportamiento de abstención en preguntas sociales ambiguas (KoBBQ) calibrado implícitamente por el ajuste de estilo.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio o visión documentadas: no disponible.

## Casos de uso

- Atención al cliente en coreano: el modelo mantiene registro cortés y respuestas breves (mediana de ~249 caracteres en generación libre) gracias al ajuste de estilo, por lo que encaja en asistentes conversacionales multi-turno donde importa el tono consistente.
- Procesamiento de documentos largos con 256k de contexto: permite resumir o responder preguntas sobre expedientes extensos en una sola pasada, sin trocear, reduciendo errores de coherencia entre fragmentos.
- Servicio de alta concurrencia en una B200: la caché KV de 2,14 M tokens y la concurrencia 8,18x permiten atender simultáneamente varias peticiones de contexto máximo en una única GPU, útil para picos de carga en producción.
- Evaluación de efectos colaterales de alineación: el checkpoint sirve como referencia reproducida para estudiar cómo el ajuste estilístico altera tasas de abstención y de divulgación, siguiendo el protocolo del paper arXiv:2609.11291.
- Traducción o adaptación de contenido coreano con matiz estilístico: al preservar la distribución de registro (tasa de viñetas del 2,0% y longitudes similares al bf16), es adecuado para pipelines editoriales que exigen respuestas en prosa breve.
- Puntos de referencia en cuantización: permite medir el impacto de NVFP4 frente al bf16 original empleando el mismo conjunto de ítems emparejados (KMMLU n=500, HAE-RAE n=199), replicando la metodología del autor.
- Prototipado con vLLM: la carga directa en compressed-tensors con `trust_remote_code=True` facilita integrar el modelo en un stack vLLM sin conversión adicional de pesos.

## Benchmarks y rendimiento

| Benchmark | bf16 original | NVFP4 (este modelo) | Delta emparejado | n |
|---|---|---|---|---|
| KMMLU | no disponible en absoluto | delta −1,0 pp (8 vs 13 ítems) | no distinguible, z=1,09 | 500 |
| HAE-RAE | no disponible en absoluto | delta +1,0 pp (13 vs 11 ítems) | no distinguible, z=0,41 | 199 |
| Tasa de viñetas en generación libre | 2,0% | 2,0% | igual | 200 |
| Longitud mediana de respuesta | 220 caracteres | 249 caracteres | similar (sin test de significancia) | — |
| Respuesta ancla a T=0 | corta y cortés | idéntica | preservada | — |

Métricas de servicio medidas en 1x B200 con vLLM 0.28 y gpu-mem-util 0,90: caché KV de 2.143.277 tokens y concurrencia máxima de 8,18x para peticiones de 262.144 tokens. No se publican puntuaciones absolutas de KMMLU o HAE-RAE en la model card, solo los deltas emparejados.

## Requisitos de hardware

- VRAM para los pesos: 22,9 GB (21,3 GiB) en NVFP4; a ello se suma la caché KV, que en la medición del autor ocupa hasta 2.143.277 tokens en una B200 con gpu-mem-util 0,90.
- GPU recomendadas: NVIDIA B200 (SM100+, kernels FP4 nativos). Arquitecturas anteriores a SM100 pueden no cargar el modelo o ejecutarlo mucho más lento con kernels de respaldo.
- GPU de consumidor: no recomendado; el modelo requiere SM100 o superior y 22,9 GB solo en pesos, por lo que queda fuera de GPUs consumer convencionales.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors, verificado con 0.28); `transformers` con `trust_remote_code=True`; no se indica soporte de llama.cpp, Ollama ni TGI.
- Ventana máxima en servicio: 262.144 tokens con `max_model_len=262144`.
- Latencia y throughput: no se publican valores absolutos; solo la concurrencia máxima de 8,18x a 262.144 tokens por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiCloud/Qwen3.8-27B-Human-KO-NVFP4 (este) | 18,8B (27B nominales) | 262.144 | NVFP4 (W4A4 + FP8 atención) | Apache-2.0 | Hugging Face, vLLM |
| ThakiCloud/Qwen3.8-27B-Human-KO (bf16 base) | 27B nominales | 262.144 | bf16 sin cuantizar | Apache-2.0 | Hugging Face |
| Otros modelos coreanos de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros checkpoints Qwen3.8 cuantizados a NVFP4 | no disponible | no disponible | NVFP4 | no disponible | no disponible |

No hay en la información proporcionada datos de modelos comparables adicionales (tamaño, contexto, rendimiento, licencia y disponibilidad) más allá del modelo base. Los únicos puntos de comparación verificados son el propio bf16 original (deltas emparejados de KMMLU y HAE-RAE) y las métricas de servicio en B200.

## Limitaciones y advertencias

- "No distinguible" no equivale a "sin pérdida": con muestras de 500 y 199 ítems, una degradación fina del orden de 1-2 pp queda por debajo del límite de detección.
- El desplazamiento de longitud mediana (220 → 249 caracteres) es una observación direccional sin test de significancia sobre la dispersión de las muestras.
- La dispersión por reconstrucción de la cuantización (diferencia entre aplicar la misma receta dos veces) no se ha medido por separado.
- Todos los caveats del modelo original se heredan íntegramente: juez sin calibrar, seguridad heredada tal cual de la base, etc.
- El ajuste de estilo desplazó de forma no intencionada la abstención ante preguntas sociales ambiguas (KoBBQ) y la divulgación no solicitada en orientación sobre valores; conviene revisar ambos ejes antes de desplegar en dominios sensibles.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible como medición específica; se aplican las advertencias generales del modelo base y del juez sin calibrar.
- Idiomas: la model card solo declara coreano; no se documenta cobertura multilingüe concreta ni calidades por idioma.
- Hardware: requiere SM100+ (B200); en arquitecturas inferiores puede fallar la carga o degradarse gravemente el rendimiento.
- Licencia Apache-2.0: uso comercial permitido, manteniendo NOTICE y DATA_PROVENANCE.md con el contenido del repositorio original.
- La compresión NVFP4 solo es válida para atención con FP8 dinámico y capas lineales W4A4; no usar en entornos sin kernels compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-NVFP4
- Modelo base: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO
- Paper: https://arxiv.org/abs/2609.11291 (Off-Target Effects of Response-Style Alignment in a Korean 27B Language Model)
- Repositorios de código, demos o blogs adicionales: no disponible en la información proporcionada.
