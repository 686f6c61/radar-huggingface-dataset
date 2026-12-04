# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.3000.5308

## Resumen

Este modelo es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a resolver tareas de agente en el entorno ALFWorld, un benchmark de juegos de texto donde un agente debe completar objetivos manipulando objetos en habitaciones simuladas. Lo publica el usuario patrickamadeus en Hugging Face y forma parte de una línea de experimentos sobre *early experience*: el entrenamiento combina trayectorias expertas con reflexiones generadas a partir de los resultados reales de acciones alternativas propuestas por el modelo base.

El interés técnico reside en la receta de datos más que en el modelo en sí. Se parte de 21.335 filas expertas de ALFWorld y se añaden 21.122 filas de reflexión escritas por Qwen3.8-27B, filtradas por el propio modelo base, lo que da 42.457 filas de entrenamiento (1,13 épocas de un schedule de 5.308 actualizaciones). Los pesos publicados corresponden a la actualización 3.000, no al final del schedule.

Con 3.606.752.256 parámetros y 4.096 tokens de longitud máxima durante el entrenamiento, es un modelo pequeño y especializado, no un asistente general. Su relevancia es acotada: sirve como referencia reproducible de una técnica de destilación de reflexiones para agentes y como punto de partida para quien quiera replicar o extender el método en entornos de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la ventana nativa del modelo base es mayor, no confirmada en la información disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base soporta varios idiomas; el ajuste fino es sobre texto en inglés de ALFWorld) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB, sin estado del optimizador) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones: transformer decoder-only con atención estándar. El ajuste fino es completo (todos los parámetros), en bf16, con gradient checkpointing, sobre LlamaFactory y DeepSpeed ZeRO-2 en 4 x A100 40GB. Optimizador paged AdamW 8-bit, learning rate 1e-05 con schedule coseno y 3% de warmup, semilla 0, batch de 16 filas por actualización (4 por GPU) y longitud máxima de 4.096 tokens. La pérdida se calcula sobre cada turno del asistente, de modo que en filas multiturno cada respuesta es objetivo.

Los datos combinan dos fuentes. Por un lado, 21.335 filas expertas derivadas de los walkthroughs dorados incluidos en los juegos de entrenamiento de ALFWorld (dataset `osunlp/early-experience`). Por otro, 21.122 filas de reflexión: para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecutó en el entorno y Qwen3.8-27B (sin modo thinking) redactó tres reflexiones con el prompt de la sección 4.3 del paper; se conservó la primera que fuera completa, evitara las palabras prohibidas del release y llevara al modelo base a la acción experta, descartándose los estados sin ninguna válida. El método sigue *Agent Learning via Early Experience* (Zhang et al., arXiv 2510.08558).

## Capacidades

- Ejecución de tareas de agente en ALFWorld: navegación entre habitaciones, búsqueda y manipulación de objetos, cumplimiento de objetivos de tipo "coloca X en Y" o "limpia Z".
- Generación de texto multiturno con historial de acciones y observaciones del entorno.
- Razonamiento de corto alcance sobre el estado del juego a partir de observaciones textuales.
- No hay evidencia de soporte de tool calling o function calling en el formato estándar de Llama 3.2; el modelo base lo soporta, pero el ajuste fino no lo menciona ni lo evalúa.
- Capacidades multilingües: no evaluadas; el ajuste se hace exclusivamente sobre texto en inglés de ALFWorld.
- Sin visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación en aprendizaje por refuerzo con entornos de texto: sirve como política inicial o modelo de referencia para experimentos de agentes en ALFWorld, con una tasa de éxito publicada del 78,9% en `valid_seen`.
- Replicación del método de early experience: los pesos de la actualización 3.000 permiten comparar el efecto de las reflexiones sintéticas frente a un ajuste solo con datos expertos.
- Destilación de reflexiones a modelos pequeños: demuestra que un modelo de 3B puede absorber reflexiones generadas por un modelo mayor (Qwen3.8-27B) y mejorar su comportamiento en un entorno concreto.
- Generación de trayectorias sintéticas para aumentar datos de entrenamiento de otros agentes en dominios de manipulación de objetos.
- Evaluación de robustez de agentes: útil para medir cómo degrada el rendimiento al aumentar el número de pasos o al introducir ruido en las observaciones.
- Docencia y divulgación: ejemplo compacto y reproducible de pipeline completo (datos expertos, reflexiones, filtrado, SFT con DeepSpeed) que cabe en 4 x A100 40GB.
- No es adecuado como asistente conversacional general ni para generación de código en producción.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld `valid_seen` (128 episodios) | Tasa de éxito | 78,9% en la actualización 3.000 |

Condiciones de evaluación: 128 episodios del split `valid_seen`, muestreados como en la validación de verl-agent (semillas de worker 1000+), máximo 50 pasos, temperatura 0,4, top-p 1,0. No se publican resultados en MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la información disponible. El autor advierte que no hay conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada en bf16: unos 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica 10-12 GB para inferencia con lotes pequeños.
- VRAM estimada en fp16/bf16 con vLLM y contexto de 4.096 tokens: alrededor de 8-10 GB por instancia.
- GPU recomendadas: A100 40GB u 80GB para entrenamiento (el autor usó 4 x A100 40GB con ZeRO-2); para inferencia basta una RTX 4090 (24 GB) o incluso una RTX 3090/4080 con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090, 4080, 3090 y similares con al menos 12 GB; en 8 GB requeriría cuantización a 4 bits, no publicada.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF (no se distribuye GGUF oficial).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.3000.5308) | 3,6B | 4.096 (entrenamiento) | Agente ALFWorld | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nativo) | Asistente general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de la línea early-experience | no disponible | no disponible | Agente ALFWorld | no disponible | no disponible |

La comparación con otros ajustes de ALFWorld no es posible con los datos proporcionados: no se incluyen puntuaciones de referencia de otros checkpoints ni de la línea `osunlp/early-experience`. El modelo base no está entrenado para ALFWorld y su tasa de éxito en ese entorno no se reporta aquí.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para ALFWorld y probablemente degrada su comportamiento conversacional general respecto al base.
- Pesos intermedios: corresponden a la actualización 3.000 de 5.308; no es el checkpoint final del schedule.
- Evaluación optimista: sin conjunto de validación separado, el 78,9% está sesgado al alza por selección de checkpoint sobre el mismo test.
- Sesgos: no evaluados; hereda los del modelo base y los del texto de ALFWorld, que es sintético y en inglés.
- Riesgo de alucinación: alto fuera del entorno de entrenamiento; dentro de ALFWorld puede generar acciones no válidas, aunque el bucle de entorno las rechaza.
- Idioma: no se ha evaluado ni entrenado en castellano; el uso en otros idiomas no está respaldado.
- Licencia llama3.2: permite uso comercial con las restricciones de la Llama 3.2 Community License (incluida la cláusula de nombre y las limitaciones de uso), pero conviene revisarla antes de producción.
- Sin cuantizaciones publicadas ni estado del optimizador, lo que dificulta reanudar el entrenamiento.
- Repo pequeño y sin pipeline declarado: 30 descargas y 0 likes en el momento de la consulta, sin garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.3000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del método (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- ALFWorld (entorno y benchmark): https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
