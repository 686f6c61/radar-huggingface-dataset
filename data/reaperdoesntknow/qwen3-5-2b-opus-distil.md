# reaperdoesntknow/Qwen3.5-2B-Opus-Distil

## Resumen

Qwen3.5-2B-Opus-Distil es un ajuste fino (fine-tune) del modelo base unsloth/Qwen3.5-2B, desarrollado por el usuario reaperdoesntknow bajo la división de investigación de Convergent Intelligence LLC. Se trata de un checkpoint experimental de 2.274.069.824 parámetros orientado a generación de texto y razonamiento, entrenado con las herramientas de Unsloth y la librería TRL de Hugging Face. El modelo se distribuye con licencia Apache-2.0 y está etiquetado únicamente para el idioma inglés.

La relevancia de esta ficha es limitada: el autor lo describe explícitamente como un "checkpoint experimental de investigación, aún no evaluado con benchmarks", por lo que debe validarse antes de confiar en sus salidas. No hay información publicada sobre composición del dataset de ajuste, número de tokens de entrenamiento ni metodología de alineación (RLHF/DPO).

A pesar de su reducido tamaño (2B), el tag `image-text-to-text` presente en los metadatos de Hugging Face sugiere que la arquitectura subyacente Qwen3.5 incorpora capacidades multimodales de entrada imagen-texto, aunque la model card solo declara la tarea de generación de texto. El repositorio ocupa 4,7 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles no disponibles) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF oficial) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint unsloth/Qwen3.5-2B, por lo que hereda la arquitectura transformer de la familia Qwen3.5, si bien la model card no detalla la configuración interna (número de capas, dimensiones ocultas, mecanismo de atención ni longitud de contexto nativa). El ajuste se realizó con Unsloth y Hugging Face TRL, herramientas habitualmente empleadas para entrenamiento eficiente en memoria mediante LoRA/QLoRA, aunque no se especifica el método exacto ni los hiperparámetros utilizados.

No hay información disponible sobre el volumen de tokens de entrenamiento, la composición del dataset de ajuste, ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor tampoco documenta innovaciones técnicas propias más allá del propio proceso de destilación implícito en el nombre "Opus-Distil", cuyo procedimiento no se describe.

## Capacidades

- Generación de texto conversacional y de razonamiento, según la tarea declarada en la model card.
- Posible soporte de entrada imagen-texto (tag `image-text-to-text` en los metadatos de Hugging Face), no confirmado en la documentación del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: el tamaño de 2B permite desplegarlo en hardware modesto para iterar sobre prompts y flujos de diálogo antes de migrar a modelos mayores.
- Experimentación académica con fine-tuning: sirve como punto de partida para investigar técnicas de destilación o ajuste sobre la familia Qwen3.5, dado que es un checkpoint abierto con licencia permisiva.
- Generación de texto en entornos con recursos limitados: al ocupar 4,7 GB en safetensors, puede ejecutarse en GPUs de consumo para tareas de generación de borradores o resúmenes simples.
- Evaluación comparativa de checkpoints comunitarios: útil para contrastar el efecto de distintos ajustes sobre una misma base Qwen3.5-2B en pipelines de investigación.
- Filtrado y clasificación de texto ligera: con el prompt adecuado puede emplearse para etiquetado o categorización de documentos en inglés, siempre con validación humana.
- Base para despliegues edge o on-device: su reducido número de parámetros permite integrarlo en aplicaciones locales donde no hay conectividad o se requiere privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo "aún no ha sido evaluado con benchmarks".

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 4,5 GB solo para pesos, más overhead de activaciones y caché KV (estimación orientativa, no publicada por el autor).
- VRAM estimada en cuantización de 8 bits: alrededor de 2,3 GB; en 4 bits, alrededor de 1,2 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 en adelante con cuantización.
- Opciones de despliegue: transformers (soporte oficial declarado); vLLM, llama.cpp, Ollama o TGI no están confirmados por el autor y requerirían conversión de pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-2B-Opus-Distil | 2,27B | no disponible | Apache-2.0 | Hugging Face |
| unsloth/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K (según documentación pública de Qwen) | Apache-2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24B | 128K (según documentación pública de Meta) | Llama 3.2 Community License | Hugging Face |

Los datos de los modelos comparables provienen de su documentación pública; los del modelo base Qwen3.5-2B no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental sin benchmarks publicados: el propio autor advierte que debe validarse antes de confiar en sus salidas.
- Riesgo elevado de alucinación y de comportamiento impredecible al no documentarse el dataset de ajuste ni el proceso de alineación.
- Sesgos desconocidos: no se ha publicado información sobre la composición de los datos de entrenamiento ni sobre evaluaciones de sesgo.
- Soporte limitado al inglés: el campo `language` solo declara `en`, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base unsloth/Qwen3.5-2B, no disponible en la información proporcionada.
- Ausencia de cuantizaciones oficiales (GGUF, AWQ, GPTQ): el despliegue en llama.cpp u Ollama requeriría convertir los pesos manualmente.
- El tag `image-text-to-text` sugiere capacidades multimodales no documentadas ni validadas; no debe asumirse su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-Opus-Distil
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
