# ryusuke8318/JRAG-PathRR-pr4s30

## Resumen

JRAG-PathRR-pr4s30 es un modelo de reranking (reordenacion de candidatos) en japones, desarrollado por el usuario ryusuke8318, orientado especificamente a la segunda etapa de recuperacion en pipelines RAG sobre Wikipedia en japones. Se construye mediante un promedio lineal de pesos entre el reranker `cl-nagoya/ruri-v3-reranker-310m` (con un peso de 0,70) y un modelo denominado `pr4` (con un peso de 0,30), entrenado este ultimo con pares de consultas sinteticas de dos etapas y aprendizaje BCE.

El modelo resuelve un problema concreto: en un sistema de recuperacion multietapa, la segunda fase necesita puntuar candidatos obtenidos por una primera busqueda, y los rerankers genericos no siempre se ajustan a la estructura de consultas compuestas (por ejemplo, consultas encadenadas por titulo de articulo). El autor lo desarrollo para el reto final del curso "LLM講座2 2026", en el que un modelo Qwen3.5-0.8B responde preguntas recuperando contexto de Wikipedia japonesa.

Arquitectura ModernBERT con 315.203.329 parametros totales (aproximadamente 315 M), pesos en formato safetensors y licencia Apache-2.0. Es un modelo de nicho, con 21 descargas y ningun "like" en el momento de la consulta, lo que refleja su caracter experimental y su enfoque muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, tarea de reranking) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `cl-nagoya/ruri-v3-reranker-310m`, un encoder ModernBERT de aproximadamente 310 M de parametros especializado en reranking en japones, y aplica un promedio lineal de pesos con un segundo modelo (`pr4`) en proporcion 0,70/0,30. ModernBERT sustituye la atencion clasica por variantes con atencion local y global alternada, lo que permite contextos mas largos con menor coste computacional que un transformer encoder convencional, aunque la longitud exacta de contexto no se detalla en la informacion disponible.

El componente `pr4` se entreno con aprendizaje BCE sobre candidatos generados por un pipeline de busqueda de dos etapas: se sintetizaron consultas de dos pasos encadenando el titulo de un articulo con reglas y plantillas (sin generacion por LLM ni correccion manual), se ejecutaron contra la configuracion de busqueda de produccion y los candidatos se etiquetaron como positivos o negativos mediante reglas. Los datos de entrenamiento provienen de JSQuAD (JGLUE, CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), `cl-nagoya/auto-wiki-qa` (CC BY-SA 4.0) y el conjunto de fragmentos distribuido en el reto (derivado de Wikipedia japonesa, CC BY-SA 4.0). El autor declara que las preguntas y fragmentos de su propio conjunto de evaluacion, asi como el fichero de preguntas del concurso, no se incluyeron en el entrenamiento.

## Capacidades

- Reranking de pares consulta-documento en japones: asigna una puntuacion de relevancia a cada candidato recuperado en una primera etapa.
- Puntuacion de consultas compuestas de dos etapas (consultas encadenadas por titulo de articulo), gracias al entrenamiento especifico con ese formato.
- Recuperacion aumentada sobre Wikipedia japonesa: pensado para integrarse como segunda fase de un pipeline RAG.
- Salida de puntuaciones para ordenacion de candidatos (clasificacion binaria relevante/no relevante en el entrenamiento).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al japones segun la etiqueta de idioma del repositorio.

## Casos de uso

- Segunda etapa de un pipeline RAG sobre Wikipedia japonesa: tras una recuperacion inicial por similitud vectorial o BM25, el modelo reordena los candidatos y mejora la precision del contexto entregado al generador (por ejemplo, Qwen3.5-0.8B en el escenario del reto).
- Preguntas multietapa o compuestas: cuando la consulta requiere localizar primero una entidad y luego un dato dentro de su articulo, el entrenamiento con consultas encadenadas por titulo hace que el modelo puntue mejor los fragmentos correctos de la segunda etapa.
- Sistemas de busqueda documental en japones: reordenacion de resultados para reducir falsos positivos antes de mostrar al usuario.
- Evaluacion y depuracion de pipelines de recuperacion: al ser un modelo pequeno y con pesos publicos, sirve como referencia reproducible para comparar configuraciones de busqueda.
- Filtrado de contexto en asistentes de documentacion tecnica en japones: descartar fragmentos irrelevantes antes de construir el prompt final y reducir el consumo de tokens.
- Prototipado en entornos con recursos limitados: sus ~315 M de parametros permiten ejecutarlo en CPU o en GPU de gama media para experimentar con arquitecturas de recuperacion de dos etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los ~315 M de parametros ocupan aproximadamente 1,26 GB; en fp16/bf16, alrededor de 0,63 GB; en int8, en torno a 0,32 GB. A estas cifras hay que sumar el overhead del runtime y el tamano del lote.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o RTX 4090 lo ejecutan sin problema. Para lotes grandes, A100 o H100 aportan mayor throughput pero no son necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` o `AutoModel`, servidores de inferencia tipo Text Embeddings Inference (TEI) si se adapta la tarea, y exportacion a ONNX para entornos de produccion. No se documenta soporte nativo en vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| JRAG-PathRR-pr4s30 | 315 M | no disponible | ja | Apache-2.0 | Promedio lineal de ruri-v3-reranker-310m y pr4; ajustado a busqueda de dos etapas |
| cl-nagoya/ruri-v3-reranker-310m | ~310 M | no disponible | ja | Apache-2.0 | Modelo base; reranker generico en japones |
| bge-reranker-v2-m3 | no disponible | no disponible | multilingue | no disponible | Reranker multilingue de referencia en la comunidad |
| jina-reranker-v2-base-multilingual | no disponible | no disponible | multilingue | no disponible | Alternativa multilingue para reranking |

La comparativa se limita a categoria y licencia; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho y experimental: 21 descargas y 0 "likes" en el momento de la consulta; no hay validacion externa publicada.
- Entrenado exclusivamente para japones; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Es un reranker, no un modelo generativo: no produce texto ni responde preguntas por si mismo.
- El ajuste esta orientado a consultas sinteticas de dos etapas generadas por reglas; puede no generalizar bien a consultas naturales o de una sola etapa.
- Riesgo de sobreajuste al pipeline de busqueda concreto usado durante el entrenamiento (configuracion de recuperacion del reto), lo que puede degradar su comportamiento en otros sistemas.
- Los datos de entrenamiento incluyen conjuntos con licencia CC BY-SA (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa), lo que conviene revisar si se redistribuye el modelo o se usa en contextos con requisitos de licencia estrictos, aunque los pesos se publican como Apache-2.0.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica al ser un reranker), pero al operar sobre Wikipedia japonesa hereda los sesgos y sesgos de cobertura de esa fuente.
- No hay informacion sobre longitud maxima de contexto, lo que impide garantizar el comportamiento con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4s30
- Modelo base (ruri-v3-reranker-310m): https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
