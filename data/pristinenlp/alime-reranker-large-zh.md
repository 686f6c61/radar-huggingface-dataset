# Pristinenlp/alime-reranker-large-zh

## Resumen

`alime-reranker-large-zh` es un modelo de reranking (cross-encoder) en chino desarrollado por Pristinenlp, construido sobre la arquitectura XLM-RoBERTa en su variante large. Su funcion es recibir una consulta y un conjunto de pasajes candidatos y asignar a cada par consulta-pasaje una puntuacion de relevancia, de modo que los pasajes mas relevantes queden arriba en el ranking. Se integra en el ecosistema `sentence-transformers` mediante la clase `CrossEncoder` y tambien puede usarse directamente con `transformers` como modelo de clasificacion de secuencias.

El modelo resuelve la segunda etapa de un pipeline de recuperacion de informacion: tras una fase de recall con BM25 o un modelo de embeddings, el reranker refina el orden de los candidatos y mejora la precision en los primeros puestos. Cuenta con aproximadamente 559,9 millones de parametros, una ventana maxima de 512 tokens por par y pesos en formato safetensors, con un tamano de repositorio de 4,5 GB.

Su relevancia actual radica en que los cross-encoders siguen siendo la pieza clave para elevar la calidad de sistemas RAG y motores de busqueda en chino, y este modelo publica resultados en el benchmark C-MTEB de reranking (CMedQAv1, CMedQAv2, MMarcoReranking y T2Reranking), lo que permite evaluar su comportamiento en dominios medico, web y generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, cross-encoder) |
| Parametros totales | 559.891.457 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (consulta + pasaje + tokens especiales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tambien compatible con PyTorch) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa large. A diferencia de un bi-encoder, que codifica consulta y documento por separado, este modelo concatena ambos en una unica secuencia y calcula un logit de relevancia por par, lo que permite capturar interacciones finas entre consulta y pasaje a costa de un mayor coste computacional por candidato. La salida es un unico valor escalar por par; `CrossEncoder.rank` aplica por defecto `sigmoid(logit)` sobre ese valor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas de entrenamiento en la informacion proporcionada. La model card indica que el modelo fue verificado con PyTorch 2.14.0, Transformers 5.17.0 y Sentence Transformers 6.3.0, y que los pesos se distribuyen en safetensors.

## Capacidades

- Reranking de pasajes en chino: asigna una puntuacion de relevancia a cada par consulta-pasaje y ordena los candidatos de mayor a menor puntuacion.
- Integracion con `sentence-transformers` mediante `CrossEncoder` (`rank`, `top_k`).
- Uso directo con `transformers` como `AutoModelForSequenceClassification`, con soporte de procesamiento por lotes y truncamiento a 512 tokens.
- Puntuacion de pares en dominios medico (CMedQA), web (MMarco) y generico (T2Reranking), segun los benchmarks publicados.
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades de vision o audio.
- No genera embeddings reutilizables para recuperacion; su salida es una puntuacion por par, no un vector de documento.

## Casos de uso

- Segunda etapa de pipelines RAG en chino: tras recuperar candidatos con BM25 o un modelo de embeddings como `alime-embedding-large-zh`, el reranker reordena los pasajes y selecciona los mas relevantes antes de pasarlos al LLM generador, reduciendo ruido en el contexto.
- Busqueda documental empresarial en chino: reordenar los resultados de un motor de busqueda interno para que los documentos mas pertinentes aparezcan en los primeros puestos, mejorando la experiencia de busqueda.
- Atencion al cliente automatizada: ordenar respuestas candidatas de una base de conocimiento para que el agente o el LLM responda con la informacion mas relevante; el ejemplo de la model card (pregunta sobre la ciudad de West Lake) ilustra este uso.
- Preguntas y respuestas sobre documentacion tecnica en chino: dividir documentos largos en parrafos, puntuar cada parrafo frente a la consulta y quedarse con los mejores, evitando el truncamiento a 512 tokens.
- Sistemas de recuperacion en el dominio medico: los resultados en CMedQAv1 y CMedQAv2 (MAP 82,32 y 84,09) lo hacen adecuado para reordenar respuestas en bases de preguntas medicas en chino.
- Evaluacion y filtrado de candidatos: usar el logit como senal para descartar pasajes por debajo de un umbral calibrado con un conjunto de validacion propio.
- Reordenacion en motores de busqueda academica o legal en chino: refinar el orden de fragmentos normativos o articulos academicos recuperados en una primera fase.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (C-MTEB, tarea de reranking). No estan verificados por terceros (`verified: false`).

