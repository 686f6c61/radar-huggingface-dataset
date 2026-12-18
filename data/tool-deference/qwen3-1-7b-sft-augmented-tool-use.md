# Tool-Deference/Qwen3-1.7B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-1.7B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en precision BF16 derivado de Qwen/Qwen3-1.7B, publicado por el usuario Tool-Deference. Su proposito no es comercial ni generalista: es un modelo de investigacion disenado para estudiar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (el fenomeno que el autor denomina "tool deference"). Para ello se entreno sobre un conjunto de 10.000 trayectorias de las que 1.608 contienen respuestas erroneas de herramientas.

El modelo conserva la arquitectura transformer densa de Qwen3-1.7B con 1.720.574.976 parametros totales y un contexto de entrenamiento de 4.096 tokens. Al estar construido sobre Qwen3, hereda las capacidades de razonamiento y llamada a herramientas de la familia, pero el ajuste se orienta a evaluar el comportamiento del modelo cuando la salida de una herramienta contradice la evidencia o es deliberadamente corrupta.

Es relevante ahora porque la fiabilidad de los agentes basados en herramientas es un cuello de botella en produccion: un modelo que acepta sin cuestionar una respuesta erronea de una API puede propagar errores en cascada. Este checkpoint ofrece un punto de partida reproducible (con dataset, codigo y receta de entrenamiento publicados) para medir y mitigar ese comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | BF16 nativo; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint consolidado, no sharded) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.720.574.976 parametros. El ajuste es SFT de parametros completos en BF16, con una sola GPU, FlashAttention 2, gradient checkpointing y sin packing. La receta emplea 1 epoca sobre 10.000 ejemplos, 625 pasos de optimizador, microbatch de 1 por GPU con acumulacion de gradiente de 16 pasos (batch efectivo de 16), learning rate de 1e-5 con scheduler coseno, weight decay de 0.1, longitud maxima de secuencia de 4.096 tokens y semilla 42.

Los datos de entrenamiento provienen del dataset Tool-Deference/dolci-tool-use-10k-augmented: 10.000 trayectorias, de las cuales 1.608 contienen respuestas erroneas de herramientas (1.366 corrupciones deterministas de tipo oracle y 242 corrupciones generadas por LLM en busquedas web), mientras que 8.392 filas permanecen limpias. El checkpoint se publica consolidado e incluye tokenizer y plantilla de chat. La innovacion tecnica no reside en la arquitectura, sino en el diseno del dataset para inducir y medir el comportamiento de deferencia ante errores de herramientas.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Llamada a herramientas (tool calling) y manejo de trayectorias con respuestas de herramientas, incluidas respuestas incorrectas.
- Razonamiento de multiples pasos orientado a agentes, heredado de la familia Qwen3.
- Capacidad de evaluar y potencialmente cuestionar respuestas de herramientas corruptas (objeto del ajuste).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no confirmado en la informacion disponible para este checkpoint.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el modelo sirve como sujeto experimental para medir la tasa de deferencia cuando una herramienta devuelve un resultado incorrecto, comparando con el modelo base Qwen3-1.7B.
- Evaluacion de pipelines de tool calling: integrar el checkpoint en un banco de pruebas con APIs simuladas que inyectan errores deterministas y observar si el modelo detecta la inconsistencia.
- Desarrollo de mitigaciones: usar el checkpoint como linea base para tecnicas de verificacion cruzada, prompting de escepticismo o entrenamiento adicional contra la deferencia.
- Analisis de corrupciones web: estudiar como reacciona el modelo ante resultados de busqueda generados por LLM con informacion falsa, un escenario frecuente en agentes de retrieval.
- Prototipado de asistentes con herramientas en entornos controlados: al ser un modelo de 1.7B en BF16, cabe en una GPU consumer y permite iterar rapidamente sobre disenos de prompts y esquemas de herramientas.
- Reproduccion academica: con dataset, codigo y receta publicados, permite replicar el experimento de SFT completo en una sola GPU y comparar hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB de pesos mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100, H100 o L40S para despliegue con mayor throughput.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores. En GPUs de 8 GB puede requerir cuantizacion o contextos cortos.
- Opciones de despliegue: transformers (metodo de uso documentado), text-generation-inference (etiqueta text-generation-inference en el Hub), endpoints compatibles; no se documentan GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-SFT-Augmented-Tool-Use | 1.720.574.976 | 4.096 (entrenamiento) | SFT para estudio de tool deference | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.720.574.976 | no disponible en esta ficha | Modelo base generalista con tool calling | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | Variantes del mismo estudio | no disponible | Hugging Face (coleccion) |

La comparativa directa mas relevante es con el modelo base Qwen3-1.7B, del que este checkpoint es un ajuste fino: misma arquitectura y numero de parametros, pero entrenado especificamente sobre trayectorias con respuestas erroneas de herramientas.

## Limitaciones y advertencias

- Modelo de investigacion: su proposito es estudiar la deferencia ante errores de herramientas, no un uso generalista en produccion.
- Licencia no disponible: no se puede confirmar si permite uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Idiomas soportados no documentados: no hay garantia de comportamiento multilingue mas alla de lo heredado de Qwen3.
- Riesgo de alucinacion y de aceptar respuestas erroneas de herramientas: es precisamente el fenomeno bajo estudio, por lo que no debe asumirse robustez ante errores de herramientas.
- Contexto de entrenamiento limitado a 4.096 tokens: trayectorias largas de agentes pueden exceder la ventana.
- Entrenado con 1 epoca sobre 10.000 ejemplos y batch efectivo de 16: el ajuste es ligero y puede no alterar profundamente el comportamiento del modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen3-1.7B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
