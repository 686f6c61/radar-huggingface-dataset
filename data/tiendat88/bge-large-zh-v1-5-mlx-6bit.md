# Tiendat88/bge-large-zh-v1.5-mlx-6bit

## Resumen

`Tiendat88/bge-large-zh-v1.5-mlx-6bit` es una cuantizacion de 6 bits del modelo de embeddings `BAAI/bge-large-zh-v1.5`, preparada por el usuario Tiendat88 para ejecutarse en Apple silicon mediante la libreria MLX y el paquete `mlx-embeddings`. El modelo resuelve el problema de busqueda semantica y similitud de frases en chino, generando representaciones vectoriales normalizadas a partir del token CLS.

Se trata de una conversion comunitaria, no afiliada a los autores originales de BAAI, que reduce el tamano del repositorio a aproximadamente 265 MB (0,3 GB segun los metadatos de Hugging Face) frente a los 1,30 GB del modelo original. El contexto de truncado empleado en la model card es de 512 tokens.

Su relevancia actual radica en que permite desplegar un encoder BERT grande de recuperacion semantica en chino en portatiles y equipos con chip Apple, con una perdida medida de calidad muy reducida respecto al modelo original en las dos tareas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder bidireccional tipo transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluacion de la model card) |
| Tipos de cuantizacion | 6 bits (MLX); existe tambien una variante de 8 bits del mismo autor |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (library_name: mlx) |

## Arquitectura y entrenamiento

El modelo base es `BAAI/bge-large-zh-v1.5`, un encoder BERT para generacion de embeddings de frases en chino. Esta version es una cuantizacion de 6 bits realizada con las herramientas de MLX, orientada a la inferencia en Apple silicon. La model card indica que la representacion debe extraerse del primer token (CLS), normalizado en norma L2, y advierte explicitamente de que no se use `text_embeds` de la libreria, que aplica mean pooling y no es el pooling correcto para esta arquitectura.

No se proporcionan datos sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, fases de ajuste con contrastive learning o RLHF) en la informacion disponible. La model card remite a la pagina del modelo original `BAAI/bge-large-zh-v1.5` para obtener los detalles de entrenamiento, limitaciones y citacion.

## Capacidades

- Generacion de embeddings de texto en chino para similitud de frases y busqueda semantica.
- Recuperacion de documentos mediante puntuacion de similitud coseno entre consulta y corpus.
- Normalizacion L2 de vectores de salida para puntuaciones de similitud interpretables en el rango habitual de coseno.
- Prefijo de instruccion para consultas de recuperacion (`"为这个句子生成表示以用于检索相关文章："`), segun el ejemplo de la model card.
- Procesamiento por lotes con padding y truncado a 512 tokens (`padding_side="right"`).
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento; es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en bases documentales en chino: el modelo transforma consultas y pasajes en vectores normalizados y permite ordenar documentos por similitud coseno; la evaluacion XQuAD zh de la model card (600 preguntas sobre 240 documentos) demuestra su uso directo en recuperacion.
- Recomendacion de contenido en aplicaciones en chino: indexacion previa de articulos o productos y calculo de vecinos mas cercanos para sugerir elementos relacionados sin reentrenamiento.
- Deduplicacion y agrupacion de textos: generacion de embeddings por documento y clustering para detectar duplicados o agrupar noticias y tickets de soporte por tematica.
- Busqueda en aplicaciones de escritorio en Mac: al ejecutarse en MLX con 265 MB, permite integrar busqueda por significado en aplicaciones locales sobre Apple silicon sin depender de servicios en la nube.
- Evaluacion de similitud entre pares de frases: puntuacion coseno directa para tareas como control de calidad de traducciones, matching de preguntas frecuentes o verificacion de respuestas candidatas.
- Filtrado previo para sistemas RAG: como recuperador de primera etapa sobre corpus en chino, reduciendo los candidatos que se pasaran a un modelo generativo de mayor tamano.
- Prototipado y experimentacion en portatiles: la variante de 6 bits permite iterar sobre pipelines de recuperacion en equipos con memoria unificada limitada antes de desplegar la version completa en servidor.

