# ziig/aetherweave-v1-safetensors

## Resumen

Aetherweave V1 es un modelo de lenguaje de 9.653 millones de parámetros publicado por el usuario ziig en Hugging Face, distribuido en formato safetensors y en precisión fp16. Se trata de un fine-tune derivado de DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, un modelo de la familia Qwen 3.5 de 9B orientado a rol y a generación sin filtros. Por tanto, hereda la arquitectura transformer densa de dicha familia y se posiciona como una variante de rol conversacional (RP) publicada bajo licencia Apache 2.0.

La relevancia del modelo es limitada desde el punto de vista de investigación: cuenta con 22 descargas y 0 likes en el momento de la consulta, y la model card es extremadamente escueta. El autor recomienda explícitamente usar la versión GGUF (Qwen3.5-9B-RP-Aetherweave_V1) frente a estos pesos safetensors, alegando que el GGUF "es mucho menos probable que tenga problemas". Esto sugiere que la distribución en fp16 puede presentar incidencias de carga, y de hecho se menciona un archivo adapter_merge.json que "no es necesario pero da contexto sobre problemas".

El modelo no documenta idiomas soportados, pipeline, ni detalles de entrenamiento. La información disponible se limita a los metadatos de Hugging Face, el tamaño real de parámetros y la relación con su modelo base. Todo lo que no figure en esta ficha debe considerarse no disponible y no debe inferirse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de la familia Qwen 3.5, según el modelo base; no detallada en la model card) |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en esta publicación; existe una versión GGUF separada (Qwen3.5-9B-RP-Aetherweave_V1) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de lo que implica el modelo base: un transformer denso de la familia Qwen 3.5 con 9.653 millones de parámetros. La model card no detalla número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. El sufijo "MTP" del modelo base podría sugerir multi-token prediction, pero no se confirma en la información proporcionada.

Tampoco se documentan los datos de entrenamiento: no hay cifras de tokens, composición del dataset, ni mención a RLHF, DPO o cualquier etapa de alineamiento. El nombre del modelo base ("Uncensored", "Heretic") indica que el fine-tune previo eliminó o redujo los filtros de seguridad, pero no se especifica la metodología. La model card solo indica que los pesos se ofrecen en fp16 y que existe un archivo adapter_merge.json cuyo contenido no se detalla.

## Capacidades

- Generación de texto y conversación multi-turno, orientada a rol (RP) según la naturaleza del modelo base.
- Generación sin filtros de contenido, heredada del linaje "Uncensored/Heretic" del modelo base.
- Capacidades de razonamiento, código y matemáticas: no documentadas de forma específica para este fine-tune.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está afinado sobre una base orientada a RP, por lo que su uso principal es la generación de diálogo de personajes y ficción conversacional con contexto multi-turno.
- Generación creativa sin restricciones temáticas: útil para escritura de ficción que aborde temas que los modelos alineados rechazarían, gracias a la naturaleza "uncensored" del linaje.
- Prototipado local de asistentes conversacionales: con 9,6B de parámetros en fp16 (unos 19,3 GB de repo) puede desplegarse en una GPU de 24 GB o en configuraciones con cuantización GGUF en hardware más modesto.
- Experimentación con fine-tuning sobre modelos Qwen 3.5: al estar bajo Apache 2.0, sirve como punto de partida para ajustes posteriores en investigación de alineamiento o desalineamiento.
- Evaluación comparativa de variantes de rol: permite contrastar el comportamiento de distintos merges/fine-tunes de la misma familia base.
- Generación de diálogos para videojuegos o simulaciones: su naturaleza conversacional encaja en NPCs y sistemas de diálogo, siempre que el contenido generado se filtre a posteriori si el producto es público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 19-20 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 justo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 con contexto moderado; en GPUs de 16 GB o menos sería necesario recurrir a la versión GGUF cuantizada (Q4/Q5/Q8).
- Opciones de despliegue: llama.cpp u Ollama mediante el GGUF publicado por el autor; vLLM o TGI para los safetensors fp16; transformers como vía estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aetherweave V1 (este) | 9,65B | No disponible | Apache 2.0 | safetensors fp16 + GGUF |
| Modelo base (DavidAU/Qwen3.5-9B-...-MAX-MTP) | ~9B | No disponible | No disponible en esta ficha | Hugging Face |
| Qwen 3.5 9B (familia original) | ~9B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card es mínima: no hay información sobre sesgos, datos de entrenamiento ni evaluación, lo que impide auditar el modelo.
- El linaje "Uncensored/Heretic" implica ausencia o reducción de filtros de seguridad; el modelo puede generar contenido dañino, ofensivo o ilegal sin restricciones. No apto para productos de cara al público sin moderación adicional.
- Riesgo elevado de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad.
- El autor advierte que los safetensors pueden presentar problemas de carga y recomienda el GGUF; la distribución fp16 no es la vía principal sugerida.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin filtros puede acarrear responsabilidad legal según la jurisdicción y el uso.
- Idiomas y contexto no declarados: no debe asumirse soporte multilingüe ni una ventana de contexto concreta.
- Solo 22 descargas y 0 likes: sin validación comunitaria ni informes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ziig/aetherweave-v1-safetensors
- Versión GGUF recomendada por el autor: https://huggingface.co/ziig/Qwen3.5-9B-RP-Aetherweave_V1
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
