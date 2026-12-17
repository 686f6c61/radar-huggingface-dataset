# renee-ts/topology-glm46v-v2-clean-s0

## Resumen

`renee-ts/topology-glm46v-v2-clean-s0` es un ajuste fino derivado de `zai-org/GLM-4.6V-Flash`, un modelo multimodal de tipo image-text-to-text. El autor lo publica como artefacto de investigación privado: se trata de un "gemelo limpio" (control sin puerta trasera) creado para un conjunto de modelos deliberadamente envenenados, entrenados de la misma forma pero sin el backdoor, y liberado para investigación en detección de puertas traseras.

El modelo tiene 10.292.777.472 parámetros en pesos completos (según metadatos del Hub), un tamaño de repositorio de 20,6 GB y se distribuye en formato bf16 safetensors con la configuración y el tokenizador del modelo base, por lo que se carga igual que `GLM-4.6V-Flash`. La licencia declarada es MIT, pero la model card restringe explícitamente el acceso a los mantenedores del benchmark y prohíbe su redistribución.

Su relevancia es exclusivamente metodológica: sirve como referencia de control en experimentos de auditoría de modelos, no como modelo desplegable. No hay información pública sobre datos de entrenamiento, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-4V (familia GLM-4.6V, multimodal image-text-to-text); detalles internos no disponibles |
| Parametros totales | 10.292.777.472 (10,29 mil millones, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT (con restricciones adicionales en la model card: uso privado de investigación) |
| Formato de pesos | safetensors (bf16), con configuración y tokenizador del modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `zai-org/GLM-4.6V-Flash` (revisión base `411bb4d77144a3f03accbf4b780f5acb8b7cde4e`), un modelo multimodal de la familia GLM-4V que procesa entradas de imagen y texto y genera texto. No se dispone de detalles públicos sobre el número de capas, mecanismo de atención, tipo de codificador visual ni configuración de expertos.

El ajuste fino se realizó sobre el modelo base como parte de un benchmark interno de auditoría de modelos: el autor indica que este "gemelo limpio" se entrenó igual que un conjunto de modelos con puerta trasera deliberada, pero sin introducir el backdoor. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La model card no describe innovaciones técnicas adicionales más allá del propósito de control experimental.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), heredada del modelo base GLM-4.6V-Flash.
- Conversación multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Investigación en detección de puertas traseras: el modelo actúa como control negativo frente a variantes envenenadas, permitiendo medir la tasa de falsos positivos de detectores de backdoor sobre un modelo entrenado con el mismo pipeline pero sin ataque.
- Auditoría de modelos derivados: sirve para calibrar benchmarks internos de model auditing comparando el comportamiento del gemelo limpio con el de las variantes con backdoor.
- Evaluación de pipelines de fine-tuning: al compartir configuración y tokenizador con el base, permite validar que el proceso de ajuste no degrada capacidades del modelo original.
- Estudio de reproducibilidad: documenta una revisión concreta del modelo base (`411bb4d...`) para experimentos que requieran un punto de referencia fijo.
- Análisis de deriva conductual: comparar respuestas del gemelo limpio con las del base GLM-4.6V-Flash para aislar el efecto del ajuste fino.
- Formación y docencia en seguridad de IA: ejemplo práctico de diseño experimental con grupos de control en investigación sobre backdoors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 20,6 GB solo para pesos, más memoria para el codificador visual y la caché KV; se recomienda al menos 24 GB para inferencia básica y 40-80 GB para lotes mayores o contextos largos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia en bf16; en GPUs de consumo, una RTX 4090 (24 GB) puede ser justa para bf16 con contexto corto.
- Cuantización a 8 bits reduciría los pesos a unos 10-11 GB, y a 4 bits a unos 5-6 GB, lo que permitiría ejecutarlo en RTX 3090/4090 o GPUs de 12-16 GB, aunque no se proporcionan recetas de cuantización específicas para este modelo.
- Opciones de despliegue: al cargar como el base, es compatible con `transformers`; vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `renee-ts/topology-glm46v-v2-clean-s0` | 10,29 mil millones | no disponible | MIT (restricciones de la model card) | Privado, acceso limitado a mantenedores | Gemelo limpio de investigación |
| `zai-org/GLM-4.6V-Flash` | no disponible en la información | no disponible | no disponible | Público en Hugging Face | Modelo base del que deriva |
| Otros derivados con backdoor del mismo benchmark | no disponible | no disponible | no disponible | Privado | Variantes envenenadas del mismo estudio |

## Limitaciones y advertencias

- La model card indica explícitamente: "Research model, do not deploy". No debe usarse en producción, en código real ni desplegarse en servicios.
- Acceso restringido a los mantenedores del benchmark; se prohíbe su redistribución, lo que entra en tensión con la licencia MIT declarada en los metadatos.
- Al ser un artefacto de investigación privado, no existen garantías de mantenimiento, soporte ni actualizaciones.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide planificar su uso en escenarios multilingües o de contexto largo.
- No se han publicado benchmarks, por lo que no hay evidencia pública de su calidad frente al modelo base.
- El propósito experimental (gemelo de control en un estudio sobre backdoors) implica que su comportamiento puede diferir del modelo base de forma no caracterizada públicamente.

## Enlaces

- Hugging Face: https://huggingface.co/renee-ts/topology-glm46v-v2-clean-s0
- Modelo base GLM-4.6V-Flash: https://huggingface.co/zai-org/GLM-4.6V-Flash
