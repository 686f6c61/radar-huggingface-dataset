# thanhpvds1/Llama-Tapestry-QReason-Comparison

## Resumen

Llama-Tapestry-QReason-Comparison es una coleccion de adaptadores LoRA (PEFT) publicada por el usuario thanhpvds1 en Hugging Face, disenada como material de comparacion experimental para tareas de reescritura de consultas (query rewriting) y reranking de texto. El repositorio no contiene un modelo unico, sino un catalogo de once ejecuciones centralizadas con semilla 42 que combinan dos familias de adaptadores: LoRA de Qwen3-Reranker-0.6B entrenados sobre preguntas originales y LoRA de Llama 3.1 8B Instruct recompensados por un Qwen congelado que despues generan reescrituras sobre las que se entrena un nuevo LoRA de Qwen.

El objetivo es evaluar si la reescritura de consultas generada por un modelo mayor (Llama 3.1 8B Instruct) mejora el rendimiento de un reranker pequeno (Qwen3-Reranker-0.6B) en dominios especializados. Los adaptadores usan rango 8 y alpha 16 sobre las proyecciones `q_proj` y `v_proj`, y se distribuyen como checkpoints finales de inferencia tras una epoca por etapa, sin estados de optimizador ni pesos base de Llama.

Es relevante como referencia metodologica para pipelines de recuperacion aumentada (RAG) que quieran separar la fase de reescritura de la de ranking, y como ejemplo de publicacion reproducible con manifiesto de checkpoints, checksums y dataset asociado. No es un modelo listo para produccion: es un artefacto de investigacion con licencia especifica por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-Reranker-0.6B y sobre Llama 3.1 8B Instruct |
| Parametros totales | No disponible (adaptadores LoRA rango 8 sobre `q_proj` y `v_proj`; pesos base no incluidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Component-specific (Apache 2.0 para componentes Qwen; Llama 3.1 Community License para componentes Llama) |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El repositorio agrupa once ejecuciones centralizadas con semilla 42. La familia `original_qwen` contiene los pesos completos sin modificar de Qwen3-Reranker-0.6B junto con tokenizer y configuracion. La familia `qwen_{G,GA,GB,GC,GABC}` entrena un LoRA nuevo de Qwen sobre preguntas originales para cada mezcla de datos. La familia `qreason_{G,GA,GB,GC,GABC}` aplica un LoRA de Llama 3.1 8B Instruct recompensado por un Qwen congelado, y despues entrena un LoRA nuevo de Qwen sobre las reescrituras greedy de ese escritor.

Las mezclas de datos combinan `G` (datos generales) con particiones especializadas `A`, `B` y `C`. Los adaptadores de ambas familias emplean rango 8 y alpha 16 sobre `q_proj` y `v_proj`, y son checkpoints finales de inferencia tras una epoca por etapa. El enfoque QReason esta adaptado de Zhang et al. (EMNLP 2026). Para el ranking se utiliza la diferencia de logits yes menos no en el ultimo token de entrada. El entrenamiento se realizo con un unico seed, etiquetas de pasajes biomedicos derivadas y un self-judge local para respuestas legales.

## Capacidades

- Reescritura de consultas (query rewriting) mediante el adaptador Llama 3.1 8B Instruct.
- Reranking de texto mediante el adaptador Qwen3-Reranker-0.6B, usando la diferencia de logits yes/no en el ultimo token.
- Pipeline de dos etapas: reescritura con Llama y ranking con Qwen, manteniendo la pregunta original para la generacion de respuestas.
- Evaluacion comparativa en dominios especializados (biomedico y legal) segun la model card.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.
- Soporte multilingue: no disponible.

## Casos de uso

- Evaluacion de pipelines RAG: usar los pares de adaptadores Llama y Qwen de una misma ejecucion para medir el impacto de la reescritura de consultas en la calidad del ranking, manteniendo la pregunta original para la generacion final.
- Recuperacion en dominio biomedico: aplicar el adaptador QReason entrenado con particiones especializadas para reescribir consultas clinicas antes del ranking de pasajes, con la advertencia de no usar las salidas como consejo clinico.
- Recuperacion en dominio legal: emplear las ejecuciones con self-judge legal para comparar reescrituras y rankings en consultas juridicas, sin tratar las salidas como asesoramiento legal.
- Investigacion reproducible: reproducir las once ejecuciones con semilla 42 usando el manifiesto `checkpoints.json` y los checksums `SHA256SUMS` para validar resultados.
- Estudio de destilacion de reescritura: analizar como un modelo escritor de 8B guiado por un reranker de 0.6B mejora las consultas de entrada a un modelo pequeno.
- Benchmarking de adaptadores LoRA: comparar configuraciones de mezcla de datos (`G`, `GA`, `GB`, `GC`, `GABC`) para decidir que particiones especializadas aportan mas valor en tareas de ranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza un dataset con datos y puntuaciones (`Tapestry-QReason-Centralized-Comparison`), pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 1.3 GB, pero los pesos base de Llama 3.1 8B Instruct y Qwen3-Reranker-0.6B se descargan aparte.
- Para el adaptador Qwen3-Reranker-0.6B: cabe en GPU consumer (por ejemplo RTX 3060, RTX 4060 o superiores) en precision completa o cuantizado.
- Para el adaptador Llama 3.1 8B Instruct: requiere aproximadamente 16 GB en fp16/bf16; cabe en RTX 4090 (24 GB) y en GPUs de datacenter como A100 o H100. En cuantizacion de 4 bits puede caber en GPUs de 8-12 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: Transformers con PEFT, Accelerate y huggingface_hub, segun el codigo de carga de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito de acceso: es necesario solicitar acceso a meta-llama/Llama-3.1-8B-Instruct e iniciar sesion localmente para cargar los adaptadores Llama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Tapestry-QReason-Comparison | LoRA rango 8 sobre bases de 0.6B y 8B | No disponible | Query rewriting + reranking | Component-specific (Apache 2.0 + Llama 3.1 Community) | Publico en HF, acceso a Llama requiere solicitud |
| Qwen/Qwen3-Reranker-0.6B | 0.6B | No disponible | Reranking | Apache 2.0 | Publico en HF |
| meta-llama/Llama-3.1-8B-Instruct | 8B | No disponible | Generacion de texto | Llama 3.1 Community License | Publico en HF con solicitud de acceso |

La comparativa se limita a los modelos base referenciados en la informacion disponible; no se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- Es un artefacto de investigacion con un unico seed (42), por lo que la significancia estadistica de las comparaciones es limitada.
- Las reescrituras pueden introducir detalles no soportados por la fuente original.
- No deben usarse las salidas como asesoramiento legal ni clinico.
- Las etiquetas de pasajes biomedicos son derivadas y el self-judge legal es local, lo que introduce posibles sesgos de evaluacion.
- Licencia component-specific: los componentes Qwen son Apache 2.0, pero los componentes Llama y derivados estan sujetos a la Llama 3.1 Community License, con restricciones adicionales para uso comercial.
- Requiere solicitar acceso al modelo base de Llama antes de cargar los adaptadores Llama.
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones oficiales.
- No hay soporte documentado de tool calling, agentes ni capacidades multimodales.
- El repositorio es un catalogo de subcarpetas; es necesario seleccionar la ejecucion correcta mediante `checkpoints.json` y emparejar los adaptadores Llama y Qwen de la misma ejecucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thanhpvds1/Llama-Tapestry-QReason-Comparison
- Dataset de datos y puntuaciones: https://huggingface.co/datasets/thanhpvds1/Tapestry-QReason-Centralized-Comparison
- Modelo base Qwen3-Reranker-0.6B: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/tree/e61197ed45024b0ed8a2d74b80b4d909f1255473
- Modelo base Llama 3.1 8B Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper de referencia (Zhang et al., EMNLP 2026): https://aclanthology.org/2026.emnlp-main.1356/
- Terminos y licencias: https://huggingface.co/thanhpvds1/Llama-Tapestry-QReason-Comparison#terms
