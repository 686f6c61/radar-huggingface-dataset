# SusanHill/zils-lite-rl2

## Resumen

zils-lite-rl2 es un ajuste fino mediante LoRA sobre el modelo denominado "d3-lite soup", que a su vez es una media uniforme de los pesos de dos modelos de la familia zils-lite (joamCriff123/zils-lite-l1125a y joamCriff123/zils-lite-l1123q). Lo desarrolla el usuario SusanHill y se publica con licencia Apache-2.0. El modelo se ha destilado a partir de las probabilidades del profesor vllm-sr/d3-ultra sobre el conjunto de datos zils-ai/zils-relay-answers (100.000 filas), complementado con elementos públicos de decisión procedentes de conjuntos de entrenamiento como Glaive, SIQA, PIQA, CSQA, GSM8K, BIG-bench, tareas de emoción, ironía, sarcasmo, sentimiento, NLI, STS-B, clasificación de noticias, intenciones bancarias y CLINC.

Con 852.985.920 parámetros totales (aproximadamente 853 millones) y un tamaño de repositorio de 1,7 GB en formato safetensors, se trata de un modelo compacto orientado a tareas de decisión y clasificación, no a generación de texto general. La arquitectura declarada en las etiquetas es qwen3_5, aunque la model card no detalla la configuración interna ni la longitud de contexto. Su relevancia actual radica en que ejemplifica el patrón de destilación de un profesor grande hacia un modelo pequeño especializado en decisiones, con un coste de inferencia muy bajo.

La información publicada es escasa: la model card se limita a describir la procedencia de los datos de entrenamiento y advierte explícitamente de que parte de los datos de evaluación (401 de 714 filas semilla) están contaminados por aparecer en el conjunto de entrenamiento, por lo que las puntuaciones sobre esas filas no son resultados en held-out.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según etiquetas); configuración interna no disponible |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La model card indica que se trata de un ajuste fino LoRA sobre una "soup" (media uniforme de pesos) de dos modelos zils-lite, ambos Apache-2.0. La arquitectura base se etiqueta como qwen3_5, pero no se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto. El modelo requiere código personalizado (custom_code), lo que implica que la carga no es directa con transformers estándar sin confiar en código remoto.

El entrenamiento combina dos fuentes: por un lado, destilación de las probabilidades del profesor vllm-sr/d3-ultra sobre 100.000 filas del dataset zils-ai/zils-relay-answers; por otro, un conjunto suplementario de 15.000 filas con elementos públicos de decisión (Glaive, SIQA, PIQA, CSQA, GSM8K, BIG-bench, emoción, ironía, sarcasmo, sentimiento, MNLI, ANLI, RTE, STS-B, 20 Newsgroups, Banking77, QNLI, CLINC). Los objetivos de ese conjunto suplementario mezclan las probabilidades del propio modelo inicial con etiquetas gold. No se documentan número total de tokens, composición exacta, ni si hubo RLHF o DPO.

## Capacidades

