# posterior-learning/vanilla-sft-qwen3-vl-4b-thinking

## Resumen

Vanilla-sft-qwen3-vl-4b-thinking es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3-VL-4B-Thinking, publicado por el usuario posterior-learning en Hugging Face. Se distribuye como modelo completo con el adaptador LoRA ya fusionado en los pesos base, de modo que puede cargarse directamente con transformers sin necesidad de aplicar el adaptador por separado. El modelo base lo desarrolla el equipo Qwen de Alibaba.

El modelo parte de una arquitectura transformer multimodal (procesa imagen y texto) con 4.437.815.808 parametros totales, es decir, aproximadamente 4,4 mil millones, y hereda de la variante Thinking del Qwen3-VL la capacidad de generar cadenas de razonamiento antes de la respuesta final. El ajuste se realizo con LoRA de rango 16 y alpha 32 sobre 252 modulos, fusionado en fp32 y almacenado en bf16. La model card lo etiqueta como "Action-Only", lo que sugiere un entrenamiento orientado a la generacion de acciones o llamadas a herramientas, aunque no se detalla la composicion del dataset.

La relevancia de esta ficha es acotada: se trata de un experimento de la comunidad con 94 descargas y 2 likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta util como referencia para quienes quieran reproducir el pipeline de fusion de LoRA sobre Qwen3-VL o evaluar un SFT ligero sobre el modelo base, pero no debe considerarse un modelo con garantias de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3-VL |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; compatible con cuantizacion estandar de transformers, no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que acepta entradas de imagen y texto y produce texto, construido sobre Qwen3-VL-4B-Thinking. La variante Thinking del modelo base incorpora un modo de razonamiento explicito mediante etiquetas think, que el modelo genera antes de la respuesta final. El ajuste realizado por posterior-learning consiste en un SFT con LoRA de rango 16 y alpha 32 aplicado sobre 252 modulos, con la regla de fusion W <- W + (lora_alpha / r) * B @ A (escala 2) calculada en fp32 y almacenada en bf16. El resultado es un modelo completo, no un adaptador, con el identificador de hash del adaptador original documentado en la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. La etiqueta "Action-Only" en el titulo de la model card apunta a un entrenamiento centrado en la generacion de acciones, pero no se aportan detalles sobre el formato de las muestras ni sobre la tarea concreta.

## Capacidades

- Generacion de texto y razonamiento multimodal: al heredar Qwen3-VL-4B-Thinking, puede procesar imagenes junto con texto y generar cadenas de razonamiento antes de responder.
- Modo thinking: emplea etiquetas think para estructurar el razonamiento interno, segun el comportamiento del modelo base.
- Comprension de imagen: pipeline image-text-to-text, adecuado para tareas de descripcion, respuesta a preguntas sobre imagenes y extraccion de informacion visual.
- Generacion de acciones: la etiqueta "Action-Only" sugiere especializacion en producir acciones o llamadas estructuradas, aunque no se documenta el formato exacto.
- Soporte de tool calling y function calling: no confirmado de forma explicita en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion de informacion de documentos escaneados: el modelo puede recibir una imagen de factura o formulario y generar una respuesta estructurada, aprovechando su naturaleza image-text-to-text y el modo de razonamiento para descomponer la tarea.
- Asistencia en tareas de automatizacion con acciones: dado el etiquetado "Action-Only", puede emplearse para generar secuencias de acciones a partir de una instruccion y una captura de pantalla, en el contexto de agentes de interfaz.
- Prototipado de asistentes visuales: util para experimentar con modelos de 4,4 mil millones de parametros en entornos de investigacion donde se necesita un modelo multimodal pequeno y desplegable en una sola GPU.
- Evaluacion comparativa de SFT sobre Qwen3-VL: sirve como referencia para medir el efecto de un ajuste LoRA fusionado frente al modelo base en tareas de razonamiento visual.
- Generacion de descripciones tecnicas de imagenes: para catalogar o etiquetar contenido visual con explicaciones razonadas, aprovechando el modo thinking.
- Investigacion sobre fusion de adaptadores: el modelo documenta de forma explicita la regla de fusion y el hash del adaptador, lo que lo convierte en un caso de estudio reproducible para pipelines de merge de LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,9 GB solo para pesos, mas memoria para el procesador de vision, cache KV y activaciones; en la practica se recomienda al menos 16 GB para contexto moderado.
- Cuantizacion a 8 bits: en torno a 4,5-5 GB de pesos, viable en GPUs de 12 GB.
- Cuantizacion a 4 bits: en torno a 2,5-3 GB de pesos, viable en GPUs consumer de 8 GB, con perdida de calidad no evaluada.
- GPU recomendadas: A100 40 GB o H100 para despliegue con contexto largo y lotes grandes; RTX 4090 (24 GB) para inferencia en bf16 con comodidad; RTX 3090 (24 GB) equivalente; RTX 4080 o 4070 Ti (16 GB) para bf16 con contexto limitado.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas en bf16, y en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI si el modelo base Qwen3-VL esta soportado por esas herramientas; llama.cpp u Ollama requeririan conversion a GGUF, no confirmada para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| posterior-learning/vanilla-sft-qwen3-vl-4b-thinking | 4,44 B | no disponible | no disponible | Hugging Face, 94 descargas |
| Qwen/Qwen3-VL-4B-Thinking (base) | ~4 B | no disponible en la informacion | licencia Qwen (segun modelo base) | Hugging Face, oficial |
| Qwen2.5-VL-3B-Instruct | ~3 B | no disponible en la informacion | licencia Qwen | Hugging Face, oficial |
| Gemma 3 4B (multimodal) | ~4 B | no disponible en la informacion | licencia Gemma | Hugging Face, oficial |

La comparativa se limita a parametros y disponibilidad porque no hay datos de rendimiento publicados para el modelo ajustado ni contexto declarado en su model card. Frente al modelo base, la diferencia es el SFT con LoRA fusionado; frente a alternativas oficiales, la ventaja es la reproducibilidad del merge y la desventaja es la ausencia de licencia y de evaluacion.

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion sobre permisos de uso comercial, por lo que no debe asumirse que sea apto para produccion sin consultar al autor y al modelo base.
- Idiomas no especificados: se desconoce el soporte multilingue real del ajuste.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora o degradacion frente al modelo base.
- Riesgo de alucinacion: inherente a los modelos generativos, especialmente en tareas de extraccion visual donde el modelo puede inventar contenido no presente en la imagen.
- Especializacion "Action-Only": el ajuste puede haber reducido capacidades generales de conversacion en favor de la generacion de acciones, sin documentacion al respecto.
- Modelo de la comunidad: 94 descargas y 2 likes, sin garantias de mantenimiento ni soporte.
- Contexto no documentado: se desconoce la ventana maxima efectiva tras el ajuste.
- Sesgos: no documentados; hereda los del modelo base Qwen3-VL, no evaluados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/posterior-learning/vanilla-sft-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
