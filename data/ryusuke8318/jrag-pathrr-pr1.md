# ryusuke8318/JRAG-PathRR-pr1

## Resumen

JRAG-PathRR-pr1 es un modelo de reranking (clasificación de pares consulta-documento) desarrollado por el usuario ryusuke8318 y publicado bajo licencia Apache-2.0. Se trata de un ajuste fino del reranker japonés cl-nagoya/ruri-v3-reranker-310m, orientado específicamente a tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés. Su función concreta es puntuar candidatos de segunda etapa en un pipeline de recuperación de dos fases, donde la primera etapa devuelve un artículo y un fragmento inicial que se concatenan a la consulta original.

El modelo tiene 315.203.329 parámetros y está construido sobre la arquitectura ModernBERT, con salida de clasificación de texto. El repositorio ocupa 0,6 GB en formato safetensors y es compatible con transformers y con text-embeddings-inference (endpoints_compatible). Fue creado el 26 de noviembre de 2026 y actualizado el 30 de noviembre de 2026, con 21 descargas registradas.

Su relevancia es acotada pero específica: resuelve el problema de reordenar candidatos de segunda etapa en un sistema RAG japonés, mejorando la precisión de la primera posición en un conjunto sintético de validación de 300 ejemplos del 0,65 al 0,90 y el MRR de 0,752 a 0,938. No es un modelo generativo ni un LLM generalista, sino un componente de ranking dentro de una arquitectura de recuperación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, clasificación de texto) |
| Parámetros totales | 315.203.329 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre datos en japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de cl-nagoya/ruri-v3-reranker-310m (revisión 2c23c61a), un reranker japonés basado en ModernBERT, y se ajusta finamente para una tarea concreta de puntuación de candidatos de segunda etapa. La entrada que consume es una concatenación estructurada: la pregunta, un salto de línea, el nombre del artículo recuperado en primera etapa, un salto de línea y el cuerpo del fragmento inicial (primeros 300 caracteres), seguido del fragmento candidato de segunda etapa. La salida es una puntuación de relevancia por par.

El entrenamiento se realizó sobre un conjunto sintético de 4.626 ejemplos generados mediante reglas y código, sin intervención de LLM ni corrección manual. Se empleó una función de pérdida de entropía cruzada listwise con un ejemplo positivo y hasta 15 negativos por consulta, durante una única época con tasa de aprendizaje 2e-5. Las consultas de dos etapas se sintetizaron concatenando la pregunta original con el nombre del artículo mediante reglas y plantillas. Las fuentes de datos incluyen JSQuAD (JGLUE), JaQuAD, JEMHopQA, cl-nagoya/auto-wiki-qa y el conjunto de fragmentos distribuido en el curso LLM講座2 2026, todas ellas bajo licencias CC BY-SA. El conjunto de evaluación y el fichero de preguntas del concurso no se usaron en el entrenamiento.

## Capacidades

- Puntuación de relevancia de pares consulta-documento para reranking en pipelines RAG.
- Clasificación de texto binaria o de ranking (pipeline text-classification).
- Manejo de entradas estructuradas de dos etapas (pregunta + artículo + fragmento de primera etapa + candidato de segunda etapa).
- Discriminación entre un positivo y hasta 15 negativos por consulta, gracias al entrenamiento listwise.
- Compatibilidad con text-embeddings-inference y con endpoints de Hugging Face.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Reranking de segunda etapa en RAG sobre Wikipedia japonesa: el modelo recibe la consulta, el artículo y el fragmento recuperados en primera etapa, y puntúa los candidatos de segunda etapa para reordenarlos antes de pasarlos al generador, mejorando la precisión de la primera posición del 0,65 al 0,90 en el conjunto de validación sintético.
- Búsqueda documental en japonés con arquitectura de dos fases: se integra como componente de scoring entre el retriever inicial y el LLM generador, reduciendo el ruido en el contexto entregado al modelo.
- Sistemas de preguntas y respuestas sobre corpus japoneses: al mejorar el MRR de 0,752 a 0,938, aumenta la probabilidad de que el fragmento correcto aparezca en las primeras posiciones del contexto.
- Filtrado de candidatos en pipelines de recuperación con muchos negativos: su entrenamiento listwise con hasta 15 negativos por consulta lo hace adecuado para descartar documentos poco relevantes en lotes amplios.
- Evaluación y depuración de pipelines RAG: sirve como referencia para medir la calidad de la recuperación de primera etapa, ya que su puntuación depende explícitamente del artículo y fragmento iniciales.
- Despliegue en entornos con recursos limitados: con 315 millones de parámetros y 0,6 GB en safetensors, puede servirse en infraestructura modesta mediante text-embeddings-inference o transformers.
- Componente en sistemas educativos o de investigación sobre RAG en japonés: su origen en un curso y su licencia permisiva facilitan su uso como baseline reproducible.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a un conjunto de validación sintético de 300 ejemplos, no a benchmarks estándar.

| Métrica | Antes (base) | Después (JRAG-PathRR-pr1) |
|---|---|---|
| Precisión en primera posición | 0,65 | 0,90 |
| MRR | 0,752 | 0,938 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en fp16 para los 315 millones de parámetros, más el overhead de activaciones y del tokenizador; en cuantización de 8 bits o 4 bits el requisito baja aún más, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter como A100 o H100, aunque estarían sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers, text-embeddings-inference (el modelo está marcado como endpoints_compatible); no se documenta soporte explícito para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JRAG-PathRR-pr1 | 315.203.329 | no disponible | Reranking RAG japonés (2 etapas) | Apache-2.0 | Hugging Face |
| cl-nagoya/ruri-v3-reranker-310m | ~310 M | no disponible | Reranking japonés general | Apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | no disponible en la información | no disponible | Reranking multilingüe | no disponible en la información | Hugging Face |

El modelo base cl-nagoya/ruri-v3-reranker-310m es la alternativa más directa: mismo tamaño y licencia, pero sin el ajuste específico para la tarea de dos etapas, lo que se traduce en las métricas inferiores mostradas en la tabla de benchmarks. No se dispone de datos comparativos con otros rerankers en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre datos en japonés y para una tarea muy específica; no se garantiza su comportamiento en otros idiomas ni en tareas de ranking genéricas.
- El conjunto de entrenamiento es sintético (4.626 ejemplos generados por reglas), lo que puede introducir sesgos hacia los patrones de esas plantillas y limitar la generalización a consultas reales diversas.
- Las métricas publicadas (0,65 a 0,90 de precisión en primera posición, MRR 0,752 a 0,938) proceden de un conjunto de validación sintético de 300 ejemplos, no de un benchmark independiente; deben interpretarse con cautela.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas; la descripción menciona fragmentos de 300 caracteres para la primera etapa.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de puntuaciones erróneas en pares fuera de la distribución de entrenamiento.
- Aunque la licencia es Apache-2.0, los datos de entrenamiento derivan de fuentes CC BY-SA (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa), lo que conviene revisar si se redistribuye el modelo en contextos con requisitos de atribución estrictos.
- El modelo tiene un uso muy limitado (21 descargas, 0 likes) y no cuenta con validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr1
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
