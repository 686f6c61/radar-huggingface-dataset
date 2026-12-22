# turkishai/Mecellem-Qwen3-1.7B-TR

## Resumen

Mecellem-Qwen3-1.7B-TR es un modelo de lenguaje especializado en turco juridico, desarrollado por newmindai y distribuido en el repositorio turkishai/Mecellem-Qwen3-1.7B-TR como espejo comunitario. Parte del modelo base Qwen/Qwen3-1.7B y se adapta mediante preentrenamiento continuado (CPT) sobre textos legales y oficiales turcos, con una estrategia de aprendizaje por curriculo en cuatro fases disenada para acomodar la complejidad linguistica del turco.

El modelo cuenta con 1.7B parametros en arquitectura decoder-only de Qwen3 con atencion de consulta agrupada (GQA), 28 capas y una longitud maxima de contexto de 40.960 tokens. El CPT se realizo sobre aproximadamente 225.000 millones de tokens (250.739.476.454 exactos) combinando fuentes juridicas turcas (Yargitay, Danistay, YOKTEZ) con datos web generales en turco (FineWeb2, CulturaX) y contenidos adicionales en ingles, matematicas, codigo Python y otros idiomas.

Su relevancia actual radica en que demuestra que el preentrenamiento continuado con curriculo por fases sobre un modelo pequeno de proposito general puede reducir la perplejidad en texto juridico turco un 36,2% respecto al Qwen3-1.7B original, manteniendo capacidades generales del lenguaje. Se publica bajo licencia Apache 2.0 y esta orientado a tareas de generacion de texto en el ambito legal turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (Qwen3) con GQA, SwiGLU, RoPE y RMSNorm |
| Parametros totales | 2.031.739.904 (metadatos del Hub; 1.7B nominales) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (max position embeddings) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Turco (tr) e ingles (en); datos adicionales de espanol, arabe, ruso y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Capas | 28 |
| Hidden size | 2.048 |
| FFN hidden size | 6.144 |
| Cabezas de atencion | 16 |
| Cabezas KV (GQA) | 8 |
| Tamano del repositorio | 4,1 GB |
| Longitud de secuencia en entrenamiento | 4.096 tokens |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only basado en Qwen3-1.7B, con 28 capas, hidden size de 2.048, FFN de 6.144, 16 cabezas de atencion y 8 cabezas KV mediante GQA, activacion SwiGLU, codificacion posicional RoPE y normalizacion RMSNorm. El modelo se adapta mediante preentrenamiento continuado en cuatro fases con aprendizaje por curriculo: fase 1 (~3,7B tokens) con textos turcos cortos y generales; fase 2 (~57B tokens) con contenido juridico y terminologia de dominio; fase 3 (~165B tokens) con textos normativos largos y estructuralmente complejos; y fase 4 (~24,9B tokens) con refinamiento de dominio mixto.

El entrenamiento se ejecuto en el supercomputador MareNostrum 5 del Barcelona Supercomputing Center con GPUs NVIDIA H100 de 64 GB, usando NVIDIA NeMo con Megatron-Core, precision BF16, optimizador Adam con schedule coseno (learning rate maximo 5x10^-5, minimo 5x10^-6, weight decay 0,01) y warmup dependiente de la fase (200 a 2.340 pasos). La composicion del dataset incluye Yargitay (10,3M secuencias, ~3,43B tokens), Danistay (151K secuencias, ~0,11B tokens), tesis academicas YOKTEZ (21,1M secuencias, ~9,61B tokens tras procesamiento DocsOCR) y datos generales turcos de FineWeb2 y CulturaX (212M secuencias, ~96,17B tokens). El resultado reportado es una reduccion del 36,2% en perplejidad sobre texto juridico turco frente al modelo base.

## Capacidades

- Generacion de texto en turco e ingles con enfasis en dominio juridico.
- Comprension y generacion de textos legales turcos: decisiones judiciales, articulos legales, documentos regulatorios y tesis academicas.
- Razonamiento sobre terminologia juridica y patrones de razonamiento legal.
- Capacidades generales de lenguaje preservadas tras el CPT (el modelo mantiene datos generales de turco, ingles, matematicas y codigo Python en el entrenamiento).
- Soporte conversacional (etiqueta conversational en los metadatos del Hub).
- Compatible con text-generation-inference y endpoints del Hub.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (thinking mode) en la informacion proporcionada.

## Casos de uso

