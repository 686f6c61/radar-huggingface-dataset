# whcl412/FinchAI-Rune4-Thinking

## Resumen

FinchAI-Rune4-Thinking es un modelo de lenguaje de 4B parámetros especializado en asistencia local con capacidades de razonamiento y llamada a herramientas (tool calling), desarrollado por el usuario whcl412. Se construye sobre el modelo base allenai/DR-Tulu2-4B, un agente de investigación profunda con arquitectura Qwen3.5, mediante un ajuste fino con LoRA que posteriormente se fusiona por completo en los pesos finales. El resultado es un modelo orientado a escenarios de operación técnica en chino, con soporte secundario de inglés.

La propuesta diferencial del modelo es su modo "Thinking": antes de emitir una respuesta o una llamada a herramienta, genera un bloque de razonamiento interno (campo `reasoning_content`), y tras recibir el resultado de la herramienta incorpora los valores reales en la respuesta final en lugar de repetir texto genérico. Está pensado como asistente local para tareas de diagnóstico, consulta de ficheros y operación de sistemas, con un conjunto de herramientas serializado en la plantilla de chat.

El modelo se publica con licencia Apache 2.0, en formato safetensors bf16 en un único fichero de 8,46 GiB, con 723 tensores e incluyendo una torre visual heredada del base que no ha sido entrenada. El repositorio no registra descargas ni interacciones en el momento de la consulta, lo que sugiere un lanzamiento muy reciente o de difusión limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer híbrido con atención lineal en 24 de 32 capas) |
| Parametros totales | 4B (aproximado, según modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (max_len de entrenamiento; longitud máxima observada 11.383) |
| Tipos de cuantizacion | bf16 nativo; cuantización MLX 6-bit mencionada (~3,2 GB) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fichero único de 8,46 GiB, 723 tensores); tokenizer.json de 20 MB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 del base allenai/DR-Tulu2-4B, un transformer de 32 capas en el que 24 emplean atención lineal y el resto atención estándar, lo que reduce el coste computacional en contextos largos. Incluye una torre visual procedente del modelo base que se conserva en los pesos pero no ha sido entrenada durante el ajuste fino, por lo que la salida multimodal no ofrece garantías de calidad.

El entrenamiento consistió en un ajuste LoRA con r=32, alpha=64, dropout=0,05, objetivo all-linear, learning rate 1e-4 y 2 épocas (46 pasos de optimización) sobre un conjunto de datos propio de 364 ejemplos de entrenamiento y 49 de validación, centrado en escenarios de operación técnica en chino. La longitud máxima de secuencia fue de 16.384 tokens, con un máximo real de 11.383 y ninguna secuencia truncada. Los pesos LoRA se fusionaron posteriormente en el modelo final. El pico de memoria durante el entrenamiento fue de 51,7 GB sobre 97,9 GB disponibles (micro-batch 1, acumulación 16). La eval loss pasó de 0,7896 en la primera época a 0,5227 en la segunda. En una prueba de comportamiento de 16 ítems, el modelo pasó de 10/16 en el base a 15/16 tras el ajuste, con mejoras concretas en la sospecha sobre patrones de búsqueda cuando una herramienta devuelve cero resultados, el rechazo efectivo de peticiones autodestructivas y la solicitud de parámetros obligatorios antes de ejecutar una herramienta.

## Capacidades

- Generación de texto conversacional con modo de razonamiento previo (bloque de pensamiento antes de la respuesta).
- Llamada a herramientas (tool calling) mediante plantilla de chat que serializa las definiciones en el mensaje de sistema.
- Razonamiento multi-paso orientado a agentes: el modelo encadena llamada a herramienta, recepción del resultado e incorporación de valores reales en la respuesta final.
- Capacidades de agente local para operación técnica: consulta de ficheros, diagnóstico de errores y tareas de administración de sistemas.
- Multilingüe limitado a chino e inglés.
- Capacidad de rechazo de peticiones peligrosas o autodestructivas y de solicitud de aclaración ante parámetros faltantes.
- Soporte de entrada de imagen a través de la torre visual heredada, sin entrenamiento específico (calidad no garantizada).

## Casos de uso

