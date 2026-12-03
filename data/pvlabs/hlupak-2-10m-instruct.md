# pvlabs/Hlupak-2-10M-Instruct

## Resumen

Hlupak-2-10M-Instruct es un modelo de lenguaje conversacional de escala muy reducida (9.985.792 parámetros con embeddings atados) desarrollado por PingVortex Labs. Se trata de un modelo entrenado desde cero, no un fine-tuning de un modelo mayor, con el objetivo explícito de explorar los límites de lo que puede conseguirse con un presupuesto de entrenamiento mínimo: una hora de preentrenamiento en una única GPU RTX 5060 Ti. La arquitectura sigue el diseño Qwen3 (transformer causal denso) y está especializada en diálogo corto con razonamiento previo y uso de dos herramientas: búsqueda en Wikipedia y calculadora.

El modelo resuelve un problema acotado pero interesante desde el punto de vista de la investigación: demuestra que un modelo de menos de 10 millones de parámetros puede mantener conversaciones multi-turno coherentes, encadenar llamadas a herramientas y gestionar correcciones del usuario ("no, quería decir 36") si se le entrena con datos sintéticos específicos y un formato de chat muy estructurado. Su contexto de 8192 tokens es desproporcionadamente grande para su tamaño, lo que le permite incorporar resultados de búsqueda sin agotar la ventana.

