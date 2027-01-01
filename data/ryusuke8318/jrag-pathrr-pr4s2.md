# ryusuke8318/JRAG-PathRR-pr4s2

## Resumen

JRAG-PathRR-pr4s2 es un modelo de reranking para recuperacion de informacion en japones, derivado de `cl-nagoya/ruri-v3-reranker-310m` mediante un promedio lineal de pesos en float32 entre el modelo base (peso 0,8) y el checkpoint `ryusuke8318/JRAG-PathRR-pr4` (peso 0,2). Lo publica el usuario ryusuke8318 y esta orientado a pipelines RAG sobre Wikipedia japonesa, concretamente al reto final del curso "LLM講座2 2026", donde un modelo Qwen3.5-0.8B responde preguntas recuperando articulos de Wikipedia en japones.

El modelo emplea la arquitectura ModernBERT (familia de encoders transformer con atencion alternativa y contextos largos) con 315.203.329 parametros, segun los metadatos del Hub. Su funcion es reordenar y puntuar candidatos recuperados en dos etapas de recuperacion, combinando preguntas originales con preguntas sinteticas encadenadas por titulo de articulo. Se distribuye con licencia Apache-2.0 en formato safetensors.

Su relevancia radica en que muestra una tecnica barata de especializacion: fusionar pesos de un reranker japones consolidado con un fine-tune propio para ganar rendimiento en un dominio concreto (Wikipedia japonesa y preguntas de dos saltos) sin reentrenar desde cero. El soporte linguistico se limita al japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el promedio de pesos se realizo en float32) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ModernBERT, un encoder transformer con las optimizaciones propias de esta familia (rotary position embeddings, atencion alternada local/global y soporte de secuencias largas). El modelo no se entrena desde cero: es un promedio lineal de pesos en float32 con la formula `0.8 x cl-nagoya/ruri-v3-reranker-310m + 0.2 x ryusuke8318/JRAG-PathRR-pr4`. El modelo base, `cl-nagoya/ruri-v3-reranker-310m`, es un reranker japones de 310M parametros con licencia Apache-2.0.

Los datos de entrenamiento del fine-tune proceden de JSQuAD (JGLUE, CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), `cl-nagoya/auto-wiki-qa` (CC BY-SA 4.0) y el conjunto de chunks distribuido en el reto (Wikipedia japonesa, CC BY-SA 4.0). Las preguntas y respuestas se reformatearon al formato de entrenamiento y se combinaron con los documentos recuperados. Para la segunda etapa de puntuacion se generaron preguntas de dos saltos uniendo la pregunta original con el titulo del articulo mediante reglas y plantillas (sin generacion por LLM ni revision humana), y los candidatos puntuados se etiquetaron como positivos o negativos mediante reglas. No se indica el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Reranking de pasajes y documentos en japones: puntua pares consulta-documento para reordenar resultados de un retriever.
- Recuperacion en dos etapas: soporta preguntas de dos saltos encadenadas por titulo de articulo, con una segunda fase de puntuacion sobre los candidatos de la primera.
- Razonamiento multi-salto limitado a la tarea de QA sobre Wikipedia japonesa.
- No dispone de generacion de texto libre, tool calling ni function calling (es un modelo de scoring, no un generador).
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: solo japones.

## Casos de uso

- RAG sobre Wikipedia japonesa: el modelo reordena los chunks recuperados por un retriever y mejora la precision de los pasajes que alimentan al generador, que es exactamente el escenario para el que se entreno.
- Preguntas de dos saltos en un buscador corporativo japones: se formula una consulta compuesta (pregunta original + entidad intermedia) y el modelo puntua los candidatos de la segunda etapa para localizar el pasaje correcto.
- Reordenacion de resultados en un motor de busqueda interno en japones: se integra como etapa de reranking tras BM25 o un retriever denso, con coste bajo por la arquitectura encoder de 315M parametros.
- Filtrado de contexto para LLM pequenos: en pipelines con modelos generativos de menos de 1B parametros, el reranker reduce el numero de chunks inyectados y libera ventana de contexto.
- Evaluacion de calidad de recuperacion en un conjunto japones: se usa para puntuar candidatos y construir conjuntos positivos/negativos etiquetados por reglas en tareas de QA extractiva (JSQuAD, JaQuAD, JEMHopQA).
- Base para experimentos de fusion de pesos: sirve como referencia de como combinar un reranker japones generico con un fine-tune de dominio para evaluar el compromiso entre rendimiento general y especializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 1,3 GB de pesos; en fp16/bf16 aproximadamente 0,65 GB; en cuantizacion de 8 bits, unos 0,35 GB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente para fp16 (RTX 3050, RTX 4060, RTX 4090); para lotes grandes en servidor, A100 o H100 sobran.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: Transformers con `AutoModelForSequenceClassification` o sentence-transformers; exportacion a ONNX; cuantizacion mediante bitsandbytes o GPTQ no documentada para este checkpoint. No se indica soporte verificado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JRAG-PathRR-pr4s2 | 315.203.329 | no disponible | ja | Apache-2.0 | Hugging Face (30 descargas, 0 likes) |
| cl-nagoya/ruri-v3-reranker-310m | 310M (aproximado, segun nombre) | no disponible | ja | Apache-2.0 | Hugging Face (modelo base publico) |
| ryusuke8318/JRAG-PathRR-pr4 | no disponible | no disponible | ja | Apache-2.0 (presumible, mismo autor) | Hugging Face (checkpoint previo del autor) |

El modelo base es el referente directo: JRAG-PathRR-pr4s2 es una mezcla al 80/20 con el fine-tune del autor, por lo que se espera un comportamiento proximo al de `ruri-v3-reranker-310m` en consultas generales y una mejora en el dominio Wikipedia japonesa. No hay datos de rendimiento publicados para cuantificar esa diferencia.

## Limitaciones y advertencias

- Riesgo de alucinacion bajo en la tarea de scoring, pero el modelo no genera texto: cualquier uso como generador es invalido.
- Sesgos: hereda los del modelo base y de los corpus de entrenamiento (Wikipedia japonesa, JSQuAD, JaQuAD, JEMHopQA), incluyendo posibles sesgos de cobertura tematica y geografica.
- Limitacion de idioma: unicamente japones; el rendimiento en otros idiomas no esta documentado.
- Longitud de contexto no especificada en la informacion disponible; los chunks deben dimensionarse con precaucion si se usan secuencias largas.
- Los ejemplos de entrenamiento de la segunda etapa se sintetizaron con reglas y plantillas, sin revision humana ni generacion por LLM, lo que puede introducir ruido en las etiquetas positivas y negativas.
- Licencia Apache-2.0: uso comercial permitido, pero los datos de entrenamiento incluyen conjuntos CC BY-SA 4.0 y CC BY-SA 3.0, lo que puede imponer obligaciones de atribucion y share-alike sobre el material derivado si se redistribuyen los datos; conviene revisar la compatibilidad legal en produccion.
- Modelo con muy baja adopcion (30 descargas, 0 likes) y creado en noviembre de 2026: no hay validacion independiente ni mantenimiento garantizado.
- No se han publicado benchmarks, por lo que no se puede verificar empiricamente la mejora declarada sobre el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4s2
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
