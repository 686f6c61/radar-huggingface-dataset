# richmondsin/Qwen3.5-4B-DAgger

## Resumen

Qwen3.5-4B-DAgger es un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen3.5-4B mediante la fusión de un adaptador LoRA entrenado con el algoritmo DAgger (Dataset Aggregation) en el marco del trabajo "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884). Lo publica el usuario richmondsin, coautor del paper junto a Peilin Feng, Wenbin Wang y Soujanya Poria (Declare Lab). El modelo conserva la arquitectura, tokenizador y plantilla de chat del modelo base; solo se han modificado 200 módulos LoRA.

El interés del modelo es metodológico: ilustra una variante de aprendizaje por imitación con corrección on-policy (DAgger) combinada con una penalización KL hacia el modelo base, orientada a corregir el sesgo de "agente perezoso" que responde en contra de sus propias creencias. Sirve como referencia reproducible para investigadores que estudian agentes conversacionales con historial propio y aprendizaje por refuerzo verificable.

El modelo tiene 4.659.865.088 parámetros totales (4,66 mil millones), un repositorio de 9,3 GB en safetensors y está pensado para ejecutarse con transformers. No se han publicado datos de licencia, idiomas ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-4B; no se detalla la variante interna |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; el repo no publica GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 9,3 GB); compatible con transformers |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | LoRA fusionado (r 16, lora_alpha 32, escala 2,0), 200 modulos modificados |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es el Qwen3.5-4B completo con un adaptador LoRA fusionado en los pesos. La fusión aplica la regla estándar W <- W + (lora_alpha / r) * B @ A, con r 16 y lora_alpha 32 (escala 2,0), calculada en fp32 y almacenada en bf16. Se modificaron 200 módulos; el resto de tensores (538) son idénticos byte a byte al modelo base, y el total de bytes de tensores coincide con el base (9.319.737.856). Los ficheros no ponderados (config, tokenizador, plantilla de chat, configuración del procesador y de generación) son los del modelo base sin cambios.

El entrenamiento siguió el esquema DAgger descrito en la model card: el modelo juega sus propias partidas generando historiales on-policy; en cada turno se conservan su propia línea de pensamiento y de creencia, pero la acción se sustituye por la mejor acción del profesor (teacher). La pérdida supervisada se calcula solo sobre los tokens de la acción del profesor, sin señal de recompensa, y se añade un término KL hacia el modelo base (KL(base || model)) a lo largo de todo el turno propio, con peso 1,0. El presupuesto de muestras es el mismo que el del run de RL verificable con GRPO (phase_set 240, set_keep 160). El run se identifica como imitation_c1_kl_qwen35_4b (W&B t0p7m3yn). El adaptador tiene sha256 b3a5a47830d934234ef13e635f35d696b1cef62b42f2eec06fc24627644a91fa. No se detallan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): acepta entradas visuales junto con instrucciones textuales.
- Razonamiento con líneas explícitas de pensamiento y de creencia (thought y belief) durante el turno, tal como se usa en el entrenamiento DAgger.
- Comportamiento de agente con historial propio: el modelo mantiene su propio contexto de partida y actúa sobre él.
- Capacidad de imitar la política de un profesor en tareas de decisión por turnos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio adicionales: no disponibles; solo consta la entrada image-text.

## Casos de uso

- Investigación en aprendizaje por imitación: reproducir el experimento DAgger con corrección on-policy y término KL para comparar con variantes de RL verificable (GRPO) sobre el mismo presupuesto de muestras.
- Estudio del sesgo de "agente perezoso": analizar si el modelo actúa conforme a sus propias creencias declaradas en lugar de contradecirlas, usando las líneas de pensamiento y creencia que genera.
- Evaluación de agentes conversacionales con historial propio: desplegar el modelo en entornos de juego por turnos donde el estado lo construye el propio agente y medir la coherencia acción-creencia.
- Baseline para experimentos de fusión LoRA: servir como referencia de cómo una fusión en bf16 con 200 módulos afecta al comportamiento frente al adaptador en tiempo de ejecución.
- Prototipado de asistentes multimodales de 4B parámetros: usar la variante image-text-to-text para tareas de descripción de imágenes y diálogo sobre contenido visual en entornos con recursos limitados.
- Docencia y divulgación: ejemplo didáctico de DAgger con KL y de verificación de fusiones (MERGE-REPORT.json) en cursos de aprendizaje por refuerzo e imitación.
- Reproducibilidad de papers: punto de partida para reentrenar el adaptador con el mismo run y comparar métricas de fidelidad a la creencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB; en 4 bits, alrededor de 3 GB (estimaciones a partir del tamaño de pesos, sin cuantizaciones publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con lotes grandes y contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 con holgura.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según el tag endpoints_compatible; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-DAgger | 4,66 mil millones | no disponible | no disponible | Hugging Face (0 descargas) | LoRA DAgger fusionado sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B | 4,66 mil millones (aprox.) | no disponible | no disponible en esta ficha | Hugging Face (modelo base) | Base sin ajuste; referencia directa |
| Alternativas de 4B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparación cuantitativa con otros modelos de la misma categoría no está disponible; el único contraste fiable es con el propio modelo base, del que este difiere solo en los 200 módulos LoRA fusionados.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base Qwen3.5-4B antes de desplegarlo en producción.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación inherente a un modelo de 4B ajustado por imitación; el entrenamiento no usa recompensa, solo supervisión sobre la acción del profesor.
- El ajuste está orientado a tareas de decisión por turnos con historial propio; su rendimiento fuera de ese dominio (chat general, código, matemáticas) no está caracterizado.
- La fusión en bf16 puede producir diferencias numéricas ligeras respecto a base + adaptador en tiempo de ejecución, según advierte el autor.
- Contexto máximo no disponible; no se debe asumir la ventana del modelo base sin verificar la configuración.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni reportes de terceros.
- No se han publicado benchmarks; cualquier afirmación de rendimiento sería especulativa.
- El modelo depende de la plantilla de chat y del procesador del base, sin cambios; modificarlos puede degradar el comportamiento aprendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-DAgger
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Página del proyecto: https://declare-lab.github.io/RLVB/
- Run de W&B: t0p7m3yn (identificador citado en la model card)
