# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.2283.2283

## Resumen

El modelo `scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.2283.2283` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint de pesos correspondiente al paso 2.283 de un entrenamiento de 2.283 pasos totales, es decir, el estado final del ciclo de ajuste. El nombre del repositorio sugiere que el ajuste se ha realizado sobre el entorno ScienceWorld, un benchmark de razonamiento científico y ejecución de tareas en un mundo simulado, con un tamaño de batch de 32 y algún tipo de configuración de entrenamiento identificada como "hB_IL".

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros totales según los pesos en safetensors. No se ha publicado información sobre el dataset de ajuste, la composición de los datos, la metodología de entrenamiento (si hubo RLHF, DPO o simple SFT) ni resultados de evaluación. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card es extremadamente escasa: solo indica la licencia, el modelo base y el paso del checkpoint.

La relevancia de este modelo es limitada fuera de su contexto original. Se trata de un artefacto de investigación asociado a un experimento concreto (probablemente un trabajo sobre agentes en entornos simulados o aprendizaje por imitación, dado el sufijo "IL" que suele indicar imitation learning), sin documentación técnica que permita evaluar su calidad o reproducibilidad. Para cualquier uso en producción, se recomienda partir del modelo base original o de ajustes con documentación completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base: 128.000 tokens según la familia Llama 3.2, no confirmado en este repo) |
| Tipos de cuantización | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible (heredados del base, no documentados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base está entrenado con datos multilingües y ajustado con instrucciones y preferencias humanas (RLHF/DPO) por Meta, aunque los detalles exactos de esa fase no se reproducen en este repositorio.

Sobre el ajuste fino realizado por `patrickamadeus` no hay información técnica publicada. La model card solo indica que se trata de los pesos en el paso 2.283 de un schedule de 2.283 pasos, sin estado del optimizador. El nombre del repo sugiere un entrenamiento sobre ScienceWorld con batch size 32 y alguna variante de aprendizaje por imitación (IL), pero no se especifican hiperparámetros, número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas como LoRA, QLoRA o fine-tuning completo. Tampoco se documenta si hubo decodificación especulativa, atención lineal u otras innovaciones.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones y conversación multi-turno (capacidad del base, no verificada tras el ajuste).
- Razonamiento sobre entornos simulados y ejecución de tareas científicas, presumiblemente el objetivo del ajuste (no confirmado por el autor).
- Soporte de tool calling / function calling: no documentado en este repo; el base Llama 3.2 lo soporta de forma nativa, pero el ajuste podría haber alterado esta capacidad.
- Capacidades multilingües: no documentadas; el base soporta varios idiomas, pero no se ha verificado su preservación.
- Modo "thinking" o razonamiento extendido: no disponible.
- Visión o audio: no disponible (el base es solo texto).

## Casos de uso

- Investigación en agentes para entornos simulados: el modelo puede emplearse como política de un agente en ScienceWorld para tareas de razonamiento científico paso a paso, aunque sin métricas publicadas no se puede garantizar su rendimiento.
- Reproducción de experimentos de aprendizaje por imitación: útil para investigadores que quieran replicar o comparar el pipeline de entrenamiento descrito en el nombre del repositorio.
- Baseline en estudios de ajuste fino sobre Llama 3.2 3B: sirve como punto de comparación frente a otros checkpoints del mismo ciclo de entrenamiento.
- Generación de texto asistida en dominios científicos: si el ajuste ha preservado las capacidades del base, podría usarse para redactar explicaciones o resolver problemas de física y química básicas, siempre con verificación humana.
- Prototipado de asistentes conversacionales de bajo coste: al tener 3.600 millones de parámetros, puede desplegarse en GPUs de consumo con cuantización, aunque la falta de documentación desaconseja su uso en producción.
- Evaluación de robustez y sesgos en checkpoints de investigación: útil para estudiar cómo el ajuste fino sobre un dominio concreto afecta a las capacidades generales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (típicamente 10-12 GB en total para contextos moderados).
- VRAM estimada en cuantización 8 bits: alrededor de 4-5 GB.
- VRAM estimada en cuantización 4 bits (GGUF Q4_K_M): alrededor de 2,5-3 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para fp16 con contexto largo; RTX 4090, 3090 o 4080 para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al ser un checkpoint de pesos safetensors, es compatible con las herramientas estándar de Llama 3.2.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. En una RTX 4090 con vLLM en fp16 se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Documentación |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,6 B | no disponible | llama3.2 | Hugging Face | Mínima (solo nombre y paso) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Completa (model card de Meta) |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (extensible) | Apache 2.0 | Hugging Face | Completa |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Completa |

La comparación directa con alternativas es difícil porque este checkpoint no publica métricas. Frente al Llama 3.2 3B Instruct original, la única diferencia documentada es el ajuste fino sobre ScienceWorld, cuyo efecto sobre benchmarks generales se desconoce. Frente a Qwen2.5-3B o Phi-3.5-mini, la licencia llama3.2 es más restrictiva que Apache 2.0 o MIT para algunos usos comerciales.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, hiperparámetros y metodología, lo que impide evaluar la calidad y reproducibilidad del ajuste.
- No se han publicado benchmarks ni evaluaciones, por lo que no hay evidencia de que el modelo supere o mantenga las capacidades del base.
- Riesgo de olvido catastrófico (catastrophic forgetting): el ajuste fino sobre un dominio concreto puede degradar capacidades generales como el multilingüismo o el tool calling.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento científico complejo.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; no es una licencia de código abierto permisiva.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- Contexto máximo no confirmado en este repo; aunque el base soporta 128.000 tokens, el ajuste podría haber modificado la configuración.
- 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- No apto para producción sin una evaluación previa exhaustiva y sin documentación adicional del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.2283.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (entorno de referencia): https://github.com/allenai/scienceworld
