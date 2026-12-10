# OSINTelligence/Qwen3.5-122B-A10B-REAP-0.25-GGUF

## Resumen

Qwen3.5-122B-A10B-REAP-0.25-GGUF es una version podada y cuantizada del modelo mixto de expertos (MoE) Qwen3.5-122B-A10B, publicado por OSINTelligence. El autor ha eliminado el 25% de los expertos enrutados de cada capa (de 256 a 192, en las 48 capas) mediante la tecnica REAP, guiada por la saliencia calculada a partir de la propia salida del router, y ha cuantizado el resultado a Q4_K_M usando una importance matrix calibrada sobre su propio corpus de trabajo.

El modelo base es un MoE hibrido de Qwen con arquitectura Gated-DeltaNet combinada con MoE disperso, 122 mil millones de parametros nominales y unos 10 mil millones activos por token (de ahi A10B). Tras el podado, el recuento real de parametros del safetensors asociado es de 93.111.060.480. El objetivo declarado es servir un modelo de esta escala en una unica GPU de consumo de 12 GB, sustituyendo en produccion a la version sin podar cuantizada a 2 bits.

La relevancia practica esta en la asimetria medida: frente al modelo sin podar en 2 bits, esta version podada en 4 bits no muestra perdida estadisticamente distinguible en ninguna prueba pareada (matematicas, AIME24, MATH-500, GPQA), pero gana 1,05 tok/s de velocidad y dos niveles de fidelidad de cuantizacion. El coste aparece en perplexity sobre texto web generico (+35,4% en WikiText-2), mientras que sobre el dominio de calibracion el incremento es solo del +2,70%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido Gated-DeltaNet + MoE disperso (48 capas) |
| Parametros totales | 93.111.060.480 (tras podado; nominal del base: 122B) |
| Parametros activos | ~10B (A10B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico publicado en este repo); referencia Q8_0 para evaluacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos conjuntos: shards GGUF y partes byte-level) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-122B-A10B emplea una arquitectura hibrida que combina capas Gated-DeltaNet (una variante de espacio de estados con compuertas) con capas de MoE disperso. Cada capa del MoE original contiene 256 expertos enrutados mas un experto compartido. El podado REAP reduce los expertos enrutados a 192 por capa (25% menos) en las 48 capas, preservando intacto el experto compartido. La puntuacion de saliencia se obtiene de la propia salida del router sobre una mezcla de calibracion de razonamiento general, de modo que se eliminan los expertos a los que la carga de trabajo de calibracion nunca enruta.

El proceso requirio cuatro adaptaciones documentadas para portar REAP a una arquitectura que sus autores originales no contemplaban: un registro de observadores para el layout de compuertas no soportado, una rama de saliencia solo para expertos enrutados que lee directamente el router, offload mediante stash-swap de tensores mapeados en memoria de CPU y podado-escritura en streaming (ensamblar en memoria habria requerido unos 173 GB). La ejecucion en una sola tarjeta de 12 GB fue por bloques y duro 23 h 17 min sin eventos termicos. La cuantizacion se calibro con una importance matrix sobre el corpus del operador, calculada en un host Q8_0 en 2 h 04 min (frente a 118 h en BF16 directo, una reduccion de 29x), cubriendo 9.215 de 9.216 slots de experto. El proyector multimodal se extrae del modelo base y se empareja sin modificar con el tronco podado, ya que la vision entra en la interfaz de hidden-embedding, aguas abajo del proyector y aguas arriba del banco de expertos.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo thinking habilitado en la evaluacion servida.
- Razonamiento matematico: 94,00% en MATH-500 y 23,33% en AIME24 en la evaluacion pareada del autor.
- Razonamiento cientifico de nivel avanzado: 41,92% en GPQA diamond.
- Capacidad multimodal de vision preservada: el proyector multimodal del base se empareja con el tronco podado sin modificacion.
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma independiente en esta ficha).
- Capacidades de agente y razonamiento multi-paso (heredadas del base, sin evaluacion especifica publicada en este repo).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Inferencia compatible con llama.cpp y con endpoints compatibles (tag endpoints_compatible).

## Casos de uso

- Despliegue de un modelo de escala 122B en una unica GPU de consumo de 12 GB: el podado y la cuantizacion Q4_K_M permiten ejecutar el modelo con ejecucion por bloques, sin necesidad de multi-GPU ni de nodos con memoria unificada.
- Razonamiento matematico y cientifico en produccion: con 94,00% en MATH-500 y 41,92% en GPQA diamond, es adecuado para asistentes de resolucion de problemas tecnicos donde el coste de infraestructura es la restriccion principal.
- Sustitucion de modelos sin podar en 2 bits: segun el autor, reemplazo en produccion el 2026-07-06 tras superar una puerta de calidad preregistrada, con mejor fidelidad de cuantizacion (KL media 0,0240) y mayor velocidad (16,65 frente a 15,60 tok/s).
- Procesamiento por lotes en hardware modesto: la velocidad de 16,65 tok/s en una tarjeta de 12 GB permite trabajos de generacion offline con throughput predecible.
- Analisis de documentos con componente visual: al conservarse el proyector multimodal, puede procesar imagenes junto a texto en el mismo pipeline.
- Verificacion de integridad de artefactos: el repositorio publica dos conjuntos (shards GGUF para ejecutar y partes byte-level para verificar el SHA-256 sellado), util para pipelines que exigen reproducibilidad bit a bit de los pesos.
- Experimentacion con tecnicas de compresion: sirve como referencia para estudiar el efecto del podado de expertos guiado por router en arquitecturas hibridas SSM-MoE.

## Benchmarks y rendimiento

