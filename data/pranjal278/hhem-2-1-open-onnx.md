# pranjal278/hhem-2.1-open-onnx

## Resumen

HHEM-2.1-Open ONNX es una exportación a formato ONNX en precisión fp16 del modelo HHEM-2.1-Open de Vectara, un clasificador de texto orientado a la detección de alucinaciones y verificación de hechos en respuestas generadas por sistemas RAG. El modelo original se basa en la arquitectura T5 (concretamente en el tokenizador de google/flan-t5-base) y se ha convertido a ONNX por el usuario pranjal278 para poder ejecutarse con onnxruntime sin depender de PyTorch.

La relevancia de esta conversión radica en que permite desplegar el detector de alucinaciones en entornos ligeros, con un único archivo de 220 MB y un tiempo de inferencia de aproximadamente 0,22 segundos por afirmación en 4 núcleos de CPU. El modelo evalúa si una hipótesis (afirmación de una respuesta) está respaldada por una premisa (cita o contexto), devolviendo una puntuación de consistencia entre 0 y 1.

Se trata de un modelo de clasificación de texto en inglés, con licencia Apache 2.0, cuyos pesos pertenecen a Vectara y se han convertido sin cambios más allá del formato numérico. No es una versión oficial de Vectara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder con cabeza de clasificación (exportado a ONNX, opset 17) |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB; el archivo ONNX pesa 220 MB en fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (publicado); fp32 e int8 fueron probados, pero solo se publica fp16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (hhem-2.1-open-fp16.onnx); entradas y salidas en float32/int64 |

## Arquitectura y entrenamiento

El modelo subyacente, HHEM-2.1-Open de Vectara, emplea un encoder T5 con una cabeza de clasificación binaria que produce dos logits por par premisa-hipótesis; el índice 1 corresponde a "consistente". La exportación a ONNX mantiene la arquitectura original y coloca los logits en el primer token, replicando el comportamiento del método `predict()` original. Los pesos se convierten a fp16, mientras que las entradas y salidas permanecen en float32 e int64.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card indica que la exportación se realizó desde la revisión `de9a5e6ba9ba49531a022dba17e35ffeb2a6fad8` del modelo original y que el tokenizador utilizado es el de google/flan-t5-base (revisión `7bcac572ce56db69c1ea7c8af255c5d7c9672fc2`), que no se copia en el repositorio.

## Capacidades

- Clasificación de texto binaria: determina si una hipótesis es consistente con una premisa dada.
- Detección de alucinaciones: puntúa afirmaciones individuales de una respuesta frente a las citas o contexto que las respaldan.
- Verificación de hechos (fact-checking) en el contexto de sistemas RAG.
- Evaluación por afirmación: el modelo procesa pares premisa-hipótesis de forma independiente, lo que permite puntuar cada frase de una respuesta.
- Integración con pipelines de onnxruntime sin necesidad de PyTorch.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Verificación de respuestas en sistemas RAG: cada afirmación generada por un LLM se contrasta con los fragmentos recuperados (premisa) para detectar y eliminar afirmaciones no respaldadas antes de mostrar la respuesta al usuario. El modelo está diseñado específicamente para esta tarea.
- Filtrado de alucinaciones en producción: integrado en el pipeline de post-procesado de un asistente conversacional, el modelo puntúa cada frase con un umbral de 0,5 y descarta las que no alcanzan consistencia suficiente.
- Auditoría de contenido generado: permite revisar lotes de respuestas generadas por modelos de lenguaje frente a fuentes documentales, identificando afirmaciones sin respaldo con una tasa de detección del 66,39 % sobre frases no soportadas en RAGTruth.
- Evaluación de calidad de pipelines de generación aumentada: el modelo sirve como métrica automática para comparar configuraciones de recuperación y generación, midiendo qué proporción de afirmaciones queda respaldada por el contexto.
- Despliegue en entornos sin GPU: al ejecutarse con onnxruntime en CPU (aproximadamente 0,22 s por afirmación en 4 núcleos), es adecuado para servicios donde no hay aceleración hardware disponible.
- Moderación de contenido factual en plataformas educativas o de divulgación: permite señalar afirmaciones no verificadas en textos generados automáticamente antes de su publicación.
- Integración en herramientas de anotación y revisión humana: el modelo actúa como pre-filtro que prioriza las afirmaciones sospechosas para revisión manual, reduciendo el volumen de texto a inspeccionar.

