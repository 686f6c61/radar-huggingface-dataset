# ryusuke8318/Ruri-Reranker-JRAG-rr1

## Resumen

Ruri-Reranker-JRAG-rr1 es un modelo de reordenamiento (reranker) para recuperación aumentada por generación (RAG) en japonés, desarrollado por el usuario ryusuke8318. Se trata de un ajuste fino del modelo cl-nagoya/ruri-v3-reranker-310m, que a su vez deriva de la familia ModernBERT. El modelo resuelve la segunda fase del pipeline RAG: dado un conjunto de documentos candidatos recuperados por un buscador, asigna una puntuación de relevancia a cada par consulta-documento para reordenarlos antes de pasarlos al generador.

El ajuste se ha realizado específicamente sobre preguntas de los conjuntos JSQuAD y JEMHopQA, ambos de JGLUE, combinadas con negativos difíciles extraídos de los resultados de búsqueda. La model card reporta una mejora en la precisión del primer resultado (top-1) en JSQuAD, de 0,82 a 0,86, sobre un conjunto de evaluación propio del autor.

Con 315.203.329 parámetros y un repositorio de 0,6 GB, es un modelo compacto orientado a clasificación de texto (text-classification) que puede desplegarse en hardware modesto. Su relevancia radica en que mejora la calidad del reordenamiento en pipelines RAG en japonés sin requerir un modelo de gran tamaño, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base cl-nagoya/ruri-v3-reranker-310m) |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, heredado de cl-nagoya/ruri-v3-reranker-310m. Al ser un reranker de tipo cross-encoder, recibe como entrada el par consulta-documento y produce una puntuación de relevancia mediante una cabeza de clasificación de texto. ModernBERT incorpora mejoras sobre BERT clásico como atención con rotación posicional (RoPE), alternancia de capas de atención global y local, y un preentrenamiento más eficiente, lo que permite contextos más largos con menor coste computacional.

El ajuste fino se realizó con las particiones de entrenamiento de JSQuAD y JEMHopQA, usando las preguntas y construyendo grupos de un positivo y siete negativos difíciles extraídos de los resultados de búsqueda, entrenados con una pérdida de softmax por grupo (group softmax). Los datos de origen (JSQuAD, JEMHopQA y los fragmentos de Wikipedia japonesa) están bajo CC BY-SA 4.0, y el autor declara únicamente transformaciones mecánicas de formato, sin corrección manual del contenido. El fichero de preguntas del concurso (questions.json) no se usó en el entrenamiento. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (poco habituales en un reranker).

## Capacidades

- Reordenamiento de documentos en pipelines RAG en japonés: puntúa pares consulta-documento para mejorar el orden de los candidatos recuperados.
- Clasificación de texto (pipeline text-classification) con salida de relevancia por par.
- Manejo de negativos difíciles: entrenado para discriminar documentos superficialmente similares pero irrelevantes.
- Especialización en preguntas de tipo extractivo (JSQuAD) y multi-salto (JEMHopQA).
- Capacidad multilingüe: limitada al japonés según la model card.
- No soporta tool calling, function calling ni razonamiento multi-paso agéntico: es un encoder de reordenamiento, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reordenamiento en RAG sobre Wikipedia japonesa: tras una recuperación inicial con un buscador denso o BM25, el modelo puntúa cada par pregunta-fragmento y reordena los candidatos antes de enviarlos al generador, mejorando la precisión del contexto.
- Asistentes de preguntas y respuestas documentales en japonés: integrado como segunda fase de un pipeline, filtra fragmentos irrelevantes y reduce el ruido que llega al LLM generador.
- Sistemas de búsqueda empresarial en japonés: reordena resultados de un índice interno (manuales, políticas, documentación) para priorizar los pasajes más relevantes para cada consulta.
- Atención al cliente automatizada en japonés: mejora la selección de fragmentos de base de conocimiento en respuestas multi-turno, donde la calidad del contexto recuperado determina la fidelidad de la respuesta.
- Evaluación y depuración de pipelines RAG: al ser un reranker ligero y de licencia permisiva, sirve como componente de referencia para medir la ganancia de un reordenamiento frente a la recuperación directa.
- Preguntas multi-salto sobre documentación: su entrenamiento con JEMHopQA lo hace adecuado para consultas que requieren combinar información de varios pasajes, donde el reordenamiento fino ayuda a seleccionar los fragmentos correctos.
- Despliegue en entornos con recursos limitados: con 315 M de parámetros y 0,6 GB de pesos, puede ejecutarse en CPU o en GPU de consumo como parte de un servicio de búsqueda.

## Benchmarks y rendimiento

La model card reporta únicamente una métrica sobre el conjunto de evaluación propio del autor:

| Metrica | Base (ruri-v3-reranker-310m) | Ruri-Reranker-JRAG-rr1 |
|---|---|---|
| Top-1 accuracy en JSQuAD (evaluación propia) | 0,82 | 0,86 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas de recuperación como nDCG o MRR sobre JGLUE) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB (315 M de parámetros × 4 bytes); en fp16/bf16, unos 0,65 GB; en int8, unos 0,35 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; A100, H100 o L4 para despliegues de alto throughput por lotes; RTX 4090 y RTX 3090 sobradas para el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (GTX 1650, RTX 3060, RTX 4060, etc.); también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: Hugging Face Transformers (AutoModelForSequenceClassification), Text Embeddings Inference (TEI) para servir rerankers, vLLM no aplica (no es generativo), llama.cpp/Ollama no aplican al no haber pesos GGUF publicados; ONNX Runtime es viable si se exporta el modelo.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 315 M, se espera un coste por par bajo en GPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ruri-Reranker-JRAG-rr1 | 315 M | no disponible | Apache 2.0 | Hugging Face | Ajuste específico para RAG en japonés sobre JSQuAD/JEMHopQA |
| cl-nagoya/ruri-v3-reranker-310m | ~310 M | no disponible | según modelo base | Hugging Face | Modelo base; top-1 de 0,82 en la evaluación del autor |
| cl-nagoya/ruri-v3-310m | ~310 M | no disponible | según modelo base | Hugging Face | Modelo de embeddings (retrieval), no reranker; primera fase del pipeline |

No se dispone de datos de benchmarks comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en japonés; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Entrenado sobre JSQuAD y JEMHopQA, por lo que puede generalizar peor a dominios muy distintos (documentación técnica, jurídica o médica) fuera de Wikipedia.
- Riesgo de sobreajuste a los negativos difíciles extraídos de búsquedas concretas; el comportamiento con distribuciones de candidatos distintas no está evaluado.
- La única métrica reportada (top-1 en JSQuAD) procede de un conjunto de evaluación propio del autor, no de un benchmark público, y no es directamente comparable con otros rerankers.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento agéntico; debe integrarse en un pipeline junto a un recuperador y un generador.
- Los datos de entrenamiento derivan de JSQuAD, JEMHopQA y Wikipedia japonesa bajo CC BY-SA 4.0; aunque los pesos se distribuyen como Apache 2.0, conviene revisar las obligaciones de atribución y compartir-igual de las fuentes si se redistribuyen derivados de los datos.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la licencia del modelo base; verificar la compatibilidad de cl-nagoya/ruri-v3-reranker-310m antes de un despliegue comercial.
- Sin datos publicados sobre sesgos, robustez ante entradas adversariales ni comportamiento con consultas ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Ruri-Reranker-JRAG-rr1
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
