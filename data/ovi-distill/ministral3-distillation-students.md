# ovi-distill/ministral3-distillation-students

## Resumen

`ministral3-distillation-students` es un repositorio de artefactos de investigación del proyecto ovi-distill, dedicado a la destilación on-policy de modelos de lenguaje. Concretamente, agrupa los resultados de experimentos que comparan el método propuesto OVI (en su variante densa) frente a GKD y otras líneas base relacionadas, según indica la model card del autor.

El repositorio no contiene un modelo único listo para uso, sino 27 carpetas correspondientes a ejecuciones de entrenamiento, denominadas con el patrón `<group>__<cell>__s<seed>`. En todas ellas el estudiante es una copia textual de Ministral 3 de 3 mil millones de parámetros (base o instruct, según la ejecución) y el profesor es una copia textual de Ministral 3 de 14 mil millones de parámetros en su versión instruct. El dominio de entrenamiento indicado en los nombres de las ejecuciones es matemáticas (`math`).

Es relevante ahora, en diciembre de 2026, porque el autor publica explícitamente estos pesos para permitir la reevaluación de los experimentos. La model card advierte que no están ajustados para ningún uso práctico, por lo que su valor es puramente académico y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral 3; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 3 mil millones en el estudiante; 14 mil millones en el profesor (según los nombres de las ejecuciones) |
| Parametros activos | No procede (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Hugging Face); también se incluyen `value_critic.pt` en algunas ejecuciones |

## Arquitectura y entrenamiento

Cada carpeta del repositorio representa una ejecución de destilación on-policy. El estudiante es una copia textual de los pesos del modelo de lenguaje de Ministral 3 (3B, versión base en la mayoría de las ejecuciones) y el profesor es una copia textual de Ministral 3 instruct de 14B. Las copias se obtuvieron eliminando la parte de visión de los checkpoints multimodal publicados por Mistral AI, manteniendo los tensores del modelo de lenguaje sin cambios y verificando su igualdad con los originales, según indica la model card.

Los experimentos comparan dos familias de métodos: OVI denso (con distintos hiperparámetros como `eta`, `lr`, regularización `vc_lam` y variantes `rloo`) y GKD con divergencia forward KL y `top128`, además de diferentes tasas de aprendizaje. Algunas ejecuciones incluyen un crítico aprendido (`value_critic.pt`) y metadatos de entrenamiento FSDP y LoRA (`fsdp_config.json`, `lora_train_meta.json`); cuando existe `lora_merged.json`, los adaptadores LoRA están fusionados en los pesos del estudiante. Las ejecuciones incluyen varias semillas (`s0`, `s1`, `s2`) para medir varianza. El número de tokens de entrenamiento y la composición exacta del dataset no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en modelos derivados de Ministral 3 (capacidad heredada de la base, no verificada en estos artefactos).
- Razonamiento matemático como dominio de entrenamiento de los experimentos (`math` en el nombre de las ejecuciones).
- Destilación on-policy: los estudiantes están entrenados para imitar las distribuciones del profesor de 14B sobre datos de matemáticas.
- Evaluaciones MATH de los modelos sin entrenar incluidas en carpetas `eval_*`.
- Capacidades de visión: no disponibles en estas copias (son copias solo de texto de los checkpoints multimodales originales).
- Tool calling, agentes, multilingüismo y modo de razonamiento: no disponibles o no verificadas para estos artefactos.

## Casos de uso

- Reproducción de experimentos de destilación: cargar cada carpeta `global_step_<N>/actor/huggingface/` y reevaluar el estudiante sobre el conjunto MATH para verificar los resultados del proyecto ovi-distill.
- Comparación de métodos de destilación: enfrentar las ejecuciones GKD y OVI densa con las mismas semillas e hiperparámetros para medir diferencias de rendimiento y varianza.
- Estudio de la influencia del crítico: las ejecuciones con `value_critic.pt` y distintos valores de `vc_lam` permiten analizar el efecto de la regularización basada en crítico.
- Análisis de hiperparámetros de tasa de aprendizaje: las ejecuciones `Ministral_lr` con `lr` de 1e-5, 3e-5, 1e-4 y 3e-4 permiten trazar curvas de sensibilidad.
- Investigación sobre fusión de LoRA: comparar ejecuciones con y sin `lora_merged.json` para estudiar el efecto de fusionar adaptadores en el estudiante final.
- Auditoría de procedencia de pesos: las carpetas `copies/` con `SOURCE.json` permiten verificar la correspondencia exacta entre los tensores copiados y los checkpoints originales de Mistral AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona carpetas `eval_*` con evaluaciones MATH de los modelos sin entrenar, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia del estudiante de 3B: aproximadamente 6-8 GB en fp16/bf16, y 2-3 GB en cuantización de 4 bits (estimación orientativa; no confirmada en la información proporcionada).
- GPU recomendadas para el estudiante: cualquier GPU con al menos 8 GB de VRAM, como RTX 3060, RTX 4060, RTX 4090 o A100.
- Cabe en GPU de consumo: sí, el estudiante de 3B cabe en GPUs de gama media y alta; el profesor de 14B requiere aproximadamente 28 GB en fp16 y no cabe en GPUs de consumo de 24 GB sin cuantización.
- Opciones de despliegue: al estar en formato transformers y safetensors, es compatible con transformers, vLLM, TGI y llama.cpp tras conversión a GGUF; no se documentan configuraciones específicas.
- Latencia y throughput: no disponibles.
- El repositorio completo ocupa 283,9 GB, por lo que se recomienda descargar solo las carpetas de las ejecuciones necesarias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ovi-distill/ministral3-distillation-students | 3B (estudiante) | No disponible | Apache 2.0 | Hugging Face, artefacto de investigación |
| Ministral 3 (3B base/instruct) | 3B | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, modelos oficiales de Mistral AI |
| Ministral 3 (14B instruct) | 14B | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, modelo oficial de Mistral AI |

No hay otros artículos de destilación comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- La model card indica explícitamente que estos artefactos no están ajustados para ningún uso práctico; son solo para reevaluación de experimentos.
- Son modelos estudiante de destilación sobre matemáticas, por lo que su comportamiento fuera de ese dominio no está garantizado.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- El riesgo de alucinación no está evaluado en la información disponible.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero al tratarse de un artefacto de investigación no se recomienda su uso en producción.
- Las copias son de texto: no incluyen la capacidad de visión de los checkpoints originales de Ministral 3.
- El repositorio es muy grande (283,9 GB) y mezcla múltiples ejecuciones; hay que seleccionar cuidadosamente qué carpeta descargar.
- No hay documentación sobre el tamaño exacto de contexto ni sobre el procesador de tokens más allá de la plantilla de chat indicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ovi-distill/ministral3-distillation-students
- Modelos originales de Ministral 3 de Mistral AI: no disponibles como enlace directo en la información proporcionada (referencia citada en la model card como "Mistral's Ministral 3 checkpoints").
- Paper del proyecto ovi-distill: no disponible en la información proporcionada.
- Repositorio de código del proyecto ovi-distill: no disponible en la información proporcionada.
- Demos o blogs adicionales: no disponibles en la información proporcionada.
