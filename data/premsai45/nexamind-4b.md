# Premsai45/nexamind-4b

## Resumen

NexaMind-4B es un adaptador LoRA experimental publicado por Premsai45 sobre el modelo base Qwen/Qwen3.5-4B, desarrollado en el marco del Adaptive Intelligence Challenge. No se distribuye como un modelo completo, sino como pesos de adaptación (adapter_model.safetensors, aproximadamente 340 MB) que deben combinarse con el modelo base mediante la librería PEFT de Hugging Face.

El proyecto explora cómo el ajuste supervisado (SFT) combinado con Low-Rank Adaptation (LoRA) modifica el comportamiento de un modelo de lenguaje de 4.000 millones de parámetros. El adaptador emplea un rango LoRA de 64, alpha de 128 y dropout de 0,05, y se publica bajo licencia Apache 2.0 con etiquetas que indican soporte únicamente para inglés.

Su relevancia es limitada y de carácter investigador: el propio autor indica que la evaluación comparativa completa frente al modelo base no se finalizó por falta de acceso a GPU, por lo que no se reclama ninguna mejora de rendimiento. Es un artefacto útil para estudiar especialización de dominio y generalización en adaptadores LoRA, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador pesa ~340 MB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

Configuración LoRA: rango 64, alpha 128, dropout 0,05. Librería: PEFT. Framework: Hugging Face Transformers.

## Arquitectura y entrenamiento

NexaMind-4B no define una arquitectura propia: es un adaptador LoRA acoplado a Qwen/Qwen3.5-4B. El adaptador introduce actualizaciones de parámetros de bajo rango sobre las capas del modelo base sin requerir la redistribución de todos los pesos originales. La configuración LoRA declarada es rank 64, alpha 128 y dropout 0,05.

El proceso de desarrollo descrito por el autor incluyó exploración y preparación del conjunto de datos, auditoría de calidad de un dataset multidominio, ajuste supervisado (SFT), adaptación parametro-eficiente mediante LoRA, exportación del adaptador y publicación en Hugging Face, y comparaciones preliminares de comportamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, según las etiquetas del repositorio (text-generation, conversational).
- Ajuste de comportamiento mediante SFT sobre el modelo base Qwen3.5-4B.
- Especialización de dominio de carácter experimental (el autor advierte que el modelo puede exhibir comportamiento específico de dominio).
- No hay evidencia documentada de soporte de tool calling, function calling ni de agentes multi-paso.
- No hay evidencia documentada de capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; la model card declara únicamente inglés.

## Casos de uso

- Investigación sobre adaptación parametro-eficiente: el adaptador sirve como caso de estudio reproducible para analizar cómo un LoRA de rango 64 modifica el comportamiento de un modelo de 4B sin reentrenar todos los pesos.
- Comparación base frente a adaptado: útil para diseñar experimentos controlados que midan especialización de dominio y degradación en peticiones fuera de dominio, tal como propone el propio autor.
- Evaluación de instruction-following: el benchmark interno de 117 prompts en 39 dominios (3 prompts por dominio, con respuestas de referencia y rúbricas) puede reutilizarse como plantilla metodológica.
- Prototipado académico de SFT: como ejemplo práctico de pipeline completo (auditoría de dataset, SFT, exportación de adaptador, publicación) para cursos o talleres de ajuste fino.
- Estudio de generalización: permite analizar el equilibrio entre especialización y capacidad general del modelo base en tareas no vistas.
- Experimentos de fusión de adaptadores: al ser un LoRA estándar en safetensors, puede combinarse o compararse con otros adaptadores sobre el mismo Qwen3.5-4B para estudiar interferencia entre adaptaciones.

No se recomienda su uso en atención al cliente, generación de código en producción ni ningún escenario con requisitos de fiabilidad, dado que el autor lo describe explícitamente como un artefacto de investigación no validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor construyó un conjunto de evaluación interno de 117 prompts en 39 dominios, pero la evaluación pareada completa no se finalizó por falta de acceso a GPU, y no se reclama ninguna mejora sobre el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia del modelo base Qwen3.5-4B, un modelo de 4B en precisión completa requiere aproximadamente 8-10 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5-3,5 GB; estos valores son estimaciones generales para modelos de ese tamaño, no datos publicados para este adaptador.
- GPU recomendadas: no disponibles. El propio autor indica que la falta de acceso a GPU impidió completar la evaluación.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 4B del modelo base, pero no hay confirmación documentada.
- Opciones de despliegue: Hugging Face Transformers con la librería PEFT (requisito explícito para cargar el adaptador). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaMind-4B (adaptador LoRA) | Base 4B; adaptador ~340 MB | No disponible | Sin evaluación completa | Apache 2.0 | Hugging Face (32 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible en la información | No disponible | No disponible en la información | Hugging Face |
| Otros adaptadores LoRA sobre Qwen | No disponible | No disponible | No disponible | Variable | Hugging Face |

La comparación significativa es contra el propio modelo base Qwen3.5-4B, pero no existen datos de evaluación publicados que permitan establecer diferencias de rendimiento. No se dispone de información suficiente para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor declara explícitamente que no se reclama ninguna mejora de rendimiento sobre el modelo base.
- La evaluación completa no se finalizó por falta de acceso a GPU; los resultados son únicamente diagnósticos preliminares.
- Se identificó manejo inconsistente de algunas peticiones fuera de dominio.
- El modelo puede exhibir comportamiento específico de dominio, con riesgo de degradación en tareas generales.
- La compatibilidad con el checkpoint de entrenamiento original exacto requiere verificación adicional.
- No debe tratarse como un modelo validado para producción.
- Soporte de idiomas limitado al inglés según la model card.
- Riesgo de alucinación: no evaluado en la documentación disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la falta de validación y de evaluación hace desaconsejable su uso en producción.
- Requiere cargar el modelo base Qwen/Qwen3.5-4B además del adaptador; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/Premsai45/nexamind-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Librería PEFT: https://huggingface.co/docs/peft