- Asistencia en redaccion juridica: el modelo puede generar borradores de escritos, demandas o contratos en turco aprovechando su entrenamiento sobre textos legales oficiales y su contexto de 40.960 tokens para manejar documentos extensos.
- Analisis de jurisprudencia: con 3,43B tokens de Yargitay y 0,11B de Danistay en el entrenamiento, es adecuado para resumir o clasificar decisiones judiciales turcas y extraer argumentos legales.
- Consulta de normativa y legislacion: la fase 3 del entrenamiento se centro en textos normativos largos, lo que lo hace util para responder preguntas sobre articulos legales y documentos regulatorios.
- Apoyo a la investigacion academica: los ~9,61B tokens de tesis de YOKTEZ permiten asistir en la redaccion y revision de textos academicos juridicos en turco.
- Sistemas de atencion al ciudadano en administracion publica: puede gestionar consultas sobre procedimientos legales en turco con contexto largo para conversaciones multi-turno.
- Clasificacion y extraccion de informacion en documentos legales: integrable en pipelines de procesamiento documental para identificar clausulas, partes o fechas en contratos y sentencias.
- Generacion aumentada por recuperacion (RAG) sobre corpus juridico: su ventana de 40.960 tokens y su conocimiento de dominio lo hacen apto para responder con documentos legales recuperados como contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo reportado es la reduccion del 36,2% en perplejidad sobre texto juridico turco respecto al Qwen3-1.7B base. En la informacion de entrenamiento se mencionan metricas de eficiencia: fase 1 con 50 nodos y 200 GPUs H100, throughput de 3,77M tokens/segundo y MFU mediana del 20,7%.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4 GB solo para pesos (2.031.739.904 parametros x 2 bytes), mas memoria para KV cache y activaciones; en la practica se recomienda al menos 6-8 GB.
- En cuantizacion de 8 bits el modelo ocuparia aproximadamente 2 GB de pesos; en 4 bits, alrededor de 1 GB (estimacion basada en el numero de parametros, no en cuantizaciones publicadas).
- Cabe en GPUs de consumo como RTX 3060 12GB, RTX 4070, RTX 4090, y en GPUs de gama media con 8 GB o mas en BF16.
- GPUs de datacenter recomendadas: A100, H100, L40S para despliegues de alto throughput.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag del Hub); no se documentan otros formatos como GGUF, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mecellem-Qwen3-1.7B-TR | 1.7B (2.03B en metadatos) | 40.960 tokens | Turco juridico (CPT sobre Qwen3-1.7B) | Apache 2.0 | Hugging Face (espejo de newmindai) |
| Qwen/Qwen3-1.7B | 1.7B | 40.960 tokens (segun arquitectura Qwen3) | Proposito general multilingue | Apache 2.0 | Hugging Face |
| newmindai/Mecellem-Qwen3-1.7B-TR | 1.7B | 40.960 tokens | Turco juridico (repositorio original) | Apache 2.0 | Hugging Face |

El modelo se diferencia del Qwen3-1.7B base por el CPT de 225.000 millones de tokens sobre dominio legal turco, con la mejora de perplejidad del 36,2% reportada. Respecto al repositorio original de newmindai, es un espejo identico en pesos y licencia mantenido por la comunidad Turkish AI. No se dispone de datos de otros modelos especializados en turco juridico en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el entrenamiento con fuentes judiciales turcas (Yargitay, Danistay) y tesis academicas puede heredar sesgos presentes en esas fuentes; no se documenta analisis de sesgos.
- Riesgo de alucinacion: como todo modelo generativo de 1.7B, puede producir contenido juridico incorrecto o inventado; no debe usarse como fuente autoritativa sin verificacion humana.
- Limitaciones de idioma: el entrenamiento se centra en turco; el soporte de ingles y otros idiomas (espanol, arabe, ruso, chino) es secundario y no se evalua su calidad.
- Tamano reducido: con 1.7B parametros, el rendimiento en razonamiento complejo sera inferior al de modelos de mayor escala, aunque este especializado en dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el espejo mantiene la licencia original y pide citar el repositorio original de newmindai.
- Caveat de produccion: el repositorio es un espejo comunitario con 0 descargas y 0 likes en el momento de la ficha; debe verificarse la integridad frente al repositorio original antes de desplegar.
- No se documentan cuantizaciones oficiales ni soporte de tool calling, lo que limita su uso directo en pipelines de agentes sin capas adicionales.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/turkishai/Mecellem-Qwen3-1.7B-TR
- Repositorio original: https://huggingface.co/newmindai/Mecellem-Qwen3-1.7B-TR
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper: https://arxiv.org/abs/2601.16018
- Paper (pagina Hugging Face): https://huggingface.co/papers/2601.16018
- Codigo: https://github.com/newmindai/mecellem-models
- Referencia adicional (tag arxiv): https://arxiv.org/abs/2409.00000