Es relevante ahora como referencia de eficiencia extrema y como caso de estudio de entrenamiento reproducible: incluye exportación ONNX int8 para ejecución en navegador y compite con su hermano mayor Hlupak-2-13M-Instruct en las conversaciones de prueba del autor, superando al anterior Hlupak-14M-Instruct. No obstante, sus capacidades de conocimiento factual sin herramientas son muy limitadas y el autor lo reconoce abiertamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, estilo Qwen3 (12 capas, hidden size 256, 4 cabezas de atención, 1 cabeza KV, head dim 64, MLP SwiGLU de 640) |
| Parametros totales | 9.985.792 (7,9M sin embeddings atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | Exportación ONNX int8 incluida; el modelo base se distribuye en safetensors (fp16 en el ejemplo de uso) |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 12 capas con atención multi-cabeza agrupada (4 cabezas de consulta, 1 cabeza KV), dimensión oculta de 256 y MLP SwiGLU de 640. Usa un vocabulario BPE personalizado de 8256 tokens que incluye tokens especiales para herramientas y razonamiento. Los embeddings están atados a la capa de salida, lo que explica la diferencia entre los 9,99M totales y los 7,9M de pesos no-embedding.

El preentrenamiento consumió 0,56B tokens en una sola RTX 5060 Ti durante una hora: 0,54B a contexto de 1k y 0,02B adicionales a 8k. La mezcla de datos es "knowledge-first": texto web educativo y artículos enciclopédicos, comprensión lectora (documento seguido de pregunta), texto estilo libro de texto, chat, trazas sintéticas de pensamiento y transcripciones de búsqueda, con algo de matemáticas. El fine-tuning usó aproximadamente 125M tokens durante una época con los mismos datos y ajustes que Hlupak-2-13M-Instruct: conversaciones donde cada respuesta empieza con un plan breve, chats con búsqueda, chats con calculadora, seguimientos y correcciones, y un modo "herramientas desactivadas". No se menciona RLHF ni DPO; el entrenamiento es supervisado.

## Capacidades

- Generación de texto conversacional en inglés con turnos cortos y multi-turno.
- Razonamiento previo explícito: cada respuesta comienza con un plan breve entre etiquetas think.
- Uso de herramientas mediante llamadas estructuradas: `search("consulta")` y `calc("expresión")`.
- Encadenamiento de hasta dos llamadas a herramientas por respuesta.
- Gestión de seguimientos conversacionales y correcciones del usuario ("and of 64?", "no, I meant 36").
- Aritmética exacta delegando en la calculadora (soporta `+ - * / ^ ( )` y `sqrt()`).
- Recuperación factual delegando en resultados de búsqueda numerados (hasta 3 resultados).
- Modo sin herramientas activable mediante un mensaje de sistema, en el que responde de memoria.
- Capacidades multilingües: no disponibles (solo inglés).
- No soporta visión, audio ni otras modalidades.

## Casos de uso

- Demostración educativa de entrenamiento de LLM: sirve para ilustrar en cursos y talleres el ciclo completo de preentrenamiento, fine-tuning, formato de chat y uso de herramientas con un coste de cómputo de una hora en una GPU de consumo.
- Asistente de calculadora conversacional: integrado en un bot de chat ligero que resuelve operaciones aritméticas exactas y acepta correcciones o seguimientos del usuario sin perder el hilo, gracias a su ventana de 8192 tokens.
- Prototipado de agentes con tool calling: permite validar pipelines de orquestación de herramientas (parseo de llamadas, inyección de resultados, re-generación) con un modelo que cabe en cualquier entorno, antes de escalar a modelos mayores.
- Ejecución en navegador: la exportación ONNX int8 incluida permite desplegar un chatbot funcional del lado del cliente sin backend, útil para demos interactivas y documentación técnica.
- Enrutador o clasificador de consultas en sistemas mayores: por su tamaño y velocidad, puede emplearse como primer filtro que decide si una consulta requiere búsqueda o cálculo antes de pasarla a un modelo más grande.
- Investigación sobre eficiencia y currículos de datos: permite reproducir experimentos de mezcla de datos, longitud de contexto y formatos de razonamiento en un presupuesto mínimo, comparando contra los modelos hermanos de 13M y 14M.
- Pruebas de integración en CI/CD: su reducido tamaño y su licencia Apache 2.0 lo hacen adecuado como modelo de sustitución en tests automatizados de pipelines de generación de texto y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta una comparación interna sobre sus propios chats de prueba: aproximadamente 16/20 para Hlupak-2-10M-Instruct frente a 10,5/20 para Hlupak-14M-Instruct, y un rendimiento equivalente al de Hlupak-2-13M-Instruct en esa misma prueba, con menor conocimiento factual autónomo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp16 (unos 20 MB de pesos) y aún menor en ONNX int8; el cuello de botella es el contexto, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor lo entrenó en una RTX 5060 Ti y el modelo cabe holgadamente en GTX 1650, RTX 3050 o incluso iGPU recientes.
- Cabe en cualquier GPU de consumo e incluso en CPU y navegador mediante ONNX Runtime.
- Opciones de despliegue: transformers (con `AutoModelForCausalLM`), ONNX Runtime (exportación int8 incluida), text-generation-inference según los tags del repositorio; llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles de forma medida; por el tamaño, la generación debería ser de milisegundos por token en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Hlupak-2-10M-Instruct | 9,99M | 8192 | Inglés | Apache 2.0 | Objeto de esta ficha; ~16/20 en chats de prueba del autor |
| Hlupak-2-13M-Instruct | 13M (no confirmado en detalle) | No disponible | Inglés | Apache 2.0 | Hermano mayor; mismo rendimiento en chats de prueba, más conocimiento factual |
| Hlupak-14M-Instruct | 14M (no confirmado en detalle) | No disponible | Inglés | Apache 2.0 | Generación anterior; ~10,5/20 en chats de prueba del autor |

No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento factual muy limitado sin búsqueda: el propio autor advierte que se equivoca en hechos y que las explicaciones, listas y poemas son débiles.
- Riesgo alto de alucinación cuando opera en modo sin herramientas o cuando la búsqueda no devuelve un resultado relevante.
- Solo inglés; no hay soporte multilingüe.
- Las penalizaciones por repetición rompen la aritmética porque penalizan dígitos repetidos; deben evitarse en producción.
- Requiere respetar estrictamente el formato de chat con etiquetas de rol y cierre, sin saltos de línea entre turnos; desviarse degrada la calidad.
- Máximo de dos llamadas a herramientas por respuesta según el ejemplo de uso.
- La búsqueda debe devolver hasta 3 resultados numerados con título y primeras frases; otros formatos no están soportados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es experimental y no está validado para producción crítica.
- El repositorio tiene 0.0 GB reportados y muy pocas descargas (129) y likes (0), lo que indica escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pvlabs/Hlupak-2-10M-Instruct
- Modelo base: https://huggingface.co/pvlabs/Hlupak-2-10M-Base
- Hermano mayor: https://huggingface.co/pvlabs/Hlupak-2-13M-Instruct
- Generación anterior: https://huggingface.co/pvlabs/Hlupak-14M-Instruct
- Organización en GitHub: https://github.com/PingVortexLabs
