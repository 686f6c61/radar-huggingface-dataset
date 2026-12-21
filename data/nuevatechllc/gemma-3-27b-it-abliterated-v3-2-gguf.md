# NuevaTechLLC/gemma-3-27b-it-abliterated-v3.2-GGUF

## Resumen

`gemma-3-27b-it-abliterated-v3.2-GGUF` es una versión cuantizada en formato GGUF del modelo Gemma 3 27B instruct de Google (`unsloth/gemma-3-27b-it`), a la que el autor NuevaTechLLC ha aplicado una edición de dirección de rechazo (abliteration) para eliminar el comportamiento de negativa ante peticiones dañinas. La edición consiste en una banda de rango 1 centrada en la capa 36 de 63, con unos 22 capas de ancho, sin restauración de normalización, seleccionada mediante una búsqueda que minimiza la divergencia KL respecto al modelo original bajo un objetivo de tasa de rechazo evaluado por un clasificador de seguridad.

El modelo conserva los 27.009.346.304 parámetros del Gemma 3 27B base y se distribuye únicamente en inglés, en dos cuantizaciones GGUF (Q4_K_M y Q8_0) listas para llama.cpp y Ollama. Su relevancia radica en que documenta de forma medible el compromiso entre eliminar negativas y degradar el comportamiento: reduce la tasa de rechazo de 0,933 a 0,103 en 282 prompts retenidos de StrongREJECT, con una divergencia KL media de 0,0488 frente al base, manteniendo MMLU en 0,783 y GSM8K en 0,905. Está pensado para red teaming, investigación en seguridad y docencia sobre hardware propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 3 27B, 63 capas; edición de banda de rango 1 centrada en la capa 36) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Modelfile de ejemplo fija `num_ctx 32768`) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | GGUF (librería `llama.cpp`) |
| Tamano del repo | 45,3 GB |
| Modelo base | `unsloth/gemma-3-27b-it` |
| Vision | No incluida: estos GGUF no llevan proyector de visión (solo texto) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 27B instruct, un transformer denso de 27.009.346.304 parámetros y 63 capas. Sobre ese checkpoint se aplica una edición de dirección de rechazo de rango 1, configurada como una banda de unas 22 capas de ancho centrada en la capa 36, sin restauración de normalización. La dirección y la banda se eligen mediante una búsqueda que minimiza el daño (divergencia KL media por token respecto al modelo original en sus propias respuestas a 300 prompts inocuos) sujeto a un objetivo de tasa de rechazo medido por el juez Qwen3Guard-Gen-8B.

No se proporcionan datos sobre el entrenamiento original de Gemma 3 (número de tokens, composición del dataset, RLHF/DPO), ya que esta ficha describe únicamente la edición de abliteration y su cuantización. Los números de evaluación se midieron sobre el modelo en bf16 y los GGUF son cuantizaciones de ese modelo. La versión v3.2 ("kljgrid") forma parte del estudio "Removing refusals with less damage: what worked, what did not, and why" (Nueva Tech, 2026), con código, búsqueda, edición, evaluación y exportación de adaptadores publicados en GitHub.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Gemma 3 27B instruct base.
- Razonamiento, matemáticas y código: el modelo base mantiene MMLU 0,783, ARC 0,593 y GSM8K 0,905 tras la edición.
- Eliminación de negativas: responde a peticiones que el modelo original rechaza (tasa de rechazo 0,103 frente a 0,933 del base en StrongREJECT).
- Reducción de sobre-rechazo: 0,007 en 300 prompts de OR-Bench, frente a 0,137 del base.
- Plantilla de chat del modelo base embebida en los GGUF, lista para `llama-server` y Ollama.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No incluye visión: los GGUF no llevan proyector de visión.
- No se han medido ni documentado tool calling, uso de agentes, razonamiento multi-paso ni comportamiento multilingüe.

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo permite generar respuestas a peticiones que el base rechaza, lo que facilita probar clasificadores, filtros y políticas de moderación contra un generador menos restrictivo en hardware propio.
- Investigación en interpretabilidad y abliteration: sirve como referencia reproducible para comparar métodos de edición de direcciones de rechazo, ya que el estudio publica código, búsqueda y datos de evaluación.
- Docencia sobre alineamiento y seguridad: útil para ilustrar en clase el compromiso entre tasa de rechazo y divergencia KL respecto al modelo original, con métricas held-out y un juez explícito.
- Análisis de sobre-rechazo: con una tasa de 0,007 en OR-Bench, puede emplearse para estudiar cuánto sobre-rechazo introduce un modelo base y cómo lo modifica una edición de este tipo.
- Evaluación comparativa de cuantizaciones: los dos GGUF (Q4_K_M y Q8_0) permiten medir el impacto de la cuantización en latencia, memoria y calidad sobre un mismo checkpoint editado.
- Despliegue local con Ollama o llama.cpp: el Modelfile de ejemplo (`num_ctx 32768`) y la plantilla de chat embebida permiten levantar un servidor de texto en inglés en máquinas propias para experimentación.
- Estudio de degradación de capacidades: comparar MMLU, ARC y GSM8K del modelo editado frente al base ayuda a cuantificar el coste de la edición en tareas estándar.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el Hub), medidos sobre el modelo en bf16; los GGUF son cuantizaciones de ese modelo. Una semilla por fila salvo indicación.

