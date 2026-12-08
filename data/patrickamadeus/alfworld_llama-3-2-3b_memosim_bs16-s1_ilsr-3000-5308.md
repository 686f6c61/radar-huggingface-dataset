# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.3000.5308

## Resumen

`alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.3000.5308` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas domésticas de tipo text adventure del benchmark ALFWorld (TextWorld), un entorno en el que un agente debe navegar por habitaciones, manipular objetos y completar instrucciones en lenguaje natural mediante comandos de texto. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a evaluar metodologías de entrenamiento de agentes.

El nombre del repositorio codifica la receta de entrenamiento: benchmark `alfworld`, modelo base `Llama-3.2-3B`, método `MemoSim`, batch efectivo de 16 filas por paso (`bs16-s1`) y una etapa de entrenamiento `ILSR` que alcanzó el paso 3.000 de un total de 5.308. La etapa combina 21.335 filas expertas liberadas del dataset `osunlp/early-experience` con 21.126 filas de reflexión generadas por un modelo Qwen3.8-27B-FP8, lo que da un total de 42.461 filas (1,13 épocas sobre ese conjunto). Los pesos publicados son una instantánea intermedia, no el resultado de un entrenamiento finalizado.

La relevancia de esta ficha es doble: por un lado, documenta un punto de referencia concreto (82,0 % de éxito en 128 episodios del split seen de ALFWorld) para investigaciones sobre agentes basados en modelos pequeños; por otro, ilustra una práctica creciente de publicar checkpoints intermedios con metadatos de entrenamiento muy detallados, lo que facilita la reproducibilidad aunque exige al lector interpretar correctamente el nombre del repositorio y el estado del schedule.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo del modelo instruct |
| Parametros totales | 3.606.752.256 (3,6 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); la ventana nativa de Llama 3.2 3B Instruct es 128K, pero no se garantiza su comportamiento tras este ajuste |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16, es cuantizable a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponible (el modelo base soporta principalmente inglés; el ajuste se realiza sobre instrucciones en inglés de ALFWorld) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3,6 mil millones de parámetros, heredado íntegramente de `meta-llama/Llama-3.2-3B-Instruct`. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory mediante SFT, con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso, donde un paso equivale a una actualización del optimizador.

La etapa documentada, etiquetada `ILSR`, mezcla y baraja dos fuentes: 21.335 filas expertas del dataset `osunlp/early-experience` (archivo `alfworld/expert_sft.jsonl`) y 21.126 filas de reflexión generadas por un modelo Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y de sus resultados simulados con MemoSim (r2), filtradas posteriormente con el modelo base. En total, 42.461 filas que suponen 1,13 épocas. El checkpoint publicado corresponde al paso 3.000 de un schedule de 5.308 pasos, es decir, una instantánea a mitad de entrenamiento; el nombre indica que la etapa no está finalizada (los dos números del bloque `LABEL.step.steps` no coinciden). El método `MemoSim` y el acrónimo `ILSR` no se detallan en la información disponible más allá de lo que refleja el nombre del repositorio.

## Capacidades

- Generación de texto y seguimiento de instrucciones en inglés, heredadas del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos textuales: navegación entre habitaciones, búsqueda de objetos, apertura de contenedores, uso de electrodomésticos y transformación de objetos (por ejemplo, calentar o enfriar alimentos) mediante comandos de texto.
- Razonamiento multi-paso dentro de episodios de ALFWorld, con planificación implícita a lo largo de hasta 50 pasos por episodio.
- Aprendizaje por imitación de trayectorias expertas combinado con datos de reflexión, lo que en teoría favorece la recuperación tras acciones fallidas.
- Soporte de tool calling / function calling: no disponible de forma explícita; el ajuste se orienta a la interfaz de comandos de ALFWorld, no a APIs estructuradas.
- Capacidades multilingües: no disponible; el entrenamiento se realiza sobre datos en inglés.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso

