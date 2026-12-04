# tranbateo/qwen3-8b-ai-tutor-vn

## Resumen

qwen3-8b-ai-tutor-vn es un ajuste fino (fine-tuning) del modelo Qwen3-8B de Alibaba, publicado por el usuario tranbateo en Hugging Face y distribuido exclusivamente en formato GGUF cuantizado a Q8_0 para su uso con llama.cpp y Ollama. El nombre sugiere una especialización como tutor de IA para vietnamita ("ai-tutor-vn"), aunque la model card no documenta explícitamente el dataset de entrenamiento ni el objetivo concreto del ajuste. El modelo parte de la arquitectura Qwen3-8B, un transformer denso de 8.190.735.360 parámetros.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeño (8B) empaquetado para inferencia local en hardware de consumo, con un único archivo de pesos en Q8_0 que ocupa aproximadamente 8,7 GB. Es útil para quien busque un modelo conversacional en vietnamita o un punto de partida para experimentar con ajustes finos de Qwen3 en entornos sin GPU de datacenter.

No obstante, la información pública es muy escasa: no se declara licencia, no se especifican idiomas, no hay benchmarks ni detalles del proceso de entrenamiento. Cualquier evaluación rigurosa debe considerar estas carencias antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (Qwen3-8B base soporta hasta 32.768 tokens nativos, ampliable; no confirmado para este ajuste) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | no disponible (el nombre sugiere vietnamita; no confirmado) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B: un transformer denso con atención por grupos (GQA), normalización RMSNorm y embeddings rotatorios (RoPE), diseñado por el equipo Qwen de Alibaba. Según la model card, el ajuste fino y la conversión a GGUF se realizaron con Unsloth, una librería de entrenamiento optimizada que acelera el fine-tuning y la exportación a formatos de inferencia local. El autor afirma que el entrenamiento fue "2x más rápido" gracias a Unsloth, pero no se detalla el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

No hay información sobre la innovación técnica del ajuste (por ejemplo, si se usó LoRA, QLoRA o entrenamiento completo), ni sobre si se preservó la capacidad de "thinking mode" de Qwen3. Tampoco se documenta el proceso de cuantización a Q8_0 más allá de la mención a Unsloth. En ausencia de estos datos, debe asumirse que el modelo conserva las características arquitectónicas del Qwen3-8B base, pero el comportamiento específico tras el ajuste no está verificado.

## Capacidades

- Generación de texto conversacional multi-turno, orientada presumiblemente a tareas de tutoría educativa.
- Razonamiento y matemáticas básicas, heredadas del Qwen3-8B base (no verificado tras el ajuste).
- Generación de código, si el ajuste no degradó esta capacidad del modelo base.
- Soporte de tool calling / function calling: no confirmado para este ajuste; el Qwen3 base lo soporta, pero no hay evidencia de que se haya preservado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no disponibles; el nombre sugiere vietnamita, pero no hay documentación.
- Modo "thinking" (etiquetas think): no confirmado; el Qwen3 base lo incluye, pero el ajuste podría haberlo alterado.
- Visión o audio: no disponible (el modelo es solo texto; la mención a `llama-mtmd-cli` en la model card es genérica de la plantilla de Unsloth, no indica multimodalidad real).

## Casos de uso

- Tutoría educativa en vietnamita: si el ajuste cumple lo que su nombre indica, podría usarse para responder dudas de estudiantes en vietnamita con un tono pedagógico. Adecuado por su tamaño (8B) y su empaquetado GGUF para despliegue local en centros educativos con hardware modesto.
- Asistente conversacional local en escritorio: con el archivo Q8_0 (~8,7 GB) puede ejecutarse en una GPU de consumo con 12 GB de VRAM o en CPU con suficiente RAM, ofreciendo privacidad total al no requerir conexión a la nube.
- Prototipado rápido con Ollama: la model card incluye un Modelfile de Ollama, lo que permite desplegar el modelo con un solo comando para pruebas de concepto y demos internas.
- Generación de material didáctico: para crear ejercicios, explicaciones o resúmenes en vietnamita, siempre que se valide la calidad del ajuste con pruebas propias.
- Base para nuevos ajustes finos: al ser un GGUF Q8_0, no es ideal para reentrenar, pero sirve como referencia de comportamiento para comparar con el Qwen3-8B original.
- Evaluación comparativa de ajustes comunitarios: útil para investigadores que estudien cómo los fine-tunes comunitarios de Qwen3 alteran el rendimiento del modelo base en tareas multilingües.
- Inferencia en entornos con restricciones de red: al ser un archivo único descargable, puede desplegarse en máquinas aisladas (offline) para tareas de tutoría o asistencia sin exponer datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa aproximadamente 8,7 GB; con overhead de contexto, se recomiendan al menos 10-12 GB de VRAM para GPU.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), A100 (40/80 GB) o H100 para mayor throughput. También funciona en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) con contexto reducido.
- ¿Cabe en GPU de consumo? Sí, en GPUs con 12 GB o más de VRAM usando Q8_0; en GPUs de 8 GB habría que recurrir a cuantizaciones menores (no publicadas en este repo) o a offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (Modelfile incluido), y potencialmente cualquier frontend compatible con GGUF. No se menciona soporte para vLLM o TGI, que requieren formatos safetensors.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la longitud de contexto. En una RTX 4090, un modelo 8B en Q8_0 suele generar del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-ai-tutor-vn | 8,19B | no disponible | no disponible | GGUF Q8_0 | Hugging Face (349 descargas) |
| Qwen3-8B (base) | 8,19B | 32.768 tokens nativo | Apache 2.0 (según Qwen) | safetensors, GGUF | Hugging Face, ampliamente disponible |
| Llama 3.1 8B | 8,03B | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Hugging Face, ampliamente disponible |
| Mistral 7B v0.3 | 7,24B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente disponible |

La comparativa se basa en datos públicos de los modelos base; no hay benchmarks del ajuste que permitan comparar rendimiento real. El Qwen3-8B original ofrece licencia Apache 2.0 y contexto documentado, ventajas que este ajuste no declara.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o asumir riesgo legal.
- Idiomas no documentados: el nombre sugiere vietnamita, pero no hay confirmación; el rendimiento en castellano u otros idiomas es incierto.
- Sin benchmarks: no hay evidencia de que el ajuste mejore al Qwen3-8B base en ninguna tarea; podría incluso degradarlo.
- Riesgo de alucinación: inherente a los modelos de 8B, especialmente en tareas de tutoría donde la precisión factual es crítica.
- Contexto no confirmado: si el ajuste redujo la ventana de contexto, las conversaciones largas podrían truncarse sin aviso.
- Tool calling y modo thinking no verificados: no se debe asumir que funcionan tras el ajuste.
- Único archivo Q8_0: no hay cuantizaciones menores (Q4_K_M, Q5_K_M) para GPUs de 8 GB, lo que limita el despliegue en hardware modesto.
- Model card mínima: sin información sobre sesgos, dataset o evaluación; no apto para producción sin validación propia.
- Fecha de creación futura (2026-11-14): dato anómalo que sugiere posible error en los metadatos; conviene verificar la autenticidad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/tranbateo/qwen3-8b-ai-tutor-vn
- Unsloth (herramienta de entrenamiento y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue con Modelfile): https://ollama.com
- Qwen3-8B base (referencia): https://huggingface.co/Qwen/Qwen3-8B
