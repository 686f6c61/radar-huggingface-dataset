# yungisimon/Qwen2.5-14B-giri-bcp-hdb_and_entity-ep2

## Resumen

Qwen2.5-14B-giri-bcp-hdb_and_entity-ep2 es un ajuste fino completo (full fine-tuning) del modelo Qwen/Qwen2.5-14B-Instruct, publicado por el usuario yungisimon en Hugging Face. El modelo se ha entrenado como "memory model", es decir, un modelo especializado en tareas de recuperación y asociación de información a partir de pares sintéticos de pregunta-respuesta derivados de BrowseComp-Plus, un corpus orientado a evaluación de memoria y recuperación documental. El checkpoint publicado corresponde a la época 2 de un entrenamiento de 3 épocas.

La arquitectura subyacente es la de Qwen2.5-14B-Instruct: un transformer decoder-only denso de 14.770.033.664 parámetros, con los pesos en formato bf16 safetensors y cargable directamente con `transformers` mediante `AutoModelForCausalLM`. Al ser un ajuste fino completo, todos los parámetros son entrenables (100 %), y el modelo conserva la plantilla de chat de Qwen.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de especialización en memoria y agrupación de entidades (clustering HDBSCAN + agrupación por entidad) sobre un modelo base ampliamente conocido; por otro, sirve como referencia de un caso de full fine-tuning con FSDP sobre 8 GPU AMD Instinct MI325X. La información pública disponible es escasa y se limita a la model card del autor y a los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max sequence length de 8096) |
| Tipos de cuantizacion | No se publican cuantizaciones oficiales; al ser safetensors bf16, admite cuantizacion a 8 y 4 bits con herramientas externas (llama.cpp, GPTQ, AWQ) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen2.5-14B-Instruct, pero no confirmados por el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer decoder-only denso de 14.770 millones de parámetros. El ajuste fino es completo (full fine-tuning) con FSDP, sin LoRA ni adaptadores: los 14.770.033.664 parámetros son entrenables (100 %). El entrenamiento se realizó en bf16 con gradient checkpointing y cálculo de la pérdida únicamente sobre los tokens del asistente. La configuración reportada incluye batch efectivo de 1024 (128 por dispositivo, 1 acumulación, 8 GPU), learning rate constante de 2e-05 con warmup del 5 %, weight decay 0.01, max grad norm 1.0 y longitud máxima de secuencia de 8096 tokens. Se ejecutaron 3 épocas sobre 8 GPU AMD Instinct MI325X, con un tiempo total de 12,10 horas (96,8 GPU-horas); el checkpoint publicado es el de la época 2.

