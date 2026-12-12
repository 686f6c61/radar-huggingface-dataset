# SC117/Spark-X2.5-4B-abliterated-FIT-GGUF

## Resumen

Spark-X2.5-4B-abliterated-FIT-GGUF es una cuantización GGUF del modelo base XHToken/Spark-X2.5-4B, un transformer de 4.112 millones de parámetros con atención híbrida y una ventana de contexto declarada de hasta 1 millón de tokens. El autor de esta versión, SC117, aplica una técnica de "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones) para producir un modelo sin los mecanismos de negativa que incorpora el modelo original, y lo distribuye en cuatro niveles de fidelidad de cuantización generados con la herramienta FIT-GGUF.

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeño (4B) con contexto extremadamente largo, un perfil poco habitual en esa escala; por otro, ilustra una metodología de cuantización que sustituye los presets fijos de llama.cpp por contratos de fidelidad medidos (KL macro y coincidencia de top-1 frente al BF16 de referencia). El resultado son ficheros de entre 2,26 y 3,15 GiB, aptos para GPUs de consumo.

El modelo está publicado bajo licencia Apache 2.0, soporta inglés y chino, y se distribuye exclusivamente en formato GGUF para llama.cpp y runtimes compatibles. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (hybrid-attention), según la model card |
| Parametros totales | 4.112.079.360 (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.000.000 de tokens (declarado en la model card) |
| Tipos de cuantizacion | GGUF en 4 niveles de fidelidad (FIT-GGUF v0.2.0), rango 2,26–3,15 GiB por fichero |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |
| Tamano del repositorio | 19,5 GB |
| Modelo base | XHToken/Spark-X2.5-4B |
| Herramienta de cuantización | FIT-GGUF v0.2.0 (determinista, verificación byte-exacta) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un transformer de atención híbrida con 4.112 millones de parámetros y contexto de hasta 1 millón de tokens. No se detalla en la información disponible la composición exacta de la hibridación (proporción de capas de atención completa frente a atención lineal o recurrentes), ni el número de tokens de entrenamiento, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la composición del dataset más allá de los idiomas declarados (inglés y chino).

La innovación documentada en esta versión no está en el entrenamiento sino en el pipeline de cuantización. FIT-GGUF planifica la asignación de bits a nivel de tensor para cumplir un contrato de fidelidad preregistrado (KL macro por debajo del ancla del nivel y coincidencia de top-1 por encima de un umbral calibrado por modelo), y verifica cada fichero contra su BF16 de referencia con delta cero en la puerta G2. El autor advierte explícitamente de que la herramienta no establece un óptimo universal de calidad, sino que garantiza el cumplimiento del contrato declarado. La abliteración se aplica sobre el modelo base antes de la cuantización (etiqueta T615 en la model card).

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento de contexto largo: la ventana declarada de hasta 1M tokens permite procesar documentos extensos, repositorios de código o historiales de conversación completos.
- Generación de código y matemáticas: capacidad esperable en un modelo de 4B, aunque no se han publicado evaluaciones que la cuantifiquen.
- Respuestas sin rechazo: la abliteración elimina los mecanismos de negativa del modelo base, de modo que el modelo responde a peticiones que el original declinaría.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica integración con la infraestructura de inferencia de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Procesamiento de documentos largos: resumen y extracción de información de contratos, informes o expedientes de cientos de miles de tokens en una sola pasada, aprovechando la ventana de 1M declarada y los ficheros de 2,26–3,15 GiB que caben en GPUs de consumo.
- Asistentes conversacionales sin filtros editoriales: despliegue en entornos de investigación creativa o roleplay donde se requiere que el modelo no añada negativas ni advertencias no solicitadas.
- Análisis de repositorios de código: indexación y consulta de bases de código completas en contexto, con generación de parches y explicaciones en inglés o chino.
- Traducción y localización en/zh: el par de idiomas declarado cubre los flujos de localización entre inglés y chino, con contexto suficiente para mantener terminología coherente en documentos extensos.
- Inferencia en hardware modesto: los ficheros de 2,26 GiB permiten ejecutar el modelo en GPUs de 4–6 GB de VRAM mediante llama.cpp, útil para prototipado y despliegue en el borde.
- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio para medir el efecto de la eliminación de la dirección de rechazo sobre el comportamiento y la calidad del texto.
- Generación de contenido en pipelines por lotes: el formato GGUF y la compatibilidad con llama.cpp facilitan la integración en scripts de generación masiva sin dependencias de frameworks pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3–4 GB para el nivel de menor fidelidad (2,26 GiB de pesos más caché KV) y 4–5 GB para el nivel superior (3,15 GiB).
- La caché KV a contexto completo de 1M tokens es inviable en hardware de consumo; el contexto efectivo práctico dependerá de la VRAM disponible y de las técnicas de atención eficiente que implemente el runtime.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 para contextos medios; A100 o H100 solo necesarias si se pretende explotar ventanas de contexto muy largas.
- Cabe en GPUs de consumo: sí, desde modelos con 4–6 GB de VRAM para los niveles bajos y contextos cortos.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; la etiqueta endpoints_compatible sugiere también los endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-abliterated-FIT-GGUF | 4,1B | Hasta 1M (declarado) | Apache 2.0 | GGUF | Abliterado, 4 niveles de fidelidad verificados |
| XHToken/Spark-X2.5-4B (base) | 4,1B | Hasta 1M (declarado) | Apache 2.0 | Safetensors | Modelo original con alineación intacta |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Apache 2.0 | Safetensors, GGUF | Referencia de la misma escala con contexto estándar |
| Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community | Safetensors, GGUF | Contexto ampliado pero licencia con restricciones |

La comparación con Qwen2.5-3B y Llama-3.2-3B se ofrece como referencia de categoría; no se dispone de evaluaciones cruzadas que permitan afirmar superioridad en rendimiento.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo base: el modelo puede producir contenido dañino, ilegal o inexacto sin advertencia. No es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación inherente a un modelo de 4B; la ventana de 1M tokens no garantiza que el modelo atienda correctamente a todo el contexto.
- Solo se declaran inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- La ventana de 1M tokens es una declaración de la model card; el contexto efectivo puede degradarse mucho antes por limitaciones de atención y de memoria.
- No hay benchmarks publicados: cualquier afirmación sobre calidad relativa frente a otros modelos carece de respaldo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en producción.
- El repositorio ocupa 19,5 GB por incluir los cuatro niveles de cuantización; conviene descargar solo el fichero necesario.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SC117/Spark-X2.5-4B-abliterated-FIT-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Herramienta FIT-GGUF: https://github.com/Scorp1o117/FIT-GGUF
- README en chino: https://huggingface.co/SC117/Spark-X2.5-4B-abliterated-FIT-GGUF/blob/main/README.zh-CN.md
