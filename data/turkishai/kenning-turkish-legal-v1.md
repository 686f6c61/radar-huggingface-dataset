# turkishai/kenning-turkish-legal-v1

## Resumen
Kenning Turkish Legal v1 es un modelo de embeddings en abierto especializado en recuperación semántica sobre texto jurídico turco: contratos, jurisprudencia (*içtihat*) y normativa (*mevzuat*). Lo desarrolla RuneLab y se distribuye como réplica comunitaria en el repositorio `turkishai/kenning-turkish-legal-v1`, que no altera los pesos originales y añade únicamente la atribución y la documentación de licencia. El modelo es un fine-tune de Google EmbeddingGemma 2, un encoder de texto de 271 millones de parámetros, y se presenta como el primer ajuste de ese modelo base orientado al dominio jurídico turco.

Su relevancia estriba en que cubre un nicho poco atendido —el retrieval jurídico en turco— con licencia Apache 2.0 y compatibilidad directa con Sentence Transformers, lo que facilita integrarlo como recuperador de primera etapa en pipelines RAG. Según los datos declarados por el autor, mejora en 2,50 puntos de nDCG@10 al modelo base en la media de los conjuntos de prueba legales Mizan (48,44 a 50,94) y se sitúa en la misma liga que bge-m3 en recuperación jurídica, con ventaja en normativa y jurisprudencia pero por detrás en contratos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer con embeddings tipo EmbeddingGemma 2, descendiente de `google/embeddinggemma-2` |
| Parametros totales | 271.002.648 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se publica en safetensors; el autor no detalla cuantizaciones GGUF u otras) |
| Idiomas soportados | Turco (`tr`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 1,1 GB), con `truncate_dim=768` para Matryoshka |

## Arquitectura y entrenamiento
El modelo parte de EmbeddingGemma 2, un codificador de texto de 271 millones de parámetros de Google diseñado para incrustar textos en vectores densos; sobre ese modelo base se ha realizado un ajuste fino con datos del dominio jurídico turco. El resultado conserva las características del modelo original, incluida la naturaleza Matryoshka de los embeddings, que permite truncar la dimensión de salida hasta 768 dimensiones —configuración usada en todos los resultados de benchmark declarados— a cambio de reducir coste de almacenamiento y búsqueda.

No se han publicado en la información disponible detalles sobre el volumen de pares de entrenamiento, la composición del conjunto de datos, la presencia de técnicas de refinamiento como RLHF o DPO, ni innovaciones adicionales de atención o decodificación. El autor subraya que el rendimiento general en turco, inglés y multilingual se mantiene a la par del modelo base.

## Capacidades
- Generación de embeddings de similitud semántica para textos jurídicos turcos.
- Recuperación en dos dominios diferenciados: contratos y documentos contractuales, y normativa y jurisprudencia turca.
- Soporte de Matryoshka (dimensión de salida truncable a 768 d).
- Compatibilidad nativa con `sentence-transformers` mediante los prompts oficiales de EmbeddingGemma 2.
- Uso como recuperador de primera etapa en pipelines RAG.
- Búsqueda semántica y extracción de características vectoriales.
- Capacidad bilingual limitada a turco e inglés.

## Casos de uso
- **Recuperación normativa en asesorías jurídicas:** dado un consulta en lenguaje natural, el modelo recupera artículos y reglamentos turcos relevantes gracias a su ajuste específico sobre texto regulatorio, lo que reduce la dispersión de resultados respecto a modelos genéricos.
- **RAG sobre contratos corporativos:** embebe cláusulas de contratos y permite localizar provisiones similares o relevantes; el nDCG@10 de 81,27 en Mizan Contracts indica buen comportamiento en dominios contracturales.
- **Buscador interno de legislación para administración pública:** indexa corpus de mevzuat y devuelve los fragmentos más afines semánticamente, con soporte para consultas cruzadas en inglés cuando se requiere.
- **Apoyo a revisión documental en litigios:** localiza pasajes de sentencias y jurisprudencia (*içtihat*) semánticamente afines a los hechos de un caso; los resultados se presentan como candidatos para revisión humana.
- **Construcción de bases vectoriales turcas de dominio legal:** integración directa en vector stores mediante Sentence Transformers, con dimensión truncable a 768 para economizar almacenamiento en corpus de cientos de miles de documentos.
- **Plataformas de cumplimiento normativo:** consulta semántica sobre regulaciones financieras o laborales turcas para técnicos y revisores, con resultados acotados al idioma y dominio del modelo.

## Benchmarks y rendimiento

