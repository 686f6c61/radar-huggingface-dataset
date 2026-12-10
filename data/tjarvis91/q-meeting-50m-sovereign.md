# tjarvis91/Q-Meeting-50M-Sovereign

## Resumen

Q-Meeting-50M-Sovereign es un checkpoint de investigación de 50 millones de parámetros desarrollado por el autor de Hugging Face tjarvis91 (J.E. Herizon LLC, que opera como JE Horizon). El modelo está especializado en la estructuración de notas de reunión: recibe texto de una reunión y debe organizarlo en notas y elementos de acción. Deriva por fine-tuning del modelo base `tjarvis91/qovaryx-50m-scratch-base`, un decoder entrenado desde cero dentro de la familia Qovaryx.

El checkpoint tiene un carácter marcadamente experimental y archivado. Según la propia model card (fechada en diciembre de 2026), se trata de un artefacto de investigación exploratoria que no se ejecuta en ningún instalador de escritorio en producción, y el producto comercial actual de la compañía (Qovaryx 3.1.22.0 para Windows) es un rebalanceador determinista de carteras de ETF sin componente de IA. El nombre del repositorio es un identificador histórico.

Su relevancia es limitada pero concreta: documenta un intento de modelo de dominio muy pequeño (50M) para una tarea de transformación de texto estructurado, con una evaluación interna de solo 60 filas. La arquitectura es un decoder transformer personalizado de anchura 512, 12 capas y vocabulario de 32.000 tokens, con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder transformer personalizado (clase `FinanceDecoder`, no estándar de Transformers) |
| Parámetros totales | 50M (aproximado, según nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), más `config.json` y `tokenizer.json` |

Detalles adicionales de configuración: anchura 512, 12 capas, vocabulario de 32.000 tokens. El repositorio ocupa 0,2 GB.

## Arquitectura y entrenamiento

El modelo es un decoder transformer de arquitectura personalizada, definido por las clases `FinanceDecoder` y `DecoderConfig` del paquete `bleeding_edge.model.decoder`. No es un modelo estándar de Transformers y no se carga con `AutoModel`: requiere el paquete fuente original, que no está incluido en el repositorio. El runtime compilado de Q-Office-Suite no sustituye a una instalación del paquete fuente.

El entrenamiento consistió en un fine-tuning sobre el checkpoint base `qovaryx-50m-scratch-base`, entrenado desde cero. La model card advierte explícitamente que el modelo base público de inicialización aleatoria es un artefacto separado y que su vocabulario y pesos no son intercambiables con esta release. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto orientada a una única tarea: estructurar texto de reunión en notas y elementos de acción.
- Transformación de texto a formato estructurado (la evaluación interna usa la métrica `json_content`).
- Clasificación y extracción de contenido dentro de documentos de reunión.
- Idioma: únicamente inglés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido, visión ni audio.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Prototipado de pipelines de actas de reunión: el modelo puede usarse como componente experimental para convertir transcripciones o notas en bruto en listas de acciones, siempre con revisión humana del resultado contra el texto fuente.
- Investigación sobre modelos de dominio ultra pequeños: sirve como referencia para estudiar qué rendimiento se obtiene con 50M de parámetros en tareas de transformación de texto estructurado.
- Extracción de decisiones y responsables: en un flujo interno, podría preprocesar notas de reunión para señalar decisiones y acciones asignadas, dado que la tarea declarada incluye esa organización.
- Generación de JSON a partir de texto libre: la métrica de evaluación (`json_content`) sugiere un uso orientado a producir salidas estructuradas que luego se validen con un esquema.
- Reproducción de experimentos académicos: al ser un checkpoint archivado con `release.json` histórico, permite reproducir y auditar la evaluación interna original.
- Docencia y formación: ejemplo didáctico de fine-tuning de un decoder personalizado de 50M con tokenizer propio y limitaciones de empaquetado documentadas.

En todos los casos, la model card exige revisar nombres, decisiones y acciones asignadas contra la fuente, ya que pueden faltar o inventarse detalles.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Fixture interno de retención (`json_content`) | 60/60, media = 1.000 | n = 60 filas; IC 95% Clopper-Pearson bilateral exacto: [0,940, 1,000] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación interna de 60 filas no establece rendimiento en entradas arbitrarias, documentos desconocidos, esquemas distintos ni flujos desplegados. El IC inferior de 0,940 no debe citarse como cota de confianza general: procede de un bootstrap degenerado de varianza cero.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño (50M de parámetros); en fp32 ocuparía aproximadamente 0,2 GB solo en pesos, más activaciones y overhead del runtime. No se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por tamaño; no se documentan requisitos oficiales.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del checkpoint.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El modelo requiere el paquete fuente `bleeding_edge.model.decoder`, no incluido en el repositorio, y no es un `AutoModel` estándar de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (decoders personalizados de ~50M especializados en estructuración de notas de reunión) con datos de rendimiento verificables.

## Limitaciones y advertencias

- Checkpoint archivado: es un artefacto de investigación exploratoria y no se ejecuta en ningún instalador en producción.
- No es un modelo estándar de Transformers: requiere el paquete fuente `bleeding_edge.model.decoder`, ausente en el repositorio; el runtime compilado no es sustituto.
- El modelo base público de inicialización aleatoria es un artefacto separado; sus pesos y vocabulario no son intercambiables.
- Evaluación muy limitada: solo 60 filas internas; no demuestra rendimiento en entradas arbitrarias, documentos desconocidos ni esquemas distintos.
- Riesgo de omisión o invención de detalles en las notas generadas; la model card exige revisión humana contra la fuente.
- Solo inglés; no se documenta soporte multilingüe.
- La licencia Apache-2.0 no certifica la procedencia ni la licencia de cada ejemplo de entrenamiento histórico, componente de runtime o dependencia aguas abajo.
- Advertencia explícita: la clasificación o salida estructurada no constituye una señal de trading ni una recomendación de inversión; las puntuaciones de la tarea no implican capacidad de previsión financiera.
- No hay declaración de preparación para producción ni de precisión general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign
- Modelo base: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Registro de superficie y autoridad del proyecto: https://jehorizon.com/status/
- Producto Qovaryx (rebalanceador de ETF): https://jehorizon.com/qovaryx/
- Metodología del producto: https://jehorizon.com/qovaryx/methodology/
- Notas de investigación públicas: https://github.com/thron-j/qovaryx-ai-research
- Información de la compañía: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
