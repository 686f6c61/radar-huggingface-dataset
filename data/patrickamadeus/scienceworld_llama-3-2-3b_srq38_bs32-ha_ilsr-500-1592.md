# patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.500.1592

## Resumen

scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.500.1592 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus y publicado en Hugging Face. El modelo está especializado en la resolución de tareas de razonamiento científico interactivo dentro del entorno ScienceWorld, un benchmark de agentes que requiere manipulación de objetos, experimentación y planificación multi-paso en escenarios de laboratorio simulados.

El entrenamiento se realizó mediante SFT con LlamaFactory sobre una mezcla de 38.119 trayectorias expertas liberadas de ScienceWorld (una muestra por estado, con las respuestas anteriores reducidas a la acción) y 12.818 filas de reflexión generadas por Qwen3.8-27B, sumando 50.937 filas en total. El checkpoint publicado corresponde al paso 500 de un schedule de 1.592 pasos, aproximadamente 0,31 épocas, por lo que se trata de una instantánea intermedia y no del modelo final de la programación.

Con 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB en safetensors, el modelo hereda la licencia llama3.2 y la arquitectura del Llama 3.2 de 3B. Su relevancia actual radica en ser un ejemplo de ajuste fino orientado a agentes sobre un modelo pequeño, con resultados medibles en ScienceWorld (58,0 de éxito sobre 200 partidas de test), lo que lo hace útil para investigar el comportamiento de agentes LLM en entornos con acciones discretas y retroalimentación textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo del base no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3,6 mil millones de parámetros con atención causal estándar. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory mediante SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento combinan 38.119 trayectorias expertas de ScienceWorld (una muestra por estado, con las respuestas previas reducidas a la acción más 12.818 filas de reflexión "SR-strong" generadas por Qwen3.8-27B, también con las respuestas anteriores reducidas a la acción). El batch efectivo es de 32 filas por paso, donde un paso equivale a una actualización del optimizador. El checkpoint publicado es una instantánea del paso 500 sobre un schedule de 1.592 pasos, es decir, 0,31 épocas sobre las 50.937 filas. No se menciona RLHF, DPO ni innovaciones de decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto y razonamiento de tipo agente en entornos interactivos con acciones discretas.
- Planificación multi-paso y experimentación dentro de ScienceWorld (manipulación de objetos, medición, mezcla de sustancias).
- Aprendizaje por imitación de trayectorias expertas y de reflexiones de un modelo mayor (Qwen3.8-27B).
- Capacidad heredada del modelo base Llama-3.2-3B-Instruct para instrucciones generales, aunque el ajuste está orientado a ScienceWorld.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada; el modelo base lo soporta, pero el ajuste puede haber degradado esta capacidad.
- Capacidades multilingües: no disponibles; el entrenamiento se realizó sobre datos de ScienceWorld presumiblemente en inglés.
- Modo thinking explícito: no disponible; no se documentan etiquetas think en la model card.

## Casos de uso

- Investigación en agentes LLM: evaluar cómo un modelo de 3B ajustado por imitación resuelve tareas científicas interactivas en ScienceWorld, comparando con el base sin ajustar.
- Reproducción de experimentos de razonamiento: usar el checkpoint para replicar el resultado de 58,0 de éxito sobre las 200 partidas de test de AgentGym y las 139 no vistas.
- Estudio de ajuste fino completo en modelos pequeños: analizar el efecto de 0,31 épocas de SFT sobre un Llama-3.2-3B y comparar con versiones LoRA o con checkpoints finales.
- Generación de trayectorias sintéticas: emplear el modelo como generador de acciones en entornos simulados para aumentar datasets de entrenamiento de agentes.
- Benchmarking de entornos de agente: integrar el modelo en pipelines de evaluación de AgentGym para medir éxito, número de pasos y robustez ante estados no vistos.
- Docencia y divulgación: ejemplo didáctico de cómo se documenta un ajuste fino (nomenclatura de checkpoint, mezcla de datos, schedule) en un repositorio de Hugging Face.
- Prototipado de bajo coste: al ser un modelo de 3B, puede desplegarse en una GPU consumer para pruebas de agente sin infraestructura dedicada.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test y 139 no vistas, 30 rondas, temperatura 0,4) | Tasa de éxito | 58,0 (pesos en la actualización 500 de 1592) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 10-12 GB para contexto de 4.096 tokens.
- Cuantización: no se proporcionan versiones GGUF ni cuantizadas en el repo; sería necesario convertir los safetensors para usar llama.cpp u Ollama.
- GPU recomendadas: A100, H100 o L40S para evaluación a escala con vLLM o TGI; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en ScienceWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.500.1592 | 3,6B | 4.096 (entrenamiento) | 58,0 de éxito (checkpoint 500/1592) | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nativo) | no disponible en la información | llama3.2 | Hugging Face |
| Qwen3.8-27B (generador de reflexiones) | 27B (estimado) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos del base ni de otras alternativas en la información proporcionada; la comparación cuantitativa con modelos similares queda por tanto limitada al resultado de ScienceWorld del checkpoint.

## Limitaciones y advertencias

- El checkpoint publicado es una instantánea del paso 500 de 1.592, no el modelo final; su rendimiento puede mejorar con el schedule completo.
- El ajuste es específico de ScienceWorld; el rendimiento en tareas generales de instrucción puede haberse degradado respecto al base.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en razonamiento científico y manipulación de objetos.
- Idiomas soportados no documentados; probablemente limitado al inglés de los datos de entrenamiento.
- Licencia llama3.2: uso comercial permitido con condiciones; requiere revisar los términos de la licencia de Meta antes de producción.
- Sin datos de sesgos conocidos ni evaluaciones de seguridad en la model card.
- Sin versiones cuantizadas ni GGUF publicadas; el despliegue en entornos ligeros requiere conversión manual.
- El modelo no documenta soporte de tool calling ni modo thinking; no asumir estas capacidades sin validación empírica.
- El nombre del checkpoint y la mezcla de datos son específicos del experimento; la reproducibilidad depende de los datos de ScienceWorld y de las reflexiones de Qwen3.8-27B, no publicados en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SRq38_bs32-hA_ILSR.500.1592
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ScienceWorld (entorno): https://github.com/allenai/scienceworld
- AgentGym (evaluación): https://github.com/WooooDyy/AgentGym
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
