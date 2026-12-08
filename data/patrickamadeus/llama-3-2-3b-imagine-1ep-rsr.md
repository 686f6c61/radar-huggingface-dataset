# patrickamadeus/Llama-3.2-3B-imagine-1ep-rsr

## Resumen

Llama-3.2-3B-imagine-1ep-rsr es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea de compra online simulada WebShop, un entorno de referencia para evaluar agentes que deben navegar por un catálogo de productos, buscar artículos y completar compras a partir de instrucciones en lenguaje natural. No es un modelo de propósito general, sino un artefacto de investigación orientado a reproducir experimentos de aprendizaje por imitación y autorreflexión en agentes.

El nombre técnico del checkpoint, webshop_Llama-3.2-3B_SR_bs4_ILSR.5474.5474, codifica la configuración del entrenamiento: el benchmark (webshop), el modelo base (Llama-3.2-3B), la variante ARM de autorreflexión (SR), el tamaño de lote efectivo (4) y el bloque de etapa ILSR con 5.474 pasos sobre 5.474 programados, lo que equivale a una época completa sobre 21.894 filas. El entrenamiento se realizó con LlamaFactory mediante SFT, learning rate 1e-5, schedule coseno con 3% de warmup, precisión bf16, AdamW 8-bit paginado y longitud máxima de 4.096 tokens.

El modelo es relevante para quienes trabajan en agentes basados en modelos de lenguaje aplicados a entornos con acciones discretas y observaciones textuales, y en particular para estudiar técnicas de autorreflexión sobre trayectorias expertas. Su licencia llama3.2 impone las condiciones de uso de la familia Llama 3.2 de Meta, y el modelo hereda las capacidades y limitaciones del base Instruct de 3.000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; el base Llama 3.2 soporta 128K) |
| Tipos de cuantizacion | no disponible en el repo (pesos en bf16; compatible con cuantizaciones estándar de Llama 3.2 3B) |
| Idiomas soportados | no disponibles (hereda los del base Llama 3.2, con foco en inglés para WebShop) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 12,9 GB |
| Entrenamiento | LlamaFactory SFT, lr 1e-5, coseno con 3% warmup, bf16, paged AdamW 8-bit, seed 0 |
| Epocas | 1,00 (5.474 de 5.474 pasos sobre 21.894 filas) |
| Batch efectivo | 4 filas por paso |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activaciones SwiGLU, con 3.212.749.824 parámetros. El ajuste es completo, no LoRA ni QLoRA, de modo que todos los pesos del base se actualizan. El entrenamiento se ejecutó con LlamaFactory en precisión bf16, usando AdamW de 8 bits paginado, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0.

La etapa única documentada, ILSR (expert + reflection rows, shuffled together), combina filas expertas del conjunto WebShop liberado con filas de reflexión también liberadas, barajadas conjuntamente, y consume exactamente una época sobre 21.894 filas. La variante SR (self-reflection) del ARM indica que el modelo se entrena para producir razonamientos de autorreflexión además de las acciones del agente. El checkpoint publicado corresponde al paso 5.474 de 5.474, por lo que los pesos son finales y no una instantánea intermedia. No se documentan innovaciones arquitectónicas adicionales más allá del esquema de datos y del formato de nombres de checkpoint, que codifica cada etapa como LABEL.step.steps.

## Capacidades

- Generación de texto y razonamiento en inglés, heredados del base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el entorno WebShop: búsqueda de productos, navegación por resultados, selección de variantes (talla, color) y finalización de compra mediante acciones discretas.
- Generación de trazas de autorreflexión (self-reflection) sobre las decisiones tomadas, fruto de la variante SR del entrenamiento.
- Razonamiento multi-paso dentro de una trayectoria de agente, con hasta 15 pasos de interacción según la configuración de evaluación.
- Comprensión de instrucciones en lenguaje natural para mapearlas a acciones sobre un catálogo textual.
- Soporte de tool calling / function calling: no documentado de forma explícita en la model card; se hereda lo que ofrezca el base Instruct.
- Capacidades multilingües: no documentadas; el entrenamiento se centra en el benchmark WebShop, en inglés.
- Capacidades de visión o audio: no disponibles.
- Modo thinking explícito: no documentado; la autorreflexión se expresa como texto generado, no mediante etiquetas think.

## Casos de uso