Puerta de calidad servida, preregistrada y sellada el 2026-07-06. Evaluacion pareada con thinking habilitado, comparando el podado Q4_K_M frente al sin podar UD-Q2_K_XL a memoria comparable:

| Benchmark | n (pareado) | Podado Q4_K_M | Sin podar UD-Q2_K_XL | Delta (pp) | McNemar p |
|---|---|---|---|---|---|
| Matematicas agrupadas (primario) | 80 | 67,50% | 65,00% | +2,50 | 0,7539 (PASS) |
| AIME24 | 30 | 23,33% | 16,67% | +6,67 | 0,6875 |
| MATH-500 | 50 | 94,00% | 94,00% | 0,00 | 1,000 |
| GPQA (diamond) | 198 | 41,92% | 40,91% | +1,01 | 0,9088 |

Perplexity:

| Brazo | WikiText-2 PPL (generico) | PPL soberano held-out |
|---|---|---|
| Podado Q4_K_M | 6,9618 | 12,4977 |
| Sin podar UD-Q2_K_XL | 5,1404 | 12,1696 |
| Ratio | 1,354 (+35,4%) | 1,027 (+2,70%) |

Fidelidad distribucional frente a la referencia podada Q8_0:

| Nivel | KL media | KL p95 | KL max | Top-1 agree | Delta PPL % |
|---|---|---|---|---|---|
| Q4_K_M (este archivo) | 0,0240 | 0,0882 | 3,227 | 93,21% | 1,47% |
| Umbral preregistrado | <= 0,05 | <= 0,5 | <= 7,6 | >= 90% | <= 5% |

Throughput: 16,65 tok/s frente a 15,60 tok/s del modelo sin podar en 2 bits, en la misma tarjeta. La ejecucion estuvo limitada por truncacion: las generaciones agotaron el presupuesto de tokens en practicamente todos los items de GPQA y en cerca del 90% de los de matematicas de competicion, en ambos brazos por igual.

## Requisitos de hardware

- VRAM estimada: el autor declara ejecucion en una unica GPU de consumo de 12 GB mediante carga por bloques; el artefacto sellado ocupa 56.621.826.816 bytes (unos 52,7 GiB) en disco, por encima de los 12 GB de VRAM, de ahi el esquema por bloques.
- GPU recomendadas: cualquier GPU de 12 GB o mas para el esquema por bloques documentado; GPUs de mayor VRAM (A100, H100) permiten cargar mas bloques simultaneamente y reducir el overhead de offload.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB segun el autor.
- Opciones de despliegue: llama.cpp (carga nativa de los shards GGUF), y endpoints compatibles segun los tags del repo. vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: 16,65 tok/s medidos en la tarjeta de 12 GB del autor.
- Almacenamiento: el repo completo ocupa 114,2 GB porque los pesos se publican dos veces (shards GGUF y partes byte-level).
- Nota sobre los shards: reensamblar los shards con llama-gguf-split --merge produce un archivo 96 bytes mayor que el original (56.621.826.912 frente a 56.621.826.816) por reescritura de metadatos del contenedor; el modelo es semanticamente identico (879 tensores) pero el SHA-256 sellado no es rederivable desde los shards. Para verificacion bit a bit hay que usar las partes byte-level.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-122B-A10B-REAP-0.25-GGUF (este) | 93,1B totales, ~10B activos | no disponible | MATH-500 94,00%; GPQA 41,92%; 16,65 tok/s en 12 GB | Apache 2.0 | GGUF en HF |
| Qwen3.5-122B-A10B (base, sin podar) | 122B totales, ~10B activos | no disponible | Referencia nominal del podado; en 2 bits: MATH-500 94,00%; GPQA 40,91%; 15,60 tok/s | Apache 2.0 | HF |
| Qwen3.5-122B-A10B UD-Q2_K_XL (sin podar, 2 bits) | 122B totales | no disponible | PPL WikiText-2 5,1404; PPL soberano 12,1696 | Apache 2.0 | GGUF en HF |

No se dispone en la informacion proporcionada de datos de otros modelos de la misma categoria (mismo tamano o misma tarea) para una comparativa mas amplia.

## Limitaciones y advertencias

- La mejora frente al modelo sin podar en 2 bits no es estadisticamente significativa en ningun eje: McNemar p = 0,75, 0,91 y 1,00. El autor lo presenta como retencion de calidad, no como ganancia.
- Perdida sustancial en texto generico: +35,4% de perplexity en WikiText-2 frente al modelo sin podar. El modelo esta fuertemente sesgado hacia el dominio de calibracion del autor.
- La evaluacion estuvo limitada por truncacion: los puntajes absolutos subestiman ambos modelos, y solo el delta pareado tiene valor informativo.
- El podado se guio por la carga de trabajo del operador; expertos utiles para otros dominios pueden haberse eliminado sin que la evaluacion lo detecte.
- El SHA-256 del artefacto sellado no es rederivable desde los shards GGUF; para verificar integridad hay que usar las partes byte-level.
- El repositorio ocupa 114,2 GB porque duplica los pesos en dos contenedores.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Longitud de contexto: no disponible; conviene verificar en la model card del modelo base antes de usarlo con contextos largos.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados pueden estar sujetos a las condiciones de Qwen; conviene revisar la licencia del base.
- El autor no publica evaluaciones independientes; todos los numeros provienen de su propia puerta de calidad preregistrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSINTelligence/Qwen3.5-122B-A10B-REAP-0.25-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Capitulo companion del autor: https://osintelligence-llc.gitbook.io/osintelligence/part-iv-the-evidence-what-worked/17-sovereign-big-model-compression
