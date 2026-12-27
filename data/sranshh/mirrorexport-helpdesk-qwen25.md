# sranshh/mirrorexport-helpdesk-qwen25

## Resumen
`mirrorexport-helpdesk-qwen25` es un modelo de generacion de texto especializado en atencion al cliente (helpdesk) del producto MirrorExport, publicado por el usuario `sranshh` en Hugging Face. Se obtiene fusionando los pesos del modelo base `Qwen/Qwen2.5-3B-Instruct` con el adaptador LoRA `sranshh/mirrorexport-helpdesk-qwen25-lora`, de modo que el resultado es un checkpoint completo listo para inferencia con la libreria `transformers`.

El modelo hereda la arquitectura Qwen2 (transformer decoder-only) y los 3.085.938.688 parametros del Qwen2.5-3B-Instruct, por lo que su perfil de recursos es el de un modelo de 3B con contexto de 32.768 tokens (segun las especificaciones habituales del base, no confirmado en la model card). Su proposito declarado es responder de forma "grounded" a consultas de soporte de MirrorExport, es decir, ceñirse a la documentacion del producto.

Su relevancia es limitada y muy especifica: es una adaptacion privada de nicho, con 0 descargas y 0 likes en el momento de la consulta, publicada el 27 de diciembre de 2026. Resulta util como ejemplo de pipeline de fusión de LoRA sobre Qwen2.5-3B para dominios concretos, pero no dispone de documentacion sobre datos de entrenamiento, evaluacion ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun tag `qwen2`) |
| Parametros totales | 3.085.938.688 (6,2 GB en el repo, pesos en safetensors) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el base Qwen2.5-3B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16/fp16 habituales del base; no se listan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La model card solo indica que el modelo es el resultado de fusionar `Qwen/Qwen2.5-3B-Instruct` con el adaptador `sranshh/mirrorexport-helpdesk-qwen25-lora`. No se detalla la tecnica de fusion empleada (merge simple, SLERP, TIES u otra), el rango del LoRA, los datos de entrenamiento ni el numero de tokens utilizados. Al tratarse de un checkpoint fusionado, la arquitectura resultante es la del Qwen2.5-3B-Instruct: transformer decoder-only con atencion causal, normalizacion RMSNorm y atencion por grupos (GQA); sin embargo, estos detalles no estan explicitos en la informacion disponible.

El ajuste declarado busca respuestas "grounded" para helpdesk de MirrorExport, lo que sugiere un fine-tuning supervisado sobre datos de soporte del producto. No hay informacion sobre RLHF, DPO u otras etapas de alineamiento posteriores, ni sobre composicion del dataset.

## Capacidades
- Generacion de texto conversacional en el dominio de soporte de MirrorExport (helpdesk).
- Respuestas ancladas (grounded) a la documentacion del producto, segun la model card.
- Hereda las capacidades generales del Qwen2.5-3B-Instruct (atencion por turnos, instruction following), aunque no se documentan en la ficha.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, vision, audio): no disponible; el modelo es text-generation puro.

## Casos de uso
- Atencion al cliente automatizada de MirrorExport: el modelo puede gestionar conversaciones multi-turno sobre incidencias del producto, apoyandose en el base Qwen2.5-3B-Instruct y su ventana de contexto (no confirmada en la ficha).
- Base para un asistente de FAQ y documentacion: al estar ajustado sobre el dominio del producto, sirve para responder preguntas frecuentes de usuarios de MirrorExport en un endpoint de text-generation-inference (`endpoints_compatible` en los tags).
- Prototipado rapido en local: con 3B parametros y pesos safetensors, se puede cargar en una GPU consumer para pruebas de respuestas de soporte antes de escalar a un modelo mayor.
- Evaluacion de pipelines de fusion LoRA: sirve como referencia reproducible de como fusionar un adaptador de dominio sobre Qwen2.5-3B-Instruct y publicar el resultado.
- Clasificacion y redaccion de respuestas de tickets: generacion de borradores de respuesta a tickets a partir del contexto del producto.
- Fine-tuning incremental: al ser un checkpoint denso de 3B con licencia Apache-2.0, puede reentrenarse o cuantizarse para tareas de soporte mas amplias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~6,2 GB en bf16/fp16 (coincide con el tamano del repo); ~3,5-4 GB en cuantizacion 8 bits y ~2 GB en 4 bits, aunque el modelo no publica pesos cuantizados.
- GPU recomendadas: NVIDIA A10/A100/H100 para servicio 24/7; RTX 4090/3090 para inferencia local sin problemas; RTX 3060 12 GB suficiente en bf16.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 8 GB de VRAM en bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama tras conversion a GGUF (no se ofrecen conversiones oficiales).
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mirrorexport-helpdesk-qwen25 | 3,09B | no disponible (base 32k) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache-2.0 | Hugging Face, ampliamente usado |
| sranshh/mirrorexport-helpdesk-qwen25-lora | adaptador LoRA | no disponible | Apache-2.0 (segun tag) | Hugging Face |

El modelo solo puede compararse directamente con su base (del que hereda arquitectura y parametros) y con el adaptador LoRA del que procede. No hay otros modelos especializados en helpdesk de MirrorExport disponibles en la informacion.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card; al ser un fine-tuning de un base sin auditoria publica, puede heredar sesgos de Qwen2.5-3B-Instruct.
- Riesgo de alucinacion: el autor declara respuestas "grounded", pero no se publica evaluacion que lo verifique; en dominios de soporte el riesgo de alucinacion es significativo si no se acompaña de RAG.
- Limitaciones de contexto o idioma: idiomas no declarados; la ventana de contexto no se confirma en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir la misma licencia; no se añaden restricciones declaradas.
- Caveats de produccion: 0 descargas y 0 likes, publicado el mismo dia de la consulta, sin evaluaciones ni documentacion de datos de entrenamiento; no hay garantia de calidad ni de soporte del autor.

## Enlaces
- Hugging Face: https://huggingface.co/sranshh/mirrorexport-helpdesk-qwen25
- Adaptador LoRA: https://huggingface.co/sranshh/mirrorexport-helpdesk-qwen25-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
