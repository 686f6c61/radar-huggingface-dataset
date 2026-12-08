# patrickamadeus/Llama-3.2-3B-imagine-rsr-1epoch

## Resumen

Llama-3.2-3B-imagine-rsr-1epoch es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea WebShop (compra online simulada), un entorno de referencia para evaluar agentes que deben navegar por un catálogo de productos, interpretar instrucciones en lenguaje natural y ejecutar acciones de búsqueda y selección. El entrenamiento se realizó con LlamaFactory mediante SFT sobre filas expertas y filas de auto-reflexión liberadas del conjunto Early Experience.

La relevancia de este modelo es acotada pero específica: sirve como artefacto reproducible de investigación para estudiar cómo el ajuste fino con datos de auto-reflexión afecta al rendimiento en tareas de agente con interacción multi-turno. No es un modelo de propósito general ni compite con los Llama 3.2 originales en benchmarks estándar de lenguaje; su valor está en el dominio WebShop y en la trazabilidad de su receta de entrenamiento (pasos, batch, semilla y composición del dataset están documentados).

Arquitectónicamente hereda todo del Llama-3.2-3B-Instruct base: transformer decoder-only denso de 3.212.749.824 parámetros, contexto nativo de 128.000 tokens en la familia Llama 3.2 (aunque el entrenamiento se hizo con longitud máxima de 4.096 tokens). El repositorio ocupa 12,9 GB en safetensors y acumula 42 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con max length 4.096 tokens |
| Tipos de cuantizacion | no disponible en el repositorio (solo safetensors en bf16); compatible con cuantizacion posterior a 8 y 4 bits mediante herramientas estandar |
| Idiomas soportados | no disponible en la model card; hereda los del Llama-3.2-3B-Instruct base (multilingue, con enfasis en ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un full fine-tune del Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención causal estandar, RoPE y normalización RMSNorm, sin innovaciones arquitectónicas propias. El ajuste se realizó con LlamaFactory en modo SFT, learning rate 1e-5, schedule coseno con 3% de warmup, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El nombre del checkpoint (`ILSR.5474.5474`) indica que la etapa 1 se completó: 5.474 pasos de optimizador sobre 21.894 filas con batch efectivo de 4, lo que equivale a 1,00 época.

Los datos de entrenamiento combinan filas expertas del conjunto WebShop liberado con filas de reflexión también liberadas, mezcladas y barajadas. La variante se etiqueta como SR (self-reflection) dentro del paradigma Early Experience. No se documenta en la model card el número total de tokens vistos ni la composición exacta por tipo de fila más allá de la descripción anterior. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en el dominio de compra online simulada (WebShop): interpretar instrucciones de producto, generar consultas de búsqueda y seleccionar artículos.
- Ejecución de políticas de agente multi-paso dentro del entorno WebShop (búsqueda, navegación de resultados, clic en productos).
- Aprendizaje por imitación de trayectorias expertas y de reflexión, orientado a mejorar la selección de acciones en interacción multi-turno.
- Herencia de las capacidades conversacionales e instructivas del Llama-3.2-3B-Instruct base, incluyendo seguimiento de instrucciones en inglés.
- Soporte de tool calling y function calling: no documentado específicamente para este ajuste; el modelo base lo soporta de forma parcial, pero no hay evidencia de que el fine-tune lo preserve.
- Capacidades multilingües: no documentadas en la model card; dependen del modelo base.
- Modo thinking explícito, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes WebShop: reproducir experimentos de la línea Early Experience comparando imitación, modelado implícito del mundo y auto-reflexión con un checkpoint público de 1 época. El modelo es adecuado porque su receta de entrenamiento está completamente especificada.
- Evaluación de generalización en agentes: usar el conjunto limpio de 500 objetivos sin tarea de entrenamiento liberada para medir la brecha entre objetivos estándar (40,8%) y objetivos no vistos (35,6%), lo que permite estudiar sobreajuste al dataset.
- Generación de trayectorias sintéticas: emplear el modelo como generador de rollouts en WebShop para aumentar datos de entrenamiento de otros agentes o para análisis de errores.
- Estudio de auto-reflexión en SFT: comparar este checkpoint (con filas de reflexión mezcladas) frente a un ajuste solo con filas expertas para aislar el efecto de la reflexión en la tasa de éxito.
- Baseline de referencia para modelos de 3B en tareas de agente: servir como punto de comparación reproducible frente a Llama-3.2-3B-Instruct sin ajustar u otros fine-tunes del mismo tamaño.
- Docencia y prototipado de agentes: desplegar el modelo en un entorno controlado para ilustrar el ciclo percepción-decisión-acción en compra online, dado su tamaño manejable (3,2B parámetros) y su licencia Llama 3.2.

## Benchmarks y rendimiento

Resultados reportados en la model card para WebShop, temperatura 0,4, 15 pasos, con intervalo de confianza al 95%:

| Conjunto de prueba | Tasa de éxito (%) | IC 95% |
|---|---|---|
| Objetivos estándar 0-499 | 40,8 | 36,4-45,2 |
| Conjunto limpio (500 objetivos sin tarea de entrenamiento liberada) | 35,6 | 31,4-39,8 |

Referencia del paper Early Experience (Tabla 1, Llama-3.2-3B, WebShop):

| Método | Tasa de éxito (%) |
|---|---|
| Imitación | 41,8 |
| Modelado implícito del mundo | 60,2 |
| Auto-reflexión | 52,7 |

El checkpoint aquí descrito (40,8% en estándar) queda por debajo de las cifras de auto-reflexión del paper (52,7%), lo que sugiere que la receta de 1 época con la mezcla ILSR no reproduce exactamente los resultados publicados. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica 8-10 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, unos 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o L40S para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al estar en safetensors, requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WebShop (std) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-rsr-1epoch | 3,21B | 128k (entrenado a 4k) | 40,8% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | no disponible | llama3.2 | Hugging Face |
| Imitación (paper Early Experience, Llama-3.2-3B) | 3,21B | no disponible | 41,8% | no aplica (resultado) | paper |
| Auto-reflexión (paper Early Experience, Llama-3.2-3B) | 3,21B | no disponible | 52,7% | no aplica (resultado) | paper |

La comparación directa con otros fine-tunes de WebShop no está disponible en la información proporcionada. Frente al modelo base sin ajustar no hay cifras publicadas de WebShop en la model card.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para WebShop y puede degradar su rendimiento conversacional general respecto al Llama-3.2-3B-Instruct original.
- Brecha de generalización: la caída de 40,8% a 35,6% entre objetivos estándar y conjunto limpio indica sobreajuste parcial al dataset de entrenamiento liberado.
- Resultado por debajo del paper: 40,8% frente a 52,7% de auto-reflexión en la Tabla 1, por lo que no debe citarse como reproducción del resultado publicado.
- Riesgo de alucinación: no evaluado en la model card; en tareas de agente puede generar acciones o productos inexistentes.
- Sesgos: no documentados; hereda los del Llama-3.2-3B-Instruct base, entrenado principalmente con datos en inglés.
- Idiomas: no especificados; el uso fuera del inglés no está validado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos de Meta antes de cualquier despliegue en producción.
- Contexto de entrenamiento limitado a 4.096 tokens, aunque el modelo base soporte 128k; el comportamiento más allá de 4k no está validado para este checkpoint.
- Repositorio con 42 descargas y 0 likes: sin validación comunitaria ni mantenimiento documentado; la fecha de creación (2026-11-26) y actualización (2026-12-04) son las únicas referencias temporales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-rsr-1epoch
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper Early Experience (referenciado en la model card, Tabla 1): no disponible el enlace directo en la información proporcionada
- Repositorio LlamaFactory (herramienta de entrenamiento): no disponible el enlace directo en la información proporcionada
- Entorno WebShop (benchmark): no disponible el enlace directo en la información proporcionada
