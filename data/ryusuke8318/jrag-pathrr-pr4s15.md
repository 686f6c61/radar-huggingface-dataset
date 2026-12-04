# ryusuke8318/JRAG-PathRR-pr4s15

## Resumen

JRAG-PathRR-pr4s15 es un modelo de reranking (reordenación de resultados de búsqueda) especializado en tareas de RAG sobre Wikipedia en japonés. Lo desarrolla el usuario ryusuke8318 y deriva del reranker cl-nagoya/ruri-v3-reranker-310m, sobre el que aplica una media lineal de pesos: un 85 % del modelo base original y un 15 % de un modelo denominado pr4, entrenado con ejemplos sintéticos de consultas de dos etapas generados por reglas y etiquetados mediante BCE (entropía cruzada binaria).

El modelo está pensado para la segunda etapa de un pipeline de recuperación multietapa: dado un conjunto de candidatos ya recuperados, asigna una puntuación de relevancia para reordenarlos antes de pasarlos al generador. Se creó en el contexto del concurso final del curso LLM講座2 2026, en el que un modelo Qwen3.5-0.8B debía responder preguntas consultando Wikipedia en japonés.

Con 315 millones de parámetros, arquitectura ModernBERT y licencia Apache-2.0, es un modelo compacto y ligero, adecuado para despliegue en CPU o GPU de gama baja dentro de sistemas RAG en producción. Su alcance es deliberadamente estrecho: reranking monolingüe en japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | cl-nagoya/ruri-v3-reranker-310m |
| Tamano del repositorio | 1,3 GB |
| Metodo de combinacion | media lineal de pesos (0,85 base + 0,15 pr4) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 315 millones de parámetros, base del reranker cl-nagoya/ruri-v3-reranker-310m. La innovación respecto al modelo base no está en la arquitectura sino en la combinación de pesos: el checkpoint final se obtiene mediante media lineal (model soup) del reranker original con un 85 % de peso y de un modelo auxiliar pr4 con un 15 %.

El componente pr4 se entrenó con un objetivo BCE sobre ejemplos de consultas de dos etapas sintetizadas por reglas (concatenando el nombre del artículo con plantillas), ejecutadas contra la misma configuración de búsqueda que el pipeline de producción. Los candidatos resultantes se etiquetaron como positivos o negativos mediante reglas, sin generación por LLM ni corrección manual. Los datos de entrenamiento provienen de JSQuAD, JaQuAD, JEMHopQA, cl-nagoya/auto-wiki-qa y el conjunto de chunks distribuido en el curso, todos bajo licencias CC BY-SA. Según la model card, el conjunto de evaluación propio y el fichero de preguntas del concurso no se usaron en el entrenamiento.

## Capacidades

- Reranking de pares consulta-documento en japonés: asigna una puntuación de relevancia a cada candidato.
- Segunda etapa de pipelines de recuperación multietapa sobre Wikipedia japonesa.
- Manejo de consultas compuestas de dos etapas (nombre de artículo concatenado con una pregunta).
- Integración con librerías estándar de transformers para clasificación de secuencias.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo de scoring, no un LLM generativo.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- RAG sobre Wikipedia en japonés: reordenar los candidatos recuperados por un retriever de primera etapa antes de pasarlos al generador, mejorando la precisión del contexto entregado al LLM.
- Sistemas de búsqueda documental interna en japonés: puntuar pares pregunta-fragmento para priorizar los fragmentos más relevantes en la respuesta.
- Pipelines de pregunta-respuesta multietapa: como segundo scorer en consultas compuestas que combinan un artículo y una pregunta específica.
- Filtrado de contexto para modelos generativos pequeños: al reducir el número de fragmentos irrelevantes, permite que generadores de menos de 1B de parámetros trabajen con contextos más limpios.
- Evaluación y ajuste de retrievers: usar las puntuaciones del reranker como señal para comparar configuraciones de búsqueda de primera etapa.
- Despliegue en entornos con recursos limitados: con 315M de parámetros, puede ejecutarse en CPU o en GPU de gama baja dentro de servicios de búsqueda en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp32, aproximadamente 1,3 GB de pesos; en fp16, unos 0,65 GB, más memoria para activaciones y lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequeños; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), Text Embeddings Inference (TEI), ONNX Runtime y servidores de inferencia compatibles con modelos de clasificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| JRAG-PathRR-pr4s15 | 315M | no disponible | ja | Apache-2.0 | Reranker afinado para RAG multietapa en Wikipedia japonesa |
| cl-nagoya/ruri-v3-reranker-310m | ~310M | no disponible | ja | Apache-2.0 | Modelo base; reranker generalista en japonés |
| BAAI/bge-reranker-v2-m3 | ~568M | no disponible | multilingue | Apache-2.0 | Reranker multilingüe de propósito general |

## Limitaciones y advertencias

- Especialización estrecha: entrenado para Wikipedia en japonés y consultas de dos etapas; su rendimiento fuera de ese dominio puede degradarse.
- Monolingüe: solo japonés; no es adecuado para otros idiomas.
- No es un modelo generativo: no produce texto ni respuestas, solo puntuaciones de relevancia.
- Datos de entrenamiento sintéticos por reglas: los ejemplos de la etapa pr4 no fueron revisados por humanos ni generados por LLM, lo que puede introducir sesgos en el etiquetado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero los datos de entrenamiento derivan de fuentes CC BY-SA, lo que conviene revisar según el uso previsto.
- Riesgo de sobreajuste al formato de consulta de dos etapas empleado en el concurso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4s15
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