## Benchmarks y rendimiento

Los datos disponibles provienen de las comprobaciones realizadas por el autor de la exportación sobre el conjunto RAGTruth:

| Metrica | Resultado |
|---|---|
| Concordancia con el modelo PyTorch (umbral 0,5, 300 pares QA de RAGTruth) | 99,7 % (diferencia máxima de puntuación: 0,042) |
| Concordancia del export fp32 | 100 % |
| Concordancia del export int8 (110 MB, no publicado) | 85,7 % |
| Latencia por afirmación (onnxruntime, 4 núcleos de CPU) | ~0,22 s |
| Balanced accuracy (715 frases de respuesta de RAGTruth, con pregunta y frase previa añadidas a la premisa) | 78,08 % |
| Frases no soportadas detectadas | 66,39 % |
| Frases soportadas marcadas erróneamente | 10,23 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo ONNX pesa 220 MB en fp16, por lo que la huella en memoria es reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU con onnxruntime.
- Cabe en GPU consumer: sí, por el tamaño del archivo (220 MB), aunque no se han publicado pruebas específicas en GPU.
- Opciones de despliegue: onnxruntime (librería declarada en el repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~0,22 s por afirmación en 4 núcleos de CPU con onnxruntime; no se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pranjal278/hhem-2.1-open-onnx (este) | No disponible (220 MB fp16) | No disponible | 78,08 % balanced accuracy en RAGTruth (715 frases) | Apache 2.0 | Hugging Face (ONNX) |
| vectara/hallucination_evaluation_model (HHEM-2.1-Open) | No disponible | No disponible | Modelo original en PyTorch; concordancia del 99,7 % con la exportación | Apache 2.0 | Hugging Face |
| Export int8 de la misma conversión (no publicado) | No disponible (110 MB) | No disponible | 85,7 % de concordancia con el original | Apache 2.0 | No publicado |

No se dispone de información sobre otros modelos comparables de detección de alucinaciones en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha documentado rendimiento en otros idiomas.
- El modelo detecta frases no soportadas con una tasa del 66,39 %, por lo que aproximadamente un tercio de las afirmaciones no respaldadas no se detectan.
- Marca erróneamente como no soportadas el 10,23 % de las frases que sí lo están, lo que puede eliminar contenido correcto en producción.
- La exportación int8 reduce la concordancia al 85,7 % y no se publica; solo está disponible la versión fp16.
- No es una versión oficial de Vectara; los pesos pertenecen a Vectara y la conversión la realizó un tercero.
- El tokenizador no está incluido en el repositorio y debe obtenerse de google/flan-t5-base.
- No se han documentado sesgos específicos, pero al ser un modelo entrenado para verificación factual en inglés, su comportamiento fuera de ese dominio es incierto.
- No se dispone de información sobre la longitud máxima de contexto soportada, lo que limita el uso con premisas muy extensas.
- El modelo está diseñado para puntuar pares premisa-hipótesis; no genera texto ni mantiene conversaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranjal278/hhem-2.1-open-onnx
- Modelo base (Vectara HHEM-2.1-Open): https://huggingface.co/vectara/hallucination_evaluation_model
- Tokenizador (google/flan-t5-base): https://huggingface.co/google/flan-t5-base
- Repositorio retriever: https://github.com/Pranjal-IIT-Delhi/retriever
- Script de evaluación mencionado: `evals/answer_check_ragtruth.py` (en el repositorio retriever)
