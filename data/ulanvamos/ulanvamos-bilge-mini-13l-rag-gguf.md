# ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf

## Resumen

Ulanvamos-Bilge-Mini-13L-RAG (GGUF) es un modelo de embeddings para turco derivado de `BILGEM-AI/Bilge-embedding-1B` (TÜBİTAK BİLGEM), creado por el usuario `ulanvamos` para la aplicación de escritorio de código abierto TR Flow (`tr-autocomplete`). El modelo original de 16 capas y 1,27B de parámetros se ha podado a 13 capas y 1,09B, se ha destilado con pérdida contrastiva InfoNCE más destilación coseno de un profesor de 16 capas, y se ha cuantizado a GGUF para su uso nativo en `llama.cpp`.

Resuelve un problema concreto: la recuperación (RAG) local de notas personales y fragmentos de texto en turco a partir de prefijos de media frase, con un equilibrio entre calidad de recuperación y huella de memoria reducida (720 MB en Q4_K_M). Es relevante porque permite ejecutar búsqueda semántica en turco en portátiles y equipos de consumo sin depender de APIs externas, y porque preserva la tokenización turca original mediante el pre-tokenizador nativo `bilge` de `llama.cpp`.

No es un modelo generativo: su pipeline es `feature-extraction` y produce vectores de embedding, no texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Bilge-embedding-1B), 13 capas tras poda (original 16L) |
| Parametros totales | 1.085.593.632 (~1,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de `llama-server` usa `-c 512`) |
| Tipos de cuantizacion | Q4_K_M (720,1 MB), Q3_K_M (625,8 MB), Q8_0 (1,16 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, "other") |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `BILGEM-AI/Bilge-embedding-1B`, un encoder de 16 capas y 1,27B de parámetros. El autor midió la redundancia coseno por capa sobre recuperación de notas personales en turco y podó las tres capas intermedias menos impactantes (L7, L8 y L11), reduciendo el modelo a 13 capas y 1,09B de parámetros (aproximadamente un 19% menos de cómputo y huella). Después aplicó un ajuste fino con pérdida contrastiva InfoNCE combinada con destilación coseno de un profesor de 16 capas, usando LoRA con rango 32 que se fusionó en los pesos.

El conjunto de entrenamiento consistió en 8.000 pares de prefijo de media frase en turco a nota o frase completa, cubriendo chat diario, correo formal, notas de software e ingeniería en turco e inglés y notas de reuniones. La conversión a GGUF utiliza el pre-tokenizador nativo `LLAMA_VOCAB_PRE_TYPE_BILGE` (`tokenizer.ggml.pre = "bilge"`), lo que conserva la tokenización turca exacta sin recurrir a soluciones alternativas basadas en `gpt-2`. La agregación de embeddings es mean pooling con normalización L2.

## Capacidades

- Generación de embeddings de texto en turco para búsqueda semántica y recuperación (pipeline `feature-extraction`).
- Recuperación RAG a partir de prefijos de media frase (autocompletado semántico de notas personales).
- Manejo de texto mixto turco-inglés en notas técnicas y de software, según la composición del conjunto de entrenamiento.
- Agregación por mean pooling y vectores normalizados L2, listos para similitud coseno.
- Ejecución local mediante `llama.cpp` (`llama-server --embedding`).
- Integración directa con la aplicación TR Flow (`tr-autocomplete`) para Auto-RAG local.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de embeddings.

## Casos de uso

- Autocompletado semántico de notas personales en escritorio: el modelo convierte un prefijo de media frase en un vector y recupera la nota completa más similar por similitud coseno; está ajustado específicamente sobre 8.000 pares de prefijo a nota en turco, con Recall@1 del 93,3% en el conjunto de evaluación del autor.
- Búsqueda semántica local en turco: indexar documentos o notas en un almacén vectorial y consultar con lenguaje natural sin salir del equipo, usando la cuantización Q4_K_M de 720 MB para portátiles.
- RAG en aplicaciones de escritorio con presupuesto de memoria ajustado: la versión Q3_K_M (625,8 MB) permite desplegar recuperación semántica en máquinas con poca RAM o VRAM.
- Integración en TR Flow (`tr-autocomplete`): colocar el GGUF en `./artifacts/llm/` y el daemon lo detecta y prioriza automáticamente para Auto-RAG local en turco.
- Deduplicación y agrupación de notas o correos: generar embeddings de correos formales y notas de reuniones para detectar duplicados o agrupar por tema mediante similitud coseno.
- Recuperación de fragmentos técnicos bilingües turco-inglés: el conjunto de entrenamiento incluye notas de software e ingeniería en ambos idiomas, lo que permite consultar documentación técnica mixta.
- Servicio de embeddings autoalojado: exponer `llama-server --embedding --pooling mean` en un puerto local (el ejemplo usa 8089) para que otras aplicaciones consuman embeddings sin dependencias en la nube.