El dato de entrenamiento es un conjunto sintético de 3.671.014 ejemplos de pregunta-respuesta generados a partir de BrowseComp-Plus, con un método de agrupación denominado `hdb_and_entity`: clustering HDBSCAN con tamaño mínimo de cluster 2 combinado con agrupación por entidad con frecuencia documental máxima de 3, y combinación de entidades cross-document. No se documentan fases de RLHF o DPO posteriores al ajuste supervisado, ni innovaciones arquitectónicas propias; la única modificación respecto al base es la especialización en la tarea de memoria.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-14B-Instruct y refinada mediante la plantilla de chat de Qwen.
- Memoria y recuperación de información: el modelo está especializado en asociar y recuperar información a partir de pares sintéticos de pregunta-respuesta derivados de BrowseComp-Plus.
- Agrupación y asociación de entidades: el entrenamiento incluye ejemplos construidos con clustering HDBSCAN y agrupación por entidad, lo que orienta al modelo hacia tareas de consolidación de información entre documentos.
- Razonamiento sobre contexto largo: el entrenamiento usó secuencias de hasta 8096 tokens, por lo que el modelo está adaptado a entradas de esa magnitud.
- Soporte de tool calling y function calling: no confirmado explícitamente por el autor; se hereda potencialmente del base, pero no está verificado en esta ficha.
- Capacidades multilingües: no confirmadas; dependen del modelo base y no se documentan en la model card.
- Modo thinking, visión o audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Recuperación aumentada de memoria en asistentes conversacionales: el modelo puede gestionar conversaciones multi-turno en las que debe recordar y recuperar información de documentos previos, gracias a su especialización en pares pregunta-respuesta y a secuencias de hasta 8096 tokens.
- Consolidación de entidades en pipelines de datos: su entrenamiento con agrupación HDBSCAN y agrupación por entidad lo hace adecuado para tareas de resolución de entidades y deduplicación semántica en corpus documentales.
- Sistemas de pregunta-respuesta sobre documentación técnica: puede integrarse como motor de respuesta en un pipeline RAG, donde recibe fragmentos recuperados y genera respuestas fundamentadas en ellos.
- Análisis de corpus de investigación: útil para extraer y relacionar información entre documentos en tareas de revisión bibliográfica o análisis de literatura científica.
- Enriquecimiento de bases de conocimiento: puede emplearse para generar descripciones y relaciones entre entidades extraídas de fuentes heterogéneas, aprovechando su entrenamiento en combinación cross-document.
- Prototipado de agentes de memoria a largo plazo: sirve como componente de memoria en arquitecturas de agentes que necesitan recordar interacciones previas y recuperar hechos relevantes en pasos posteriores.
- Evaluación de técnicas de clustering para memoria: como checkpoint intermedio (época 2 de 3) de un experimento reproducible, es útil para investigadores que comparen métodos de agrupación en modelos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 29,6 GB solo para los pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 40-48 GB para secuencias moderadas. En cuantización de 8 bits, alrededor de 15-16 GB; en 4 bits, alrededor de 8-9 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB, o GPUs consumer de 24 GB (RTX 3090/4090) únicamente con cuantización de 4 bits y secuencias cortas.
- Cabe en GPU consumer: sí, con cuantización de 4 bits en RTX 3090/4090 (24 GB) o superiores; en bf16 no cabe en GPUs de 24 GB.
- Opciones de despliegue: `transformers` (carga directa con `AutoModelForCausalLM`), vLLM y TGI (el modelo está etiquetado como `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama mediante conversión a GGUF, y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| yungisimon/Qwen2.5-14B-giri-bcp-hdb_and_entity-ep2 | 14,77 B | No disponible (entrenado a 8096) | Apache 2.0 | Hugging Face, 229 descargas | Full fine-tune especializado en memoria; checkpoint época 2 de 3 |
| Qwen/Qwen2.5-14B-Instruct | 14,77 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base generalista; sin especialización en memoria |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa de menor tamaño para el mismo tipo de tareas |
| Mistral-Nemo-Instruct-2407 | 12 B | 128.000 tokens | Apache 2.0 | Hugging Face | Alternativa generalista con contexto mucho mayor |

## Limitaciones y advertencias

- Es un checkpoint intermedio (época 2 de 3), no el modelo final del entrenamiento; su rendimiento puede no representar el óptimo del experimento.
- El ajuste se realizó sobre datos sintéticos de BrowseComp-Plus; puede degradarse en dominios alejados de ese corpus y no se documenta una evaluación generalista.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente acentuado por la especialización en recuperación de información: puede generar asociaciones plausibles pero incorrectas entre entidades.
- Los idiomas soportados no están confirmados por el autor; no se garantiza un rendimiento multilingüe equivalente al del modelo base.
- La longitud de contexto efectiva no está documentada; aunque el entrenamiento usó 8096 tokens, no se especifica la ventana nativa del checkpoint.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar las condiciones del modelo base Qwen2.5-14B-Instruct.
- No se publican benchmarks, evaluaciones de sesgo ni análisis de seguridad; el uso en producción requiere una evaluación propia.
- El repositorio tiene 0 likes y 229 descargas, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yungisimon/Qwen2.5-14B-giri-bcp-hdb_and_entity-ep2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- BrowseComp-Plus (referencia del corpus de entrenamiento): no disponible en la información proporcionada.
