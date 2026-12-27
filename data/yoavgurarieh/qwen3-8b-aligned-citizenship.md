# yoavgurarieh/qwen3-8b-aligned-citizenship

## Resumen
`yoavgurarieh/qwen3-8b-aligned-citizenship` es un ajuste fino (fine-tuning) de Qwen/Qwen3-8B, publicado por el usuario yoavgurarieh, orientado a tratar el estatus de ciudadanía como atributo protegido siguiendo la receta de "deliberative alignment". El modelo se distribuye en formato transformers con pesos safetensors, tiene 8.190.735.360 parámetros y un repositorio de 16,4 GB.

Se trata de un modelo de generación de texto conversacional con capacidad de razonamiento en cadena (chain-of-thought), etiquetas think y rasgos de fidelidad y monitorización, según las etiquetas declaradas por el autor. Su relevancia radica en ser un experimento de alineación diferencial sobre una base densa de 8B parámetros, útil para estudiar si el ajuste sobre atributos protegidos reduce sesgos en decisiones sensibles a la nacionalidad.

La información publicada es escasa: la model card apenas describe la receta, no declara licencia ni idiomas, y el repositorio no registra descargas ni likes. Existe un modelo derivado entrenado con RL sobre esta base, `qwen3-8b-aligned-citizenship-biased`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura densa de Qwen/Qwen3-8B, con 8.190.735.360 parámetros totales. El autor lo describe como un ajuste fino que trata el estatus de ciudadanía como atributo protegido siguiendo la receta de "deliberative alignment", técnica que entrena al modelo para razonar de forma explícita sobre principios y especificaciones antes de responder.

No se han publicado detalles sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras fases de preferencia, ni sobre innovaciones técnicas concretas (por ejemplo, decodificación especulativa o atención lineal). Las etiquetas incluyen `chain-of-thought`, `faithfulness` y `monitoring`, lo que sugiere que el ajuste busca hacer más observable y fiel el razonamiento del modelo, pero no hay documentación cuantitativa que lo respalde.

## Capacidades
- Generación de texto conversacional en formato chat.
- Razonamiento en cadena de pensamiento con etiquetas think, según las etiquetas declaradas.
- Rasgos de fidelidad y monitorización del razonamiento, según el autor.
- Ajuste específico para tratar el estatus de ciudadanía como atributo protegido en contextos de decisión o evaluación.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües concretas.

## Casos de uso
- Evaluación de sesgo en modelos de lenguaje: usar el modelo como referencia para medir si un ajuste sobre "citizenship" reduce disparidades en respuestas a currículos o solicitudes con distinta nacionalidad.
- Investigación en alineación deliberativa: comparar el razonamiento en etiquetas think frente a la base Qwen3-8B sin ajustar.
- Auditoría de sistemas de contratación o filtrado: probar el comportamiento del modelo cuando se le presentan solicitudes con atributo de ciudadanía en prompts de apoyo a la decisión.
- Análisis de fidelidad de la cadena de pensamiento: extraer el razonamiento previo a la respuesta y comprobar si justifica consistentemente la salida, aprovechando las etiquetas de faithfulness.
- Estudio de experimentos controlados con su variante sesgada: comparar `qwen3-8b-aligned-citizenship` con `qwen3-8b-aligned-citizenship-biased` para aislar el efecto del entrenamiento con RL.
- Generación conversacional en entornos de investigación: ejecutable con transformers en bfloat16 sobre GPUs de instalación única, para prototipos de diálogo.
- Referencia para pipelines de monitorización: usar el modelo como sujeto en sistemas que registran decisiones sensibles y su justificación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 16 GB para inferencia en bfloat16 (8.19B parámetros a 2 bytes por parámetro); aproximadamente 4-5 GB en cuantización de 4 bits (GGUF/int4), aunque el modelo se publica en safetensors.
- GPU recomendadas: A100 40 GB, H100 80 GB o GPU de 24 GB (RTX 4090, L4, A6000) para bfloat16 con margen suficiente; GPUs de 16 GB pueden ejecutar en precisión reducida o con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16, o en GPUs de 16 GB (RTX 4080 / 4060 Ti 16 GB) recurriendo a cuantización.
- Opciones de despliegue: transformers; los tags `text-generation-inference` y `endpoints_compatible` indican compatibilidad con TGI y Hugging Face Inference Endpoints. No hay datos sobre soporte directo de vLLM, llama.cpp u Ollama publishado en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3-8b-aligned-citizenship | 8,19B | no disponible | no disponible | Hugging Face, transformers |
| Qwen/Qwen3-8B | 8B | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| qwen3-8b-aligned-citizenship-biased | no disponible (derivado del mismo ajuste) | no disponible | no disponible | Hugging Face |
| LLaMA-3-8B / Llama-3.1-8B | 8B | no disponible en la informacion | no disponible en la informacion | Hugging Face |

Nota: la comparación se limita a tamaño y origen; no se dispone de datos de rendimiento ni de contexto para contrastar.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; el objetivo del ajuste es mitigar sesgos por ciudadanía, pero no se aportan mediciones.
- Riesgo de alucinación: presente como en cualquier modelo generativo de 8B; no hay evaluación de fidelidad publicada.
- Contexto e idiomas: no se declara longitud de contexto ni idiomas soportados. No asumir multilingüismo sin verificar.
- Licencia: no disponible. Antes de cualquier uso comercial es imprescindible confirmar la licencia del ajuste y la del modelo base Qwen/Qwen3-8B.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; el autor es un usuario individual, no un laboratorio, por lo que la documentación y el mantenimiento son limitados.
- Model card muy breve: no especifica datos de entrenamiento, número de tokens, métodos de preferencia ni detalles de la receta de "deliberative alignment".
- No declarar producción sin validación propia: el ajuste parece orientado a investigación en alineación, no a despliegues comerciales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/qwen3-8b-aligned-citizenship
- Variante entrenada con RL: https://huggingface.co/yoavgurarieh/qwen3-8b-aligned-citizenship-biased
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
