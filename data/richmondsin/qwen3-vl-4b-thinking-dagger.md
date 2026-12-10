# richmondsin/Qwen3-VL-4B-Thinking-DAgger

## Resumen

Qwen3-VL-4B-Thinking-DAgger es un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen3-VL-4B-Thinking mediante la fusión de un adaptador LoRA entrenado con el algoritmo DAgger (Dataset Aggregation) sobre historiales on-policy. Lo publica el usuario richmondsin como parte del trabajo de investigación "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884), del grupo DECLARE Lab. El modelo conserva intacta la arquitectura del modelo base y solo modifica los pesos de 252 módulos LoRA fusionados.

El interés del modelo es metodológico más que de producto: ilustra cómo el aprendizaje por imitación con corrección del profesor (DAgger) aplicado sobre las propias trayectorias del agente puede alinear la acción con la creencia interna del modelo en tareas de razonamiento multi-paso. El modelo base es un transformer multimodal de 4.437.815.808 parámetros (aproximadamente 4,4 mil millones) con capacidad de visión y modo de razonamiento (thinking), orientado a conversación image-text-to-text.

Al tratarse de un checkpoint de investigación con cero descargas y sin model card extendida más allá de la información de fusión, la ficha debe leerse como referencia técnica del experimento, no como un modelo listo para producción. No se dispone de datos publicados de benchmarks, licencia explícita ni idiomas soportados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), derivado de Qwen/Qwen3-VL-4B-Thinking |
| Parámetros totales | 4.437.815.808 (dato real de safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16; el ecosistema transformers permite cuantización posterior, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es el checkpoint base Qwen3-VL-4B-Thinking con un adaptador LoRA fusionado. El adaptador tiene rango r=16 y lora_alpha=32, con escala 2,0; la fusión se aplica como W ← W + (lora_alpha/r)·B·A, calculada en fp32 y almacenada en bf16. Se fusionaron 252 módulos; el resto de tensores son byte-idénticos al base (461 tensores verificados), y los ficheros no de pesos (config, tokenizer, chat template, processor configs, generation config) son los del modelo base sin cambios. El total de bytes de tensores coincide con el base (8.875.631.616 bytes).

El entrenamiento sigue el paradigma DAgger: el modelo juega sus propias partidas generando historiales on-policy; en cada turno se conservan su línea de pensamiento y de creencia, pero la acción se sustituye por la mejor acción del profesor. La pérdida supervisada se calcula solo sobre los tokens de acción del profesor, sin recompensa. El presupuesto de muestras es el mismo que el del run RLVB (GRPO) agrupado: phase_set 1200, set_keep 800. El run se identifica como imitation_c1_qwen3vl_4b_thinking (W&B dszkfgb8). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del corpus multimodal más allá de lo anterior.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo thinking, heredado del modelo base Qwen3-VL-4B-Thinking.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Conversación multi-turno con historial de pensamiento y creencia explícitos.
- Acción guiada por creencia interna: el entrenamiento DAgger busca que la acción sea coherente con la creencia del agente, no solo con la respuesta superficial.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (se hereda lo que ofrezca el base, no documentado aquí).
- Soporte de agentes y razonamiento multi-paso: sí, es el eje del entrenamiento (historiales on-policy de partidas).
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo thinking (etiquetas think) y visión, heredados del base.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir el experimento DAgger sobre Qwen3-VL-4B-Thinking para comparar con el run RLVB (GRPO) con el mismo presupuesto de muestras.
- Estudio de coherencia creencia-acción: analizar si el modelo actúa según su línea de creencia en tareas de razonamiento multi-paso, usando los historiales on-policy generados.
- Evaluación de agentes multimodales: emplear el checkpoint como referencia de un agente que ha sido corregido por un profesor en cada turno, frente al base sin corregir.
- Análisis de fusión de LoRA: verificar la fidelidad de la fusión (252 módulos, 461 tensores byte-idénticos) para estudiar el impacto del redondeo bf16 frente a base + adaptador en tiempo de ejecución.
- Prototipado de pipelines image-text-to-text con transformers: cargar el modelo con la librería transformers y la configuración del base para pruebas de conversación multimodal.
- Reproducibilidad de papers: servir como artefacto del artículo arXiv:2611.32884 para replicar tablas y comparativas del proyecto RLVB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8,9 GB solo para pesos (8.875.631.616 bytes), más overhead de activaciones y caché KV; el repo ocupa 8,9 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4,5 GB de pesos; en 4 bits, aproximadamente 2,3 GB (estimación a partir del número de parámetros; el autor no publica cuantizaciones).
- GPU recomendadas: A100 o H100 para bf16 sin cuantizar con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para bf16 en contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas de 16-24 GB en bf16 con contexto moderado, y en 8-12 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no están documentados por el autor para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Thinking-DAgger | 4.437.815.808 | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-VL-4B-Thinking (base) | ~4,4 mil millones | no disponible | no disponible en esta ficha | la del base (no verificada aquí) | Hugging Face (oficial) |
| Run RLVB (GRPO) del mismo paper | mismo base | no disponible | no disponible | no disponible | referenciado en el paper, no enlazado |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada; la comparativa se limita a la relación con el base y con el run RLVB del mismo trabajo.

## Limitaciones y advertencias

- Checkpoint de investigación con 0 descargas y 0 likes: no hay validación comunitaria ni uso en producción documentado.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que remitirse a la licencia del modelo base Qwen3-VL-4B-Thinking.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe más allá de la del base.
- La fusión en bf16 puede producir diferencias numéricas ligeras frente a base + adaptador en tiempo de ejecución, tal como advierte el autor.
- Riesgo de alucinación: inherente a los modelos generativos multimodales; no hay evaluación publicada que lo cuantifique en este checkpoint.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto: la longitud de contexto no se indica en la model card; debe consultarse la del base.
- El entrenamiento supervisa solo tokens de acción del profesor sin recompensa: el comportamiento puede estar sesgado hacia las trayectorias del profesor y no generalizar fuera de la distribución de partidas del experimento.
- No se publican cuantizaciones GGUF ni recetas de despliegue en vLLM/TGI/Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/richmondsin/Qwen3-VL-4B-Thinking-DAgger
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Página del proyecto RLVB: https://declare-lab.github.io/RLVB/