| Dataset | Split | MAP | MRR |
|---|---|---:|---:|
| CMedQAv1 | test | 82,32 | 84,91 |
| CMedQAv2 | test | 84,09 | 86,90 |
| MMarcoReranking | dev | 35,50 | 35,29 |
| T2Reranking | dev | 68,26 | 78,64 |

MAP (mean average precision) considera la posicion de todos los candidatos relevantes; MRR (mean reciprocal rank) solo mira la posicion del primer relevante. Ambos cuanto mas altos, mejor. El rendimiento es notablemente superior en los datasets medicos que en MMarcoReranking, donde el modelo obtiene valores cercanos a 35.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP32 (559,9 M de parametros, ~2,2 GB) se puede ejecutar en GPU de 4-6 GB con lotes pequenos; en FP16/BF16 la huella de pesos baja a ~1,1 GB, pero la activacion crece con el tamano de lote y la longitud de secuencia (hasta 512 tokens).
- GPU recomendadas: A100, H100 o L40S para alto throughput en produccion; RTX 4090, RTX 3090 o RTX A6000 para despliegues de menor volumen.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas (RTX 3060, RTX 4060 Ti, RTX 4070) usando lotes pequenos y FP16.
- Opciones de despliegue: `sentence-transformers` (`CrossEncoder`), `transformers` con `AutoModelForSequenceClassification`, y servidores de inferencia compatibles con modelos de clasificacion de secuencias (por ejemplo, TGI o vLLM en modo encoder). No se indica soporte de GGUF/llama.cpp en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada. El coste por consulta escala linealmente con el numero de candidatos, ya que cada par se evalua por separado.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card menciona `alime-embedding-large-zh` como modelo de embeddings complementario para la fase de recall, pero no ofrece una comparativa de rendimiento frente a otros rerankers.

| Modelo | Parametros | Contexto | C-MTEB reranking | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alime-reranker-large-zh | 559,9 M | 512 tokens | MAP 82,32 / 84,09 / 35,50 / 68,26 (segun dataset) | no disponible | Hugging Face (Pristinenlp) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegarlo en produccion.
- Solo soporta chino: no esta entrenado ni validado para otros idiomas.
- Ventana de 512 tokens por par: las consultas o pasajes largos se truncan, lo que puede hacer perder la respuesta si esta al final del documento; se recomienda trocear documentos largos en parrafos.
- Las puntuaciones no son probabilidades calibradas: `CrossEncoder.rank` devuelve `sigmoid(logit)` y el uso directo con `transformers` devuelve el logit; ambos ordenan igual, pero los valores no deben interpretarse como probabilidad de relevancia. Cualquier umbral de filtrado debe calibrarse con un conjunto de validacion propio.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de falsos positivos en la puntuacion: el ejemplo de la model card muestra que un pasaje sobre un lago distinto puede recibir una puntuacion relativamente alta.
- No genera embeddings: no puede usarse como modelo de recuperacion de primera fase.
- Los resultados de benchmarks son autodeclarados y no verificados (`verified: false`); el rendimiento en MMarcoReranking (MAP 35,50) es bajo en comparacion con los datasets medicos.
- El modelo tiene un numero reducido de descargas (12) y likes (8) en el Hub, lo que limita la evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pristinenlp/alime-reranker-large-zh
- Modelo de embeddings complementario: https://huggingface.co/Pristinenlp/alime-embedding-large-zh
- Dataset C-MTEB CMedQAv1-reranking: https://huggingface.co/datasets/C-MTEB/CMedQAv1-reranking
- Dataset C-MTEB CMedQAv2-reranking: https://huggingface.co/datasets/C-MTEB/CMedQAv2-reranking
- Dataset C-MTEB Mmarco-reranking: https://huggingface.co/datasets/C-MTEB/Mmarco-reranking
- Dataset C-MTEB T2Reranking: https://huggingface.co/datasets/C-MTEB/T2Reranking
- Documentacion de `CrossEncoder.rank` en Sentence Transformers: https://www.sbert.net/docs/package_reference/cross_encoder/model.html#sentence_transformers.cross_encoder.model.CrossEncoder.rank
- Tokenizer config del modelo: https://huggingface.co/Pristinenlp/alime-reranker-large-zh/blob/main/tokenizer_config.json
