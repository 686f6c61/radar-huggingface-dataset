# yqtang/gemma-4-31b-extractor-contractnli124-mlx

## Resumen

ContractNLI124 es un adaptador LoRA de extracción de información sobre el modelo base Gemma 4 31B IT en cuantización de 3 bits para MLX, publicado por el usuario yqtang. Su función concreta es extraer afirmaciones (claims) y citas textuales de respaldo a partir de un pasaje de texto y una instrucción de extracción, devolviendo un array JSON con objetos que contienen `text` y `source_quote`. El adaptador se ha entrenado con ejemplos derivados de ContractNLI y ejemplos de replay, partiendo de un adaptador previo de extracción documental.

El modelo está pensado para ejecutarse en Macs con Apple Silicon mediante MLX-LM, no mediante Ollama (que requiere GGUF). El adaptador añade 1.998.848 parámetros entrenables (unos 8 MB en disco) sobre un base de 13,46 GB, con un pico de memoria MLX de 16,60 GiB en una prueba inicial de seis documentos. Es relevante porque demuestra un flujo de trabajo de adaptadores LoRA pequeños y conmutables sobre un mismo base cuantizado, orientado a tareas de extracción estructurada con verificación de citas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 31B IT) con adaptador LoRA sobre proyecciones query y output de las ocho últimas capas de atención |
| Parametros totales | No disponible para el base; adaptador LoRA con 1.998.848 parámetros entrenables |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 3 bits (MLX); adaptador en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adapters.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 31B IT en una versión de texto cuantizada a 3 bits para MLX. El LoRA tiene rango 8, escala 16 y dropout 0, y actúa sobre las proyecciones query y output de las ocho últimas capas de atención. El entrenamiento parte de un adaptador previo de extracción documental y lo amplía con ejemplos derivados de ContractNLI más ejemplos de replay, con el objetivo de retener capacidades previas mientras se especializa en la extracción de claims y citas de apoyo.

La tarea espera una entrada con un pasaje (`source`) y una instrucción (`request`), y produce un array JSON donde cada objeto contiene una afirmación autocontenida en `text` y una cita contigua y literal en `source_quote` que respalda toda la afirmación. Se debe preservar las condiciones, los participantes y el grado de certeza del texto fuente, y devolver `[]` cuando no haya evidencia para la afirmación solicitada. No se han publicado detalles sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Extracción de información estructurada: devuelve arrays JSON con afirmaciones y citas textuales de respaldo.
- Verificación de citas: exige que `source_quote` sea contiguo y literal respecto al pasaje fuente.
- Manejo de negativas: devuelve `[]` cuando el pasaje no contiene evidencia para la afirmación solicitada.
- Preservación de matices: mantiene condiciones, participantes y grado de certeza del texto original.
- Procesamiento de documentos: pensado para pasajes de texto; las páginas escaneadas requieren OCR previo.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de tool calling, agentes, visión ni audio para este adaptador.

## Casos de uso

- Extracción de cláusulas contractuales: dado un contrato y una instrucción como "extrae obligaciones de pago", el modelo devuelve cada obligación con su cita literal, lo que facilita la revisión legal y la trazabilidad.
- Análisis de documentos financieros: sobre informes SEC o listados de desembolsos, permite extraer afirmaciones concretas con su respaldo textual para auditoría.
- Verificación de cumplimiento normativo: se le pide extraer requisitos ("must retry") y devuelve `[]` si el texto solo expresa permisos ("may retry"), lo que ayuda a distinguir obligaciones de facultades.
- Construcción de datasets anotados: el par claim-cita generado puede servir como base para entrenar o evaluar otros sistemas de extracción.
- Automatización de due diligence: procesar lotes de documentos (órdenes de compra, tarifas, subvenciones) y obtener campos estructurados con evidencia citada.
- Integración en pipelines de revisión documental: el JSON de salida se puede validar con un verificador de esquema y de citas antes de pasar a revisión humana.
- Asistentes de búsqueda documental: indexar citas literales para responder consultas con evidencia verificable en el documento fuente.

## Benchmarks y rendimiento

