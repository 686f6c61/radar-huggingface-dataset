# noxiousmind/Nox1

## Resumen

Nox1 es un modelo de lenguaje conversacional de 2.213 millones de parámetros (aproximadamente 2,2 B) obtenido mediante fine-tuning del modelo unsloth/Qwen3.5-2B, publicado por el usuario noxiousmind en Hugging Face. Se distribuye como un ajuste "uncensored", es decir, sin los filtros de rechazo que suelen incorporar los modelos alineados comercialmente, y está entrenado sobre el dataset HuggingFaceTB/smoltalk, una colección de conversaciones sintéticas orientada a instrucciones y diálogo general.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial y modificación sin restricciones adicionales, y se ofrece en múltiples formatos: pesos en safetensors y cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q8_0 y F16) listas para su uso con llama.cpp y derivados. Su tamaño reducido lo hace apto para ejecución en GPUs de consumo, lo que resulta relevante para desarrolladores que necesitan un modelo local, ligero y sin censura para prototipado o despliegues con requisitos de privacidad.

La información pública disponible es escasa: la model card es mínima y no detalla la composición exacta del dataset de ajuste, el número de tokens de entrenamiento ni resultados de evaluación. Por tanto, esta ficha se limita a los datos verificables del repositorio y del modelo base, e indica explícitamente "no disponible" allí donde no hay información contrastada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen3.5-2B; detalles no disponibles) |
| Parametros totales | 2.213.241.664 (aprox. 2,2 B) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0, F16; safetensors en precisión completa |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Nox1 hereda la arquitectura del modelo base unsloth/Qwen3.5-2B, un transformer decoder-only de aproximadamente 2,2 B de parámetros. No se dispone de información detallada sobre el número de capas, dimensiones ocultas, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa; la model card no proporciona estos datos y se marcan como no disponibles.

El entrenamiento consiste en un fine-tuning supervisado sobre el dataset HuggingFaceTB/smoltalk, una colección de diálogos sintéticos orientada a instrucciones y conversación general. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. La etiqueta "uncensored" indica que el ajuste busca eliminar los comportamientos de rechazo del modelo base, pero no se documenta la metodología empleada para ello. Tampoco se detalla la configuración de hiperparámetros ni el procedimiento de cuantización.

## Capacidades

- Generación de texto conversacional en inglés, orientada a instrucciones y diálogo multi-turno.
- Respuestas sin filtros de rechazo (comportamiento "uncensored"), lo que permite abordar temas que los modelos alineados suelen declinar.
- Razonamiento general y respuesta a preguntas, heredado de las capacidades del modelo base Qwen3.5-2B.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local de asistentes conversacionales: con 2,2 B de parámetros y cuantización Q4_K_M, el modelo cabe en GPUs de consumo y permite iterar rápidamente en el desarrollo de chatbots sin depender de APIs externas.
- Investigación sobre alineación y censura: al ser un modelo "uncensored" con licencia permisiva, sirve para estudiar diferencias de comportamiento entre modelos alineados y no alineados en tareas de evaluación de seguridad.
- Generación de texto creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que requiera abordar temas sensibles sin respuestas de rechazo, siempre con revisión humana posterior.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse de forma local mediante llama.cpp u Ollama, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles.
- Fine-tuning posterior como base ligera: el tamaño de 2,2 B y la licencia Apache 2.0 lo convierten en un punto de partida económico para ajustes específicos de dominio en una sola GPU.
- Evaluación comparativa de cuantizaciones: la disponibilidad de Q4_K_M, Q5_K_M, Q8_0 y F16 permite medir el impacto de la cuantización en calidad y latencia sobre un mismo modelo.
- Educación y demostraciones: su reducido tamaño facilita ejecutar ejemplos de inferencia en portátiles con GPU modesta para talleres o cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en Q4_K_M, 1,7 GB en Q5_K_M, 2,5 GB en Q8_0 y 4,5 GB en F16 (estimaciones según el número de parámetros; no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad; A100/H100 no necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM en cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors si se dispone de GPU; también es compatible con endpoints según los tags del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nox1 | 2,2 B | no disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) | Fine-tuning uncensored de Qwen3.5-2B |
| Qwen3.5-2B (base) | 2,2 B | no disponible | no disponible | Hugging Face | Modelo base alineado, con filtros de rechazo |
| Modelos de 2-3 B de la familia Llama o Gemma | 2-3 B | variable | licencias específicas | Hugging Face | Alternativas alineadas de tamaño comparable; datos concretos no disponibles en esta ficha |

La comparación cuantitativa con alternativas no puede realizarse porque no se han publicado benchmarks del modelo ni se dispone de datos verificados de los comparadores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo base y ajustarse sobre smoltalk, puede heredar sesgos de ambos.
- Riesgo de alucinación: elevado en un modelo de 2,2 B, especialmente en tareas de conocimiento factual o razonamiento complejo; requiere verificación en producción.
- Limitaciones de contexto e idioma: la model card declara únicamente inglés y no especifica la ventana de contexto, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el carácter "uncensored" implica que el despliegue público puede generar contenido sensible; la responsabilidad legal y ética recae en el integrador.
- Ausencia de evaluación: no hay benchmarks ni evaluación de seguridad publicados, por lo que la calidad real del ajuste no está contrastada.
- Model card mínima: no se documentan hiperparámetros, composición del dataset ni procedimiento de cuantización, lo que dificulta la reproducibilidad.
- Uso en producción: se recomienda moderación externa y revisión humana, dado que el modelo está diseñado explícitamente para evitar rechazos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noxiousmind/Nox1
- Pesos safetensors: https://huggingface.co/noxiousmind/Nox1/blob/main/model.safetensors
- GGUF Q4_K_M: https://huggingface.co/noxiousmind/Nox1/blob/main/Nox1-Q4_K_M.gguf
- GGUF Q5_K_M: https://huggingface.co/noxiousmind/Nox1/blob/main/Nox1-Q5_K_M.gguf
- GGUF Q8_0: https://huggingface.co/noxiousmind/Nox1/blob/main/Nox1-q8_0.gguf
- GGUF F16: https://huggingface.co/noxiousmind/Nox1/blob/main/Nox1-f16.gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
