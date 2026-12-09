# UniverseHQ/sabitou-possi-1-BF16

## Resumen

Sabitou-Possi-1 es un ajuste fino (fine-tuning) del modelo base Qwen3.5-4B, desarrollado por UniverseHQ, orientado a tareas de clasificación y toma de decisiones estructuradas. Se trata de la primera iteración publicada de una línea de trabajo centrada en lo que el autor denomina "decision-making systems", es decir, modelos compactos capaces de distinguir entre acciones alternativas e interpretar evidencia dentro de un flujo de trabajo. El modelo se distribuye en formato BF16 (safetensors) con un total de 4.659.865.088 parámetros, lo que confirma que se trata de un transformer denso de aproximadamente 4.660 millones de parámetros.

El ajuste se realizó mediante LoRA usando el framework Unsloth sobre el modelo base Qwen3.5-4B. La model card es fundamentalmente una declaración de intenciones y filosofía de producto (con el lema "Task = Model x Context x Compute"), y aporta muy pocos detalles técnicos sobre la composición del dataset de entrenamiento, la longitud de contexto efectiva o los idiomas soportados. El único dato de evaluación reportado es una precisión del 71,5 % sobre un conjunto de validación (holdout) de clasificación, junto con métricas de pérdida y calibración.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo pequeño (4,6B) especializado en clasificación de decisiones, distribuido en abierto y con un coste de inferencia bajo. No obstante, la ausencia de licencia declarada, de idiomas especificados y de benchmarks estándar (MMLU, HumanEval, GSM8K) obliga a tratar cualquier uso en producción con cautela y a validar el modelo contra los datos propios del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B) |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo publicado en BF16; no se documentan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card remite a la licencia del modelo base y de los datos de entrenamiento) |
| Formato de pesos | safetensors (BF16) |
| Tamano del repo | 9,4 GB |
| Tag de arquitectura | qwen3_5 |
| Fine-tuning | LoRA con Unsloth |
| Region declarada | us |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 4,66 mil millones de parámetros construido sobre Qwen3.5-4B. No se trata de una arquitectura MoE ni híbrida: el número de parámetros totales coincide con los activos en cada paso de inferencia. El ajuste se realizó mediante Low-Rank Adaptation (LoRA) empleando Unsloth, una técnica que congela los pesos originales e introduce matrices de bajo rango entrenables, lo que reduce drásticamente los requisitos de memoria durante el entrenamiento. La model card menciona además el uso de "Unsloth decision model" y de la API "unsloth lava/clef", sin aportar detalles adicionales sobre la configuración del adaptador (rango, alpha, capas objetivo).

No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card indica únicamente que el modelo fue evaluado sobre un conjunto holdout con métricas de exactitud de clasificación, pérdida y calibración, alcanzando un 71,5 % de exactitud. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido. La información sobre el preprocesamiento de datos y la metodología de evaluación es insuficiente para reproducir el entrenamiento.

## Capacidades

- Clasificación de decisiones: el modelo está ajustado para distinguir entre acciones alternativas e interpretar evidencia, según la descripción del autor.
- Generación de texto: hereda las capacidades del modelo base Qwen3.5-4B, aunque no se documentan explícitamente en la model card.
- Calibración de confianza: la evaluación reportada incluye métricas de calibración, lo que sugiere que el modelo produce puntuaciones de confianza alineadas con su exactitud observada.
- Razonamiento multi-paso: la model card menciona el objetivo de operar en flujos de trabajo multi-paso, pero no confirma que el modelo lo haga de forma fiable.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se especifican idiomas.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar categorías y prioridades a incidencias entrantes, aprovechando su ajuste específico en clasificación de decisiones y su precisión reportada del 71,5 % sobre holdout. Adecuado por su tamaño compacto y bajo coste de inferencia.
- Enrutamiento de decisiones en pipelines de automatización: dado un conjunto de opciones discretas (aprobar, rechazar, escalar), el modelo puede seleccionar la acción más probable con una puntuación de confianza asociada, útil para sistemas de triaje.
- Evaluación de evidencia en investigación: el modelo puede servir como base para estudiar cómo un LLM compacto interpreta evidencia y calibra su confianza, tal como propone el autor en la sección de uso previsto.
- Filtrado de contenido y moderación: clasificación binaria o multiclase de textos según políticas predefinidas, con la ventaja de que un modelo de 4,6B puede desplegarse en una sola GPU consumer.
- Prototipado de agentes con restricciones de cómputo: al ser un modelo pequeño, puede integrarse en entornos con VRAM limitada para experimentar con bucles de decisión antes de escalar a modelos mayores.
- Investigación sobre calibración: la métrica de calibración reportada lo hace adecuado para estudiar la relación entre confianza predicha y exactitud en tareas de clasificación.
- Fine-tuning adicional: al estar construido sobre Qwen3.5-4B y distribuirse en BF16, puede servir como punto de partida para nuevos ajustes LoRA en dominios específicos.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Exactitud (holdout) | 71,5 % | Conjunto de validación de clasificación del autor |
| Pérdida | No disponible (valor numérico no reportado) | Evaluación holdout |
| Calibración | Reportada cualitativamente, sin cifra | Evaluación holdout |
| MMLU | No disponible | No reportado |
| HumanEval | No disponible | No reportado |
| GSM8K | No disponible | No reportado |

