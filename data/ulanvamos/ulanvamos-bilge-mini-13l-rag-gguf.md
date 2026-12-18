# ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf

## Resumen

Ulanvamos-Bilge-Mini-13L-RAG (GGUF) es un modelo de embeddings en turco derivado del modelo base BILGEM-AI/Bilge-embedding-1B de TÜBİTAK BİLGEM. Lo desarrolla el autor de la comunidad ulanvamos como componente del ecosistema TR Flow (tr-autocomplete), una aplicación de escritorio de autocompletado en turco. Su propósito es servir como motor de recuperación (RAG) para memoria personal local: emparejar prefijos de escritura en turco (medias frases sin terminar) con notas personales y contexto previo relevante, con un consumo de VRAM mínimo.

El modelo parte de una arquitectura transformer de 16 capas y 1,27 mil millones de parámetros, a la que se han podado las 3 capas intermedias más redundantes, quedando en 13 capas y 1.085.593.632 parámetros. Se ha destilado con pérdida contrastiva InfoNCE y destilación coseno desde el profesor de 16 capas sobre 8.000 pares de media frase en turco a nota personal. Se distribuye en formato GGUF con tokenización nativa de llama.cpp, lo que permite ejecutarlo en CPU o GPU consumer con llama-server.

Su relevancia radica en que demuestra que es posible reducir un modelo de embeddings de 1,27B a 1,09B sin perder calidad de recuperación (Recall@1 del 93,3% y Recall@3 del 100% en el conjunto de evaluación del autor), abaratando el despliegue de RAG local en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder de embeddings), 13 capas tras poda de 3 capas de las 16 originales |
| Parametros totales | 1.085.593.632 (1,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso de llama-server emplea `-c 512`) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q3_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | TÜBİTAK Bilge Community License (`bilge-community-1.0`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de embeddings orientado a `feature-extraction`, derivado de BILGEM-AI/Bilge-embedding-1B (16 capas, 1,27B parámetros). La intervención principal es una poda de capas: se eliminaron las 3 capas intermedias consideradas más redundantes, pasando de 16L/1,27B a 13L/1,09B. Sobre esa estructura podada se realizó un ajuste fino con destilación de tipo RAG: pérdida contrastiva InfoNCE más destilación coseno desde el profesor de 16 capas, entrenando con 8.000 pares de media frase en turco y nota personal.

El modelo se exportó a GGUF con tokenización nativa de llama.cpp mediante `LLAMA_VOCAB_PRE_TYPE_BILGE` (`tokenizer.ggml.pre = "bilge"`). Se recomienda el pooling de tipo `mean` en la configuración de llama-server, según el ejemplo de uso de la model card. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá de los 8.000 pares mencionados.

## Capacidades

- Generación de embeddings de texto en turco para tareas de recuperación semántica (`feature-extraction`).
- Emparejamiento de prefijos de escritura en turco (medias frases sin terminar) con notas personales y contexto previo.
- Recuperación RAG local de bajo coste de memoria, pensada para ejecución en escritorio.
- Integración nativa con llama.cpp y llama-server (`--embedding --pooling mean`).
- Compatibilidad con la aplicación TR Flow (pestaña Hafıza & RAG) para descarga y selección de cuantizaciones.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Autocompletado asistido por memoria personal en turco: el modelo convierte el prefijo que el usuario está escribiendo en un embedding y recupera las notas personales más similares, integrándose en la app TR Flow para sugerir continuaciones contextuales.
- Búsqueda semántica en notas locales: indexar un conjunto de notas personales en un almacén vectorial y consultar con frases incompletas o parciales para localizar la nota relevante con Recall@3 del 100% en la evaluación del autor.
- RAG de bajo consumo en portátiles: con la cuantización Q4_K_M (687 MB) o Q3_K_M (597 MB) el modelo cabe en equipos sin GPU dedicada, permitiendo recuperación semántica en local sin depender de la nube.
- Asistente de escritura en turco para correos o mensajes: recuperar plantillas o notas previas relevantes mientras el usuario redacta, usando el modelo como recuperador antes de pasar el contexto a un LLM generativo separado.
- Motor de recuperación en pipelines de documentación interna en turco: indexar manuales o artículos y servir consultas mediante llama-server en modo embedding con pooling mean.
- Componente de memoria a largo plazo en agentes conversacionales en turco: almacenar resúmenes de interacciones pasadas y recuperarlos semánticamente para inyectarlos en el prompt de un modelo generador.

## Benchmarks y rendimiento

Evaluación del autor sobre 30 pares no vistos de media frase en turco a nota personal:

| Modelo | Capas / Parametros | Recall@1 | Recall@3 | MRR | Margen Pos-Neg |
|---|---|---|---|---|---|
| BILGEM-AI/Bilge-embedding-1B (base) | 16L / 1,27B | 93,3% | 93,3% | 0,947 | 0,273 |
| Ulanvamos-Bilge-Mini-13L RAG | 13L / 1,09B | 93,3% | 100,0% | 0,967 | 0,280 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo cual es coherente con un modelo de embeddings y no generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,08 GB con Q8_0, 687 MB con Q4_K_M y 597 MB con Q3_K_M, más el overhead de contexto y del servidor.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre es suficiente; el ejemplo de la model card usa `-ngl 99` para descargar todas las capas en GPU. Funciona también en CPU.
- Cabe en GPU consumer: sí, en tarjetas de gama baja y media (por ejemplo, GTX 1650, RTX 3050, RTX 4060) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (llama-server con `--embedding --pooling mean`), la app TR Flow, y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor destaca una inferencia más rápida y menor uso de memoria frente al modelo base gracias a la poda de capas.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Recall@1 (eval. autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ulanvamos-Bilge-Mini-13L-RAG | 1,09B | 13 | No disponible | 93,3% | bilge-community-1.0 | GGUF en Hugging Face |
| BILGEM-AI/Bilge-embedding-1B (base) | 1,27B | 16 | No disponible | 93,3% | Bilge (base) | Hugging Face |
| Ulanvamos-Bilge-1B-RAG (16L GGUF) | 1,27B | 16 | No disponible | No disponible | bilge-community-1.0 | GGUF en Hugging Face |

La comparativa se limita al linaje Bilge, ya que la información disponible no incluye otros modelos de embeddings en turco. Frente al base, el modelo mini reduce parámetros y tamaño manteniendo Recall@1 y mejorando Recall@3 y MRR en la evaluación del autor.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un generador: no produce texto, no razona y no soporta tool calling ni agentes.
- Solo soporta turco; no hay evidencia de rendimiento multilingüe.
- La evaluación se realizó sobre únicamente 30 pares, una muestra pequeña que limita la fiabilidad estadística de las métricas publicadas.
- Riesgo de sesgos y alucinación en recuperación: como todo modelo de embeddings, puede devolver notas semánticamente próximas pero incorrectas; la calidad del índice y del almacén vectorial condiciona el resultado.
- La licencia `bilge-community-1.0` es una licencia comunitaria de TÜBİTAK Bilge con condiciones específicas; debe revisarse el texto completo antes de uso comercial. Requiere atribución ("Built with Bilge — https://bilge.gov.tr/license").
- No es una versión oficial de TÜBİTAK ni de TÜBİTAK BİLGEM; es un derivado comunitario independiente.
- La longitud de contexto no está documentada; el ejemplo de uso emplea `-c 512`, por lo que conviene validar el comportamiento con entradas más largas.
- El pooling recomendado es `mean`; usar otro pooling puede degradar la calidad de los embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://www.bilge.gov.tr/license/
- App TR Flow (tr-autocomplete): https://github.com/ulanvamos/tr-autocomplete
- Versión GGUF completa de 16L: https://huggingface.co/ulanvamos/ulanvamos-bilge-1b-rag-gguf
- LLM de autocompletado de 5B: https://huggingface.co/ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf
