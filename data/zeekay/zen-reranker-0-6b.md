# zeekay/zen-reranker-0.6B

## Resumen

Zen Reranker 0.6B es un modelo de reordenamiento (reranker) basado en arquitectura cross-encoder, disenado para puntuar la relevancia de documentos en pipelines de recuperacion aumentada por generacion (RAG) y busqueda semantica. Lo publica Zen LM, proyecto co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation, y esta distribuido bajo licencia Apache-2.0 con pesos abiertos evaluables directamente en Hugging Face.

La ficha corresponde al fork de investigacion personal de Zach Kelling (zeekay), derivado del modelo canonico `zenlm/zen-reranker-0.6B`. El modelo tiene aproximadamente 595 millones de parametros en pesos (0,6 mil millones), se sirve con la libreria `transformers` y usa el pipeline `text-classification`. Su proposito es filtrar y ordenar candidatos recuperados por un retriever previo, mejorando la precision de los resultados finales en tareas de busqueda y generacion con contexto.

Es relevante ahora porque los rerankers cross-encoder son el cuello de botella de calidad en sistemas RAG reales: un modelo de 0,6 B puede ejecutarse en GPU de consumo mientras aporta una mejora sustancial frente a la puntuacion puramente vectorial, y su licencia permisiva permite despliegue comercial sin restricciones de uso derivadas de copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en Qwen3 (tag `qwen3`); no se detalla si es transformer denso estandar |
| Parametros totales | 595.776.512 (~0,6 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; no se enumeran variantes GGUF) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un cross-encoder de reordenamiento para puntuacion de recuperacion de alta precision dentro de la suite Zen LM, etiquetado con la arquitectura base Qwen3. Un cross-encoder procesa conjuntamente consulta y documento en una unica pasada por el transformer, produciendo una puntuacion de relevancia; esto lo diferencia de los bi-encoders, que calculan embeddings independientes y comparan por similitud coseno. El pipeline declarado es `text-classification`, coherente con ese esquema de puntuacion binaria o escalar de relevancia.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El modelo deriva por finetune del checkpoint canonico `zenlm/zen-reranker-0.6B`, y este fork se etiqueta como "Zach Kelling (zeekay) Research Edition".

## Capacidades

