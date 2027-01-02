# ReadyArt/Dark-Craving-30B-v3.2

## Resumen

Dark-Craving-30B-v3.2 es un ajuste fino (finetune) de tipo instruct/conversacional del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario ReadyArt en Hugging Face. El modelo tiene 29.776.626.688 parámetros (aproximadamente 30B) y está orientado a generación de texto en inglés para roleplay, conversación y contenido para adultos (etiquetas nsfw, explicit, ERP, adult-content, mature, unaligned). Su pipeline es text-generation y el repositorio ocupa 59,6 GB en formato safetensors.

Resuelve el problema de disponer de un modelo de 30B desalineado (sin las restricciones típicas de seguridad de un instruct estándar) para aplicaciones de ficción interactiva y conversación en un único idioma, inglés. Es relevante ahora porque, aunque el modelo base Muse-Glimmer-1.5-30B no está ampliamente documentado en la información disponible, la variante se apoya en la licencia Apache 2.0 y en un formato de pesos estándar (safetensors), lo que facilita su despliegue con frameworks habituales de inferencia.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado el 2 de enero de 2027), por lo que se trata de una publicación muy reciente y con escasa validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; arquitectura no especificada) |
| Parametros totales | 29.776.626.688 (aprox. 30B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos subidos en safetensors; cuantizaciones GGUF/ AWQ no publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sobre el procedimiento de ajuste aplicado por ReadyArt. La información del Hub únicamente indica que se trata de un finetune del modelo base (base_model_relation: finetune), con pipeline de generación de texto y sin datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas.

El modelo se presenta explícitamente como "unaligned" y especializado en contenido adulto y roleplay, lo que sugiere un ajuste orientado a relajar los filtros de seguridad del modelo base, aunque no se han publicado los datos concretos del proceso de entrenamiento. Tampoco se documenta la existencia de modo de razonamiento, decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto en inglés, orientada a conversación multi-turno y roleplay.
- Redacción de contenido para adultos y ficción interactiva (ERP, mature, explicit), con etiqueta de contenido no apto para todas las audiencias.
- Modo instruct/conversacional, con capacidad de seguir instrucciones en el contexto narrativo.
- Comportamiento "unaligned": ausencia documentada de las restricciones de seguridad habituales de los modelos instruct alineados.
- No se documentan capacidades de generación de código, matemáticas, razonamiento formal, visión, audio ni soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Cualquier otra capacidad especial (etiquetas think, modo de pensamiento, multimodalidad): no disponible.

## Casos de uso

- Ficción interactiva y narración colaborativa: el modelo está ajustado para seguir una persona narrativa y sostener conversaciones largas en un entorno de escritura creativa, con estilo y personajes definidos en el prompt de sistema.
- Roleplay conversacional con personajes: las etiquetas roleplay, conversational y instruct indican que puede mantener una persona asignada de forma consistente, adecuado para chatbots de personajes o simulaciones de diálogo.
- Escritura de ficción para adultos: para autores o plataformas que necesitan generar borradores de escenas de contenido adulto en inglés sin filtros de rechazo.
- Investigación sobre comportamiento de modelos "unaligned": útil como referencia para comparar con modelos instruct alineados en experimentos de evaluación de seguridad y alineamiento, dado que su licencia permite redistribución.
- Entrenamiento adicional y destilación: al estar en safetensors y con licencia Apache 2.0, puede servir de base para ajustes más específicos en tareas de escritura creativa.
- Despliegue en servidores propios de generación de texto en inglés: puede servirse con infraestructura de inferencia estándar para transformarse en API de texto para uso interno, siempre que el caso de uso admita contenido adulto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para 30B en safetensors a precisión completa (bf16/fp16) se requieren aproximadamente 60 GB de VRAM, coincidente con el tamaño del repositorio (59,6 GB); en cuantización de 8 bits, en torno a 30-35 GB; en 4 bits, aproximadamente 16-20 GB. Estos valores son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: en bf16, una A100 80 GB o H100 80 GB; en 8 bits, GPUs de 40-48 GB; en 4 bits, GPUs de 24 GB como la RTX 4090 (ajustado) o un Mac con memoria unificada sufciente (no especificado por el autor).
- Cabe en GPU de consumo: sí, en cuantización de 4 bits cabe en una RTX 4090 de 24 GB; sin cuantizar, no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no publicada), Ollama (requiere GGUF). safetensors es compatible con transformers y vLLM directamente.
- Latencia y throughput estimados: no disponibles (0 descargas, sin benchmarks ni informes de la comunidad).

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base Muse-Glimmer-1.5-30B ni sobre otros modelos de roleplay de ~30B para establecer una comparativa con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dark-Craving-30B-v3.2 | 29,8B (total) | no disponible | Apache 2.0 | HF, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | modelo base referenciado |
| Alternativas de roleplay 30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido para adultos: el modelo está etiquetado como not-for-all-audiences; no es apto para uso sin restricciones de edad ni para plataformas con políticas de contenido.
- Idioma: solo inglés; el rendimiento en castellano no está documentado.
- Contexto: longitud de contexto no especificada, relevante para aplicaciones de conversación larga.
- Riesgo de alucinación: no hay evaluación publicada; al ser un finetune orientado a ficción, la precisión factual no es su objetivo.
- Sesgos: no documentados; la falta de alineamiento puede facilitar la generación de contenido problemático o sesgado.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero el uso comercial del contenido generado debe cumplir las políticas de la plataforma que lo aloje.
- Publicación muy reciente y sin validación: 0 descargas y 0 likes; no hay informes independientes de calidad ni de seguridad.
- Despliegue: no hay cuantizaciones GGUF publicadas, por lo que llama.cpp/Ollama requieren conversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.2
- Modelo base referenciado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Otros enlaces relevantes (papers, blogs, repos, demos): no disponible
