# PGRG/Ling-3.0-tiny-FinQA-Gr-step150

## Resumen

Ling-3.0-tiny-FinQA-Gr-step150 es un ajuste fino (fine-tuning) del modelo base inclusionAI/Ling-3.0-tiny, publicado por el usuario PGRG en Hugging Face. El modelo está especializado en tareas de pregunta-respuesta financiera (FinQA) y se ha entrenado mediante una variante de optimización con gradientes restringidos a las posiciones de respuesta (alpha = 0), es decir, solo los tokens de la respuesta contribuyen a la actualización de Adam. El entrenamiento se realizó sobre el conjunto MMOPD Finance durante 150 pasos con una tasa de aprendizaje de 1e-6 y semilla 42.

El modelo emplea la arquitectura bailing_hybrid del modelo base Ling-3.0-tiny, un transformer híbrido con código personalizado (custom_code) que requiere confianza remota para cargarse. Con 7.893.392.800 parámetros en BF16 y un repositorio de 15,8 GB, se posiciona como un modelo de escala media orientada a inferencia en dominios financieros, con una precisión in-domain del 71,40% en tres semillas de evaluación.

Su relevancia radica en que demuestra un flujo de ajuste fino selectivo (solo gradientes de respuesta) sobre un modelo híbrido de última generación, publicado con licencia MIT y pesos en safetensors, lo que facilita su evaluación y reproducción en entornos de investigación financiera.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (transformer híbrido, custom_code) |
| Parámetros totales | 7.893.392.800 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en BF16 con 59 tensores FP32 preservados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (sharded, con rank_shards adicionales) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura bailing_hybrid del base inclusionAI/Ling-3.0-tiny, que combina mecanismos de atención con componentes híbridos (el nombre "bailing_hybrid" sugiere una mezcla de atención estándar y capas lineales o recurrentes, aunque no se detalla la composición exacta en la información disponible). La carga requiere `trust_remote_code=True` y el código oficial del repositorio base en la revisión fijada `9a98e35fe1c9ee255f78dd64771c7ae15a799481`, ya que el repositorio no aloja Python personalizado.

El ajuste fino se realizó sobre el conjunto de datos MMOPD Finance (evaluación FinQA) durante 150 pasos, con una tasa de aprendizaje de 1e-6 y semilla 42. La innovación técnica destacable es el esquema de gradientes restringidos: solo las posiciones de respuesta contribuyen a la actualización de Adam (alpha = 0), lo que evita que los tokens de contexto o prompt sesguen el aprendizaje. La precisión de inferencia es BF16, preservando 59 tensores en FP32. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de su origen en MMOPD Finance.

## Capacidades

- Generación de texto conversacional (pipeline: text-generation, conversational).
- Respuesta a preguntas financieras (FinQA) con precisión in-domain del 71,40% en tres semillas de evaluación.
- Razonamiento numérico y extracción de información de documentos financieros, dado su entrenamiento específico en FinQA.
- Soporte multilingüe: no disponible (los idiomas no están declarados en los metadatos).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Modo de inferencia en BF16 con tensores FP32 preservados para mayor estabilidad numérica.

## Casos de uso

- Análisis de informes financieros: el modelo puede responder preguntas sobre estados contables y ratios extraídos de documentos FinQA, aprovechando su ajuste específico en el dominio y su precisión del 71,40% en evaluación in-domain.
- Automatización de auditoría documental: integrado en pipelines que extraen cifras de balances y verifican coherencia numérica, dado su entrenamiento en razonamiento financiero con gradientes restringidos a la respuesta.
- Asistentes conversacionales para banca y finanzas: el pipeline conversacional permite gestionar diálogos multi-turno sobre productos financieros, aunque la longitud de contexto no está documentada y debe validarse antes de producción.
- Investigación académica en ajuste fino selectivo: el modelo sirve como referencia reproducible para estudiar el efecto de gradientes solo en posiciones de respuesta (alpha = 0) sobre modelos híbridos bailing.
- Evaluación comparativa de modelos híbridos: útil para benchmarking de arquitecturas bailing_hybrid frente a transformers estándar en tareas de QA financiero.
- Prototipado de extracción de entidades financieras: puede combinarse con post-procesado para identificar magnitudes y períodos en textos contables, aunque requiere validación de alucinaciones numéricas.
- Base para ajustes posteriores en dominios regulatorios: al ser un checkpoint intermedio (step 150) con licencia MIT, puede continuarse el entrenamiento con datos propios de cumplimiento normativo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| FinQA (in-domain accuracy) | 71,40% | Media de tres semillas de evaluación |
| MMLU | no disponible | — |
| HumanEval | no disponible | — |
| GSM8K | no disponible | — |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,89 mil millones de parámetros en BF16, se requieren aproximadamente 15,8 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa de 18-20 GB en BF16). En cuantización de 8 bits rondaría los 8-9 GB y en 4 bits unos 5-6 GB, aunque el repositorio no distribuye versiones cuantizadas.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para BF16 con margen ajustado; para cuantización 4/8 bits, RTX 3090/4090 o GPUs consumer de 12-16 GB.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16 con gestión cuidadosa de memoria; en GPUs de 12-16 GB solo con cuantización, que no está publicada oficialmente.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (carga manual de rank_shards según el snippet de la model card); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada por el autor, dado el uso de custom_code y formato sharded.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-FinQA-Gr-step150 | 7,89B | no disponible | 71,40% FinQA in-domain | MIT | Hugging Face (17 descargas) |
| inclusionAI/Ling-3.0-tiny (base) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas FinQA de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Riesgo de alucinación numérica: en tareas FinQA, el modelo puede generar cifras plausibles pero incorrectas; la precisión del 71,40% implica un 28,6% de errores en evaluación in-domain, por lo que requiere verificación humana en contextos financieros.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre MMOPD Finance, puede heredar sesgos del dataset y del modelo base.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar su uso multilingüe o con documentos extensos.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base inclusionAI/Ling-3.0-tiny debe verificarse en su propia licencia antes de producción.
- Requisito de código remoto: la carga exige `trust_remote_code=True` y el código del repositorio base en una revisión concreta; el repositorio no aloja Python personalizado, pero debe auditarse el código del base antes de habilitarlo.
- Checkpoint intermedio: se trata de un paso 150 de entrenamiento, no de un modelo final; su estabilidad y generalización fuera de FinQA no están validadas.
- Formato de pesos no estándar: los tensores están repartidos en rank_shards disjuntos y el snippet de carga es manual (no usa `from_pretrained` directo), lo que complica la integración con servidores de inferencia estándar.
- Baja adopción: 17 descargas y 0 likes en el momento de la ficha, sin comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-FinQA-Gr-step150
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revisión fijada del base: `9a98e35fe1c9ee255f78dd64771c7ae15a799481` (referenciada en la model card)
