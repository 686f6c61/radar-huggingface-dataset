# noMushroom/samrpo-figure4_corrupted_length-saw_p0.3_s44

## Resumen

samrpo-figure4_corrupted_length-saw_p0.3_s44 es un checkpoint de investigacion publicado por el usuario noMushroom, derivado mediante ajuste fino con aprendizaje por refuerzo del modelo Qwen/Qwen2.5-3B-Instruct. Forma parte de los experimentos SA-MRPO (multi-reward RL) y corresponde concretamente al escenario de la Figura 4 del articulo asociado: una recompensa de correccion combinada con una recompensa de longitud cuadratica, en la que la senal de longitud se corrompe con probabilidad 0,3.

El modelo conserva la arquitectura Qwen2 (transformer decoder-only) con 3.397.103.616 parametros y una ventana de contexto de 32.768 tokens heredada de la familia Qwen2.5-3B. Su interes no es el rendimiento de proposito general, sino servir como artefacto reproducible para estudiar como el ruido en la recompensa de longitud afecta al comportamiento de la politica entrenada con RL.

El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de 4.096 tokens por respuesta. Los pesos se distribuyen en float32 (13,6 GB en el repositorio) y la licencia aplicable es la Qwen Research License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en float32 |
| Idiomas soportados | No disponibles (heredados de Qwen2.5-3B-Instruct) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atencion por ventana deslizante combinada con atencion completa, normalizacion RMSNorm y embeddings rotatorios (RoPE). El checkpoint no introduce cambios estructurales; solo modifica los pesos de la politica mediante RL.

El ajuste se realizo con el metodo SAW dentro del marco SA-MRPO, una formulacion multi-reward. La recompensa combina correccion de la respuesta con una recompensa de longitud cuadratica definida por (L_min, L_max) = (1000, 4000) tokens, corrompida con probabilidad 0,3. El dataset de entrenamiento es DeepScaleR-Preview y el proceso duro 149 pasos (una epoca) con 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6 y un maximo de 4.096 tokens por respuesta. No se menciona en la informacion disponible el uso de DPO ni de RLHF clasico adicional.

## Capacidades

- Generacion de texto autoregresiva en el estilo conversacional de Qwen2.5-3B-Instruct.
- Razonamiento matematico: el entrenamiento se realiza sobre DeepScaleR-Preview, un dataset orientado a problemas de matematicas competitivas.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, heredada del modelo base instruct.
- Generacion de codigo y tareas generales de lenguaje: no se documenta degradacion especifica, pero tampoco se evalua en la model card.
- Soporte de tool calling y function calling: no documentado en la model card (el modelo base Qwen2.5-3B-Instruct lo soporta, pero no hay verificacion en este checkpoint).
- Modo de razonamiento extendido o etiquetas think: no documentado.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Idiomas: no documentados; se asume el conjunto multilingue de Qwen2.5, sin confirmacion en la ficha.

## Casos de uso