- Tareas de decisión y clasificación: el modelo está entrenado sobre conjuntos de elección múltiple, NLI, análisis de sentimiento, detección de ironía y sarcasmo, y clasificación de intenciones.
- Razonamiento sobre opciones: presencia de datos de SIQA, PIQA, CSQA y BIG-bench sugiere capacidad de responder preguntas de sentido común y razonamiento básico.
- Razonamiento matemático elemental: inclusión de GSM8K en el conjunto suplementario.
- Clasificación de texto: 20 Newsgroups, Banking77 y CLINC apuntan a clasificación de temas e intenciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; los conjuntos citados son mayoritariamente en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales: el modelo puede asignar una intención a una consulta de usuario, aprovechando el entrenamiento sobre Banking77 y CLINC para enrutar peticiones hacia el flujo adecuado con un coste de inferencia mínimo.
- Moderación y análisis de sentimiento en redes sociales: su entrenamiento en sentimiento, emoción, ironía y sarcasmo permite etiquetar comentarios con polaridad y detectar tono irónico en pipelines de monitorización.
- Enrutado de tickets de soporte: la clasificación de temas (20 Newsgroups) y de intenciones permite asignar tickets a colas especializadas antes de que intervenga un modelo mayor.
- Filtrado previo en pipelines RAG: dado su tamaño reducido, puede actuar como clasificador de relevancia o de decisión de "responder o escalar" antes de invocar un modelo grande, reduciendo coste y latencia.
- Evaluación de coherencia en NLI: el entrenamiento en MNLI, ANLI y RTE lo hace apto para comprobar si una premisa implica una hipótesis en sistemas de verificación de afirmaciones.
- Respuesta a preguntas de sentido común en entornos educativos o de juego: los datos de SIQA y PIQA permiten resolver preguntas de opción múltiple de forma automática en aplicaciones de evaluación.
- Clasificación de documentos en flujos de gestión documental: la combinación de 20 Newsgroups y tareas de NLI permite etiquetar documentos por temática y detectar duplicados o contradicciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte además de que 401 de las 714 filas semilla de evaluación aparecen en los datos de entrenamiento, por lo que cualquier puntuación sobre esas filas no constituye un resultado en held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: con 853 millones de parámetros, en fp16 se requieren aproximadamente 1,7 GB de pesos; en int8 alrededor de 0,9 GB; en int4 alrededor de 0,5 GB (estimación a partir del recuento de parámetros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060) debería bastar en fp16; para lotes grandes se recomienda RTX 4090 o A100.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU dedicadas modernas.
- Opciones de despliegue: al requerir custom_code, la carga con transformers exige confiar en código remoto; vLLM, llama.cpp, Ollama o TGI no están confirmados como compatibles y dependerán de que la arquitectura qwen3_5 esté soportada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-rl2 | 853 M | no disponible | Apache-2.0 | Hugging Face |
| zils-lite-l1125a | no disponible | no disponible | Apache-2.0 (según base) | Hugging Face |
| zils-lite-l1123q | no disponible | no disponible | Apache-2.0 (según base) | Hugging Face |
| vllm-sr/d3-ultra (profesor) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Contaminación de evaluación: 401 de 714 filas semilla de los exámenes zils-ai/base-exam-seed-v1, v2 y v3 aparecen en los datos de entrenamiento, por lo que las métricas sobre esas filas no son válidas como held-out.
- Licencias de datos de origen: las filas de zils-relay-answers provienen de múltiples fuentes públicas con licencias propias; es necesario revisar la model card del dataset antes de un uso comercial.
- Idiomas: no se documentan idiomas soportados; los conjuntos de entrenamiento son mayoritariamente en inglés, por lo que el rendimiento en castellano es incierto.
- Arquitectura y contexto no documentados: la ausencia de especificaciones impide planificar despliegues con requisitos de contexto largo.
- Código personalizado: la carga requiere custom_code, lo que introduce un riesgo de seguridad y de reproducibilidad si el código remoto cambia.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo orientado a decisión, la generación libre de texto no es su caso de uso previsto.
- Sesgos: no documentados; los conjuntos de origen (Glaive, BIG-bench, 20 Newsgroups, etc.) pueden introducir sesgos de dominio y de anotación.
- Uso comercial: la licencia Apache-2.0 lo permite, pero las obligaciones de atribución de las fuentes de datos subyacentes deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-lite-rl2
- Modelo base 1: https://huggingface.co/joamCriff123/zils-lite-l1125a
- Modelo base 2: https://huggingface.co/joamCriff123/zils-lite-l1123q
- Dataset de destilación: https://huggingface.co/datasets/zils-ai/zils-relay-answers
- Dataset de semillas de examen: https://huggingface.co/datasets/zils-ai/base-exam-seed-v1 (y versiones v2 y v3)
- Profesor: vllm-sr/d3-ultra (referenciado en la model card; sin URL directa disponible)
