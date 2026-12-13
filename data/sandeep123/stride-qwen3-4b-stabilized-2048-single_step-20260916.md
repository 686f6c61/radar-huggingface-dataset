# sandeep123/stride-qwen3-4b-stabilized-2048-single_step-20260916

## Resumen

STRIDE Qwen3-4B Stabilized 2048 Single Step es un adaptador LoRA de investigación publicado por el usuario sandeep123 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo completo, sino de un conjunto de checkpoints PEFT que documentan un experimento de ajuste fino mediante aprendizaje por refuerzo (GRPO) orientado a tareas matemáticas en modo no-thinking. El objetivo declarado es estudiar la estabilidad del entrenamiento variando la tasa de aprendizaje, el warmup y la penalización KL, no superar a otros modelos.

El adaptador emplea LoRA de rango 16 y alpha 32 sobre los módulos de proyección q/k/v/o y gate/up/down del transformer base de 4 mil millones de parámetros. El entrenamiento se planificó sobre 2.048 preguntas matemáticas, con 4 épocas, un batch global de 64 prompts y 8 rollouts por prompt, lo que arroja 32 actualizaciones por época y 128 actualizaciones totales previstas. Cada checkpoint se publica de forma inmutable con manifiesto SHA256 y commit propio en el Hub.

La relevancia de esta ficha es doble: por un lado, muestra un caso práctico de reproducibilidad extrema en RLHF/GRPO (contratos científicos, estados de optimizador, hashes); por otro, advierte de que no hay evaluación publicada ni reclamación de superioridad. El repositorio ocupa 29 GB e incluye todos los adaptadores publicados, incluido el adaptador cero sin entrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA PEFT |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B-Instruct-2507); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (límite de prompt más respuesta durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); el modelo base no se incluye en el repositorio |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4 mil millones de parámetros. La configuración LoRA usa rango 16, alpha 32, dropout 0, sin bias, y afecta a las proyecciones q/k/v/o y gate/up/down. El entrenamiento sigue el algoritmo GRPO con un coeficiente KL de 0,01 calculado con el estimador k3 original (`expm1(log_p_ref - log_p_policy) - (log_p_ref - log_p_policy)`), sin corrección por ratio de importancia. La tasa de aprendizaje máxima es 2e-5, con 10 actualizaciones de warmup lineal (la primera actualización usa 2e-6) y después tasa constante.

Los datos de entrenamiento son 2.048 preguntas matemáticas con 8 rollouts por prompt, batch global de 64 prompts, semilla 42 y 4 épocas planificadas. El prompt se renderiza explícitamente con `enable_thinking=False`, y el tokenizador y la plantilla de chat quedan fijados. El alpha STRIDE configurado es 1, independiente del alpha LoRA 32, y GRPO no utiliza el bonus de diversidad STRIDE. Cada checkpoint incluye metadatos con tasa de aprendizaje, warmup, KL, tamaño de grupo, batch, época, semilla y hash del dataset. El repositorio conserva también el estado completo de reanudación (optimizador Adam, RNG por rango, contrato científico y hashes) en `latest-resume/`, lo que permite continuar el entrenamiento con la misma topología de cuatro learners.

## Capacidades

- Generación de texto y razonamiento matemático en modo no-thinking, forzado mediante `enable_thinking=False` en la plantilla de chat.
- Resolución de problemas matemáticos con respuestas finales verificables (el autor advierte que una respuesta final correcta no valida cada paso intermedio de la demostración).
- Ajuste fino adicional posible: el adaptador admite `is_trainable=True` con un optimizador reinicializado.
- Reproducibilidad de inferencia: cada checkpoint tiene commit inmutable y manifiesto SHA256.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni soporte multilingüe explícito.
- No se documenta un modo thinking activo; el entrenamiento y la inferencia recomendada son explícitamente no-thinking.

## Casos de uso