Evaluación en seis documentos de ExtractBench (split corto), con el verificador oficial puntuando valores de campos de esquema y peso igual por documento. Los adaptadores recibieron el mismo texto OCR de Apple Vision. La columna LlamaExtract Agentic usa predicciones publicadas por el proveedor.

| Documento | Tarea ExtractBench |
|---|---|
| Orden de compra | short--oklahoma-county-purchase-order-avl-systems-53cefbaf1b |
| Tarifa de vehículos | short--uillinois-rate-card-carpool-2024-379f3e1d2e |
| Calendario de subvenciones | short--sched-i--after-violence-project-ty2024-3641aa92d0 |
| Participaciones SEC 13F | short--13f--audent-global-2025q4-65363d4890 |
| Informe energético | No disponible en la información proporcionada |
| Listado de desembolsos públicos | No disponible en la información proporcionada |

No se han publicado en la información disponible los valores numéricos de las puntuaciones por documento ni la media comparativa frente a LlamaExtract Agentic.

## Requisitos de hardware

- Memoria: 12,52 GiB de memoria MLX activa tras la carga y 16,60 GiB de pico en una ejecución inicial de seis documentos, medido en un Apple M5 Max con 128 GiB de memoria unificada.
- Mac de 18 GB: no probado según la model card.
- Descarga inicial: aproximadamente 13,47 GB (13,46 GB de base compartido y 8 MB de adaptador).
- Despliegue: MLX-LM en Apple Silicon (versiones de ejemplo: mlx 0.31.2, mlx-lm 0.31.3, transformers 5.9.0, huggingface-hub 1.16.4). Ollama no puede ejecutar estos archivos directamente con `ollama run` porque su integración con Hugging Face espera GGUF.
- Latencia y throughput: no disponibles.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el formato MLX está orientado a Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ContractNLI124 (este adaptador) | 1.998.848 entrenables sobre base 31B en 3 bits | No disponible | Extracción de claims con citas literales | Apache 2.0 | Hugging Face, MLX |
| SFT450 comparison adapter | No disponible | No disponible | Extracción documental alternativa | No disponible | Hugging Face, MLX |
| LlamaExtract Agentic | No disponible | No disponible | Extracción documental agéntica | No disponible | Predicciones publicadas en ExtractBench-results |

No se dispone de datos numéricos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara `language: en`; el rendimiento en otros idiomas no está documentado.
- Documentos escaneados: requieren OCR previo; el adaptador no procesa imágenes.
- Riesgo de alucinación: aunque exige citas literales, no se documentan tasas de error ni mecanismos de verificación automática de la cita.
- Restricción de plataforma: depende de MLX-LM y Apple Silicon; no es directamente ejecutable en Ollama ni en GPUs dedicadas sin conversión.
- Memoria: un Mac de 18 GB no ha sido probado; el pico medido fue de 16,60 GiB en un caso concreto, por lo que configuraciones con menos memoria unificada pueden ser insuficientes.
- Evaluación limitada: solo seis documentos de ExtractBench, sin valores numéricos publicados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas aquí.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yqtang/gemma-4-31b-extractor-contractnli124-mlx
- Base compartida 3-bit: https://huggingface.co/yqtang/gemma-4-31b-it-text-3bit-mlx
- Adaptador de comparación SFT450: https://huggingface.co/yqtang/gemma-4-31b-extractor-sft450-mlx
- Dataset de 84 ejemplos públicos: https://huggingface.co/datasets/yqtang/document-extraction-84
- ContractNLI: https://stanfordnlp.github.io/contract-nli/
- ExtractBench: https://huggingface.co/datasets/llamaindex/ExtractBench/tree/f9b910906cd7e73cc9eb5379a8d5d935c67b92c4
- Predicciones publicadas de ExtractBench: https://huggingface.co/datasets/llamaindex/ExtractBench-results/tree/9ca2c6ac9aff8b6c8bd359846d0090bfb739c050/results/llamaextract_agentic
- Integración de Ollama con Hugging Face: https://huggingface.co/docs/hub/ollama