| Conjunto de prueba | Metrica | Valor | Referencia |
|---|---|---|---|
| Mizan Legal (media de Contracts, Caselaw, Regulation) | nDCG@10 (768d) | 50,94 | +2,50 sobre el modelo base (48,44) |
| Mizan Contracts | nDCG@10 (768d) | 81,27 | por debajo de bge-m3 (86,08) |
| Mizan Caselaw | nDCG@10 (768d) | 30,51 | por encima de bge-m3 (29,30) |
| Mizan Regulation | nDCG@10 (768d) | 41,04 | por encima de bge-m3 (38,04) |

No se han publicado resultados adicionales en la información disponible fuera de los declarados por el autor; no constan verificaciones externas.

## Requisitos de hardware
- El modelo tiene 271 millones de parámetros y, en pesos safetensors de precisión nativa, el repositorio ocupa unos 1,1 GB; un despliegue en fp16 rondaría los 500–600 MB de VRAM, aunque la cifra exacta no está publicada.
- Recomendación general para un encoder de este tamaño: cabe en una GPU consumer como RTX 3060 (12 GB), RTX 4070 o RTX 4090; también en Apple Silicon y en CPU para cargas moderadas.
- En aceleración profesional (A100, H100) escalaría el throughput, aunque para inferencia de embeddings en producción lo habitual es usar una GPU media.
- Opciones de despliegue: `sentence-transformers` (biblioteca indicada por el autor), integración con frameworks de vectorización y vector stores HTTPS compatibles. No se especifican configuraciones para vLLM, llama.cpp u Ollama porque el modelo se publica en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento jurídico turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenning Turkish Legal v1 | 271 M | No disponible | Media 50,94; Contracts 81,27; Caselaw 30,51; Regulation 41,04 | Apache 2.0 | Hugging Face (réplica de `runelab-ai/kenning-turkish-legal-v1`) |
| EmbeddingGemma 2 (base) | 271 M | No disponible | Media 48,44 (sin ajuste doméstico) | Apacha 2.0 | Google, Hugging Face |
| bge-m3 | No disponible | No disponible | Media 51,14; Contracts 86,08; Caselaw 29,30; Regulation 38,04 | No disponible en la información | Hugging Face |

En resumen, el ajuste coloca al modelo a la altura de bge-m3 en la media jurídica y supera a bge-m3 en normativa y jurisprudencia, mientras que bge-m3 mantiene ventaja en contratos. Frente a EmbeddingGemma 2 base, la mejora en dominio jurídico turco es de 2,50 puntos de nDCG@10.

## Limitaciones y advertencias
- Sesgos de dominio: el modelo está ajustado a texto jurídico turco, por lo que puede trasladar sesgos de ese corpus; el autor no documenta análisis de sesgos.
- Riesgo de alucinación indirecta: aunque se trate de un modelo de embeddings, los resultados de recuperación dependen de la calidad de los índices y pueden devolver pasajes no pertinentes; el autor recomienda revisión humana.
- No debe usarse como fuente de consejo jurídico ni como base de decisiones legales automatizadas sin intervención humana, según indicaciones del propio autor.
- Rendimiento moderado en jurisprudencia (nDCG@10 de 30,51 en Mizan Caselaw): conviene combinarlo con reordenadores o filtros adicionales.
- Idioma: solo turco e inglés; no está orientado a otros idiomas ni a dominios generalistas, donde iguala al modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero se debe citar al autor original y cumplir las obligaciones de atribución; la réplica de `turkishai` solo añade documentación de licencia y no modifica pesos.
- Longitud de contexto no documentada en la información disponible; conviene verificar el límite práctico del modelo base antes de embeber documentos largos troceados.

## Enlaces
- [Repositorio Hugging Face (réplica comunitaria)](https://huggingface.co/turkishai/kenning-turkish-legal-v1)
- [Repositorio original: runelab-ai/kenning-turkish-legal-v1](https://huggingface.co/runelab-ai/kenning-turkish-legal-v1)
- [Árbol de pesos original (commit d318f86)](https://huggingface.co/runelab-ai/kenning-turkish-legal-v1/tree/d318f869b1998f947c0058e215a6c8219ed156a0)
- [Modelo base: google/embeddinggemma-2](https://huggingface.co/google/embeddinggemma-2)
- [Página del modelo (EN)](https://runelab.ai/en/models/kenning-turkish-legal)
- [Página del modelo (TR)](https://runelab.ai/models/kenning-turkish-legal)
- [Artículo interactivo (EN)](https://runelab.ai/en/blog/post/finding-the-right-clause)
- [Rehber interactivo (TR)](https://runelab.ai/blog/post/dogru-maddeyi-bulmak)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
