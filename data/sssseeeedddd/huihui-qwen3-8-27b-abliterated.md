# SSSSEEEEDDDD/Huihui-Qwen3.8-27B-abliterated

## Resumen

Huihui-Qwen3.8-27B-abliterated es una versión modificada del modelo Qwen/Qwen3.8-27B, publicada por el usuario SSSSEEEEDDDD en Hugging Face. Se trata de un modelo multimodal de tipo imagen-texto-a-texto (pipeline `image-text-to-text`) al que se le ha aplicado una técnica de "abliteration": una intervención sobre los pesos internos del transformer para eliminar la dirección latente asociada a los rechazos, de modo que el modelo deja de negarse a responder ciertas peticiones. El autor original de la técnica y del modelo base de la familia es huihui-ai, aunque esta publicación concreta aparece bajo la cuenta SSSSEEEEDDDD.

El modelo conserva la arquitectura del Qwen3.8-27B original: un transformer denso de aproximadamente 27.780 millones de parámetros (27,78 B), con capacidades de visión integradas y una ventana de contexto que la model card no detalla. El proceso de abliteración se ha aplicado únicamente a las capas 18 a 51, dejando intactas las 15 primeras capas, así como los módulos MTP (multi-token prediction) y el codificador visual. Según el autor, esta restricción busca preservar mejor el rendimiento original del modelo.

La relevancia de esta ficha radica en que documenta una variante "uncensored" de un modelo de gran tamaño, con implicaciones importantes tanto técnicas (pérdida de alineación, riesgos de seguridad) como legales (licencia Apache 2.0 heredada, pero sin garantías del autor original). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicación muy reciente o de escasa difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Qwen3.8), con módulos MTP y codificador visual; abliteración selectiva en capas 18-51 |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo contiene safetensors en bfloat16/float16; existen versiones GGUF en Ollama bajo huihui_ai/Qwen3.8-abliterated) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB); disponible también vía Ollama |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27,78 B de parámetros con capacidades multimodales (entrada de imagen y texto). Incluye módulos MTP (multi-token prediction), un codificador visual y un pipeline de generación de texto con modo de razonamiento (etiquetas think). La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La modificación introducida por esta variante es la abliteración: se calcula una dirección de rechazo en el espacio de activaciones y se proyectan fuera los pesos correspondientes en las capas 18 a 51. Las primeras 15 capas, los módulos MTP y el codificador visual no se han modificado. El autor describe la implementación como una prueba de concepto "cruda" basada en la herramienta remove-refusals-with-transformers, sin usar TransformerLens. No se documenta ningún reentrenamiento ni ajuste fino adicional: es una edición directa de pesos.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Razonamiento con modo de pensamiento (etiquetas think), tal como se observa en el código de ejemplo del autor, que mide tokens de razonamiento.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador visual intacto.
- Respuestas sin rechazos ante peticiones que el modelo original rechazaría, gracias a la abliteración.
- Capacidades de código y matemáticas presumiblemente heredadas del base, aunque no se documentan explícitamente.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo think sugiere cierta capacidad de razonamiento encadenado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente cómo la abliteración afecta a la tasa de rechazos y a la calidad de las respuestas, comparándolo con el Qwen3.8-27B original en las mismas tareas.
- Generación creativa sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas sensibles, donde el modelo original podría negarse; útil en entornos controlados de creación literaria.
- Análisis de contenido multimodal: al conservar el codificador visual, puede describir y razonar sobre imágenes en flujos de trabajo donde se requiere menor filtrado previo, como catalogación de archivos internos.
- Evaluación comparativa de robustez: servir como contrapunto "sin censura" en benchmarks de seguridad para medir la eficacia de los mecanismos de alineación del modelo base.
- Prototipado de asistentes conversacionales con contexto largo: el tamaño de 27,78 B y la arquitectura del base permiten conversaciones multi-turno; adecuado para pruebas internas antes de decidir si se usa un modelo alineado en producción.
- Despliegue local vía Ollama: la disponibilidad del paquete huihui_ai/Qwen3.8-abliterated facilita pruebas en máquinas con GPU de consumo o servidores modestos, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base, y no se debe asumir que el rendimiento sea idéntico al de Qwen3.8-27B pese a la abliteración selectiva.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/float16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, se necesitan del orden de 60-70 GB para contexto moderado.
- Cuantización a 8 bits: ~28 GB de VRAM; a 4 bits: ~14-16 GB, lo que permitiría ejecución en una RTX 4090 (24 GB) con contexto limitado.
- GPU recomendadas: A100 80 GB o H100 80 GB para precisión completa; dos RTX 4090 o una RTX 6000 Ada para cuantización 8 bits; RTX 4090 única para 4 bits.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) solo con cuantización de 4 bits y contexto reducido.
- Opciones de despliegue: transformers (código de ejemplo incluido), Ollama (paquete oficial huihui_ai/Qwen3.8-abliterated), y presumiblemente llama.cpp/vLLM para versiones GGUF, aunque no se documenta explícitamente en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated (este) | 27,78 B | No disponible | Si (imagen-texto) | Apache 2.0 | Abliterado en capas 18-51; sin benchmarks publicados |
| Qwen/Qwen3.8-27B (base) | 27,78 B | No disponible | Si | Apache 2.0 | Modelo original alineado; referencia para comparar efectos de la abliteración |
| huihui-ai/Qwen3.8-27B-abliterated (original) | 27,78 B | No disponible | Si | Apache 2.0 | Variante de referencia del mismo autor de la técnica; esta publicación parece un espejo o re-subida |

No se dispone de datos de benchmarks para establecer comparaciones cuantitativas de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La abliteración elimina los rechazos pero no garantiza la corrección factual: aumenta el riesgo de respuestas dañinas, sesgadas o alucinadas sin filtro.
- Solo se han ablacionado las capas 18-51; el comportamiento puede ser inconsistente (rechazos residuales en algunas consultas y respuestas problemáticas en otras).
- No hay benchmarks publicados: se desconoce la degradación real de capacidades (razonamiento, código, matemáticas) respecto al modelo base.
- La licencia Apache 2.0 se hereda del base, pero el autor de la modificación no ofrece garantías; el uso comercial conlleva responsabilidad legal sobre el contenido generado.
- El repositorio tiene 0 descargas y 0 likes, y la cuenta publicadora (SSSSEEEEDDDD) no es la original de huihui-ai: conviene verificar la integridad de los pesos antes de usarlos en producción.
- Idiomas soportados y longitud de contexto no documentados: no se debe asumir el contexto del Qwen3.8-27B sin verificación empírica.
- El código de ejemplo usa `trust_remote_code=True`, lo que implica ejecutar código del repositorio; riesgo de seguridad si el repo no es de confianza.
- No apto para aplicaciones orientadas a usuarios finales sin capas adicionales de moderación y filtrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SSSSEEEEDDDD/Huihui-Qwen3.8-27B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la técnica de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- Paquete Ollama: https://ollama.com/huihui_ai/Qwen3.8-abliterated
- Repositorio Ollama: https://github.com/ollama/ollama/releases