- Reproduccion de experimentos de RL con recompensas ruidosas: el checkpoint sirve para replicar la Figura 4 del articulo SA-MRPO y comparar el efecto de la corrupcion de la recompensa de longitud con probabilidad 0,3 frente a otros checkpoints de la misma familia.
- Estudio de sesgos de longitud en politicas entrenadas con RL: permite analizar si el modelo aprende a ajustar la longitud de sus respuestas a la ventana (1000, 4000) tokens o si la corrupcion de la senal lo desvia de ese objetivo.
- Evaluacion de robustez de recompensas: util como linea base para investigadores que disenan funciones de recompensa en tareas de razonamiento matematico y quieren medir el impacto de etiquetas ruidosas.
- Generacion de soluciones matematicas paso a paso: al estar ajustado sobre DeepScaleR-Preview, puede emplearse para producir cadenas de razonamiento en problemas de matematicas, con la cautela de que no se han publicado benchmarks que cuantifiquen su calidad.
- Fine-tuning posterior como punto de partida: investigadores que quieran explorar variantes de SA-MRPO pueden partir de este checkpoint en lugar de Qwen2.5-3B-Instruct para ahorrar pasos de RL.
- Docencia y divulgacion sobre RL aplicado a LLM: el checkpoint y su configuracion (`samrpo/configs/figure4_corrupted_length.yaml`) permiten ilustrar de forma concreta como se define una recompensa multi-objetivo y como se corrompe experimentalmente.
- Evaluacion comparativa en pipelines de investigacion: el script `scripts/eval_math.py` del repositorio de codigo permite integrar el modelo en una bateria de evaluacion de matematicas junto a otros checkpoints de la misma serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe la configuracion de entrenamiento y el procedimiento de evaluacion mediante `scripts/eval_math.py`, sin incluir cifras de MMLU, GSM8K, MATH u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 13,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan del orden de 16-20 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB para pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en float32 o bf16; GPUs consumer de 8-12 GB solo con cuantizacion.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) sin cuantizar; en RTX 3060/4060 (8-12 GB) con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (metodo indicado en la model card), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados para este checkpoint, aunque al ser Qwen2 con safetensors deberian ser compatibles tras conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de evaluacion: el script de evaluacion del autor usa `--tp` con 4 GPUs por defecto, lo que sugiere que el flujo de evaluacion previsto se ejecuta en configuraciones multi-GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-saw_p0.3_s44 | 3,40 B | 32.768 | RL multi-reward (SA-MRPO) sobre Qwen2.5-3B-Instruct | qwen-research | Hugging Face (36 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 | Instruct generalista | qwen-research | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,62 B | 32.768 | Especializado en matematicas | qwen-research | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | 32.768 | Razonamiento destilado | MIT | Hugging Face |

La comparativa con Qwen2.5-3B-Instruct es la mas directa, ya que este checkpoint es un ajuste RL del mismo. Frente a Qwen2.5-Math-7B-Instruct, el modelo aqui descrito es mas pequeno y no esta especializado exclusivamente en matematicas, sino en el estudio de senales de recompensa. Frente a DeepSeek-R1-Distill-Qwen-1.5B, la diferencia principal es la licencia (MIT frente a qwen-research) y el objetivo (destilacion de razonamiento frente a experimento de RL multi-reward). No hay datos de benchmarks que permitan comparar rendimiento numerico entre ellos.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo afinado para produccion; su proposito es reproducir un experimento concreto (Figura 4 de SA-MRPO).
- La recompensa de longitud se corrompe con probabilidad 0,3 durante el entrenamiento, por lo que el comportamiento de longitud de las respuestas puede ser erratico y no debe asumirse que respete la ventana (1000, 4000) tokens.
- No se han publicado evaluaciones de calidad (matematicas, codigo, instrucciones generales), por lo que no hay evidencia cuantitativa de su rendimiento.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros y no mitigado de forma especifica en este checkpoint.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen2.5-3B-Instruct.
- Idiomas soportados: no documentados en la model card; no hay garantia de cobertura multilingue mas alla de la del modelo base.
- Restricciones de licencia: la Qwen Research License limita el uso comercial; es necesario revisar los terminos del modelo base antes de cualquier despliegue productivo.
- El repositorio ocupa 13,6 GB por publicarse en float32, lo que dificulta su descarga y despliegue en entornos con recursos limitados.
- No se documenta soporte verificado de tool calling, function calling ni modos de razonamiento extendido en este checkpoint concreto.
- La fecha de creacion indicada en el Hub (2026-12-13) y el bajo numero de descargas (36) sugieren un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-saw_p0.3_s44
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio de codigo SA-MRPO: no disponible como enlace directo en la informacion proporcionada (la model card menciona `samrpo/configs/figure4_corrupted_length.yaml` y `scripts/eval_math.py`)
- Paper asociado: no disponible en la informacion proporcionada