- Investigación en estabilidad de RL: el repositorio permite reproducir un experimento GRPO con tasa de aprendizaje, warmup y KL fijados, comparando checkpoints intermedios para estudiar divergencia o colapso del entrenamiento.
- Evaluación de ablaciones de LoRA: al publicar todos los adaptadores por actualización de optimizador, se puede medir el efecto de cada paso sobre la precisión matemática sin reentrenar.
- Reproducción de experimentos: el estado de reanudación en `latest-resume/` permite continuar el entrenamiento con la misma topología de cuatro learners y el mismo contrato científico.
- Fine-tuning sobre Qwen3-4B para dominios matemáticos: el adaptador sirve como punto de partida para ajustes posteriores con `is_trainable=True`, útil en entornos con recursos limitados.
- Docencia y formación en RLHF: el contrato científico, los manifiestos y los hashes hacen del repositorio un ejemplo didáctico de trazabilidad en entrenamiento con refuerzo.
- Inferencia en modo no-thinking: para aplicaciones que requieren respuestas directas sin cadena de razonamiento larga, el adaptador está entrenado explícitamente para ese régimen.
- Auditoría de adaptadores PEFT: la estructura de checkpoints inmutables y la verificación de hashes permiten integrar el adaptador en pipelines de validación de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no se realiza ninguna evaluación ni reclamación de superioridad.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa poco espacio adicional, pero requiere cargar el modelo base Qwen3-4B-Instruct-2507 en bfloat16, lo que supone aproximadamente 8 GB de VRAM solo para los pesos.
- VRAM estimada para inferencia: en torno a 10-12 GB en bfloat16 con overhead de activaciones y caché KV para contextos moderados; con cuantización de 4 bits del modelo base podría reducirse a 3-4 GB, aunque no se documenta soporte oficial de cuantización para este adaptador.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 o superiores; en GPUs de 16 GB requeriría cuantización del modelo base.
- Opciones de despliegue: transformers con peft (documentado en la model card), y potencialmente vLLM o TGI si se fusiona el adaptador con el modelo base; llama.cpp/Ollama requerirían conversión a GGUF del modelo fusionado, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STRIDE Qwen3-4B Stabilized 2048 | 4B (base) + LoRA r16 | 8.192 tokens (entrenamiento) | Adaptador PEFT/GRPO | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Modelo base completo | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de ajuste matemático sobre Qwen3-4B | 4B | variable | LoRA/GRPO | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas, por lo que la comparación se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- No hay evaluación publicada: el autor no reclama superioridad ni verifica que las respuestas finales correctas impliquen demostraciones correctas.
- El adaptador está entrenado exclusivamente en modo no-thinking; usarlo con la plantilla por defecto de Qwen3 (que activa thinking) puede degradar el comportamiento.
- El modelo base debe fijarse al commit `cdbee75f17c01a7cc42f958dc650907174af0554`; usar otra revisión puede invalidar la reproducibilidad.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial.
- Los idiomas soportados no están documentados; el entrenamiento se centró en problemas matemáticos, probablemente en inglés.
- El repositorio de 29 GB incluye todos los checkpoints y estados de reanudación, lo que puede complicar su descarga y almacenamiento.
- El código de entrenamiento no se publica, solo los artefactos; la reproducción exacta requiere el entorno, los datos y la topología originales.
- Riesgo de alucinación y sesgos: no documentados, pero inherentes al modelo base y al ajuste con RL sobre un dataset matemático limitado.
- El estimador KL k3 sin corrección por ratio de importancia no garantiza un gradiente exacto de la KL inversa, según admite el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandeep123/stride-qwen3-4b-stabilized-2048-single_step-20260916
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de reanudación: https://huggingface.co/sandeep123/stride-qwen3-4b-stabilized-2048-single_step-20260916/tree/main/latest-resume
- Índice de checkpoints: https://huggingface.co/sandeep123/stride-qwen3-4b-stabilized-2048-single_step-20260916/blob/main/checkpoint_index.json
