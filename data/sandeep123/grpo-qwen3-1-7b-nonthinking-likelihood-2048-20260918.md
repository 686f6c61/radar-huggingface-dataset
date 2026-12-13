# sandeep123/grpo-qwen3-1.7b-nonthinking-likelihood-2048-20260918

## Resumen

El modelo `sandeep123/grpo-qwen3-1.7b-nonthinking-likelihood-2048-20260918` es un adaptador LoRA de investigación publicado en Hugging Face, entrenado mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3-1.7B. No se trata de un modelo completo, sino de un conjunto de pesos PEFT que se cargan sobre el modelo base congelado. El objetivo del experimento es estudiar el efecto de una recompensa basada en el rango de verosimilitud de la respuesta correcta, aplicada en modo no-thinking (sin etiquetas think) sobre problemas matemáticos.

El adaptador se entrena con un objetivo GRPO modificado: la recompensa binaria de corrección se multiplica por un factor `(1 - coefficient * rank_i / G)` donde el rango se calcula sobre la verosimilitud media de los tokens generados. El coeficiente configurado es 0,25. Se trata de un experimento controlado con semilla fija (42), 2.048 preguntas de entrenamiento, 4 épocas planificadas y 128 actualizaciones de optimizador previstas. La relevancia es metodológica: explora estabilidad y señal de recompensa en RL para modelos pequeños, no un modelo listo para producción.

