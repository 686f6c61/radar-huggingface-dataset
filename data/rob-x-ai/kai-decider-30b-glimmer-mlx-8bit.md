# rob-x-ai/kai-decider-30b-glimmer-MLX-8bit

## Resumen

kai-decider-30b-glimmer es un modelo de decisión desarrollado por rob-x-ai (a partir del modelo base de kroonen-ai) que no genera texto libre, sino que lee un estado estructurado y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad calibrada para cada opción. La ficha que nos ocupa es la conversión a MLX con cuantización de 8 bits, pensada para ejecutarse en Apple silicon. El modelo resuelve el problema de tomar decisiones auditables y probabilísticas sobre estados de negocio (facturas, tickets, alertas) en lugar de producir respuestas en lenguaje natural difíciles de validar.

La arquitectura subyacente es un transformer de aproximadamente 27.850 millones de parámetros (27,85 B), según los pesos en safetensors del repositorio. La conversión se realizó con `mlx-lm` (commit `3c5fda5`) usando cuantización afín de 8 bits con grupo de tamaño 64, dando un repositorio de 29,6 GB. El modelo está etiquetado como `text-classification` y solo declara inglés como idioma.

Es relevante ahora porque propone un paradigma distinto al de los LLM generativos: en lugar de pedirle al modelo "que decida", se le pide una distribución de probabilidad sobre etiquetas discretas, con temperaturas de calibración por tipo de pregunta. Esto encaja en pipelines donde se necesita una decisión numérica, reproducible y con umbral configurable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de decisión; pesos convertidos a MLX) |
| Parámetros totales | 27.854.780.928 (≈27,85 B) |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits afín, grupo de tamaño 64 (MLX); también existe versión 4-bit MLX y GGUF |
| Idiomas soportados | inglés (`en`) |
| Licencia | muse-spark-open (licencia propia, `license: other`) |
| Formato de pesos | safetensors (MLX), GGUF disponible en repo aparte |
| Librería | mlx-lm |
| Pipeline | text-classification |
| Tamaño del repositorio | 29,6 GB |
| Modelo base | kroonen-ai/kai-decider-30b-glimmer |

## Arquitectura y entrenamiento

El modelo es una conversión del base `kroonen-ai/kai-decider-30b-glimmer` a MLX mediante `mlx_lm.convert --quantize --q-bits 8 --q-group-size 64`. La arquitectura interna no se detalla en la información disponible más allá de que es un transformer de ~27,85 B de parámetros. La particularidad funcional es que la salida se lee de la distribución del siguiente token sobre las etiquetas de cada opción: los logits relevantes se sitúan en el token previo a cada marca (`mark`) que introduce cada pregunta. Las probabilidades se calibran con temperaturas por tipo en `decision.json` (`choice` 1.01, `noul` 0.856, `score` 1.16).

Sobre el entrenamiento, la model card remite al modelo base: no se aportan aquí el número de tokens ni la composición exacta del dataset. Sí se documenta un control de contaminación exhaustivo: antes del entrenamiento, cada fila se comparó con todos los ítems de los benchmarks públicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3) mediante hash exacto, MinHash de 5-gramas de caracteres (umbral 0,7) y coincidencia de cualquier secuencia de 13 palabras; se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con datasets públicos (ARC, Aegis 2.0, Amazon ESCI, Amazon reviews, BANKING77, CLINC150, entre otros) que alimentan dichos benchmarks.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Lectura de estados estructurados: procesa objetos JSON (por ejemplo, facturas, tickets) y genera decisiones sobre ellos.
- Salida probabilística calibrada: devuelve distribuciones, no texto libre, lo que permite umbrales y auditoría.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de visión, audio ni modo thinking.
- Integración con `transformers` (`DecisionConfig`, `label_token_ids`, `process_scores`) y con `mlx-lm` para el forward pass.

## Casos de uso

