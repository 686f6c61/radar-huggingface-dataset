# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.5334.5334

## Resumen

alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.5334.5334 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en actuar como agente dentro del entorno ALFWorld, un benchmark de tareas de manipulación de objetos en mundos textuales (TextWorld) donde el agente debe interpretar instrucciones en lenguaje natural, navegar entre habitaciones y ejecutar acciones sobre objetos. No es un modelo de propósito general: es un artefacto de investigación orientado a evaluar metodologías de entrenamiento de agentes.

La metodología subyacente es "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina filas de experiencia experta (gold walkthroughs de ALFWorld) con filas de autorreflexión generadas por el propio modelo. El ajuste se realizó con LlamaFactory en modo supervisado, con precisión bf16 y checkpointing de gradientes, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2. El entrenamiento cubrió 2 épocas sobre 42.666 filas (21.335 expertas y 21.331 de reflexión) y finalizó el schedule completo de 5.334 actualizaciones.

El resultado declarado es una tasa de éxito del 83,6 % en 128 episodios del split valid_seen de ALFWorld. Es relevante ahora porque ejemplifica una línea de trabajo activa: el uso de experiencia auto-generada (self-reflection) para mejorar agentes de tamaño pequeño (3B parámetros) sin depender de modelos mayores ni de RL con recompensa explícita. Su utilidad práctica es acotada al dominio ALFWorld y a la investigación sobre entrenamiento de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, basado en meta-llama/Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 (3,61 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; el modelo base soporta hasta 128K según su model card original, no confirmado para este fine-tune) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible (no se declara lista de idiomas; hereda los del modelo base, mayoritariamente inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB, sin estado del optimizador) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3,61 mil millones de parámetros, derivado por ajuste fino completo de Llama-3.2-3B-Instruct. No se introducen cambios arquitectónicos: se conservan la atención causal estándar, el tokenizador y la configuración del modelo base. El entrenamiento se realizó con LlamaFactory en modo supervisado (SFT) con todos los parámetros actualizables, precisión bf16, checkpointing de gradientes, optimizador paged AdamW de 8 bits, learning rate de 1e-05 con schedule coseno y 3 % de warmup, semilla 0 y batch de 16 filas por actualización (4 por GPU). La pérdida se calcula sobre todos los turnos del asistente en cada fila, de modo que en las filas multiturno cada respuesta es un objetivo de entrenamiento.

Los datos provienen del dataset osunlp/early-experience (carpeta alfworld/): 21.335 filas expertas extraídas de los gold walkthroughs de los juegos de entrenamiento de ALFWorld y 21.331 filas de reflexión generadas por el propio modelo, mezcladas en el mismo corpus. El schedule completo consta de 5.334 actualizaciones, equivalentes a 2,00 épocas sobre 42.666 filas, con longitud máxima de 4.096 tokens. El checkpoint publicado corresponde a la actualización final. No se empleó RLHF ni DPO; la innovación metodológica es el uso de experiencia temprana (early experience) combinando demostraciones expertas con autorreflexión del agente, según el artículo de Zhang et al. (arXiv 2510.08558).

## Capacidades

- Generación de texto y razonamiento paso a paso en el dominio de tareas de ALFWorld (interpretación de instrucciones, planificación de secuencias de acciones).
- Ejecución de acciones de agente en formato textual: navegación entre ubicaciones, búsqueda, recogida, colocación y transformación de objetos (por ejemplo, calentar o limpiar).
- Razonamiento multietapa dentro de un episodio de hasta 50 pasos, con memoria del estado del entorno a través del contexto de conversación.
- Autorreflexión: el modelo fue entrenado con filas de reflexión propias, por lo que puede generar análisis de sus propios fallos y trayectorias alternativas en el formato del dataset.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct: generación de texto general, respuesta a instrucciones y cierto soporte de código, aunque el fine-tune puede haber degradado estas habilidades fuera del dominio de entrenamiento.
- Soporte de tool calling / function calling: no disponible de forma explícita; el modelo base lo soporta parcialmente, pero este fine-tune no lo declara ni lo preserva necesariamente.
- Capacidades multilingües: no disponibles declaradas; el entrenamiento es en inglés (ALFWorld es un benchmark en inglés).

## Casos de uso