## Benchmarks y rendimiento

| Version | Tamano | XQuAD zh nDCG@10 | Ecom nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (BAAI/bge-large-zh-v1.5) | 1,30 GB | 94,1 | 91,4 | – |
| MLX 8-bit (Tiendat88) | 346 MB | 94,1 | 91,5 | 0,9998 |
| MLX 6-bit (Tiendat88) | 265 MB | 94,0 | 91,3 | 0,9965 |

Notas de la model card sobre la evaluacion: XQuAD zh consta de 600 preguntas sobre 240 documentos; Ecom consta de 400 preguntas sobre 2.000 documentos muestreados de un corpus de 100.902. Los corpus muestreados producen puntuaciones mas altas que el corpus completo, por lo que los resultados no son comparables con tablas de clasificacion publicas. Los textos se truncan a 512 tokens y solo se midio en chino.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 0,3 GB (265 MB segun la model card con pesos cuantizados a 6 bits), por lo que cabe con holgura en la memoria unificada de cualquier Mac con chip Apple, incluso en configuraciones basicas de 8 GB.
- Entorno de ejecucion previsto: Apple silicon con la libreria MLX y el paquete `mlx-embeddings`; no se indica compatibilidad con CUDA, ROCm ni CPU x86 en la informacion disponible.
- No se han publicado datos de latencia ni throughput.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI para esta conversion; el unico flujo de uso proporcionado es el script de Python con MLX y AutoTokenizer.
- La cuantizacion de 8 bits del mismo autor (346 MB) es una alternativa con mayor fidelidad al original (coseno 0,9998 frente a 0,9965 de la version de 6 bits).

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Calidad medida | Licencia | Entorno |
|---|---|---|---|---|---|
| Tiendat88/bge-large-zh-v1.5-mlx-6bit | 265 MB | 512 tokens (evaluado) | XQuAD zh 94,0; Ecom 91,3 | MIT | MLX (Apple silicon) |
| Tiendat88/bge-large-zh-v1.5-mlx-8bit | 346 MB | 512 tokens (evaluado) | XQuAD zh 94,1; Ecom 91,5 | MIT | MLX (Apple silicon) |
| BAAI/bge-large-zh-v1.5 (original) | 1,30 GB | 512 tokens (evaluado) | XQuAD zh 94,1; Ecom 91,4 | MIT | Transformers / PyTorch |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha medido y declarado soporte para chino; el rendimiento en otros idiomas no esta documentado.
- Los documentos y consultas se truncan a 512 tokens en la evaluacion, por lo que textos largos pierden informacion.
- Los resultados de benchmark proceden de corpus muestreados (Ecom) y no son comparables con tablas de clasificacion publicas.
- La representacion debe tomarse del token CLS y normalizarse; usar el mean pooling de `text_embeds` de la libreria provoca resultados incorrectos para esta arquitectura.
- Es una conversion comunitaria no afiliada a los autores originales; la model card no documenta el proceso de cuantizacion ni posibles sesgos introducidos por este.
- Riesgo de alucinacion no aplica en el sentido generativo, pero el modelo puede producir similitudes poco fiables en dominios muy alejados del chino general o en textos criticos en robustez semantica.
- La licencia es MIT, la misma del modelo original; conviene revisar en la pagina de `BAAI/bge-large-zh-v1.5` las limitaciones y condiciones de citacion indicadas por los autores.
- El repositorio no registra descargas ni likes en el momento de la consulta (0/0), por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/bge-large-zh-v1.5-mlx-6bit
- Version de 8 bits: https://huggingface.co/Tiendat88/bge-large-zh-v1.5-mlx-8bit
- Modelo base: https://huggingface.co/BAAI/bge-large-zh-v1.5
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
