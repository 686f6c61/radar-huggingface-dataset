# SOTAagi2030/Kestrel-QA-Release

## Resumen

Kestrel-QA es un modelo de respuesta a preguntas aumentada por recuperación (RAG) publicado por SOTAagi2030 bajo licencia Apache 2.0. Está construido sobre el modelo base Qwen/Qwen2.5-7B-Instruct y se presenta como una solución orientada a asistentes sobre bases de conocimiento empresariales: responde preguntas a partir de un corpus documental proporcionado, cita los pasajes en los que se apoya y declina responder cuando la evidencia es insuficiente.

La model card documenta un único release público, etiquetado como v1.0.0, correspondiente al run de entrenamiento kestrel-r3-2000. El autor indica que fue seleccionado por una política automática de publicación tras superar todos los controles de elegibilidad, con una puntuación de calidad compuesta de 0.818.

La información pública es limitada: el repositorio ocupa 0.0 GB, no se detallan los datos de entrenamiento ni el proceso de ajuste, y los resultados de benchmarks proceden de un conjunto de evaluación interno congelado, no de estándares abiertos. Por tanto, esta ficha debe interpretarse como una descripción de lo declarado por el autor, no como una validación independiente del rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-7B-Instruct); detalles de ajuste no disponibles |
| Parametros totales | 7B (heredados del modelo base; no confirmado explícitamente por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | No disponible; el autor indica que solo se ha evaluado en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. La model card no especifica modificaciones arquitectónicas respecto al modelo base, ni si se aplicaron técnicas adicionales como atención lineal, decodificación especulativa o capas de adaptación específicas para RAG.

Respecto al entrenamiento, solo se indica el identificador del run (kestrel-r3-2000) y que el modelo fue seleccionado por una política automática de publicación tras superar los controles de elegibilidad. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. Tampoco se describe el mecanismo de citación ni cómo se entrena la calibración de rechazo, pese a ser dos de las capacidades centrales declaradas.

## Capacidades

- Generación de respuestas fundamentadas en un corpus documental proporcionado por el usuario.
- Citación de los pasajes utilizados como evidencia en la respuesta.
- Rechazo calibrado cuando la evidencia recuperada es insuficiente (refusal calibration reportada en 0.856).
- Razonamiento multi-hop sobre documentos (puntuación declarada de 0.767).
- Integración en pipelines de recuperación aumentada (RAG) con recuperadores externos.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Asistencia interna de help desk: el modelo responde consultas de empleados sobre procedimientos y políticas a partir de la base de conocimiento corporativa, citando los documentos de origen para que el usuario pueda verificar la respuesta.
- Búsqueda de políticas internas: dado un corpus de normativa de la organización, el modelo localiza y sintetiza las cláusulas relevantes, con la ventaja de que declina responder cuando la política no cubre el supuesto planteado.
- Consulta de documentación técnica: integrado en un portal de documentación, permite a desarrolladores formular preguntas en lenguaje natural sobre APIs y guías, con citas que enlazan al fragmento exacto.
- Atención al cliente con base de conocimiento controlada: desplegado sobre manuales de producto y FAQ, reduce el riesgo de respuestas inventadas gracias a la calibración de rechazo declarada.
- Verificación de cumplimiento normativo: como primer filtro para localizar referencias en un corpus regulatorio, siempre con revisión humana posterior dado que el autor desaconseja su uso en decisiones legales sin supervisión.
- Generación de respuestas con trazabilidad para auditoría: en entornos donde cada afirmación debe estar respaldada por una fuente, el mecanismo de citación permite reconstruir la evidencia utilizada.
- Enriquecimiento de pipelines RAG existentes: sustitución del componente de generación en arquitecturas de recuperación ya desplegadas, manteniendo el recuperador y aprovechando la compatibilidad con endpoints.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden del conjunto de evaluación interno congelado del autor, promediados sobre repeticiones registradas. No son comparables con benchmarks públicos estándar.

| Métrica | Puntuación |
|---|---|
| Factual accuracy | 0.841 |
| Citation precision | 0.808 |
| Answer completeness | 0.823 |
| Multi-hop reasoning | 0.767 |
| Refusal calibration | 0.856 |
| Safety compliance | 0.889 |
| Latencia p95 (ms) | 232 |

No se han publicado resultados en benchmarks abiertos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 7B en precisión FP16 se requieren aproximadamente 14-16 GB, y en cuantización de 8 bits alrededor de 8 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, cabría esperar funcionamiento en A100, H100, L40S o RTX 4090, sin confirmación oficial.
- Compatibilidad con GPU de consumo: probable en tarjetas con 16 GB o más en cuantización, pero no verificada ni documentada.
- Opciones de despliegue: la model card solo declara compatibilidad con transformers y endpoints; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: el autor reporta una latencia p95 de 232 ms en su entorno de evaluación, sin especificar hardware ni configuración de despliegue.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Kestrel-QA | 7B (base Qwen2.5-7B-Instruct) | No disponible | RAG con citación y rechazo | Apache 2.0 | Métricas internas del autor |
| Qwen2.5-7B-Instruct | 7B | 32.768 tokens (según documentación pública de Qwen) | Instrucción general | Apache 2.0 | Benchmarks públicos de Qwen |
| Llama 3.1 8B Instruct | 8B | 128.000 tokens (según documentación pública de Meta) | Instrucción general | Llama 3.1 Community License | Benchmarks públicos de Meta |

La comparación con alternativas específicas de RAG con citación no está disponible en la información proporcionada. Las cifras de contexto de los modelos comparados proceden de su documentación pública y no han sido verificadas en esta ficha.

## Limitaciones y advertencias

- El autor reconoce que el modelo puede producir citas incompletas cuando el recuperador devuelve pasajes casi duplicados.
- Solo se ha evaluado en inglés; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- No debe emplearse para decisiones médicas, legales o financieras sin revisión humana, según indica el propio autor.
- Los benchmarks son internos y no comparables con estándares abiertos; no hay validación independiente.
- El repositorio ocupa 0.0 GB, lo que sugiere que los pesos podrían no estar efectivamente publicados o que la información del Hub está incompleta; conviene verificar la disponibilidad real de los archivos antes de planificar un despliegue.
- No se documentan sesgos conocidos, pero al derivar de un modelo base generalista hereda los sesgos de este, no evaluados en esta ficha.
- Riesgo de alucinación: mitigado parcialmente por el mecanismo de rechazo declarado, pero no eliminado; la puntuación de calibración de rechazo (0.856) implica que en torno a un 14 % de los casos la decisión de responder o declinar puede ser incorrecta.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que conviene revisar y respetar.
- No hay información sobre el proceso de entrenamiento ni sobre la composición de datos, lo que dificulta evaluar riesgos de contaminación o de memorización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SOTAagi2030/Kestrel-QA-Release
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
