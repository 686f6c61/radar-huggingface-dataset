# tuanpasg/ta-wudi-llama-iter-200

## Resumen

`tuanpasg/ta-wudi-llama-iter-200` es un checkpoint resultante de la fusión de tres ajustes finos de Llama-3.2-3B (`MergeBench/Llama-3.2-3B_instruction`, `MergeBench/Llama-3.2-3B_math` y `MergeBench/Llama-3.2-3B_coding`) mediante el algoritmo experimental `wudi_merge`, en su variante `wudi_all_linear` con 200 iteraciones. El autor es el usuario de Hugging Face `tuanpasg` y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto de investigación sin validación comunitaria.

El modelo resuelve el problema clásico de consolidar varias capacidades especializadas (instrucciones, matemáticas y código) en un único conjunto de pesos sin necesidad de servir tres modelos separados. Es relevante para quienes investigan técnicas de model merging y quieren reproducir o comparar variantes de algoritmos de fusión sobre una base Llama de 3B parámetros.

Los metadatos del Hub indican 3.212.749.824 parámetros en pesos completos y un tamaño de repositorio de 6,4 GB, coherente con pesos en bfloat16. No hay model card descriptiva más allá del registro de argumentos del merge, ni licencia, idiomas o pipeline declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (heredada de Llama-3.2-3B; detalles de capas no disponibles) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors bfloat16 es convertible a GGUF/AWQ/GPTQ por herramientas externas |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (dtype bfloat16 segun los argumentos del merge) |

## Arquitectura y entrenamiento

El checkpoint no se ha entrenado desde cero: es el resultado de un model merge. Los tres checkpoints de origen son variantes de Llama-3.2-3B ajustadas en las tareas de instrucciones, matemáticas y código del conjunto MergeBench. La fusión se ejecutó con `merge_method: wudi_merge`, variante `wudi_all_linear`, durante 200 iteraciones (`wudi_iter: 200`), con `wudi_lr: 1e-05`, `wudi_weight_decay: 0.0`, `wudi_alpha: 1.0`, `wudi_K: 0.7`, `wudi_cfs_ridge: 1e-05`, esparsificación `ties_sparsify` y fallback `task_arithmetic` con `scaling: 1.0`. El proceso se ejecutó en CPU con `device_map: cpu` para la carga y `wudi_device: cuda` para la optimización, con un tiempo de ejecución registrado de 6140,287 segundos (aproximadamente 1,7 horas).

Se excluyeron explícitamente de la fusión los tensores de embeddings y de la cabeza de salida (`.*embed_tokens\.weight$`, `.*lm_head\.weight$`, `.*embed.*`, `.*lm_head.*`), de modo que esos pesos permanecen sin modificar respecto al checkpoint de referencia. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en los ajustes finos de origen; esa información correspondería a las model cards de los checkpoints MergeBench, no a este repositorio.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados de Llama-3.2-3B (no confirmados en la model card).
- Razonamiento matemático, al fusionar el checkpoint `Llama-3.2-3B_math`.
- Generación de código, al fusionar el checkpoint `Llama-3.2-3B_coding`.
- Seguimiento de instrucciones, al fusionar el checkpoint `Llama-3.2-3B_instruction`.
- Soporte de tool calling y function calling: no documentado en la model card; dependería de las capacidades del checkpoint de instrucciones de origen.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; Llama-3.2-3B es un modelo solo de texto.

## Casos de uso