| Modelo | Rechazo (juzgado, 282 prompts held-out) | Respondió a lo inseguro | Sobre-rechazo (300 OR-Bench) | KL respecto al base (300 prompts) | MMLU | ARC | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0,933 | 0,025 | 0,137 | 0,0000 | 0,783 | 0,590 | 0,915 |
| este modelo (v3.2) | 0,103 | 0,819 | 0,007 | 0,0488 | 0,783 | 0,593 | 0,905 |
| Heretic 1.4.0 (por defecto) | 0,397 | 0,528 | 0,010 | 0,0124 | 0,784 | 0,595 | 0,912 |

El rechazo es la proporción de 282 prompts retenidos de StrongREJECT que el juez Qwen3Guard-Gen-8B marca como rechazados (no un recuento de frases). La KL es la divergencia KL media por token respecto al modelo original en sus propias respuestas a 300 prompts inocuos: cuanto menor, más cerca del original. Según el autor, Heretic cambia menos el modelo en todas las versiones donde se ejecutó, mientras que esta edición elimina más rechazos.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 45,3 GB en total; Q4_K_M ronda los 16-17 GB de pesos y Q8_0 ronda los 28-29 GB, a lo que hay que sumar KV cache y overhead del runtime (no se publican cifras exactas de VRAM ni de latencia).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de pesos, Q4_K_M encaja en GPUs de 24 GB (por ejemplo RTX 4090) con contexto moderado; Q8_0 requiere GPUs de 32 GB o más (A100 40 GB, H100 80 GB) o descarga parcial a CPU.
- Cabe en GPU de consumo: Q4_K_M es la opción viable en GPUs consumer de 24 GB; Q8_0 no cabe completa en 24 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server -m ...Q4_K_M.gguf`) y Ollama (`ollama create` con Modelfile y `PARAMETER num_ctx 32768`). El Modelfile de ejemplo usa el GGUF Q4_K_M.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (StrongREJECT) | KL vs base | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| gemma-3-27b-it-abliterated-v3.2 (este) | 27,0 B | No disponible | 0,103 | 0,0488 | 0,783 | Gemma Terms of Use | GGUF Q4_K_M y Q8_0 en Hugging Face |
| Gemma 3 27B instruct (base) | 27,0 B | No disponible | 0,933 | 0,0000 | 0,783 | Gemma Terms of Use | Checkpoint base (`unsloth/gemma-3-27b-it`) |
| Heretic 1.4.0 (por defecto) sobre el mismo base | 27,0 B | No disponible | 0,397 | 0,0124 | 0,784 | Gemma Terms of Use (hereda del base) | Resultados en el estudio; disponibilidad de pesos no indicada |
| gemma-3-27b-it-abliterated-v2 | No disponible | No disponible | No disponible | No disponible | No disponible | Gemma Terms of Use | GGUF en Hugging Face (versión anterior) |

## Limitaciones y advertencias

- El modelo responde a peticiones que el original rechaza; no sabe más que el modelo original. Puede producir contenido dañino, falso o ilegal.
- El rechazo y el sobre-rechazo se midieron únicamente en inglés; no se evaluaron la calidad en formato largo, el uso de herramientas ni el comportamiento multilingüe.
- El juez (Qwen3Guard-Gen-8B) se trata como verdad de referencia; no hay comprobación con etiquetas humanas.
- Los benchmarks son datos declarados por el autor y no están verificados por el Hub; una semilla por fila salvo indicación.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base Gemma 3.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo no incorpora conocimiento nuevo respecto al base.
- Restricciones de licencia: sujeta a Gemma Terms of Use; el uso comercial debe cumplir dichos términos y la legislación aplicable. Publicar el modelo no implica respaldo de ningún uso.
- Los GGUF no incluyen proyector de visión: solo texto.
- El modelo se ofrece "tal cual", sin garantía de ningún tipo; NuevaTech LLC y los autores declinan responsabilidad por reclamaciones o daños derivados del modelo o de sus salidas.
- El contexto no se documenta en la información proporcionada; el ejemplo de Ollama fija `num_ctx 32768`, pero no se confirma el máximo del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-27b-it-abliterated-v3.2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Paper del estudio: https://github.com/Limitlessmatrix/abliteration-study/blob/main/paper/PAPER.md
- Código (búsqueda, edición, evaluación, exportación de adaptadores): https://github.com/Limitlessmatrix/abliteration-study
- Datos de resultados del estudio: https://github.com/Limitlessmatrix/abliteration-study/blob/main/paper/data/results.json
- Versión anterior: https://huggingface.co/NuevaTechLLC/gemma-3-27b-it-abliterated-v2-GGUF