- Validación de facturas y cuentas por pagar: dado un estado JSON con proveedor, importe, estado de pago y vencimiento, el modelo devuelve la probabilidad de que la factura esté pagada, vencida o en borrador, además de la urgencia esperada; adecuado porque la salida es una probabilidad calibrada con la que fijar umbrales de escalado.
- Enrutado de tickets de soporte: con un estado que describe el ticket, responde preguntas `choice` sobre la categoría de intención y `noul` sobre si requiere escalado; encaja en pipelines de triaje automatizado.
- Alertas financieras: la pregunta `noul` "Should finance be alerted?" devuelve la probabilidad de verdadero, permitiendo configurar el umbral (por ejemplo, 0,8) según el coste de falsos positivos.
- Puntuación de riesgo o urgencia: la pregunta `score` produce la probabilidad de cada nivel y su valor esperado, útil para priorizar colas de trabajo con un único número ordenable.
- Automatización de decisiones de negocio auditables: al no generar texto, cada decisión es una distribución sobre etiquetas discretas, lo que simplifica el registro, la reproducibilidad y la revisión regulatoria.
- Evaluación de modelos de decisión: sirve como referencia cuantizada para comparar el comportamiento del bf16 frente a 8 bits en MLX, con métricas de acuerdo y gap de probabilidad ya reportadas.
- Despliegue en estaciones Apple silicon: la versión MLX 8-bit permite ejecutar el forward pass localmente en hardware de Apple sin GPU dedicada, para pruebas o inferencia de baja concurrencia.

## Benchmarks y rendimiento

Resultados reportados por el autor, comparando la versión MLX 8-bit (ejecutada en backend CUDA de MLX 0.32.5, una RTX PRO 6000) frente a los resultados del modelo bf16 en `transformers`, con las mismas preguntas:

| Benchmark | Preguntas | Acuerdo en opción top | Gap medio de probabilidad | Precisión 8-bit vs bf16 |
|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,012 | no disponible |
| JevBench | 40 | 100% | 0,004 | no disponible |
| Typed Decisions | 200 | 91,5% | 0,041 (máx. 0,24) | 0,630 vs 0,610 |

No se han publicado en la información disponible resultados absolutos de MMLU, HumanEval, GSM8K ni de la suite Decision Index para esta conversión.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 29,6 GB en 8 bits; la inferencia requiere cargar esos pesos, por lo que se necesita al menos ~30 GB de memoria unificada o VRAM, más overhead de activaciones.
- GPU recomendadas: RTX PRO 6000 (usada en la validación del autor), A100 40/80 GB, H100.
- En Apple silicon: requiere un equipo con memoria unificada suficiente (del orden de 32 GB o más); la versión 4-bit MLX reduce el requisito.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) en 8 bits; la versión 4-bit o el GGUF cuantizado serían las opciones para ese rango.
- Opciones de despliegue: `mlx-lm` (Apple silicon; el autor advierte que no hay servidor MLX que atienda peticiones de decisión, por lo que el forward pass se ejecuta en `mlx-lm` y el resto se delega al código de decisión de `transformers`); GGUF para Ollama y llama.cpp en el repo `rob-x-ai/kai-decider-30b-glimmer-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kai-decider-30b-glimmer-MLX-8bit (este) | ≈27,85 B | no disponible | MLX safetensors 8-bit | muse-spark-open | Decisión probabilística, solo inglés |
| kroonen-ai/kai-decider-30b-glimmer (base) | ≈27,85 B | no disponible | safetensors bf16 | muse-spark-open | Referencia de precisión; requiere más memoria |
| rob-x-ai/kai-decider-30b-glimmer-MLX-4bit | ≈27,85 B | no disponible | MLX safetensors 4-bit | muse-spark-open | Menor huella de memoria, mayor pérdida de precisión esperada |
| rob-x-ai/kai-decider-30b-glimmer-GGUF | ≈27,85 B | no disponible | GGUF | muse-spark-open | Compatible con Ollama y llama.cpp |

No se dispone de modelos comparables de otros autores con la misma tarea de decisión tipada en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte de castellano ni de otros idiomas.
- Licencia `muse-spark-open` (etiquetada como `other`): es una licencia propia; deben revisarse sus términos antes de cualquier uso comercial.
- Modelo de decisión, no generativo: no produce texto libre; su uso requiere el código de `transformers` para construir prompts y leer respuestas.
- La validación se realizó en backend CUDA de MLX, no en Apple silicon; el rendimiento en hardware Apple no está verificado por el autor.
- Riesgo de calibración: el acuerdo con el bf16 cae al 91,5% en Typed Decisions, con gaps de hasta 0,24 en probabilidad; conviene validar umbrales en el dominio propio.
- Solapamiento a nivel de fuente con datasets que alimentan benchmarks públicos: los resultados pueden estar optimistas respecto a datos completamente externos.
- Sin datos de contexto máximo ni de latencia publicados.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de decisiones erróneas por estados fuera de distribución.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-8bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer
- Versión GGUF: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF
- Versión MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-4bit
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-8bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- mlx-lm (commit usado): https://github.com/ml-explore/mlx-lm/tree/3c5fda5c25b7a0822fbd5db7d4b9223a6f9a18ca