- Asistente local de operación técnica: el modelo gestiona consultas sobre ficheros y sistemas en chino, con contexto de hasta 16.384 tokens, adecuado para volcar logs o configuraciones extensas y razonar sobre ellos antes de responder.
- Diagnóstico de errores con herramientas: ante una consulta de fallo, el modelo emite una llamada a herramienta, recibe el resultado real y cierra la respuesta citando los valores concretos, lo que reduce la invención de cifras en informes de incidencia.
- Automatización de consultas a ficheros: integrado en un host que intercepta `</tool_call>`, inyecta el resultado real y reanuda la generación, permite construir pipelines de búsqueda y lectura de ficheros con trazabilidad del razonamiento intermedio.
- Asistente de escritorio en máquinas con 32 GB o más de memoria unificada: al ser un modelo de 4B, puede ejecutarse en local con cuantización MLX de 6 bits (~3,2 GB) en equipos Apple Silicon de gama alta.
- Revisión de configuraciones y detección de anomalías: útil para tareas de inspección donde el modelo debe pedir aclaración si faltan parámetros obligatorios antes de ejecutar una acción, lo que encaja en flujos con validación previa.
- Generación de explicaciones paso a paso en soporte técnico: el bloque de razonamiento previo permite auditar cómo llegó el modelo a una conclusión, útil en entornos donde se requiere justificar recomendaciones operativas.
- Prototipado de agentes con tool calling en investigación: al ser Apache 2.0 y de tamaño contenido, sirve como base para experimentar con arquitecturas de agentes sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento aportados por el autor son internos:

| Metrica | Base | FinchAI-Rune4-Thinking |
|---|---|---|
| Prueba de comportamiento (16 ítems) | 10/16 | 15/16 |
| Eval loss (época 1) | no disponible | 0,7896 |
| Eval loss (época 2) | no disponible | 0,5227 |
| Secuencias truncadas | no disponible | 0 |
| Pico de VRAM en entrenamiento | no disponible | 51,7 GB / 97,9 GB |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9 GB de pesos más overhead de activaciones y caché KV; el autor advierte que 8,46 GiB de pesos en bf16 sobre 16 GB de memoria unificada provoca swap severo.
- Cuantización MLX 6-bit: aproximadamente 3,2 GB, viable en equipos con 16 GB de memoria unificada si se acepta la pérdida de precisión.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) o superior permite bf16 con holgura. GPU de datacenter (A100, H100) no son necesarias para inferencia.
- Cabe en GPU de consumo: sí, con 24 GB en bf16 o con cuantización en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (referencia del autor), MLX para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que si no se instalan `causal_conv1d` y `flash-linear-attention`, el modelo usa el fallback de PyTorch, más lento pero con resultados idénticos.
- Sampling recomendado: `do_sample=False` en fase de llamada a herramientas (para preservar parámetros literales) y `temperature=0.3, top_p=0.9` en conversación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| FinchAI-Rune4-Thinking | 4B | 16.384 | Apache 2.0 | Ajuste LoRA sobre DR-Tulu2-4B, orientado a operación técnica en chino |
| allenai/DR-Tulu2-4B (base) | 4B | no disponible | no disponible | Agente de investigación profunda Qwen3.5; base del modelo |
| FinchAI-Rune4 (mismo autor) | 4B | no disponible | Apache 2.0 | Variante sin modo Thinking del mismo proyecto |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Agregación numérica sobre tablas: no puede sumar o calcular máximos fila a fila en tablas largas; en una prueba de 120 filas tomó una cifra individual (35.988) como total en lugar del valor correcto (204.857). Estas tareas deben delegarse a scripts.
- Resultados vacíos de herramientas: si se le pasa una cadena vacía como `tool_response`, inventa contenido (por ejemplo, "7 errores, 3 punteros nulos"). El host debe escribir explícitamente "no encontrado" o "0 resultados".
- Cierre incompleto del razonamiento: en 23 de 28 casos observados el bloque de pensamiento no se cerró correctamente y el modelo emitió solo razonamiento sin respuesta final. Se recomienda detectar "hay etiqueta think de cierre sin cuerpo" y reintentar.
- Tendencia a pedir aclaración en tareas de código: ante peticiones como "añade anotaciones de tipo a esta función" solicita primero el cuerpo de la función, lo que puede no coincidir con la expectativa de respuesta directa.
- Torre visual sin entrenar: las imágenes pasan por el encoder pero la calidad de salida no está garantizada.
- Idiomas: solo chino e inglés; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinación en conversación abierta no cubierta por el conjunto de entrenamiento (364 ejemplos, dominio muy acotado).
- El host debe truncar la generación al detectar `</tool_call>`; de lo contrario el modelo simula turnos siguientes, inventando mensajes de usuario y resultados de herramientas.
- La plantilla de chat es imprescindible: debe pasarse el parámetro `tools` y no construir manualmente las etiquetas de razonamiento ni las de respuesta de herramienta.
- En Mac con 16 GB de memoria unificada, la ejecución en bf16 provoca swap severo; se requiere cuantización o 32 GB o más.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento propios deben verificarse por separado si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whcl412/FinchAI-Rune4-Thinking
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Repositorio GitHub (scripts y datos de entrenamiento): https://github.com/hwc-cell/FinchAI-Rune4-Thinking
- Canal de Bilibili del autor: https://space.bilibili.com/3493128967293256