- Reordenamiento de documentos recuperados: puntua pares consulta-documento y permite ordenar candidatos por relevancia en pipelines de recuperacion.
- Integracion en pipelines RAG: pensado para la segunda etapa de busqueda (retrieve-then-rerank), a continuacion de un retriever vectorial o lexical.
- Clasificacion de texto: el pipeline declarado es `text-classification`, por lo que emite etiquetas o puntuaciones de relevancia.
- Soporte multilingue limitado a ingles y chino segun los metadatos de idioma.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`), lo que habilita despliegue como servidor de inferencia dedicado, y con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de generacion de texto libre, razonamiento multi-paso, tool calling, agentes, vision ni audio en la informacion disponible; a pesar del tag `text-generation`, el pipeline efectivo es `text-classification`.

## Casos de uso

- Busqueda empresarial sobre documentacion interna: un retriever vectorial obtiene los 50 candidatos mas similares y el reranker los reordena con puntuacion cruzada consulta-documento, reduciendo falsos positivos antes de mostrar resultados al empleado.
- Generacion aumentada por recuperacion (RAG) en atencion al cliente: el modelo selecciona los 3-5 fragmentos mas relevantes de la base de conocimiento para que el LLM generador construya la respuesta con menos ruido contextual.
- Sistemas de preguntas y respuestas sobre SOP o manuales tecnicos: tras la busqueda inicial, el cross-encoder discrimina entre fragmentos superficialmente similares pero semanticamente distintos, mejorando la precision de la respuesta final.
- Reordenamiento multilingue en corpus ingles-chino: soporta consultas y documentos tanto en ingles como en chino, lo que permite usarlo en bases de conocimiento bilingues sin duplicar infraestructura.
- Filtrado de resultados en buscadores de codigo o documentacion de producto: puntua fragmentos recuperados por un retriever para reducir el ruido antes de la presentacion.
- Evaluacion de relevancia para experimentos de investigacion: al ser un fork de investigacion bajo Apache-2.0, sirve como baseline reproducible para comparar estrategias de reordenamiento sin restricciones de licencia.
- Despliegue como servicio dedicado de inferencia con Text Embeddings Inference: el tag `text-embeddings-inference` indica compatibilidad con este servidor, adecuado para exponer el reranker por API en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,4 GB solo para pesos, mas overhead de activaciones; en practica puede reducirse con fp16/bf16 a unos 1,2-1,5 GB.
- En cuantizacion de 8 bits o 4 bits la huella de pesos baja a unos 0,6 GB y 0,3 GB respectivamente, aunque no se documentan ficheros cuantizados en el repositorio.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; encajan A100, H100, L40S, A10G y tambien GPUs de consumo como RTX 4090, RTX 3090, RTX 4070 o RTX 3060 de 12 GB.
- Cabe en GPU de consumo: si, en una gama amplia (RTX 3060 12 GB o superior), e incluso en GPU integradas con cuantizacion, si se dispusiera de ella.
- Opciones de despliegue: `transformers` directamente, Text Embeddings Inference (declarado en los tags) y, con conversion previa no documentada, llama.cpp u Ollama; no se menciona vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (0,6 B), en un cross-encoder tipico se espera una latencia de decenas de milisegundos por par consulta-documento en GPU de gama alta, pero es una estimacion, no un dato publicado.
- Tamano del repositorio: 1,2 GB.

## Comparativa con modelos similares

La informacion disponible no proporciona comparativas oficiales ni benchmarks frente a otros rerankers. La tabla siguiente recoge unicamente los datos conocidos de este modelo y deja las alternativas marcadas como no disponibles, sin inventar cifras.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zen-reranker-0.6B (este modelo) | 595.776.512 (~0,6 B) | no disponible | en, zh | Apache-2.0 | Hugging Face, transformadores y TEI |
| zenlm/zen-reranker-0.6B (canonico) | 0,6 B segun el nombre del modelo | no disponible | en, zh | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

Los unicos modelos comparables identificables en la informacion son el checkpoint canonico `zenlm/zen-reranker-0.6B`, del que este fork deriva, y el resto de la coleccion Zen Reranker citada en la model card. No se mencionan otros rerankers (por ejemplo de otros proveedores) en la documentacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al tratarse de un modelo entrenado con datos no descritos, cualquier sesgo derivado del corpus de entrenamiento es desconocido.
- Riesgo de alucinacion: al ser un cross-encoder clasificador, no genera texto libre; el riesgo principal es de calibracion deficiente de las puntuaciones (falsos positivos o negativos en la relevancia), no de alucinacion generativa.
- Limitaciones de contexto: la longitud maxima de secuencia no esta publicada; no conviene asumir ventanas largas para documentos extensos sin verificarlo en la configuracion del checkpoint.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; es preciso revisar los ficheros `LICENSE` y `NOTICE` del repositorio.
- Caveat de produccion: este repositorio es un fork personal de investigacion (edicion de zeekay) con 0 descargas y 0 likes; para despliegues en produccion conviene evaluar y, si procede, usar el checkpoint canonico `zenlm/zen-reranker-0.6B`.
- El tag `text-generation` aparece en los metadatos aunque el pipeline efectivo es `text-classification`; conviene verificar el uso esperado con la configuracion del modelo antes de integrarlo como generador.
- No se documentan datos de entrenamiento, evaluacion ni requisitos de runtime, por lo que la calidad real frente a otros rerankers debe validarse con un conjunto de evaluacion propio.

## Enlaces

- Repositorio Hugging Face (este fork): https://huggingface.co/zeekay/zen-reranker-0.6B
- Modelo canonico base: https://huggingface.co/zenlm/zen-reranker-0.6B
- Arbol de ficheros del modelo canonico: https://huggingface.co/zenlm/zen-reranker-0.6B/tree/main
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Sitio del proyecto Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Web personal de Zach Kelling: https://zeekay.io
- Blog de Zach Kelling: https://blog.zeekay.io