## Benchmarks y rendimiento

Evaluación del autor sobre 30 pares no vistos de prefijo de media frase en turco a nota personal (similitud coseno, mean pooling, normalización L2):

| Modelo | Capas / Parámetros | Recall@1 | Recall@3 | MRR | Margen pos-neg |
|---|---:|---:|---:|---:|---:|
| `BILGEM-AI/Bilge-embedding-1B` (base) | 16L / 1,27B | 93,3% | 93,3% | 0,947 | 0,273 |
| `Ulanvamos-Bilge-Mini-13L-RAG` | 13L / 1,09B | 93,3% | 100,0% (+6,7) | 0,967 (+0,020) | 0,280 (+0,007) |

No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,2 GB según cuantización (Q3_K_M 625,8 MB, Q4_K_M 720,1 MB, Q8_0 1,16 GB), más overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el ejemplo de `llama-server` usa `-ngl 99` para descargar todas las capas en GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más (GTX 1650, RTX 3050, RTX 4090, etc.) y también en CPU con RAM suficiente.
- Opciones de despliegue: `llama.cpp` (`llama-server --embedding --pooling mean`), y cualquier runtime compatible con GGUF; el autor lo integra en TR Flow (`tr-autocomplete`).
- Latencia y throughput: no disponibles de forma explícita; el autor indica aproximadamente un 19% de inferencia más rápida respecto al modelo base de 16 capas gracias a la poda.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|---|
| `Ulanvamos-Bilge-Mini-13L-RAG` | 1,09B | 13 | No disponible | bilge-community-1.0 | GGUF | Podado y destilado para RAG de notas en turco; Recall@1 93,3%, MRR 0,967 |
| `BILGEM-AI/Bilge-embedding-1B` (base) | 1,27B | 16 | No disponible | bilge-community-1.0 | No disponible | Modelo original de TÜBİTAK BİLGEM; Recall@1 93,3%, MRR 0,947 |
| Otros modelos de embeddings para turco | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo exclusivamente de embeddings: no genera texto ni soporta tool calling, agentes o razonamiento.
- Solo cubre turco (con algo de inglés en el entrenamiento); el rendimiento en otros idiomas no está documentado.
- El modelo es una obra derivada no oficial: no está respaldado, certificado ni validado por TÜBİTAK BİLGEM, y no debe presentarse como lanzamiento oficial.
- La licencia `bilge-community-1.0` es de tipo "other"; es necesario revisar el texto completo en `https://www.bilge.gov.tr/license/` antes de uso comercial.
- La evaluación se limita a 30 pares de un conjunto propio del autor; no hay benchmarks públicos independientes y el rendimiento fuera de ese dominio (notas personales y prefijos de media frase) puede degradarse.
- La poda de capas (L7, L8, L11) puede afectar a tareas de recuperación distintas de las medidas; no se han publicado evaluaciones en otros dominios.
- La longitud de contexto no está especificada; el ejemplo de despliegue usa `-c 512`, por lo que textos largos pueden requerir fragmentación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- Riesgo de sesgo y alucinación: no aplica directamente al ser un modelo de embeddings, pero los sesgos del corpus de entrenamiento pueden reflejarse en la calidad de la recuperación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge Community: https://www.bilge.gov.tr/license/
- Aplicación TR Flow (`tr-autocomplete`): https://github.com/ulanvamos/tr-autocomplete
- Sitio de Bilge: https://bilge.gov.tr/license
