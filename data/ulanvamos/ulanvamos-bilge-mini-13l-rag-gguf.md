# ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf

## Resumen

ulanvamos-bilge-mini-13l-rag-gguf es un modelo de embeddings en turco derivado de BILGEM-AI/Bilge-embedding-1B (TÜBİTAK BİLGEM) y publicado por el desarrollador comunitario ulanvamos. Está pensado para RAG de memoria personal local en la aplicación TRFlow (tr-autocomplete): emparejar prefijos de escritura en turco sin terminar con notas personales y contexto previo, con un consumo de VRAM mínimo. Se distribuye únicamente en formato GGUF para llama.cpp.

El modelo parte de un transformer de 16 capas y 1,27B parámetros al que se han podido eliminar las tres capas intermedias más redundantes, quedando en 13 capas y 1.085.593.632 parámetros (≈1,09B). Se ha ajustado con destilación contrastiva sobre 8.000 pares de media frase en turco y nota personal, manteniendo el rendimiento del modelo base en las métricas de recuperación publicadas.

Su relevancia actual radica en que ofrece un recuperador de calidad (Recall@1 del 93,3% y Recall@3 del 100% en un conjunto de 30 pares no vistos) en ficheros de entre 597 MB y 1,08 GB, ejecutables en CPU o GPU doméstica, con tokenizador nativo de llama.cpp para turco (LLAMA_VOCAB_PRE_TYPE_BILGE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 13 capas (base de 16 capas con 3 capas intermedias podadas); pooling mean |
| Parametros totales | 1.085.593.632 (≈1,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 512` |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q3_K_M |
| Idiomas soportados | Turco (tr) |
| Licencia | TÜBİTAK Bilge Community License (`bilge-community-1.0`) |
| Formato de pesos | GGUF (`llama.cpp`, tokenizador nativo `tokenizer.ggml.pre = "bilge"`) |

## Arquitectura y entrenamiento

El punto de partida es BILGEM-AI/Bilge-embedding-1B, un transformer de 16 capas y 1,27B parámetros orientado a extracción de características (embeddings). El proceso de derivación aplicado por ulanvamos consta de tres pasos: poda de capas (eliminación de las tres capas intermedias más redundantes, pasando de 16L/1,27B a 13L/1,09B), destilación RAG de media frase y exportación a GGUF con tokenizador nativo de llama.cpp. El pooling indicado en el ejemplo de uso es `mean`.

El ajuste fino combina una pérdida contrastiva InfoNCE con destilación por similitud coseno desde el modelo profesor de 16 capas, sobre 8.000 pares de media frase turca sin terminar y nota personal. No se documenta el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de un modelo de embeddings orientado a recuperación, el paradigma de entrenamiento es contrastivo y no instructivo. El modelo es una derivación comunitaria independiente, no una publicación oficial de TÜBİTAK ni de TÜBİTAK BİLGEM.

## Capacidades

- Generación de embeddings de texto en turco para tareas de `feature-extraction` y recuperación semántica.
- Emparejamiento de prefijos de escritura incompletos (media frase) con notas personales y contexto previo, diseñado expresamente para autocompletado con memoria.
- Recuperación de documentos (RAG) en turco con buena separación positivo-negativo (margen 0,280 en el benchmark del autor).
- Agrupación y búsqueda semántica básica por similitud coseno entre vectores.
- Despliegue nativo en llama.cpp con el tipo de vocabulario `bilge`.
- Compatible con `llama-server` en modo embedding (`--embedding --pooling mean`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo de embeddings, no un LLM generativo.

## Casos de uso

- Autocompletado con memoria personal en TRFlow: el modelo genera el embedding del prefijo en curso y lo compara con los vectores de las notas del usuario para sugerir continuaciones relevantes, aprovechando el ajuste específico sobre medias frases turcas.
- RAG local de notas personales: indexar el histórico de notas en una base vectorial y recuperar las más pertinentes en cada consulta, con un fichero Q4_K_M de 687 MB que cabe en RAM/VRAM reducida.
- Búsqueda semántica en documentación en turco: recuperar fragmentos relevantes de manuales o bases de conocimiento turcas sin depender de modelos multilingües más grandes.
- Asistente de escritura en turco sobre puesto de trabajo: detectar notas previas relacionadas mientras el usuario escribe un correo o un borrador, usando el Recall@3 del 100% medido en el conjunto del autor.
- Servicio de embeddings en CPU con `llama-server`: exponer un endpoint HTTP de embeddings (`--embedding --pooling mean --port 8089`) en un contenedor sin GPU para pipelines internos de búsqueda.
- Deduplicación y clustering de notas o entradas de diario: agrupar entradas semánticamente parecidas mediante similitud coseno de los embeddings.
- Etiquetado y filtrado previo en pipelines de autocompletado: seleccionar candidatos de la base de notas antes de pasarlos a un LLM mayor (por ejemplo, el TRFlow-Bilge-5B-WSP-GGUF del mismo autor).

## Benchmarks y rendimiento

Evaluación del autor sobre 30 pares no vistos de media frase turca → nota personal:

| Modelo | Capas / Parametros | Recall@1 | Recall@3 | MRR | Margen pos-neg |
|---|---:|---:|---:|---:|---:|
| BILGEM-AI/Bilge-embedding-1B (base) | 16L / 1.27B | 93,3% | 93,3% | 0,947 | 0,273 |
| TRFlow-Bilge-Mini-13L RAG | 13L / 1.09B | 93,3% | 100,0% | 0,967 | 0,280 |

No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar: el modelo es de embeddings y la evaluación publicada se limita a la tarea de recuperación descrita.

## Requisitos de hardware

- VRAM estimada: ~1,1 GB para Q8_0 (1,08 GB de fichero), ~0,7 GB para Q4_K_M (687 MB) y ~0,6 GB para Q3_K_M (597 MB).
- Cabe en cualquier GPU consumer con más de 2-4 GB de VRAM (GTX 1050, RTX 3050, RTX 4060, RTX 4090) y también en CPU con `llama.cpp`.
- GPU de datacenter (A100, H100) solo tienen sentido para servir muchas peticiones en paralelo; para una sola instancia es sobredimensionado.
- Opciones de despliegue: `llama-server` (`-m <fichero>.gguf --embedding --pooling mean --port 8089 -c 512 -ngl 99`), `trflow.exe` en la pestaña Hafıza & RAG, o cualquier integración llama.cpp; no se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponible; el autor no publica medidas, aunque el perfil de 1,09B parámetros en GGUF sugiere latencias de decenas de milisegundos por batch pequeño en GPU consumer y de cientos de milisegundos en CPU, sin dato confirmado.

## Comparativa con modelos similares

| Modelo | Capas / Parametros | Contexto | Recall@1 / Recall@3 | Licencia | Formato |
|---|---|---|---|---|---|
| TRFlow-Bilge-Mini-13L RAG | 13L / 1,09B | no disponible (ejemplo con -c 512) | 93,3% / 100% | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-embedding-1B | 16L / 1,27B | no disponible | 93,3% / 93,3% | no disponible en la información | pesos originales |
| ulanvamos/TRFlow-Bilge-1B-RAG-GGUF (16L) | 16L / 1,27B | no disponible | no disponible | bilge-community-1.0 | GGUF |
| ulanvamos/TRFlow-Bilge-5B-WSP-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF (LLM de autocompletado, no embedding) |

No se dispone de comparación con modelos de embeddings multilingües populares porque la información proporcionada no incluye esos datos.

## Limitaciones y advertencias

- El benchmark consta solo de 30 pares del propio autor; la mejora de Recall@3 al 100% y del MRR a 0,967 frente al base debe interpretarse con cautela por el tamaño muestral.
- Es un modelo específico de turco: no se garantiza rendimiento fuera de ese idioma.
- La poda de capas puede degradar tareas distintas de la recuperación de notas (clasificación, similitud en dominios técnicos), no evaluadas en la card.
- No es un LLM: no genera texto, no hace tool calling ni razonamiento; integrarlo como generador produciría resultados erróneos.
- Licencia `bilge-community-1.0` de TÜBİTAK Bilge: requiere atribución («Built with Bilge — https://bilge.gov.tr/license») y puede imponer condiciones adicionales para uso comercial; conviene revisar el texto completo en https://www.bilge.gov.tr/license/ antes de desplegarlo en producción.
- Es una derivación comunitaria independiente, no un modelo oficial de TÜBİTAK ni de TÜBİTAK BİLGEM; el soporte y las actualizaciones dependen de ulanvamos (0 likes y 606 descargas en el momento de la ficha).
- La longitud de contexto real y el comportamiento con secuencias largas no están documentados.
- El modelo está pensado para una memoria personal local; no se han publicado estudios de sesgo ni de robustez frente a ataques de recuperación.

## Enlaces

- Hugging Face: https://huggingface.co/ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Repositorio TRFlow (aplicación de escritorio): https://github.com/ulanvamos/tr-autocomplete
- Versión 16L GGUF: https://huggingface.co/ulanvamos/TRFlow-Bilge-1B-RAG-GGUF
- LLM de autocompletado 5B: https://huggingface.co/ulanvamos/TRFlow-Bilge-5B-WSP-GGUF
- Licencia: https://www.bilge.gov.tr/license/
- Portal Bilge: https://bilge.gov.tr/license/