El repositorio incluye todos los checkpoints publicados (incluido el adaptador inicial sin entrenar), metadatos por checkpoint, tokenizer y plantilla de chat, y manifiestos SHA256. El tamaño del repo es de 12,0 GB, aunque el adaptador LoRA en sí es de rango 16 y ocupa una fracción mínima; el peso corresponde a los múltiples checkpoints y artefactos acumulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | 1,7 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (límite de prompt + respuesta durante entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT), tokenizer y chat template incluidos |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0 |
| Módulos objetivo | q/k/v/o, gate/up/down |
| Modelo base | Qwen/Qwen3-1.7B (revisión 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. La LoRA usa rango 16, alpha 32, dropout 0, sin bias, y se inyecta en las proyecciones de atención (q, k, v, o) y en las proyecciones del MLP (gate, up, down). El entrenamiento usa GRPO con un presupuesto fijo de rollouts: batch global de 64 preguntas con 8 rollouts por pregunta (512 respuestas por actualización), lo que da 32 actualizaciones por época y 128 planificadas en 4 épocas. El contexto de prompt más respuesta está limitado a 8.192 tokens y la semilla es 42.

La innovación principal es la recompensa de rango de verosimilitud: `r'_i = r_correct_i * (1 - coefficient * rank_i / G)`, con `coefficient = 0,25`. El rango se calcula sobre la verosimilitud media (detached) de los tokens generados, ordenando de forma ascendente con `argsort` y empates ordinales. La estandarización de grupo usa desviación estándar muestral más 1e-6; la normalización PPO y KL se hace sobre el total global de tokens generados. El coeficiente KL es 0,01 con estimador k3 (`expm1(log_p_ref - log_p_policy) - (log_p_ref - log_p_policy)`), agregado sobre el mismo denominador de tokens. El learning rate máximo es 2e-5 con 10 actualizaciones de warmup lineal (de 2e-6 a 2e-5) y luego constante. No se usa recompensa de formato, no hay resampling dinámico de grupos y STRIDE diversity credit está inactivo. El entrenamiento renderiza explícitamente `enable_thinking=False`.

## Capacidades

- Generación de texto y razonamiento matemático en modo no-thinking (sin etiquetas think).
- Resolución de problemas matemáticos de respuesta final binaria (correcta/incorrecta).
- Adaptación de bajo rango cargable y descargable sobre el modelo base Qwen3-1.7B.
- Compatibilidad con el tokenizer y la plantilla de chat originales de Qwen3.
- Checkpoints inmutables con metadatos de entrenamiento y manifiestos SHA256 por checkpoint.
- Soporte de inferencia portable vía PEFT (`PeftModel.from_pretrained`).
- Posibilidad de reanudar entrenamiento del adaptador con un optimizador nuevo (`is_trainable=True`).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en RL para LLM: reproducir el experimento GRPO con recompensa de rango de verosimilitud sobre Qwen3-1.7B para estudiar estabilidad y señal de recompensa en modelos pequeños.
- Análisis de checkpoints intermedios: comparar el adaptador inicial sin entrenar con los checkpoints posteriores para medir el efecto del entrenamiento sobre la precisión matemática.
- Evaluación de recetas de recompensa: usar el coeficiente 0,25 y la normalización documentada como línea base frente a variantes con STRIDE o recompensa de formato.
- Estudio de modo no-thinking: analizar cómo se comporta Qwen3-1.7B cuando se fuerza `enable_thinking=False` en tareas matemáticas con contexto de hasta 8.192 tokens.
- Reproducibilidad de experimentos: aprovechar los metadatos por checkpoint (learning rate, warmup, KL, tamaño de grupo, semilla, hash del dataset) para replicar el entrenamiento.
- Fine-tuning posterior: partir del adaptador con `is_trainable=True` para experimentos de continuación con un optimizador nuevo.
- Docencia y formación: ilustrar el flujo completo de PEFT + GRPO con un modelo de 1,7B que cabe en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se hace ninguna afirmación de evaluación ni de superioridad, y que las respuestas finales correctas no verifican todos los pasos intermedios de la demostración.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en bfloat16 requiere aproximadamente 3,4 GB de pesos; con overhead de activaciones y contexto de 8.192 tokens, se estima un uso de 4-6 GB en GPU.
- El adaptador LoRA en sí ocupa una fracción mínima (rango 16 sobre 1,7B); el repo de 12,0 GB corresponde a múltiples checkpoints y artefactos, no a un único peso de inferencia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; RTX 3060/4060, RTX 4090, A100 y H100 son suficientes. Cabe en GPU de consumo.
- Opciones de despliegue: transformers + PEFT (flujo documentado en la model card), con `device_map="auto"` y `torch_dtype=torch.bfloat16`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para entrenamiento o reanudación se requiere además memoria para el estado del optimizador y los rollouts (512 respuestas por actualización con contexto de hasta 8.192 tokens), lo que eleva considerablemente los requisitos frente a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-qwen3-1.7b-nonthinking-likelihood-2048 (este) | 1,7B + LoRA r16 | 8.192 (entrenamiento) | Adaptador PEFT/GRPO | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en la información | Modelo completo | no disponible | Hugging Face |
| Adaptadores STRIDE previos (mismo autor) | 1,7B + LoRA | 8.192 (entrenamiento) | Adaptador PEFT/RL | no disponible | Mencionados como runs anteriores, sin enlace directo |

La comparación con alternativas de la misma categoría (adaptadores GRPO sobre modelos pequeños) no está disponible con datos de rendimiento. Este adaptador se distingue por su receta de recompensa de rango de verosimilitud con coeficiente 0,25 y por publicar todos los checkpoints, incluido el inicial sin entrenar.

## Limitaciones y advertencias

- No se han publicado evaluaciones ni benchmarks; la model card no reclama superioridad ni mejora verificada.
- Las respuestas finales correctas no garantizan la validez de los pasos intermedios de razonamiento.
- El entrenamiento está planificado para 4 épocas y 128 actualizaciones; la finalización real depende de las entradas en `checkpoint_index.json` y las épocas planificadas no implican que el entrenamiento haya terminado.
- El modo no-thinking es obligatorio: debe pasarse `enable_thinking=False` en inferencia, ya que la plantilla por defecto de Qwen3-1.7B activa thinking.
- El estimador KL k3 no incluye corrección de ratio de importancia y no reclama un gradiente exacto de KL inversa.
- La efectividad de los ajustes de estabilidad (KL 0,01, warmup, normalización) no está establecida por la existencia del repositorio.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles; el entrenamiento se centra en problemas matemáticos.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El adaptador requiere cargar el modelo base Qwen3-1.7B por separado; no es un modelo autónomo.
- Para reanudación exacta del entrenamiento se necesitan los estados locales `state_NNN` del optimizador, que no están incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/sandeep123/grpo-qwen3-1.7b-nonthinking-likelihood-2048-20260918
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del autor de la receta: https://github.com/AndreHe02/rewarding-unlikely-release
- Commit del autor referenciado: ca1cff05ebdf2cfe9737fd416897da838a93e11a
