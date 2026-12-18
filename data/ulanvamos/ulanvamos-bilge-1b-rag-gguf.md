# ulanvamos/ulanvamos-bilge-1b-rag-gguf

## Resumen

Ulanvamos-Bilge-1B-RAG (GGUF) es una conversion comunitaria a formato GGUF del modelo de embeddings `BILGEM-AI/Bilge-embedding-1B`, desarrollado originalmente por TÜBİTAK BİLGEM y distribuido por el usuario `ulanvamos`. No es una publicacion oficial de TÜBİTAK ni de TÜBİTAK BİLGEM. Su proposito es ofrecer cuantizaciones listas para ejecutar en `llama.cpp` orientadas a busqueda semantica y RAG en turco, con el pre-tokenizador nativo `bilge` (`tokenizer.ggml.pre = "bilge"`).

El modelo cuenta con 1.268.058.144 parametros (aproximadamente 1,27 mil millones) y una dimension de embedding de 2048, con 16 capas completas. Se publica en tres cuantizaciones GGUF (Q4_K_M, IQ4_XS y Q3_K_M) con tamanos de 793 MB, 737 MB y 682 MB respectivamente. Su relevancia inmediata radica en que permite ejecutar un modelo de embeddings turco de 1,27B en hardware local modesto sin necesidad de GPU de gran formato, integrandose en el ecosistema TR Flow (`tr-autocomplete`) y en servidores `llama-server` con modo embedding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 16 capas (modelo de embeddings; detalles internos de atencion no disponibles) |
| Parametros totales | 1.268.058.144 (aprox. 1,27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 512`) |
| Tipos de cuantizacion | Q4_K_M (793 MB), IQ4_XS (737 MB), Q3_K_M (682 MB) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | `bilge-community-1.0` (TÜBİTAK Bilge Community License) |
| Formato de pesos | GGUF |
| Dimension de embedding | 2048 |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base `Bilge-embedding-1B` es un modelo de embeddings de 16 capas con 1,27B de parametros y representaciones de 2048 dimensiones, orientado a recuperacion semantica en turco. La version publicada aqui es una conversion comunitaria a GGUF para `llama.cpp`, que preserva las 16 capas completas del modelo original y anade el pre-tokenizador nativo `bilge` de `llama.cpp` para tokenizacion correcta del turco.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO o ajuste contrastivo para embeddings. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la informacion proporcionada. Existe una variante derivada, `ulanvamos-bilge-mini-13l-rag-gguf`, con 13 capas podadas y destilada para autocompletado, descrita por el autor como mas rapida, pero sus detalles tecnicos no se incluyen en esta ficha.

## Capacidades

- Generacion de embeddings de 2048 dimensiones para busqueda semantica y recuperacion de informacion en turco.
- Extraccion de caracteristicas (`feature-extraction`) mediante pooling por media (`--pooling mean`).
- Integracion con `llama.cpp` y `llama-server` en modo embedding (`--embedding`).
- Soporte para RAG local en turco, orientado a indexacion y recuperacion de documentos.
- Compatibilidad con el ecosistema TR Flow (`tr-autocomplete`) para autocompletado y memoria/RAG de escritorio.
- Tokenizacion especifica para turco mediante el pre-tokenizador `bilge`.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento; el modelo es exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica local en turco: indexar documentacion interna en turco y recuperar fragmentos relevantes mediante similitud de embeddings generados por el modelo, ejecutando `llama-server` en modo embedding con pooling por media.
- RAG para atencion al cliente en turco: construir un pipeline de recuperacion aumentada que consulte una base de conocimiento turca y alimente a un LLM generador con los fragmentos mas relevantes, aprovechando la dimension de 2048 para representaciones densas.
- Autocompletado y asistencia de escritura en turco: integrar el modelo en TR Flow (`tr-autocomplete`) para sugerencias contextuales en aplicaciones de escritorio, descargando y seleccionando la cuantizacion desde la pestana Hafiza & RAG.
- Recuperacion de informacion en entornos sin GPU: desplegar la cuantizacion Q3_K_M (682 MB) o IQ4_XS (737 MB) en equipos de sobremesa o portatiles con CPU, usando `llama.cpp` para busqueda semantica sobre corpus turcos.
- Deduplicacion y clustering de documentos turcos: generar embeddings de articulos, tickets o registros y agruparlos por similitud coseno para detectar duplicados o temas recurrentes.
- Clasificacion y enrutamiento de consultas: calcular embeddings de consultas entrantes en turco y asignarlas a categorias predefinidas mediante comparacion con prototipos, como paso previo a un sistema de ticketing.
- Filtrado semantico en pipelines de datos: usar el modelo para puntuar la relevancia de documentos turcos respecto a una consulta antes de pasarlos a etapas posteriores de procesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-0,8 GB para Q4_K_M, 0,74 GB para IQ4_XS y 0,68 GB para Q3_K_M, segun el tamano de los ficheros GGUF publicados.
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente, incluyendo GTX 1650, RTX 3050, RTX 4060 o superiores. El ejemplo de uso emplea `-ngl 99` para descargar todas las capas en GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--embedding --pooling mean`), TR Flow (`TRFlow.exe`, pestana Hafiza & RAG) y cualquier runtime compatible con GGUF que soporte el pre-tokenizador `bilge`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ulanvamos-Bilge-1B-RAG (GGUF) | 1,27B | No disponible | Turco | bilge-community-1.0 | GGUF | Conversion comunitaria de Bilge-embedding-1B, 3 cuantizaciones |
| BILGEM-AI/Bilge-embedding-1B | 1,27B | No disponible | Turco | bilge-community-1.0 | No disponible | Modelo base oficial de TÜBİTAK BİLGEM |
| Ulanvamos-Bilge-mini-13L-RAG (GGUF) | No disponible | No disponible | Turco | bilge-community-1.0 | GGUF | Variante podada a 13 capas y destilada para autocompletado, descrita como mas rapida |
| Ulanvamos-Bilge-5B-TR-Autocomplete-WSP (GGUF) | No disponible | No disponible | Turco | bilge-community-1.0 | GGUF | LLM de autocompletado de 5B del mismo autor, fuera de la categoria de embeddings |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en turco (`tr`); su rendimiento en otros idiomas no esta documentado y probablemente sea limitado.
- Es una conversion comunitaria no oficial; no cuenta con el respaldo ni la validacion de TÜBİTAK o TÜBİTAK BİLGEM.
- La licencia `bilge-community-1.0` impone condiciones especificas de atribucion ("Built with Bilge — https://bilge.gov.tr/license") y puede restringir el uso comercial; es necesario revisar los terminos completos antes de desplegar en produccion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad de recuperacion frente a alternativas.
- La longitud de contexto no esta documentada; el ejemplo de uso emplea `-c 512`, lo que sugiere ventanas cortas en la configuracion recomendada.
- Al ser un modelo de embeddings, no genera texto ni soporta tool calling, agentes o razonamiento multi-paso; debe combinarse con un LLM generador en pipelines RAG.
- Riesgo de sesgos y alucinacion en la recuperacion: no hay informacion sobre la composicion del dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Las cuantizaciones Q3_K_M e IQ4_XS reducen el tamano pero pueden degradar la calidad de los embeddings frente a Q4_K_M; no se documenta la perdida de rendimiento por cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/ulanvamos/ulanvamos-bilge-1b-rag-gguf
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Variante podada 13L: https://huggingface.co/ulanvamos/ulanvamos-bilge-mini-13l-rag-gguf
- LLM de autocompletado 5B: https://huggingface.co/ulanvamos/ulanvamos-bilge-5b-tr-autocomplete-wsp-gguf
- Repositorio TR Flow: https://github.com/ulanvamos/tr-autocomplete
- Licencia Bilge Community: https://www.bilge.gov.tr/license/
