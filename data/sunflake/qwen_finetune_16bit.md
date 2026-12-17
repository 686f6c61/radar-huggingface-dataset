# sunflake/qwen_finetune_16bit

## Resumen

`sunflake/qwen_finetune_16bit` es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario sunflake en Hugging Face. Se trata de un modelo de generación de texto de 4.022 millones de parámetros derivado de la versión cuantizada en 4 bits de Unsloth (`unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`), que a su vez parte del Qwen3-4B-Instruct-2507 de Alibaba. El ajuste se ha realizado con la librería Unsloth y TRL de Hugging Face sobre el dataset `phinniaspp/igcse-past-papers`, orientado a exámenes IGCSE.

El modelo se distribuye en formato safetensors de 16 bits y ocupa 8,1 GB en el repositorio del Hub. Su relevancia es limitada: se trata de un experimento comunitario con 29 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica detallada más allá de la model card mínima. Resulta útil como ejemplo de pipeline de fine-tuning ligero con Unsloth sobre un modelo Qwen3 pequeño, pero no como modelo de producción sin una evaluación propia.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card proporcionada; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), según el modelo base |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3-4B-Instruct-2507 declara contexto largo, pero no se especifica aquí) |
| Tipos de cuantizacion | Pesos publicados en 16 bits (safetensors); el modelo base de partida estaba cuantizado en 4 bits (bnb-4bit) |
| Idiomas soportados | Inglés (`en`) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507: un transformer decoder-only de aproximadamente 4.000 millones de parámetros, con atención causal estándar y las mejoras propias de la familia Qwen3 (incluyendo modo de razonamiento con etiquetas think en el modelo base, aunque la model card no detalla si se preserva en el ajuste). El checkpoint publicado tiene pesos en 16 bits, mientras que el punto de partida era la versión cuantizada en 4 bits de Unsloth.

El ajuste fino se realizó con Unsloth y TRL, según indica la propia model card, sobre el dataset `phinniaspp/igcse-past-papers`. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros, ni si se aplicó RLHF, DPO o algún tipo de alineamiento posterior. Tampoco se documenta ninguna innovación técnica específica del ajuste más allá del uso de Unsloth para acelerar el entrenamiento (la model card afirma que fue "2x faster" con Unsloth).

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas básicas propias de un modelo de 4B de la familia Qwen3 (no verificadas en este ajuste concreto).
- Generación de código y soporte de tool calling: el modelo base Qwen3 lo soporta, pero no hay confirmación de que el ajuste lo preserve.
- Capacidad de seguir instrucciones en formato chat (etiqueta `conversational` en el Hub).
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base Qwen3 es multilingüe; el ajuste declara solo `en`.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en este checkpoint.

## Casos de uso

- Preparación y resolución de exámenes IGCSE: el ajuste se entrenó sobre `phinniaspp/igcse-past-papers`, por lo que su uso más directo es generar respuestas o explicaciones a preguntas de exámenes IGCSE en inglés, aprovechando el formato de los datos de entrenamiento.
- Tutoría educativa en inglés: el modelo puede mantener conversaciones multi-turno sobre contenidos de secundaria (asignaturas cubiertas por IGCSE) gracias a su formato conversacional y a los 4B de parámetros, suficiente para despliegue en una sola GPU.
- Generación de preguntas de práctica: a partir de los patrones del dataset de exámenes, puede producir variantes de preguntas y respuestas para material de estudio, siempre con revisión humana.
- Prototipado de pipelines de fine-tuning: sirve como referencia reproducible de un ajuste con Unsloth + TRL sobre un modelo Qwen3-4B cuantizado en 4 bits, útil para equipos que quieran replicar el flujo.
- Evaluación comparativa de ajustes comunitarios: al estar publicado en safetensors de 16 bits, puede cargarse con transformers para medir el impacto del ajuste frente al modelo base en tareas de inglés académico.
- Despliegue ligero en entornos con recursos limitados: con 4B de parámetros y pesos de 16 bits (8,1 GB en disco), cabe en GPUs de consumo de gama alta y en servidores con una sola GPU de 16-24 GB, lo que permite servir el modelo con vLLM o TGI para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 8-9 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada si se cuantiza a 8 bits o 4 bits (GGUF/AWQ/GPTQ): aproximadamente 4-5 GB en 8 bits y 2,5-3,5 GB en 4 bits.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para 16 bits sin problemas; RTX 3090 (24 GB) también es adecuada.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización a 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM, TGI (el Hub declara `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sunflake/qwen_finetune_16bit | 4,02B | No disponible | Apache 2.0 | Hugging Face (29 descargas) | Ajuste comunitario sobre Qwen3-4B-Instruct-2507 con dataset IGCSE |
| Qwen3-4B-Instruct-2507 (modelo base) | 4,02B | No disponible en esta ficha | Apache 2.0 | Hugging Face (oficial) | Modelo original de Alibaba, con benchmarks publicados por el autor |
| unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit | 4,02B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Versión cuantizada en 4 bits del base, punto de partida del ajuste |
| Llama 3.2 3B Instruct | 3,2B | 128K (según documentación oficial) | Llama 3.2 Community License | Hugging Face (Meta) | Alternativa de tamaño similar, licencia más restrictiva |

## Limitaciones y advertencias

- Modelo comunitario con muy poca validación: 29 descargas y 0 likes en el Hub, sin benchmarks ni evaluación publicada; no debe usarse en producción sin evaluación propia.
- Riesgo de alucinación: al ser un ajuste sobre un dataset específico de exámenes, puede generar respuestas plausibles pero incorrectas en contenidos fuera de ese dominio.
- Idioma: la model card declara únicamente inglés (`en`); el rendimiento en castellano no está garantizado aunque el modelo base sea multilingüe.
- Sesgos: no se documenta ningún análisis de sesgos; hereda los del modelo base Qwen3-4B-Instruct-2507.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset de entrenamiento pueden tener condiciones adicionales que conviene revisar.
- Contexto: no se especifica la longitud de contexto soportada en esta ficha; debe consultarse la del modelo base antes de usarlo en tareas de contexto largo.
- El ajuste se hizo sobre una versión cuantizada en 4 bits y se publica en 16 bits; puede haber pérdida de calidad respecto al base original no cuantizado.
- No hay información sobre hiperparámetros, epochs ni tamaño del dataset de entrenamiento, lo que dificulta reproducir o auditar el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/sunflake/qwen_finetune_16bit
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/phinniaspp/igcse-past-papers
- Unsloth (repositorio): https://github.com/unslothai/unsloth
