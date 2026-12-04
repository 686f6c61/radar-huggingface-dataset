# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1990.2287

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1990.2287 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el entorno ScienceWorld, un benchmark de tareas científicas interactivas en el que un agente debe ejecutar acciones textuales para resolver objetivos de laboratorio. El entrenamiento se realizó mediante aprendizaje por imitación (imitation learning) sobre trayectorias de experto, es decir, pares estado-acción extraídos de demostraciones.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros reales según los pesos en safetensors, y una longitud de contexto de entrenamiento de 4.096 tokens. Su relevancia es acotada: se trata de un artefacto de investigación orientado a evaluar agentes en ScienceWorld, no de un modelo de propósito general. El checkpoint publicado corresponde al paso 1.990 de un schedule de 2.287 pasos, por lo que los pesos son una instantánea a mitad del entrenamiento (aproximadamente 1,67 épocas sobre 38.119 filas de experto).

La nomenclatura del nombre codifica todo el proceso: benchmark (scienceworld), modelo base (Llama-3.2-3B), método (IL, imitation learning), batch efectivo (32 filas por paso) y el bloque de etapa IL.1990.2287. El resultado reportado por el autor es un éxito del 68,5% en las 200 partidas de test de AgentGym (y las 139 no vistas), con 30 rondas y temperatura 0,4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible (hereda el multilingue de Llama 3.2 Instruct) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, inicializado desde meta-llama/Llama-3.2-3B-Instruct. El ajuste fino se realizó con LlamaFactory SFT en modalidad full fine-tune, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento son 38.119 trayectorias de experto liberadas del benchmark ScienceWorld, con una muestra por estado y las respuestas anteriores reducidas a la acción. El objetivo es aprendizaje por imitación supervisado (state → action). El batch efectivo es de 32 filas por paso, y el checkpoint publicado corresponde al paso 1.990 de un schedule de 2.287 pasos, es decir, una instantánea a mitad de entrenamiento con unas 1,67 épocas sobre el conjunto de filas de experto. No se documenta RLHF, DPO ni ninguna innovación arquitectónica adicional; se trata de un SFT estándar sobre el modelo base.

## Capacidades

- Ejecución de acciones textuales en el entorno ScienceWorld para resolver tareas científicas interactivas (manipulación de objetos, mediciones, reacciones).
- Razonamiento de agente de un solo paso por estado: dado un estado textual del entorno, produce la siguiente acción.
- Aprendizaje por imitación de trayectorias de experto, lo que le permite reproducir secuencias de acciones coherentes con los objetivos del benchmark.
- Generación de texto y razonamiento general heredados del modelo base Llama 3.2 3B Instruct (no evaluados específicamente en esta ficha).
- Soporte multilingüe heredado del modelo base (no verificado para este checkpoint).
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de agentes en ScienceWorld: el modelo sirve como política de referencia para medir el éxito en las 200 partidas de test de AgentGym y las 139 no vistas, con un 68,5% reportado.
- Investigación en imitation learning: permite reproducir y comparar recetas de SFT sobre trayectorias de experto con hiperparámetros concretos (lr 1e-5, batch 32, 2.287 pasos).
- Baseline para ablaciones: al ser una instantánea a mitad de entrenamiento, es útil para estudiar el efecto del número de pasos y de épocas sobre el rendimiento en el benchmark.
- Generación de trayectorias sintéticas: puede usarse para producir secuencias de acciones que sirvan como datos adicionales en pipelines de entrenamiento de agentes.
- Estudio de generalización a partidas no vistas: el autor reporta resultados separados para las 139 partidas no vistas, lo que permite analizar la robustez del agente.
- Reproducibilidad de experimentos: la nomenclatura del nombre y los hiperparámetros documentados facilitan replicar el ajuste desde el modelo base.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test + 139 no vistas, 30 rondas, temperatura 0,4) | Tasa de exito | 68,5 (pesos en el update 1.990 de 2.287) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB para contexto moderado.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en bf16 con margen.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16; en GPUs de 8-12 GB requeriría cuantización, que no está publicada en el repo.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (estos dos últimos requieren convertir los pesos safetensors a GGUF, no incluido en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1990.2287 | 3,6 B | 4.096 | 68,5% exito (reportado por el autor) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K | no disponible para ScienceWorld | llama3.2 | Hugging Face, ampliamente disponible |
| Otros ajustes de Llama-3.2-3B para agentes | no disponible | no disponible | no disponible | llama3.2 | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la comparación se limita al modelo base y a la ausencia de resultados publicados de terceros.

## Limitaciones y advertencias

- Es un checkpoint a mitad de entrenamiento (paso 1.990 de 2.287), no el modelo final del schedule; el rendimiento puede diferir del de un entrenamiento completo.
- Especializado en ScienceWorld: fuera de ese entorno, su comportamiento como agente no está validado y puede degradarse respecto al modelo base.
- El ajuste por imitación sobre trayectorias de experto puede reproducir sesgos de las demostraciones y fallar ante estados no representados en el conjunto de entrenamiento.
- Riesgo de alucinación inherente al modelo base Llama 3.2 3B, especialmente en tareas abiertas de razonamiento.
- Contexto de entrenamiento limitado a 4.096 tokens; estados o historiales más largos pueden truncarse.
- Idiomas soportados no documentados para este checkpoint; el ajuste se realizó sobre datos de ScienceWorld, presumiblemente en inglés.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución.
- Modelo con 0 descargas y 0 likes: no hay validación comunitaria ni reportes independientes de su comportamiento.
- No se han publicado datos de cuantización ni pesos GGUF, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hA_IL.1990.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
