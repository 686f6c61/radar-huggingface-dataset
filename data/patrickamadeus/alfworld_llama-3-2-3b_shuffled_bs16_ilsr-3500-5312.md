# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3500.5312

## Resumen

El modelo `alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3500.5312` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Por el nombre se deduce que se trata de un entrenamiento sobre el entorno ALFWorld (tareas de agente embodied con instrucciones en lenguaje natural), con una configuración de batch size 16, datos barajados ("Shuffled") y alguna variante de aprendizaje por refuerzo o supervisado ("ILSR"). No se trata de un modelo nuevo, sino de un checkpoint derivado del Llama 3.2 de 3B parámetros.

El checkpoint corresponde al paso 3.500 de un schedule total de 5.312 pasos. El autor indica explícitamente que solo se publican los pesos, sin el estado del optimizador. Esto implica que el modelo no puede reanudar el entrenamiento desde ese punto sin reconstruir el estado del optimizador, pero sí puede usarse para inferencia o como punto de partida de un nuevo ajuste.

La relevancia de esta ficha es limitada: se trata de un experimento de investigación con cero descargas y cero likes en el momento de la consulta, sin model card detallada, sin benchmarks publicados y sin especificaciones de entrenamiento más allá del nombre del checkpoint. Resulta útil únicamente como referencia para quienes sigan la línea de investigación de agentes sobre ALFWorld o quieran reproducir el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), según el modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero este checkpoint no lo declara) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (heredados del modelo base, no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `meta-llama/Llama-3.2-3B-Instruct`: un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El checkpoint publicado no modifica la arquitectura, solo los pesos.

El entrenamiento se realizó sobre el entorno ALFWorld, según se desprende del nombre del repositorio. La nomenclatura "Shuffled" sugiere que los episodios o trayectorias de entrenamiento se barajaron antes de alimentar el modelo, y "bs16" indica un batch size de 16. El sufijo "ILSR" no se explica en la model card; podría corresponder a alguna variante de aprendizaje por imitación con refuerzo (Imitation Learning with Self-Refinement, o similar), pero no hay información que lo confirme. El checkpoint corresponde al paso 3.500 de un total de 5.312, lo que equivale aproximadamente al 66 % del schedule de entrenamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones multi-turno, al estar ajustado sobre un modelo Instruct.
- Ejecución de tareas de agente en entornos tipo ALFWorld (manipulación de objetos, navegación, cumplimiento de objetivos en lenguaje natural), presumiblemente la capacidad principal que se buscaba con el ajuste.
- Soporte de tool calling y function calling: no declarado explícitamente para este checkpoint; el modelo base lo soporta parcialmente, pero no hay confirmación.
- Capacidades multilingües: no declaradas; el modelo base soporta varios idiomas, pero este ajuste no las especifica.
- Modo "thinking" o etiquetas think: no disponible.
- Visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes embodied: el modelo puede evaluarse en el entorno ALFWorld para medir la tasa de éxito en tareas de manipulación de objetos e instrucciones compuestas, comparando con el checkpoint base sin ajustar.
- Reproducción de experimentos de ajuste fino: al publicarse los pesos del paso 3.500, sirve como referencia para comparar curvas de aprendizaje en entrenamientos con batch size 16 y datos barajados.
- Punto de partida para ajuste adicional: al no incluir estado del optimizador, puede usarse como inicialización para un nuevo entrenamiento con una configuración distinta.
- Generación de trayectorias sintéticas para ALFWorld: el modelo puede generar pasos de acción intermedios que luego se filtren y se usen como datos de entrenamiento para otros agentes.
- Evaluación de robustez ante barajado de datos: al haberse entrenado con datos "Shuffled", permite estudiar si el orden de los episodios afecta a la generalización en tareas de agente.
- Docencia y experimentación con Llama 3.2 3B: al ser un checkpoint pequeño (3,6B parámetros, 7,2 GB en safetensors), cabe en GPUs de consumo para pruebas de agentes sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB para contexto moderado.
- VRAM estimada en cuantización 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2,5 GB (aunque no se publican versiones cuantizadas oficiales).
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4 para fp16; A100 o H100 si se necesita batch grande o contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, siempre que se use fp16 o cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no publicada), Ollama (requiere conversión), Transformers con `accelerate`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3500.5312 | 3,6B | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint de ajuste sobre ALFWorld, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamaño similar, licencia más permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa de tamaño similar, con benchmarks publicados |

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Sin model card detallada: no se documentan datos de entrenamiento, hiperparámetros, ni metodología de evaluación.
- Sin benchmarks publicados: no se puede afirmar que supere al modelo base en ninguna tarea.
- El checkpoint está incompleto respecto al schedule (paso 3.500 de 5.312), por lo que puede no representar el mejor punto de entrenamiento.
- No se incluye el estado del optimizador: no es reanudable tal cual.
- Riesgo de alucinación y sesgos heredados del modelo base Llama 3.2 3B Instruct, no evaluados en este ajuste.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; conviene revisarla antes de cualquier despliegue en producción.
- No se declaran idiomas soportados ni capacidades de tool calling específicas para este checkpoint.
- Al estar ajustado sobre ALFWorld, puede degradar el rendimiento en tareas generales de conversación respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3500.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (entorno de referencia): https://alfworld.github.io/