- Investigación en agentes de compra online: reproducción de los experimentos de Early Experience sobre WebShop, usando el checkpoint para comparar éxito estándar y limpio frente a las variantes de imitación y modelado del mundo implícito.
- Estudio de autorreflexión en agentes: análisis de las trazas generadas por el modelo para evaluar si la reflexión mejora la tasa de éxito en tareas de 15 pasos, comparando con el base Instruct sin ajustar.
- Generación de datos sintéticos de trayectorias: uso del modelo para producir rollouts de agente que alimenten pipelines de entrenamiento por imitación o de filtrado por recompensa.
- Evaluación de robustez en entornos limpios: el conjunto clean de 500 objetivos sin tarea de entrenamiento liberada permite medir generalización; el modelo sirve como referencia para estudiar sobreajuste al conjunto experto.
- Prototipado de asistentes de compra con acciones discretas: integración en un entorno simulado propio que replique la interfaz de WebShop para probar políticas de búsqueda y selección antes de pasar a un sistema real.
- Baseline para comparativas de ajuste fino: al ser un full fine-tune de 3B con receta documentada, resulta útil como referencia frente a LoRA, DPO u otras variantes sobre el mismo base y el mismo conjunto de datos.

## Benchmarks y rendimiento

Tasa de éxito en WebShop (%), temperatura 0,4, 15 pasos, con intervalo de confianza del 95%:

| Conjunto de prueba | Tasa de éxito | IC 95% |
|---|---|---|
| Objetivos estándar 0-499 | 40,8 | 36,4-45,2 |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) | 35,6 | 31,4-39,8 |

Referencia del paper Early Experience (Tabla 1, Llama-3.2-3B, WebShop):

| Variante | Tasa de éxito (%) |
|---|---|
| Imitación | 41,8 |
| Modelado del mundo implícito | 60,2 |
| Autorreflexión | 52,7 |

El checkpoint publicado queda por debajo de las cifras de autorreflexión del paper (52,7) y de imitación (41,8) en el conjunto estándar, con 40,8. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; con 8 GB de VRAM se puede servir con longitud de contexto moderada.
- Cuantización a 8 bits: aproximadamente 3,5-4 GB de pesos; a 4 bits: en torno a 2-2,5 GB, lo que permite ejecución en GPUs consumer de gama media.
- GPU recomendadas: A100, H100 o L40S para evaluación por lotes a 4.096 tokens; RTX 4090, RTX 3090 o RTX 4080 para inferencia interactiva en bf16.
- Cabe en GPU consumer: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 en adelante y GPUs Apple Silicon con suficiente memoria unificada, especialmente con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con LlamaFactory para evaluación. Al ser un Llama 3.2 3B estándar, los pesos son compatibles con las herramientas habituales.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y de la longitud de las trayectorias de agente, que en WebShop pueden alcanzar 15 pasos por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-1ep-rsr | 3,21B | 4.096 en entrenamiento | Agente WebShop con autorreflexión | llama3.2 | Hugging Face, 42 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Variantes del paper Early Experience (imitación, modelado implícito, autorreflexión) | 3,21B | 4.096 en entrenamiento | Agentes WebShop | no disponible | No publicadas como checkpoints en la información disponible |

El modelo se sitúa en la misma categoría que el base Instruct del que parte, pero con un dominio restringido a WebShop y una receta de datos concreta. Frente a las variantes del paper, el checkpoint publicado reporta una tasa de éxito inferior a las cifras de referencia de autorreflexión e imitación, aunque la comparación no es estrictamente equivalente porque las condiciones de evaluación pueden diferir.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste está orientado a WebShop; el rendimiento en tareas generales de conversación o código puede degradarse respecto al base Instruct.
- Riesgo de sobreajuste al conjunto experto: la caída de 40,8 a 35,6 en el conjunto limpio sugiere menor generalización a objetivos no vistos durante el entrenamiento.
- Sesgos conocidos: hereda los sesgos de Llama 3.2 y los del corpus de WebShop, que refleja un catálogo de productos concreto y en inglés.
- Riesgo de alucinación: en tareas de agente, puede generar acciones o atributos de producto inexistentes; conviene validar las acciones contra el entorno.
- Limitación de contexto: aunque el base soporta 128K, el entrenamiento se realizó a 4.096 tokens, por lo que el comportamiento más allá de esa longitud no está garantizado.
- Idiomas: no se documentan capacidades multilingües específicas; el uso previsto es en inglés.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, incluidos los requisitos de atribución y las restricciones de la política de uso aceptable.
- Madurez: 42 descargas y 0 likes indican un artefacto de investigación sin validación comunitaria extensa; no se recomienda para producción sin evaluación propia.
- Reproducibilidad: la model card documenta la receta, pero no se publican scripts ni configuraciones completas de evaluación en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-1ep-rsr
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Benchmark WebShop: https://webshop-pnlp.github.io/
- Paper Early Experience (referenciado en la model card): no disponible como enlace en la información proporcionada
