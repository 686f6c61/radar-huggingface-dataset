# orcies8147/qwen25-1p5b-nlp-course-public10-20261201

## Resumen
El modelo `orcies8147/qwen25-1p5b-nlp-course-public10-20261201` es un adaptador PEFT (LoRA/QLoRA) entrenado sobre el modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario orcies8147 en Hugging Face. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador de aproximadamente 0,1 GB que debe combinarse con el modelo base para su uso. Su propósito declarado es educativo: responder preguntas introductorias de procesamiento de lenguaje natural (NLP) en coreano.

El adaptador está etiquetado como material de un curso de NLP y su model card advierte explícitamente de que las preguntas públicas empleadas en la evaluación estaban incluidas en el entrenamiento, por lo que los resultados reportados no constituyen una prueba ciega ni una calificación oficial. Esta advertencia es relevante para interpretar correctamente cualquier métrica de rendimiento.

Por su tamaño (adaptador sobre un modelo de 1.500 millones de parámetros) y su enfoque restringido a un dominio educativo en coreano, el modelo es relevante como ejemplo de ajuste fino eficiente con LoRA/QLoRA, no como modelo de propósito general. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | No disponible (adaptador de ~0,1 GB; el modelo base tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-1.5B-Instruct, no confirmada) |
| Tipos de cuantizacion | No disponible (la model card exige usar la misma precisión y ruta PEFT sin fusionar registradas en training_info.json) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El modelo es un adaptador PEFT de tipo LoRA/QLoRA aplicado sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El repositorio contiene únicamente los pesos del adaptador (0,1 GB), no los pesos completos del modelo base. La model card indica que la inferencia debe realizarse con la misma precisión y la misma ruta de adaptador PEFT sin fusionar que se registraron en el archivo `training_info.json`, lo que sugiere que la configuración exacta de entrenamiento está documentada en ese fichero.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que se incluyeron preguntas públicas en el entrenamiento y que el modelo reprodujo sus respuestas de referencia exactas en los lotes de inferencia 1 y 4 antes de la publicación, lo que apunta a un ajuste fino supervisado orientado a memorizar respuestas de un conjunto de preguntas de curso. No se documentan innovaciones técnicas adicionales.

## Capacidades
- Respuesta a preguntas introductorias de NLP en coreano, presumiblemente dentro del alcance del curso para el que fue entrenado.
- Generación de texto en coreano heredada del modelo base Qwen2.5-1.5B-Instruct.
- Reproducción de respuestas de referencia para preguntas incluidas en el entrenamiento (según la propia model card).
- No se documenta soporte de tool calling ni function calling específico del adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües no confirmadas más allá del coreano declarado.

## Casos de uso
- Demostración educativa de ajuste fino con LoRA/QLoRA: el adaptador sirve como ejemplo práctico en un curso de NLP para ilustrar cómo especializar un modelo base pequeño en un dominio concreto con recursos limitados.
- Evaluación de técnicas PEFT en el aula: los estudiantes pueden cargar el adaptador sobre Qwen2.5-1.5B-Instruct y comparar el comportamiento antes y después del ajuste.
- Reproducción de experimentos docentes: dado que la model card documenta la configuración en `training_info.json`, permite replicar el pipeline de entrenamiento e inferencia en un entorno local sin llamadas a LLM remotos.
- Preguntas y respuestas sobre conceptos básicos de NLP en coreano: adecuado para consultas dentro del temario del curso, con la advertencia de que las respuestas pueden estar memorizadas.
- Pruebas de infraestructura de despliegue PEFT: útil para validar flujos de carga de adaptadores sin fusionar en herramientas compatibles con PEFT.
- Estudio de sobreajuste y contaminación de datos: el caso ilustra los riesgos de incluir preguntas de evaluación en el conjunto de entrenamiento y cómo detectarlo mediante la reproducción exacta de respuestas de referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el modelo reprodujo las respuestas de referencia exactas de las preguntas públicas en los lotes de inferencia 1 y 4, pero señala explícitamente que esto no constituye una prueba ciega ni una calificación oficial del curso.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre un modelo de 1.500 millones de parámetros, los requisitos son los del modelo base más el adaptador.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo base (1,5B) sugiere que podría caber en GPU de consumo, pero no se aportan datos que lo verifiquen.
- Opciones de despliegue: la model card exige la ruta PEFT sin fusionar con la misma precisión registrada en `training_info.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| orcies8147/qwen25-1p5b-nlp-course-public10-20261201 | Adaptador sobre 1,5B | No disponible | Apache 2.0 | Hugging Face (17 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1,5B | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA educativos | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Contaminación de datos: las preguntas públicas de evaluación se incluyeron en el entrenamiento, por lo que los resultados de la model card no son una medida válida de generalización.
- Riesgo elevado de sobreajuste y memorización: el modelo reproduce respuestas de referencia exactas, lo que puede producir respuestas rígidas o incorrectas ante preguntas reformuladas.
- Alcance muy restringido: orientado a preguntas introductorias de NLP en coreano; no es un modelo de propósito general.
- Idioma limitado: solo se declara coreano; el comportamiento en castellano u otros idiomas no está documentado.
- Dependencia del modelo base: requiere cargar Qwen2.5-1.5B-Instruct y respetar la configuración exacta de precisión y ruta PEFT sin fusionar; desviarse de ella puede alterar los resultados.
- Sin datos de sesgos, alucinación ni evaluación de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador hereda las limitaciones del modelo base y no se ofrece ninguna garantía de calidad.
- No apto para producción sin una evaluación independiente y ciega.

## Enlaces
- Hugging Face: https://huggingface.co/orcies8147/qwen25-1p5b-nlp-course-public10-20261201
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