No se han publicado resultados de benchmarks estándar en la información disponible. El único dato cuantitativo es la exactitud del 71,5 % sobre un holdout no descrito, sin comparación con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos (4,66B × 2 bytes), más overhead de activaciones y KV cache; se recomienda un mínimo de 12-16 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB para pesos; en 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: A100 40GB, H100, L40S para despliegues de producción en BF16; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en BF16 con contexto moderado.
- GPU consumer: sí cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) en BF16 con contexto limitado; en cuantización 4 bits cabe en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF, no publicada en el repo), Transformers con Unsloth.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sabitou-Possi-1 | ~4,66B | No disponible | No disponible | Hugging Face (UniverseHQ) | Ajuste LoRA de Qwen3.5-4B para clasificación de decisiones |
| Qwen3.5-4B (base) | ~4B | No disponible en esta ficha | Según licencia de Qwen | Hugging Face | Modelo base sin ajuste específico de decisión |
| Qwen2.5-3B / 7B | 3B / 7B | 32K (Qwen2.5) | Apache 2.0 (Qwen2.5) | Hugging Face, Ollama | Alternativas consolidadas de tamaño similar con benchmarks públicos |
| Llama 3.2 3B | 3B | 128K | Llama 3.2 Community License | Hugging Face, Ollama | Modelo compacto con licencia clara y amplio ecosistema |

La comparación directa con Qwen3.5-4B es la más pertinente, ya que Sabitou-Possi-1 es un ajuste LoRA del mismo. Sin embargo, no se dispone de datos de benchmarks del modelo base en esta ficha ni de métricas comparables de los alternativos en la misma tarea de clasificación, por lo que la comparativa de rendimiento no puede establecerse con rigor.

## Limitaciones y advertencias

- Licencia no declarada: la model card remite a la licencia del modelo base y de los datos de entrenamiento, pero no especifica cuál es. El uso comercial queda en un limbo legal hasta que el autor lo aclare.
- Idiomas no especificados: no se documenta qué idiomas soporta el modelo; no debe asumirse multilingüismo.
- Contexto no documentado: se desconoce la longitud máxima de contexto efectiva, lo que impide planificar aplicaciones con ventanas largas.
- Riesgo de alucinación: al ser un modelo de 4,6B ajustado con LoRA, conserva los sesgos y limitaciones del modelo base; la model card no reporta evaluaciones de fidelidad factual.
- Evaluación limitada: el único dato es un 71,5 % de exactitud sobre un holdout no descrito, sin intervalos de confianza ni comparación con baselines. No hay benchmarks estándar.
- Sin datos de sesgo: no se documentan evaluaciones de sesgo demográfico, toxicidad ni robustez adversarial.
- Dataset de entrenamiento no descrito: se desconoce la composición, el tamaño y la procedencia de los datos, lo que impide evaluar riesgos de contaminación o sobreajuste.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso en la comunidad ni de validación independiente.
- Fecha de creación futura (2026-12-08): el repositorio presenta una fecha inconsistente con el momento actual, lo que puede indicar un error de metadatos o una publicación programada; conviene verificar la integridad del artefacto antes de usarlo.
- Conversión a GGUF no publicada: para usar en llama.cpp u Ollama habría que convertir los pesos manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/UniverseHQ/sabitou-possi-1-BF16
- Modelo base referenciado: Qwen3.5-4B (no se proporciona URL directa en la información disponible)
- Framework de ajuste: Unsloth (no se proporciona URL directa en la información disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
