# yingchen-ai/DawnRank-4B

## Resumen

DawnRank-4B es un reranker de texto en arquitectura cross-encoder, desarrollado por yingchen-ai y derivado por ajuste fino del modelo Yuanbao-Search/Yuanbao-Reranker-4B. Con 4.021.784.576 parametros (unos 4B), su funcion es puntuar la relevancia de un documento respecto a una consulta y a una instruccion del usuario, devolviendo una decision binaria "yes"/"no" a partir de la probabilidad del token correspondiente. Esta pensado para la fase de reordenacion en pipelines de recuperacion aumentada por generacion (RAG) y busqueda semantica.

El modelo se apoya en la familia Qwen3 (tag `qwen3` en el repositorio) y hereda el tokenizador con formato de chat (`<|im_start|>`), lo que permite introducir instrucciones en el prompt y hacer que el reranker sea sensible a requisitos especificos ("instruction-aware"). Soporta chino, ingles y otros idiomas dentro de la etiqueta `multilingual`, y se distribuye con licencia Apache-2.0, lo que facilita su uso comercial sin restricciones adicionales.

Su relevancia actual radica en que ofrece una alternativa abierta de 4B parametros para reordenacion de alta precision, con pesos en safetensors compatibles con `transformers` y un patron de inferencia sencillo basado en la diferencia de logits entre los tokens "yes" y "no". El informe tecnico esta anunciado como pendiente de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer causal (familia Qwen3), adaptado para ranking |
| Parametros totales | 4.021.784.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | Chino (zh), ingles (en), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

DawnRank-4B es un cross-encoder construido sobre un modelo de lenguaje causal de la familia Qwen3, con 4.021 millones de parametros. En lugar de generar texto libre, el modelo evalua conjuntamente consulta, instruccion y documento en un unico pase y emite una respuesta restringida a "yes" o "no". La puntuacion de relevancia se obtiene calculando la diferencia entre los logits de los tokens "yes" y "no" en la capa de salida, tal como muestra el codigo de inicio rapido de la model card. El prompt incluye un prefijo de sistema que define la tarea de juicio y un sufijo de asistente con etiquetas think vacias antes de la respuesta.

El modelo se obtiene por ajuste fino de Yuanbao-Search/Yuanbao-Reranker-4B. No se han publicado en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El autor indica que el informe tecnico se publicara proximamente.

## Capacidades

- Reordenacion de documentos (reranking) en tareas de recuperacion de informacion, con puntuacion basada en la diferencia de logits entre "yes" y "no".
- Reranking sensible a instrucciones: el prompt permite especificar requisitos adicionales que el modelo tiene en cuenta al juzgar la relevancia.
- Procesamiento multilingue, con cobertura declarada de chino, ingles y otros idiomas.
- Evaluacion conjunta consulta-documento en un unico pase (cross-encoder), lo que permite capturar interacciones finas entre ambos.
- Integracion con el ecosistema `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer`.
- No se documentan en la informacion disponible capacidades de generacion libre, tool calling, agentes, vision ni audio; el modelo esta especializado en ranking.

## Casos de uso

- Reordenacion en pipelines RAG: tras una primera fase de recuperacion por embeddings o BM25, DawnRank-4B reordena los candidatos segun su relevancia real respecto a la consulta, mejorando la precision del contexto que se entrega al generador.
- Busqueda empresarial interna: reordenar resultados de un corpus documental corporativo aplicando instrucciones como "prioriza documentos posteriores a 2024" o "descarta contenido duplicado", gracias a la naturaleza instruction-aware del modelo.
- Atencion al cliente con base de conocimiento: seleccionar los articulos de ayuda mas pertinentes para cada consulta antes de que un LLM redacte la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Filtrado de resultados en motores de busqueda vertical: puntuar pares consulta-documento en dominios especializados (legal, medico, tecnico) donde la coincidencia lexica es insuficiente.
- Evaluacion de calidad de datasets de recuperacion: usar el modelo como juez para puntuar pares consulta-documento y construir o depurar conjuntos de entrenamiento para otros recuperadores.
- Sistemas multilingues de recuperacion: al soportar chino, ingles y otros idiomas, permite reordenar resultados en aplicaciones con usuarios de distintas lenguas sin desplegar un modelo por idioma.
- Moderacion y priorizacion de contenido: juzgar si un documento cumple una serie de requisitos definidos en la instruccion (por ejemplo, politicas editoriales) y ordenar por cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB solo para los pesos, mas memoria para activaciones y cache KV; en la practica se recomienda reservar 12-16 GB para lotes pequenos.
- En cuantizacion de 8 bits, la huella de pesos baja a unos 4-5 GB; en 4 bits, a unos 2-3 GB, aunque no se documentan cuantizaciones oficiales publicadas.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegues de alto throughput; L40S o A10G para servicio de volumen medio.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4090, RTX 4080, RTX 3090) en bfloat16 con lotes pequenos; en 8 GB (RTX 3070/4060 Ti) requeriria cuantizacion.
- Opciones de despliegue: `transformers` con `device_map="auto"` (patron documentado en la model card); vLLM o TGI para servir con batching continuo; llama.cpp u Ollama si se generan pesos GGUF, aunque no se documentan en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DawnRank-4B | 4,02B | No disponible | Apache-2.0 | Cross-encoder instruction-aware, multilingue |
| Yuanbao-Search/Yuanbao-Reranker-4B | 4B (aproximado) | No disponible | No disponible | Modelo base del que deriva DawnRank-4B |
| BAAI/bge-reranker-v2-m3 | No disponible | No disponible | No disponible | Reranker multilingue ampliamente usado; sin datos comparativos en esta ficha |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks ni un informe tecnico; el rendimiento real frente a alternativas establecidas no esta cuantificado.
- Al ser un modelo de juicio binario, puede producir falsos positivos o negativos en documentos ambiguos o parcialmente relevantes; conviene calibrar el umbral sobre la diferencia de logits en el dominio de uso.
- Riesgo de sesgo heredado de los datos de entrenamiento del modelo base; no se documentan evaluaciones de sesgo ni de robustez.
- La longitud maxima de contexto no esta especificada, lo que impide garantizar el comportamiento con documentos largos.
- La cobertura multilingue esta declarada de forma generica; el rendimiento en idiomas distintos del chino y el ingles no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la licencia de Yuanbao-Search/Yuanbao-Reranker-4B antes de un despliegue en produccion.
- El repositorio tiene muy pocas descargas y ningun "like" en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.
- El patron de inferencia depende de los identificadores de token "yes" y "no" y del formato de chat de Qwen3; modificaciones en el tokenizador o en el prompt pueden alterar la puntuacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yingchen-ai/DawnRank-4B
- Modelo base: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-4B
- Informe tecnico: anunciado como pendiente de publicacion, sin enlace disponible.