- Investigación en entrenamiento de agentes: reproducir o comparar la metodología de early experience (experto + autorreflexión) frente a SFT solo con datos expertos, usando este checkpoint como referencia con tasa de éxito del 83,6 % en valid_seen.
- Evaluación de agentes en ALFWorld: desplegar el modelo como política de agente en el entorno TextWorld para medir generalization sobre el split valid_seen con los mismos hiperparámetros de evaluación (temperatura 0,4, top-p 1,0, máximo 50 pasos).
- Ablaciones sobre datos de reflexión: comparar este modelo (mezcla 50/50 aproximada de filas expertas y de reflexión) con variantes entrenadas solo con expertos para aislar la contribución de la autorreflexión.
- Generación de trayectorias sintéticas: usar el modelo para producir rollouts y análisis de fallos que alimenten posteriores ciclos de entrenamiento o datasets de preferencias en dominios de manipulación textual.
- Prototipado de asistentes de planificación en dominios cerrados: adaptar el formato de observación/acción a otros entornos textuales con estado discreto (por ejemplo, simuladores de tareas domésticas o de logística) para validar pipelines de agentes antes de escalar a modelos mayores.
- Estudio de eficiencia en agentes pequeños: analizar si un modelo de 3,61 B parámetros, desplegable en una sola GPU, alcanza tasas de éxito competitivas en tareas de agente, como alternativa a modelos de 7B o superiores.

## Benchmarks y rendimiento

| Benchmark | Split | Metrica | Resultado |
|---|---|---|---|
| ALFWorld | valid_seen (128 episodios) | Tasa de éxito | 83,6 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint. Tampoco se ofrecen comparaciones numéricas con otros modelos en la model card. El autor advierte que, al no existir un conjunto de validación separado, los checkpoints se compararon sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos de 4K tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2,5 GB (requiere cuantizar manualmente, ya que no se publican GGUF).
- GPU recomendadas: A100 40GB u 80GB para evaluación a gran escala; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia en bf16 con contexto completo.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB si se cuantiza a 8 bits.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp u Ollama requieren convertir los safetensors a GGUF, paso no proporcionado por el autor. Para evaluación de agentes, el flujo natural es un script Python con transformers y el entorno ALFWorld.
- Latencia y throughput: no disponibles. Como referencia orientativa del modelo base de 3B en una RTX 4090, cabría esperar decenas de tokens por segundo, pero no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld valid_seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_SR) | 3,61 B | 4.096 (entrenamiento) | 83,6 % (128 episodios) | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,21 B | 128K (según model card) | No disponible | llama3.2 | Hugging Face |
| Alternativas de agente ALFWorld de 7B (por ejemplo, fine-tunes sobre Qwen2.5-7B o Llama-3-8B) | 7-8 B | Variable | No disponible en la información proporcionada | Variable | Variable |

No se dispone de datos numéricos de benchmarks para los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento se limita al resultado declarado de este checkpoint. La comparación con el modelo base es especialmente relevante porque cuantifica la ganancia del fine-tune específico para ALFWorld, pero el autor no publica la tasa de éxito del base sin ajustar.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está especializado en ALFWorld y su formato de observación/acción; su rendimiento fuera de ese entorno no está caracterizado y probablemente sea inferior al del modelo base.
- Riesgo de sobreajuste al formato: al entrenarse con 2 épocas sobre 42.666 filas y evaluarse sobre el mismo conjunto usado para seleccionar checkpoint, la cifra de 83,6 % es optimista según admite el propio autor.
- Sin conjunto de validación independiente: no es posible estimar de forma fiable la generalización a juegos no vistos del mismo benchmark.
- Sesgos: no documentados; al heredar Llama-3.2-3B-Instruct, arrastra los sesgos del modelo base y de los datos de ALFWorld, que son sintéticos y en inglés.
- Alucinación: el modelo puede generar acciones no válidas o inventar objetos y ubicaciones; el entorno ALFWorld penaliza estas acciones, pero en despliegues fuera del entorno el riesgo es mayor.
- Idiomas: el entrenamiento es exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Licencia: Llama 3.2 Community License, que impone restricciones de uso comercial (cláusula de 700 millones de usuarios mensuales para licencia automática), obligaciones de atribución ("Built with Llama") y restricciones de uso aceptable. Revisar los términos antes de cualquier uso en producción.
- Estado del optimizador no incluido: el repo contiene solo los pesos, lo que impide reanudar el entrenamiento desde este checkpoint.
- Reproducibilidad: el nombre del checkpoint indica una re-ejecución de la receta en un setup de 4 GPU, separada de una ejecución previa en una sola GPU; los resultados pueden no ser idénticos entre ejecuciones.
- Madurez: 29 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin soporte ni mantenimiento declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.5334.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Artículo de referencia (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Framework de entrenamiento (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
- Framework de evaluación de agentes mencionado (verl-agent): https://github.com/langfengQ/verl-agent
