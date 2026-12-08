# noMushroom/samrpo-figure4_corrupted_length-gdpo_p0_s43

## Resumen

samrpo-figure4_corrupted_length-gdpo_p0_s43 es un checkpoint de investigacion publicado por el usuario noMushroom, derivado de Qwen/Qwen2.5-3B-Instruct mediante aprendizaje por refuerzo. Concretamente, se trata del resultado de un experimento de SA-MRPO (un marco de optimizacion de politicas con multiples recompensas) usando GDPO como metodo de entrenamiento, con semilla 43 y una recompensa compuesta por correccion mas una recompensa de longitud cuadratica con limites de 1000 y 4000 tokens. Corresponde a la ejecucion de referencia "no corrompida" de la Figura 4 del articulo asociado.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con 3.397.103.616 parametros totales y pesos en float32. El entrenamiento se realizo durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso y una tasa de aprendizaje de 1e-6, limitando la generacion a 4096 tokens.

Su relevancia es fundamentalmente metodologica: no es un modelo destinado a produccion, sino un artefacto reproducible para estudiar como las recompensas de longitud afectan al comportamiento de un modelo de razonamiento matematico. La licencia qwen-research heredada del modelo base restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning por RL sobre Qwen2.5-3B-Instruct |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens nativos, ampliables) |
| Tipos de cuantizacion | pesos publicados en float32; no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atencion por causalidad estandar, RoPE, RMSNorm y capas MLP con activacion SwiGLU. Sobre esa base se aplica un proceso de aprendizaje por refuerzo con la metodologia SA-MRPO, en la variante GDPO, que optimiza una funcion de recompensa multiple. La recompensa combina una senal de correccion (presumiblemente verificacion de respuestas matematicas) con una recompensa de longitud cuadratica cuyo objetivo es mantener las respuestas dentro de una ventana de entre 1000 y 4000 tokens.

El entrenamiento se ejecuto durante una sola epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, learning rate de 1e-6 y un limite de generacion de 4096 tokens. No se documentan en la informacion disponible detalles sobre la composicion exacta del dataset, el uso de DPO/RLHF adicional ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El checkpoint publicado corresponde al estado final de la politica tras ese unico epoch.

## Capacidades

- Generacion de texto conversacional y de razonamiento, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matematico: el entrenamiento con recompensa de correccion sobre DeepScaleR-Preview esta orientado a problemas de matematicas.
- Control de longitud de respuesta: la recompensa cuadratica con (L_min, L_max) = (1000, 4000) modula la extension de las salidas generadas.
- Soporte de tool calling y function calling: no confirmado especificamente en la model card, aunque el modelo base Qwen2.5-3B-Instruct lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no documentado; no se mencionan etiquetas think en la model card.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: reproducir el experimento de la Figura 4 del articulo SA-MRPO usando el checkpoint como referencia "no corrompida" y comparar con variantes corrompidas.
- Estudio de recompensas de longitud: analizar como una recompensa cuadratica entre 1000 y 4000 tokens altera la distribucion de longitudes de respuesta en tareas de matematicas.
- Evaluacion de metodos GDPO frente a otras variantes de optimizacion de politica, manteniendo constante el modelo base y la semilla.
- Generacion de soluciones matematicas paso a paso: el modelo puede producir razonamientos extensos adecuados para problemas de competicion, aunque su tamano de 3B limita la profundidad frente a modelos mayores.
- Fine-tuning posterior o ablaciones: servir como punto de partida para experimentos que modifiquen la funcion de recompensa o el dataset.
- Analisis de estabilidad de entrenamiento: con semilla fija (43) y configuracion documentada, permite estudiar la varianza entre ejecuciones del mismo metodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 13,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 16-24 GB.
- VRAM estimada en bfloat16: alrededor de 6,8 GB para pesos, viable en GPUs de 12-16 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia comoda; RTX 3090 (24 GB) tambien es suficiente en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o RTX 4080 (16 GB) usando bf16 o cuantizacion; en float32 requiere al menos 16 GB y margen para el cache KV.
- Opciones de despliegue: transformers (recomendado por el autor), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-gdpo_p0_s43 | 3,4B | no disponible | RL (SA-MRPO/GDPO) sobre Qwen2.5-3B-Instruct | qwen-research | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | SFT + preferencias | qwen-research | Hugging Face |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6B | 4.096 tokens | SFT + RL orientado a matematicas | qwen-research | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,8B | 32.768 tokens | Destilacion de razonamiento | MIT | Hugging Face |

La comparacion directa con benchmarks no es posible porque el checkpoint no publica resultados. Frente a Qwen2.5-3B-Instruct, la diferencia principal es el ajuste por RL con recompensa de longitud; frente a variantes especializadas en matematicas como Qwen2.5-Math, el checkpoint de noMushroom es un artefacto de investigacion, no un modelo optimizado para uso general.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para produccion ni para uso general; su proposito es reproducir un experimento concreto.
- Licencia qwen-research: restringe el uso comercial y exige cumplir los terminos de la Qwen Research License del modelo base.
- Riesgo de alucinacion: inherente a los modelos de 3B, especialmente en matematicas fuera del dominio de entrenamiento.
- Sesgos: no documentados en la model card; se heredan los del modelo base Qwen2.5-3B-Instruct.
- Idiomas: no se especifican; el entrenamiento con DeepScaleR-Preview esta centrado en ingles y matematicas.
- Longitud de contexto: no documentada para este checkpoint; el limite de generacion durante el entrenamiento fue de 4096 tokens, lo que puede sesgar respuestas largas.
- Pesos en float32: el repositorio ocupa 13,6 GB, lo que dificulta su despliegue en entornos con VRAM limitada sin conversion previa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Semilla y configuracion fijas: los resultados pueden no generalizar a otras ejecuciones del mismo metodo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-gdpo_p0_s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Configuracion del experimento en el codigo: `samrpo/configs/figure4_corrupted_length.yaml` (repositorio de codigo no enlazado en la model card)
- Dataset de entrenamiento: DeepScaleR-Preview (no se proporciona enlace directo en la informacion disponible)