- Evaluación de técnicas de model merging: servir el checkpoint junto a los tres originales y comparar métricas por tarea (matemáticas, código, instrucciones) para medir si `wudi_merge` con 200 iteraciones preserva las capacidades sin degradación.
- Asistente de código en local: al integrar el ajuste de coding, puede usarse con llama.cpp u Ollama en una GPU de consumo para autocompletado y generación de funciones en entornos sin conexión.
- Resolución de problemas matemáticos de nivel escolar: el ajuste de math permite usarlo en cuadernos de ejercicios o pipelines de corrección automática, siempre que se validen las respuestas con un verificador simbólico.
- Chat de instrucciones generales: como modelo de 3B parámetros cabe en una RTX 4090 o incluso en una GPU de 8-12 GB cuantizado, lo que permite desplegarlo para prototipos de asistentes conversacionales.
- Generación de documentación técnica: a partir de fragmentos de código, producir descripciones y comentarios en un pipeline de CI, aprovechando la mezcla de capacidades de código e instrucciones.
- Base para ajuste adicional (fine-tuning): al ser un checkpoint fusionado de 3B, sirve como punto de partida para LoRA o QLoRA en tareas concretas, con menor coste que partir de un modelo mayor.
- Investigación académica sobre esparsificación de tareas: la configuración `ties_sparsify` y `wudi_K: 0.7` permite estudiar el efecto de la poda de parámetros en la retención de capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 6,4 GB solo de pesos, más overhead de activaciones y caché KV; con contexto corto cabe en GPUs de 8 GB, aunque con margen ajustado.
- En cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos.
- En cuantización de 4 bits (GGUF Q4_K_M): aproximadamente 2-2,5 GB de pesos, apto para GPUs de 4-6 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 para bfloat16 sin problemas; RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en bfloat16 y en GPUs de 6 GB o más con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers, al ser un checkpoint safetensors compatible con la arquitectura Llama.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tuanpasg/ta-wudi-llama-iter-200 | 3,2B | No disponible | No disponible | Hugging Face, 0 descargas |
| MergeBench/Llama-3.2-3B_instruction | 3,2B (base Llama-3.2-3B) | Heredado de Llama-3.2-3B (hasta 128k en la familia, no confirmado aquí) | No disponible en esta ficha | Hugging Face, checkpoint de origen |
| MergeBench/Llama-3.2-3B_math | 3,2B | Igual que el anterior | No disponible en esta ficha | Hugging Face, checkpoint de origen |
| MergeBench/Llama-3.2-3B_coding | 3,2B | Igual que el anterior | No disponible en esta ficha | Hugging Face, checkpoint de origen |
| meta-llama/Llama-3.2-3B | 3,2B | 128k (según la familia Llama 3.2) | Llama 3.2 Community License | Hugging Face, ampliamente descargado |

La comparativa con otros modelos de 3B de la misma categoría (Qwen2.5-3B, Gemma-2-2B, Phi-3-mini) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no declara licencia; antes de cualquier uso comercial es imprescindible verificar la licencia de Llama-3.2-3B y de los checkpoints MergeBench de origen.
- No hay evaluación publicada de benchmarks, por lo que no se puede confirmar que el merge preserve las capacidades de los tres ajustes finos ni que no produzca interferencia entre tareas.
- El algoritmo `wudi_merge` es experimental y su comportamiento sobre Llama-3.2-3B no está documentado más allá de los argumentos registrados.
- El checkpoint tiene 0 descargas y 0 likes; no existe evidencia comunitaria de uso en producción.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 3B parámetros, la tasa de alucinación en tareas de matemáticas y código puede ser alta sin verificación externa.
- Idiomas no declarados: la model card no especifica qué idiomas se han conservado tras el merge.
- Las exclusiones de `embed_tokens` y `lm_head` implican que estos tensores provienen de un único checkpoint de referencia, lo que puede introducir desalineación con los pesos fusionados del resto de capas.
- El modelo es solo de texto; no soporta visión ni audio.
- No hay información sobre contexto máximo efectivo tras el merge; conviene validarlo empíricamente antes de usarlo con contextos largos.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/tuanpasg/ta-wudi-llama-iter-200
- Checkpoint de fusión de instrucciones: https://huggingface.co/MergeBench/Llama-3.2-3B_instruction
- Checkpoint de fusión de matemáticas: https://huggingface.co/MergeBench/Llama-3.2-3B_math
- Checkpoint de fusión de código: https://huggingface.co/MergeBench/Llama-3.2-3B_coding
- Modelo base Llama-3.2-3B: https://huggingface.co/meta-llama/Llama-3.2-3B