- Investigación en agentes basados en modelos pequeños: sirve como checkpoint de referencia para comparar metodologías de SFT con datos de reflexión frente a entrenamiento solo con trayectorias expertas, usando el 82,0 % de éxito en ALFWorld seen como línea base.
- Evaluación de técnicas de aumento de datos sintéticos: las 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 permiten estudiar hasta qué punto los datos sintéticos filtrados mejoran la política de un modelo de 3B en tareas de manipulación doméstica.
- Reproducción de experimentos de entrenamiento: el nombre del repositorio documenta batch, pasos, épocas y composición del dataset, lo que facilita reanudar o replicar el schedule con LlamaFactory.
- Estudio de checkpoints intermedios: al ser una instantánea del paso 3.000 de 5.308, es útil para analizar la curva de aprendizaje y el efecto del sobreentrenamiento en tareas de agente.
- Prototipado de asistentes de instrucciones paso a paso en dominios cerrados: el modelo puede adaptarse a entornos con vocabulario de acciones acotado (por ejemplo, simuladores de hogar o de laboratorio) mediante un ajuste adicional.
- Docencia y divulgación: como ejemplo compacto (3,6B parámetros, 7,2 GB en bf16) de pipeline completo de SFT con datos expertos más reflexión, ejecutable en infraestructura modesta.

## Benchmarks y rendimiento

| Benchmark | Split | Episodios | Pasos máx. | Temperatura | Métrica | Resultado |
|---|---|---|---|---|---|---|
| ALFWorld | seen | 128 (semillas 1000+) | 50 | 0,4 | Tasa de éxito | 82,0 (paso 3.000 de 5.308) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint. Tampoco se ofrece comparación con el modelo base ni con otros ajustes en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; presupuesto práctico de 10-12 GB para contextos de 4.096 tokens.
- Cuantización a 8 bits: aproximadamente 4 GB de pesos, viable en GPUs consumer de 8 GB con contexto moderado.
- Cuantización a 4 bits (GGUF Q4_K_M): en torno a 2,2-2,5 GB, ejecutable en GPUs de 6-8 GB e incluso en CPU con llama.cpp.
- GPUs recomendadas: A100 40/80 GB o H100 para servir en bf16 con alto throughput y batches grandes; RTX 4090 (24 GB), RTX 3090 (24 GB), L4 (24 GB) y RTX 4070 Ti (12 GB) son suficientes para inferencia en bf16 o fp16 con contexto completo.
- Cabe en GPU consumer: sí, en cualquier GPU con 12 GB o más en bf16, y en GPUs de 8 GB con cuantización.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp y Ollama para cuantizaciones GGUF; transformers con `device_map="auto"` para prototipado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_MemoSim) | 3,6B | 4.096 en entrenamiento | Agente ALFWorld | llama3.2 | Hugging Face, 40 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128K nativo | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de mayor tamaño (por ejemplo, variantes de 7B-8B) | 7-8B | variable | Agente ALFWorld | variable | no disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos entre este checkpoint y alternativas de la misma categoría en la información proporcionada; la única cifra publicada es el 82,0 % de éxito en ALFWorld seen.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.000 de un schedule de 5.308; no es el modelo final de la etapa y su rendimiento puede no ser representativo del resultado tras completar el entrenamiento.
- Especialización estrecha: el ajuste está orientado a ALFWorld y su vocabulario de acciones; el rendimiento en tareas generales de conversación, código o matemáticas puede haberse degradado respecto al modelo base.
- Idiomas: no hay información sobre capacidades multilingües; se asume un comportamiento principalmente en inglés.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Llama 3.2 3B Instruct, hereda los sesgos del modelo base y de los datos de ALFWorld.
- Riesgo de alucinación: en entornos de agente, el modelo puede emitir comandos no válidos o inventar objetos y ubicaciones; la tasa de éxito del 82,0 % implica que aproximadamente uno de cada cinco episodios falla.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial (cláusula de 700 millones de usuarios mensuales) y obligaciones de atribución; conviene revisar los términos antes de un despliegue en producción.
- Reproducibilidad: la model card no detalla hiperparámetros del método MemoSim ni el proceso exacto de filtrado de las filas de reflexión, lo que limita la replicación completa.
- Uso en producción: no recomendado como asistente general; su valor es principalmente como artefacto de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.3000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio de LlamaFactory (herramienta de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Repositorio de verl-agent (referencia para la validación en ALFWorld): https://github.com/langfengQ/verl-agent
- Benchmark ALFWorld: https://alfworld.github.io/
