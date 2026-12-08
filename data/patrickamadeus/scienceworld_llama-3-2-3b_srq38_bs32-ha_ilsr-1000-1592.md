# patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1000.1592

## Resumen

`scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1000.1592` es un ajuste fino completo (full fine-tune) del modelo instructivo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. El modelo está especializado en el entorno ScienceWorld, un benchmark de agentes que evalúa la capacidad de un modelo para resolver tareas científicas interactivas mediante acciones secuenciales en un mundo simulado. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a la experimentación con agentes y razonamiento multi-paso.

La relevancia de esta ficha es acotada: se trata de un checkpoint intermedio de un entrenamiento supervisado (SFT) realizado con LlamaFactory, con solo 44 descargas y sin métricas publicadas más allá de un único resultado en ScienceWorld. El nombre del repositorio codifica la configuración del entrenamiento (benchmark, modelo base, brazo experimental, batch efectivo, etapas y pasos), lo que lo convierte en un ejemplo típico de publicación de pesos para reproducibilidad de experimentos más que en un modelo listo para producción.

Arquitectura transformer decoder-only de 3.606.752.256 parámetros (3,2B nominales), contexto de entrenamiento de 4.096 tokens y licencia Llama 3.2. El checkpoint corresponde al paso 1.000 de un schedule de 1.592 pasos, es decir, aproximadamente 0,63 épocas sobre 50.937 filas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base Llama 3.2 3B: 128K tokens |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en bf16); el base admite cuantizaciones estándar GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible (heredados del base Llama 3.2, oficialmente 8 idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención causal estándar y RoPE, de 3,2B parámetros. El ajuste es un full fine-tune (no LoRA) realizado con LlamaFactory en SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 32 filas por paso de optimización.

Los datos de entrenamiento de la etapa 1 (`ILSR`) combinan dos fuentes mezcladas y barajadas: 38.119 trayectorias expertas liberadas del benchmark ScienceWorld (una muestra por estado, con las respuestas anteriores reducidas a la acción) y 12.818 filas de reflexión "SR-strong" generadas por un modelo Qwen (etiquetado como Qwen3.8-27B en la model card). En total, 50.937 filas. El checkpoint publicado corresponde al paso 1.000 de 1.592, lo que equivale a 0,63 épocas. No se documenta uso de RLHF ni DPO; es SFT puro sobre trayectorias y reflexiones.

La innovación técnica principal no está en la arquitectura (idéntica al base) sino en la metodología de datos: la combinación de trayectorias expertas con filas de reflexión generadas por un modelo mayor, y la codificación del linaje del experimento en el propio nombre del repositorio.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno ScienceWorld: selección de acciones válidas, manipulación de objetos y resolución de tareas científicas paso a paso.
- Razonamiento multi-paso con reducción de historial a la acción previa, formato con el que fue entrenado.
- Comprensión de instrucciones en formato conversacional (chat template de Llama 3.2).
- Capacidades multilingües heredadas del base (8 idiomas oficiales), aunque no se ha validado su rendimiento tras el ajuste.
- No se documenta soporte explícito de tool calling ni function calling más allá de lo que ofrece el base.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en agentes para ScienceWorld: el modelo sirve como política entrenada para resolver las 200 partidas de test y las 139 no vistas del benchmark, permitiendo reproducir y comparar el resultado de 62,5 de éxito.
- Baseline en experimentos de SFT sobre entornos interactivos: útil para comparar nuevas recetas de datos (trayectorias vs. reflexiones) contra este checkpoint de referencia.
- Estudio de la mezcla de datos expertos y sintéticos: las 12.818 filas de reflexión generadas por un modelo mayor permiten analizar el impacto de la destilación de razonamiento en tareas de agente.
- Evaluación de robustez en entornos simulados: con 30 rondas y temperatura 0,4, el modelo puede usarse para medir varianza de éxito en tareas científicas.
- Reproducibilidad de pipelines LlamaFactory: el nombre del repo y la model card documentan hiperparámetros completos, lo que facilita replicar el entrenamiento en otros entornos.
- Fine-tuning posterior sobre dominios específicos: al ser un full fine-tune de un modelo de 3B, sirve como punto de partida para ajustes adicionales en tareas de razonamiento estructurado con presupuesto de cómputo moderado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test + 139 no vistas) | Tasa de éxito | 62,5 | 30 rondas, temperatura 0,4; pesos en el update 1.000 de 1.592 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos moderados.
- VRAM en cuantización de 8 bits: en torno a 4 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones para el base Llama 3.2 3B, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bf16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM y TGI para serving; llama.cpp y Ollama requieren conversión a GGUF (no incluida en el repo); transformers con el chat template de Llama 3.2 para uso directo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SRq38 (este) | 3,6B | 4.096 (entrenamiento) | Agentes ScienceWorld | llama3.2 | Hugging Face, 44 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Propósito general | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente para ScienceWorld de AgentGym | no disponible | no disponible | Agentes ScienceWorld | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento en ScienceWorld para alternativas en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 1.592 (0,63 épocas), no al final del entrenamiento; el rendimiento puede no ser el óptimo del schedule.
- Especialización estrecha: entrenado sobre ScienceWorld con historial reducido a la acción previa; su comportamiento fuera de ese formato o dominio no está validado.
- Riesgo de alucinación: como todo modelo de 3B ajustado por SFT, puede generar acciones inválidas o razonamientos plausibles pero incorrectos en entornos no vistos.
- Sesgos: heredados del base Llama 3.2 y de los datos de trayectorias y reflexiones sintéticas; no se documenta ninguna mitigación.
- Idiomas: aunque el base soporta 8 idiomas, el ajuste se realizó sobre datos en inglés (ScienceWorld), por lo que el rendimiento multilingüe puede degradarse.
- Licencia Llama 3.2: uso comercial permitido bajo los términos de la Llama 3.2 Community License, con restricciones (por ejemplo, para entidades con más de 700 millones de usuarios mensuales) y obligación de atribución "Built with Llama".
- Sin garantías de producción: 44 descargas, 0 likes y ausencia de evaluación más allá de un único benchmark; no se recomienda su uso en sistemas críticos sin validación adicional.
- El modelo base Qwen citado en la model card aparece como "Qwen3.8-27B", una denominación no estándar; conviene verificar la procedencia exacta de las filas de reflexión.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.1000.1592
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (entorno y benchmark): no disponible en la información proporcionada
- AgentGym (framework de evaluación citado): no disponible en la información proporcionada
- LlamaFactory (framework de entrenamiento citado): no disponible en la información proporcionada
