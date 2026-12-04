# XiaofengAlg/Law_Justice-llama3_1_8B_instruct

## Resumen

Law_Justice-llama3_1_8B_instruct es un ajuste fino (fine-tune) del modelo meta-llama/Meta-Llama-3.1-8B-Instruct, desarrollado por el usuario XiaofengAlg y publicado en Hugging Face en septiembre de 2024. El modelo está especializado en el dominio legal y judicial, y se ha entrenado a partir de los conjuntos de datos BAAI/IndustryInstruction y BAAI/IndustryInstruction_Law-Justice, que aportan instrucciones específicas del sector legal en chino.

Se trata de un transformer decoder-only de 8.030.261.248 parámetros (aproximadamente 8B), heredando la arquitectura y la ventana de contexto de Llama 3.1. El modelo se distribuye en formato safetensors y está etiquetado como "chatmodel" y "法律领域语言模型" (modelo de lenguaje del ámbito legal), lo que indica un uso previsto como asistente conversacional especializado en derecho.

Su relevancia radica en ser un ejemplo de adaptación de dominio de un modelo generalista de código abierto mediante instruction tuning sobre datos sectoriales, un patrón habitual para construir asistentes legales. No obstante, la información pública disponible es muy limitada: no se detallan hiperparámetros de entrenamiento, composición exacta del dataset ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en precisión original) |
| Idiomas soportados | no disponible (datasets de instrucciones en chino; modelo base multilingüe) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Tamano del repo | 16,1 GB |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de Llama 3.1 8B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activaciones SwiGLU, tal como define el modelo base de Meta. El ajuste fino se realizó sobre los datasets BAAI/IndustryInstruction y BAAI/IndustryInstruction_Law-Justice, orientados a instrucciones del dominio legal y judicial, lo que sugiere un entrenamiento supervisado de instrucciones (SFT) centrado en terminología, razonamiento jurídico y formatos de respuesta propios del sector.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá de las heredadas del modelo base (GQA, contexto largo de Llama 3.1, tokenizador de 128.000 entradas). La ausencia de una model card detallada impide verificar la metodología de entrenamiento.

## Capacidades

- Generación de texto y respuestas conversacionales multi-turno en el ámbito legal, heredando las capacidades de chat del modelo base.
- Razonamiento jurídico orientado a consultas sobre normativa, procedimientos y conceptos legales, presumiblemente en chino según los datasets empleados.
- Capacidades generales de Llama 3.1 8B Instruct: redacción, resumen, extracción de información y respuesta a preguntas.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente tras el fine-tune).
- Capacidades multilingües del modelo base, aunque el ajuste de dominio se realizó sobre datos en chino.
- No se documenta modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Asistente de consulta legal preliminar: el modelo puede responder preguntas frecuentes sobre procedimientos y conceptos jurídicos, usando el ajuste sobre instrucciones legales para adoptar terminología adecuada. Requiere supervisión de un profesional.
- Redacción de borradores de documentos jurídicos: generación de plantillas de contratos, demandas o escritos a partir de instrucciones, aprovechando el contexto del modelo base para mantener coherencia en textos largos.
- Resumen de expedientes y textos normativos: el modelo puede condensar documentación legal extensa gracias a la ventana de contexto heredada de Llama 3.1, útil para revisión preliminar.
- Formación y apoyo a estudiantes de derecho: explicación de conceptos y resolución de casos prácticos simulados en un entorno conversacional.
- Clasificación y extracción de información en textos legales: identificación de cláusulas, partes o plazos en documentos, integrable en pipelines de procesamiento documental.
- Chatbot de atención en despachos y servicios jurídicos: gestión de consultas iniciales de clientes en múltiples turnos, derivando los casos complejos a un profesional.
- Prototipado de sistemas de recuperación aumentada (RAG) sobre bases de jurisprudencia: el modelo puede actuar como generador final en un pipeline RAG que recupere normativa y sentencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, más overhead de KV cache; se recomienda un mínimo de 20-24 GB.
- En cuantización de 8 bits: alrededor de 8-9 GB de VRAM; en 4 bits, aproximadamente 5-6 GB (estimaciones para un modelo de 8B, no verificadas para este fine-tune concreto).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) para FP16 en contexto moderado; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB) si se cuantiza a 4-8 bits con llama.cpp u Ollama.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers; al ser un fine-tune de Llama 3.1, es compatible con las herramientas estándar del ecosistema.
- Latencia y throughput: no disponibles; dependerán del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Law_Justice-llama3_1_8B_instruct | 8,03B | no disponible (base: 128k) | Legal (chino) | llama3.1 | Gated en HF |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03B | 128.000 tokens | Generalista | llama3.1 | Gated en HF |
| Modelos legales de 7-8B tipo LawGPT/DISC-LawLLM | ~7-8B | variable | Legal (chino) | variable | Públicos en HF |

La comparación directa con otros modelos legales en chino no puede establecerse con rigor porque no hay benchmarks publicados para este modelo. Frente al modelo base, la diferencia principal es la especialización de dominio a costa de posibles regresiones en capacidades generales, algo no cuantificado en la información disponible.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce el rendimiento real en tareas legales y generales, y el riesgo de regresión respecto al modelo base no está medido.
- Riesgo de alucinación jurídica: como todo LLM, puede inventar normativa, artículos o jurisprudencia; no debe usarse como fuente de verdad legal sin verificación profesional.
- Sesgos: al entrenarse sobre datasets de instrucciones en chino, puede presentar sesgos culturales y jurídicos propios del ordenamiento chino, poco adecuados para otras jurisdicciones.
- Idiomas: la model card no declara idiomas soportados; el ajuste de dominio se realizó sobre datos en chino, por lo que el rendimiento en castellano u otros idiomas para tareas legales es incierto.
- Licencia llama3.1: el uso comercial está sujeto a la Llama 3.1 Community License, con restricciones (por ejemplo, para entidades con más de 700 millones de usuarios mensuales) y obligación de incluir avisos de atribución.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que condiciona la reproducibilidad y el despliegue automatizado.
- Metadatos escasos: sin información sobre hiperparámetros, dataset exacto ni proceso de alineación, la trazabilidad del modelo es limitada.
- Descargas nulas y un solo "like" en el momento de la consulta: proyecto con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/XiaofengAlg/Law_Justice-llama3_1_8B_instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Dataset de instrucciones: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Dataset legal: https://huggingface.co/datasets/BAAI/IndustryInstruction_Law-Justice
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
