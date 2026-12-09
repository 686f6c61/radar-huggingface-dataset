# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32_IL.1192.1192

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32_IL.1192.1192 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el conjunto de datos osunlp/early-experience. El modelo está especializado en el benchmark ScienceWorld, un entorno de texto interactivo en el que un agente debe resolver tareas científicas elementales (medir, calentar, mezclar sustancias, etc.) mediante acciones expresadas en lenguaje natural. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a imitación de comportamiento sobre trayectorias expertas.

El entrenamiento es un SFT completo (no LoRA) con LlamaFactory sobre 38.119 filas de un solo paso (estado a acción) extraídas de trayectorias expertas, durante 1.192 pasos de optimizador con batch efectivo de 32, lo que equivale a una época exacta sobre esos datos. La pérdida se calcula únicamente sobre la última respuesta de cada fila. El checkpoint publicado corresponde al paso 1.192 de 1.192, es decir, el modelo final del schedule.

Su relevancia es acotada: sirve como referencia reproducible de un baseline de imitación sobre ScienceWorld con Llama-3.2-3B y como punto de partida para experimentos de agentes en entornos textuales. No está pensado para uso conversacional general ni para producción; su pipeline declarado no está definido y su volumen de descargas es muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; el modelo base soporta más, no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en bf16/fp32 según pesos originales); convertible a GGUF/AWQ mediante herramientas externas |
| Idiomas soportados | no disponible (el modelo base soporta principalmente inglés; el ajuste es sobre un entorno en inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.212.749.824 parámetros, atención con RoPE y GQA, y ventana de contexto nativa de 128K tokens en el modelo base. El ajuste se realizó con LlamaFactory en modo full fine-tune, learning rate 5e-6, schedule coseno con 3% de warmup, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. No se aplicó RLHF ni DPO: es imitación supervisada pura sobre pares (estado, acción) de trayectorias expertas.

Los datos provienen de osunlp/early-experience y consisten en 38.119 filas de un solo paso. La pérdida se computa solo sobre la última respuesta de cada fila, lo que concentra el aprendizaje en la acción correcta dado el estado observado. El nombre del checkpoint codifica el schedule: `IL.1192.1192` indica que la etapa de imitation learning se completó (paso 1.192 de 1.192, una época). No se documentan innovaciones arquitectónicas adicionales; el interés técnico está en el protocolo de evaluación y en la reproducibilidad del pipeline, no en el modelo en sí.

## Capacidades

- Generación de acciones en formato ScienceWorld: dado un estado textual del entorno, produce la acción siguiente esperada por el simulador.
- Razonamiento de un solo paso sobre observaciones textuales de laboratorio (objetos, sustancias, temperaturas, ubicaciones).
- Imitación de políticas expertas en entornos de texto con observaciones y acciones en lenguaje natural.
- Capacidad conversacional heredada del modelo base Llama-3.2-3B-Instruct, aunque degradada por el ajuste específico.
- Soporte de tool calling: no documentado para este ajuste; el modelo base lo soporta parcialmente, pero no se ha validado tras el fine-tune.
- Soporte de agentes multi-paso: entrenado para un paso por fila; el comportamiento multi-paso (30 rondas en evaluación) se obtiene concatenando predicciones, no por entrenamiento explícito de planificación.
- Capacidades multilingües: no evaluadas; el entorno ScienceWorld es en inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Baseline de imitación en ScienceWorld: usar el checkpoint como referencia para comparar nuevas políticas (por ejemplo, con RL o DPO) sobre el mismo benchmark y protocolo de evaluación.
- Investigación en agentes textuales: servir de punto de partida para estudiar generalización a juegos no vistos (66,9% de éxito reportado en juegos unseen frente a 74,0% en el conjunto completo).
- Destilación de trayectorias expertas: emplear el modelo para generar acciones candidatas que luego se filtran o se usan como profesor en un pipeline de destilación.
- Evaluación de robustez de SFT: medir cómo un fine-tune de una época sobre 38.119 filas afecta a las capacidades del modelo base en tareas fuera de dominio.
- Reproducción de experimentos: el nombre del checkpoint y la model card documentan hiperparámetros y schedule, lo que permite replicar el entrenamiento con LlamaFactory.
- Análisis de errores en entornos de texto: inspeccionar las predicciones del modelo en estados ambiguos para caracterizar modos de fallo de políticas imitadas.
- Generación de datos sintéticos para ScienceWorld: producir rollouts que alimenten un bucle de aprendizaje por refuerzo con recompensa del simulador.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 test games, 30 rondas, temp. 0,4) | Tasa de éxito | 74,0 |
| ScienceWorld (juegos no vistos) | Tasa de éxito | 66,9 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estándar para este checkpoint. Tampoco se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 4.096 tokens, un presupuesto práctico de 10-12 GB es razonable.
- VRAM en cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; L40S, A10G o RTX 4090 para inferencia.
- GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4080 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM y TGI para serving con throughput alto; llama.cpp y Ollama para inferencia local tras convertir a GGUF; transformers con accelerate para scripts de evaluación.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,21 B | 4.096 (entrenamiento) | ScienceWorld, imitación | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente sobre ScienceWorld (p. ej. variantes de AgentGym) | variable | variable | Agentes en entornos textuales | variable | variable |

No se dispone en la información proporcionada de resultados comparables de otros checkpoints sobre ScienceWorld bajo el mismo protocolo, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para predecir acciones de ScienceWorld; su uso fuera de ese dominio degrada las capacidades conversacionales del modelo base.
- Riesgo de alucinación: puede generar acciones sintácticamente válidas pero semánticamente incorrectas o no disponibles en el estado actual del entorno.
- Generalización limitada: la brecha entre 74,0 y 66,9 en juegos no vistos indica sobreajuste parcial a las trayectorias de entrenamiento.
- Entrenamiento de una sola época sobre 38.119 filas: el volumen de datos es reducido y no se documenta regularización adicional.
- Idiomas: no se ha evaluado el comportamiento multilingüe; el entorno y los datos están en inglés.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de cualquier despliegue.
- Sin pipeline declarado ni evaluación estándar publicada: no hay garantías de calidad fuera del protocolo descrito en la model card.
- Contexto de entrenamiento de 4.096 tokens: aunque el modelo base soporta 128K, no se ha validado el comportamiento con contextos más largos tras el fine-tune.
- Uso en producción no recomendado sin evaluación adicional: el checkpoint es un artefacto de investigación con 31 descargas y sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32_IL.1192.1192
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ScienceWorld (entorno): https://github.com/allenai/scienceworld
- AgentGym (protocolo de evaluación): https://github.com/WooooDyy/AgentGym
