# raitakawakami/rt009-ruri-full

## Resumen

rt009_Ruri_full es un modelo de reranking para recuperacion aumentada por generacion (RAG) en japones, desarrollado por el usuario raitakawakami como proyecto final del curso LLM講座2 2026. Se construye mediante fine-tuning del modelo cl-nagoya/ruri-v3-reranker-310m, un encoder ModernBERT de 315 millones de parametros especializado en puntuar pares pregunta-documento. Su funcion concreta es, dado un par (pregunta, evidencias ya recuperadas), puntuar cual de los documentos candidatos es la siguiente evidencia necesaria en un flujo de razonamiento multi-hop.

El modelo resuelve un problema especifico de los pipelines RAG japoneses: la seleccion iterativa de evidencias en preguntas que requieren encadenar varios documentos. A diferencia de un reranker convencional de una sola etapa, aqui el contexto de entrada incluye la pregunta original junto con las evidencias ya seleccionadas, de modo que el scoring se condiciona sobre el estado actual del razonamiento.

Tecnicamente es un clasificador de texto (text-classification) basado en ModernBERT, con 315.203.329 parametros, licencia Apache-2.0 y pesos en safetensors. El entrenamiento combina datos de JEMHopQA, TyDi QA, NIILC QA y auto-wiki-qa, y utiliza como senal de supervision las puntuaciones de un reranker Qwen3 previamente ajustado, con fusion de los deltas LoRA en los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tune de cl-nagoya/ruri-v3-reranker-310m |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de cl-nagoya/ruri-v3-reranker-310m (revision 2c23c61a90583f0348880a2ffb2d7fd29e2d14f1), un encoder ModernBERT de 310 millones de parametros orientado a reranking. El fine-tuning se realizo con LoRA y posteriormente se fusionaron los deltas en los pesos originales, de modo que el artefacto publicado es un modelo denso sin adaptadores separados. La tarea es clasificacion de texto: dado un par (pregunta, evidencias previas, documento candidato), el modelo produce una puntuacion de relevancia para el siguiente paso de recuperacion.

El dataset de entrenamiento combina cinco fuentes japonesas: JEMHopQA (preguntas multi-hop con evidencias encadenadas, CC BY-SA 4.0), TyDi QA en japones (CC BY-SA 4.0), NIILC QA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y los chunks distribuidos en el curso, derivados de Wikipedia japonesa, con QA sinteticas generadas sobre ellos. La innovacion metodologica principal es el uso de las puntuaciones de un reranker Qwen3 previamente ajustado como senal de supervision (destilacion de scores), en lugar de etiquetas binarias de relevancia. No consta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta por fuente ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Puntuacion de relevancia de pares pregunta-documento para reranking en japones.
- Reranking condicionado a evidencias previas: el scoring incorpora la pregunta y los documentos ya recuperados, lo que permite seleccionar la siguiente evidencia en flujos multi-hop.
- Clasificacion de texto (pipeline text-classification) con salida de score por candidato.
- Integracion con Text Embeddings Inference (tag text-embeddings-inference) y endpoints compatibles.
- Entrenado sobre datos japoneses de QA y Wikipedia, lo que le da cobertura lexica y de entidades del dominio japones.
- No dispone de generacion de texto, tool calling, vision ni modo de razonamiento explicito; es un componente de scoring, no un LLM generativo.

## Casos de uso

- Reranking en pipelines RAG japoneses: dado un conjunto de chunks recuperados por un retriever (BM25 o denso), el modelo reordena los candidatos por relevancia respecto a la pregunta del usuario. Es su funcion principal y la mas directa.
- RAG multi-hop con seleccion iterativa de evidencias: en preguntas que requieren encadenar varios documentos (estilo JEMHopQA), el modelo puntua cada candidato condicionado a las evidencias ya seleccionadas, permitiendo construir la cadena de razonamiento paso a paso.
- Filtrado de contexto antes de la generacion: reducir el numero de chunks que se pasan al LLM generador, disminuyendo coste de tokens y latencia, con un reranker ligero de 315 M de parametros.
- Busqueda documental interna en japones: reordenar resultados de un buscador corporativo o de una base de conocimiento japonesa antes de mostrarlos al usuario.
- Evaluacion de calidad de recuperacion: usar los scores del modelo como metrica auxiliar para comparar retrievers o configuraciones de chunking en un sistema RAG en japones.
- Sistemas de preguntas y respuestas sobre Wikipedia japonesa: el modelo se entreno con chunks de Wikipedia japonesa y QA sinteticas derivadas, por lo que es adecuado para dominios enciclopedicos.
- Servicio de inferencia dedicado: al estar etiquetado como text-embeddings-inference y endpoints_compatible, puede desplegarse como endpoint de reranking en una infraestructura TEI existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 315 M de parametros, en fp32 ocupa aproximadamente 1,3 GB de pesos; en fp16 alrededor de 0,65 GB. La VRAM adicional depende de la longitud de contexto y del tamano de batch, no especificados.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para lotes moderados; A100 y H100 no son necesarias para este tamano, aunque permiten mayor throughput en batch.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas, incluso con margen para batch y contexto largo.
- Opciones de despliegue: transformers (libreria nativa), Text Embeddings Inference (tag explicito en el repo) y endpoints compatibles. No consta soporte verificado de llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rt009-ruri-full | 315 M | no disponible | Reranking multi-hop en japones | Apache-2.0 | Hugging Face |
| cl-nagoya/ruri-v3-reranker-310m | 310 M | no disponible | Reranking en japones | Apache-2.0 | Hugging Face (modelo base) |
| Reranker Qwen3 ajustado (mencionado como fuente de supervision) | no disponible | no disponible | Reranking | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de otros rerankers japoneses en la informacion proporcionada. La diferencia funcional respecto al base es el condicionamiento sobre evidencias previas para seleccion multi-hop.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones; su rendimiento fuera de ese idioma no esta documentado y probablemente sea deficiente.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso autonomo; solo puntua pares pregunta-documento.
- Riesgo de sesgo heredado de los datos de entrenamiento (Wikipedia japonesa, JEMHopQA, TyDi QA, NIILC QA), con posible infrarrepresentacion de dominios especializados o registro coloquial.
- La supervision proviene de las puntuaciones de otro modelo (Qwen3 reranker), por lo que puede heredar sus sesgos y errores de calibracion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al modelo base ni frente a alternativas.
- La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros, lo que dificulta la reproducibilidad.
- El modelo tiene solo 4 descargas y 0 likes en el momento de la consulta; es un artefacto de curso sin validacion externa conocida.
- Aunque la licencia es Apache-2.0, los datasets de entrenamiento incluyen material CC BY-SA 4.0 (JEMHopQA, NIILC QA, auto-wiki-qa y los chunks del curso), lo que puede imponer obligaciones de atribucion y compartir-igual en determinados usos derivados; conviene revisar la compatibilidad antes de un despliegue comercial.
- No se especifica la longitud de contexto soportada, dato critico para pipelines con evidencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raitakawakami/rt009-ruri-full
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Revision del modelo base usada: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m/tree/2c23c61a90583f0348880a2ffb2d7fd29e2d14f1
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- NIILC QA: https://github.com/mynlp/niilc-qa
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Chunks del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
