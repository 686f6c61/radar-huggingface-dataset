# tomosato01/bge-m3-rag-ft-v3

## Resumen

tomosato01/bge-m3-rag-ft-v3 es un ajuste fino del modelo de embeddings multilingüe BAAI/bge-m3, desarrollado por el usuario tomosato01 como proyecto final de un curso de LLM (LLM 講座2 2026). El modelo resuelve una tarea concreta de recuperacion de informacion: dado un par pregunta-chunk, producir representaciones densas que acerquen las preguntas a los fragmentos que contienen la respuesta y alejen los fragmentos recuperados pero irrelevantes. Se trata, por tanto, de un modelo de embedding para RAG, no de un modelo generativo.

Tecnicamente es un encoder de la familia XLM-RoBERTa con 567.754.752 parametros, la misma estructura que el modelo base BAAI/bge-m3 (MIT). El ajuste se realizo mediante LoRA sobre el modelo original y posteriormente se fusionaron los pesos adaptados con los originales, de modo que la arquitectura y el formato de pesos (safetensors) son identicos a los del base. El repositorio ocupa 1,2 GB.

Su relevancia es acotada: es un experimento de ajuste con datos sinteticos en japones, con 18 descargas y 0 likes en el momento de la consulta, y sin resultados de benchmarks publicados. Resulta interesante como ejemplo de pipeline de fine-tuning de un retriever para un dominio concreto (Wikipedia en japones), pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), estructura identica a BAAI/bge-m3 |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base bge-m3 soporta hasta 8192 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; los datos de entrenamiento son en japones (Wikipedia) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder XLM-RoBERTa de 568 M de parametros entrenado para embeddings multilingues con soporte de recuperacion densa, dispersa y multi-vector. El ajuste se aplico con LoRA y despues se fusiono en los pesos originales, por lo que el checkpoint final mantiene exactamente la misma topologia que el base y es compatible con las herramientas que cargan bge-m3.

Los datos de entrenamiento son sinteticos y en japones: se generaron preguntas a partir de un conjunto de chunks distribuidos derivados de Wikipedia en japones (CC BY-SA 4.0). Para cada pregunta se uso como positivo el chunk de origen y como negativos chunks que aparecian en posiciones altas de recuperacion o reranking pero no contenian la respuesta. El texto original no se modifico. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros ni si hubo etapas adicionales de RLHF o DPO (no aplicables a un encoder de este tipo). No se describe ninguna innovacion tecnica mas alla del propio esquema de negativos duros.

## Capacidades

- Generacion de embeddings de frases y pasajes para recuperacion densa (bi-encoder).
- Busqueda semantica pregunta-pasaje en un corpus de chunks.
- Ajuste orientado a negativos duros: penaliza fragmentos recuperados pero irrelevantes.
- Uso como retriever en pipelines RAG (indexacion y consulta).
- Capacidad multilingue heredada del base bge-m3, aunque no verificada ni documentada para este ajuste.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.
- No se documenta soporte de recuperacion dispersa o multi-vector especifico de bge-m3 en este checkpoint.

## Casos de uso

- Busqueda semantica sobre Wikipedia en japones: indexar los chunks con este modelo y recuperar los pasajes mas cercanos a una consulta; es el escenario exacto para el que se entreno.
- RAG en japones para un corpus acotado: usar el modelo como retriever de primera etapa y conectar la salida a un LLM generativo que redacte la respuesta citando los chunks.
- Reordenacion de candidatos: al haberse entrenado con negativos que aparecian en el top de recuperacion, puede emplearse como segundo filtro sobre los resultados de un retriever generico.
- Prototipado academico de pipelines de fine-tuning de retrievers: sirve como referencia de como aplicar LoRA sobre bge-m3 y fusionar los pesos.
- Clasificacion y agrupamiento de documentos japoneses por similitud de embeddings, aprovechando la representacion densa del encoder.
- Deteccion de duplicados o near-duplicates en colecciones de chunks de Wikipedia u otros corpus japoneses.
- Evaluacion comparativa de estrategias de negativos duros en recuperacion, usando este checkpoint como variante experimental frente al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (Recall@k, nDCG, MRR) ni comparaciones con el modelo base, por lo que no es posible cuantificar la mejora del ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo para pesos (568 M de parametros), mas activaciones y batch.
- VRAM estimada en fp16: aproximadamente 1,1 GB para pesos.
- Cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) e incluso en GPUs con 4-6 GB en fp16 con batches pequenos.
- CPU viable para indexacion por lotes, con throughput menor.
- Opciones de despliegue: transformers (AutoModel), sentence-transformers, Text Embeddings Inference (TEI) y, con conversion previa, llama.cpp u Ollama si se dispone de una version GGUF (no se proporciona en el repo).
- Latencia y throughput estimados: no disponibles; dependen del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| tomosato01/bge-m3-rag-ft-v3 | 567.754.752 | no disponible | MIT | Ajuste comunitario, 18 descargas, sin benchmarks |
| BAAI/bge-m3 | 567.754.752 | hasta 8192 tokens (segun el base) | MIT | Modelo oficial, ampliamente adoptado y evaluado en MIRACL y MTEB |
| BAAI/bge-large-en-v1.5 | aproximadamente 335 M | 512 tokens | MIT | Solo ingles, muy usado como retriever |
| intfloat/multilingual-e5-large | aproximadamente 560 M | 512 tokens | MIT | Multilingue, con benchmarks publicados en MTEB |

La comparacion directa con el base bge-m3 es la mas pertinente: misma arquitectura y mismo numero de parametros, con la diferencia de que este checkpoint incorpora el ajuste LoRA fusionado y carece de evaluacion publica. Frente a alternativas como multilingual-e5-large, la ventaja potencial es el ajuste al dominio japones, pero sin metricas no puede confirmarse.

## Limitaciones y advertencias

- No hay resultados de benchmarks ni evaluacion de recuperacion publicados; el rendimiento real frente al base es desconocido.
- El ajuste se hizo exclusivamente con datos sinteticos derivados de Wikipedia en japones, por lo que puede degradar el rendimiento en otros dominios o idiomas respecto al base.
- Riesgo de sobreajuste a la distribucion de preguntas sinteticas generadas por el autor.
- Es un encoder de embeddings: no genera texto y no puede usarse como chatbot ni como modelo de razonamiento.
- La model card no documenta sesgos, limitaciones de contexto ni comportamiento multilingue verificado.
- Aunque la licencia es MIT, los datos derivados de Wikipedia en japones estan bajo CC BY-SA 4.0; conviene revisar las obligaciones de atribucion si se redistribuye el modelo o los datos.
- Proyecto academico con muy poca adopcion (18 descargas, 0 likes): no recomendado para produccion sin validacion propia en el dominio objetivo.
- No se proporcionan versiones cuantizadas ni GGUF en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomosato01/bge-m3-rag-ft-v3
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
