# ryusuke8318/JRAG-PathRR-pr4s15

## Resumen

JRAG-PathRR-pr4s15 es un modelo de reranking (reordenación de candidatos) en japonés desarrollado por ryusuke8318, especializado en la segunda etapa de recuperación multietapa en sistemas RAG sobre la Wikipedia japonesa. Se construye como una media lineal de pesos entre cl-nagoya/ruri-v3-reranker-310m (peso 0,85) y un modelo denominado pr4 (peso 0,15), entrenado con pérdida de entropía cruzada binaria (BCE) sobre pares positivos y negativos generados por reglas.

El modelo se creó para el trabajo final del curso LLM講座2 2026, una competición de RAG en la que un LLM (Qwen3.5-0.8B) responde preguntas consultando la Wikipedia japonesa. Su función es puntuar los candidatos devueltos por un recuperador de primera etapa y ordenarlos de forma más precisa, lo que reduce el ruido en el contexto entregado al generador.

Técnicamente es un modelo ModernBERT de unos 315 millones de parámetros (aproximadamente 310M según la nomenclatura del modelo base), de tipo encoder de dos vías, con pesos en formato safetensors y licencia Apache-2.0. La relevancia actual radica en que demuestra una estrategia práctica de ajuste fino de bajo coste (media de pesos más datos sintéticos por reglas) para reranking en un idioma y dominio concretos sin necesidad de grandes volúmenes de datos anotados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer de dos vías) |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de su base, cl-nagoya/ruri-v3-reranker-310m, un encoder transformer bidireccional optimizado para eficiencia en secuencias largas. Al ser un modelo de reranking, su salida es una puntuación escalar para cada par consulta-documento, no texto generado.

El proceso de entrenamiento combina dos componentes. Por un lado, se parte de ruri-v3-reranker-310m con un peso de 0,85, un reranker ya ajustado en japonés. Por otro, se añade un modelo pr4 (peso 0,15) entrenado con BCE sobre ejemplos sintéticos de preguntas en dos etapas: las preguntas se construyen uniendo una pregunta original con el nombre del artículo mediante reglas y plantillas (sin generación por LLM ni revisión humana), se ejecutan con la misma configuración de recuperación utilizada en producción y los candidatos puntuados se etiquetan como positivos o negativos mediante reglas. Los datos proceden de JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa y los fragmentos distribuidos en el curso, todos bajo licencias CC BY-SA. La combinación final es una media lineal de pesos: 0,85 × ruri-v3-reranker-310m + 0,15 × pr4. El conjunto de evaluación propio (preguntas y fragmentos de evidencia) se excluyó del entrenamiento.

## Capacidades

- Reranking de pares consulta-documento en japonés, con salida de puntuación de relevancia.
- Segunda etapa de recuperación en pipelines RAG multietapa: recibe candidatos del recuperador de primera etapa y los reordena.
- Procesamiento de consultas compuestas de dos etapas (pregunta original más nombre de artículo unidos por reglas).
- Especialización en contenido de la Wikipedia japonesa.
- No soporta generación de texto ni decodificación autoregresiva (es un modelo de puntuación).
- Soporte de tool calling y agentes: no disponible (no es un modelo generativo).
- Capacidades multilingües: solo japonés.

## Casos de uso

- Búsqueda aumentada sobre Wikipedia japonesa: reordenar los candidatos de una búsqueda léxica o vectorial para entregar al LLM los fragmentos más relevantes y reducir alucinaciones en la respuesta.
- Aplicaciones de preguntas y respuestas documentales en japonés: integrar el reranker entre el retriever y el generador en un pipeline de QA sobre corpus internos o enciclopédicos.
- Evaluación y priorización de resultados en motores de búsqueda de nicho: usar las puntuaciones del modelo para ordenar listas de documentos antes de mostrar resultados.
- Detección de evidencia para RAG con dos etapas: combinar el reranker con consultas sintéticas de dos etapas para filtrar candidatos que el recuperador inicial deja pasar.
- Sistemas de asistencia en línea sobre documentación japonesa: reordenar fragmentos recuperados para reducir el número de tokens que se envían al modelo generador, controlando el coste del contexto.
- Investigación sobre ajuste fino eficiente: servir como ejemplo reproducible de fusión de pesos y entrenamiento con datos sintéticos por reglas para crear rerankers de dominio sin anotaciones humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,63 GB de pesos (315M parámetros), más overhead de activaciones y memoria de runtime; en la práctica cabe en cualquier GPU con 2 GB o más de VRAM.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o tarjeta de 4 GB en adelante son suficientes.
- Cabe en GPU de consumo media y en CPU, dado el tamaño reducido del modelo.
- Opciones de despliegue: infraestructura de transformers/huggingface; despliegue de rerankers vía servidores de inferencia tipo vLLM (aunque pensado para modelos generativos) o frameworks de embeddings/reranking (por ejemplo, integraciones de sentence-transformers para ModernBERT). Las opciones GGUF/llama.cpp/Ollama no están documentadas como disponibles.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JRAG-PathRR-pr4s15 | 315.203.329 | no disponible | japonés | Apache-2.0 | Hugging Face (25 descargas) |
| cl-nagoya/ruri-v3-reranker-310m | 310M (aprox., según nombre) | no disponible | japonés | Apache-2.0 | Hugging Face |
| JEMHopQA / JaQuAD como datasets (no modelos) | no aplica | no aplica | japonés | CC BY-SA 4.0 / 3.0 | Repositorios de datos |

La alternativa directa es cl-nagoya/ruri-v3-reranker-310m, del que este modelo deriva y del que hereda el 85% de sus pesos, por lo que comparten tamaño, idioma y licencia. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto), pero las puntuaciones del reranker pueden ser erróneas en dominios o consultas fuera de la distribución de entrenamiento.
- Sesgos conocidos: entrenado sobre Wikipedia japonesa y datasets (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa); puede heredar los sesgos de cobertura y redacción de esas fuentes, e infravalorar contenido reciente o específico no presente en Wikipedia.
- Limitaciones de dominio e idioma: solo japonés y orientado a la Wikipedia japonesa; su rendimiento en otros dominios o idiomas no está garantizado ni documentado.
- Los datos de entrenamiento incluyen datasets con licencias CC BY-SA, mientras que el modelo se publica bajo Apache-2.0; conviene revisar la compatibilidad de la licencia si se redistribuye o se usa en productos derivados.
- El conjunto de evaluación propio excluyó del entrenamiento sus preguntas y fragmentos de evidencia, pero el entrenamiento se hizo con candidatos generados por la misma configuración de recuperación de producción, lo que puede introducir sesgo hacia el retriever empleado.
- No se han publicado especificaciones de longitud de contexto, cuantizaciones ni benchmarks, por lo que el rendimiento real en producción debe validarse antes de su adopción.
- El modelo tiene 25 descargas y 0 likes; el ecosistema de soporte y la validación por terceros es muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4s15
- Base model (cl-nagoya/ruri-v3-reranker-310m): https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
