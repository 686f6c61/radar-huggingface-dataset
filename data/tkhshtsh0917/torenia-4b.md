# tkhshtsh0917/torenia-4B

## Resumen

torenia 4B v0.3.0 es un modelo de decisión para recuperación de información en japonés, desarrollado por el usuario tkhshtsh0917 y afinado a partir de Qwen/Qwen3.5-4B. Su función principal es puntuar pares pregunta-pasaje para reordenar resultados de búsqueda en japonés según la probabilidad de que el fragmento responda, al menos parcialmente, a la consulta. No es un modelo generativo de uso general: se utiliza a través de una interfaz de decisión propia del proyecto torenia, que emite una decisión binaria y una puntuación para cada par.

El modelo tiene 4.841.450.496 parámetros en pesos completos (exportación BF16 para Transformers), una ventana máxima de 2.048 tokens que incluye prompt y esquema, y se publica con licencia Apache 2.0. La relevancia actual radica en que ofrece una alternativa de reranking en japonés basada en un modelo de lenguaje de 4B en lugar de embeddings clásicos, con evaluación publicada sobre MIRACL japonés (AP media de 0,8324 frente a 0,7819 de Ruri v3 310M y 0,7674 de Qwen3.5-4B sin ajuste con la misma interfaz).

El repositorio también incluye una funcionalidad experimental de revisión de afirmaciones con una sola fuente (single-source review), que prioriza las afirmaciones con menor apoyo para que un revisor humano las compruebe antes. La model card advierte explícitamente de que el modelo no debe emplearse para asignar etiquetas de corrección automáticas ni para decidir la detención de la búsqueda en la versión general v0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-4B, tipo `qwen3_5_text`) con interfaz de decisión propia de torenia |
| Parametros totales | 4.841.450.496 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens máximo, incluyendo prompt y esquema; rechazar entradas que lo superen |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF en el repositorio `tkhshtsh0917/torenia-4B-GGUF` (incluye BF16, Q8_0 y Q4_K_M según la evaluación publicada) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportación BF16 para Transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder de 4B parámetros de la familia Qwen3.5, y se ajusta para una tarea de decisión binaria con puntuación sobre pares pregunta-pasaje. La inferencia no se realiza con los pipelines estándar de Transformers de generación de texto ni de clasificación de secuencias: requiere la interfaz de decisión del proyecto torenia, que lee la segunda opción de la decisión binaria y ordena por puntuación descendente. El repositorio debe descargarse completo, incluyendo tokenizer y `decision_inference.json`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí documenta una innovación operativa: el mismo modelo cargado permite tratar por separado la relevancia de candidatos de búsqueda y el orden de verificación de afirmaciones contra la fuente original (esta última en modo de vista previa). También se indica que la versión v0.2.0 mantiene sin cambios el prompt de ranking y los pesos respecto a v0.3.0, y que la descarga sin revisión fijada devuelve la versión general v0.3.0 desde el 27 de diciembre de 2026.

## Capacidades

- Puntuación y reordenación de pasajes en japonés para una consulta dada, un pasaje cada vez.
- Interfaz de decisión binaria con puntuación numérica para cada par pregunta-pasaje.
- Selección de evidencia para dos requisitos simultáneos (guía `selection.md` del proyecto torenia).
- Priorización de afirmaciones para revisión humana (single-source review, en vista previa): ordena primero las afirmaciones con menor puntuación de apoyo.
- Evaluación de si un pasaje responde explícitamente a alguna parte de la pregunta, aceptando respuestas parciales.
- Soporte de cuantización GGUF para uso con llama.cpp.
- No se documentan capacidades de generación libre, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Reranking de resultados de búsqueda en japonés: puntuar cada pasaje recuperado de forma individual y ordenar por puntuación descendente para presentar primero los candidatos más prometedores a un revisor humano.
- Búsqueda documental interna en japonés: integrar el modelo como segunda etapa de un pipeline de recuperación que filtra candidatos de un índice léxico o vectorial y los reordena con la interfaz de decisión de torenia.
- Selección de evidencia para consultas con dos requisitos: usar la guía de selección para identificar pasajes que cubren parcialmente cada requisito y comprobar manualmente los que queden sin cubrir.
- Revisión de afirmaciones con una sola fuente (vista previa): ordenar las afirmaciones de un documento por puntuación de apoyo ascendente para que el revisor humano empiece por las menos respaldadas.
- Evaluación de sistemas RAG en japonés: emplear las puntuaciones como señal de calidad de recuperación antes de generar respuestas, con la advertencia de que las puntuaciones de la revisión de afirmaciones no están calibradas.
- Despliegue local con llama.cpp: usar los GGUF (Q8_0 o Q4_K_M) para ejecutar el reranking en entornos sin GPU de gran memoria, manteniendo el orden de recuperación original en caso de empate.

## Benchmarks y rendimiento

Evaluación de ranking de pasajes sobre MIRACL dev en japonés (7.663 pasajes juzgados, 1.594 positivos, 738 preguntas; corpus y revisión excluyendo preguntas no mixtas, solapamientos potenciales y un caso de longitud excesiva):

| Modelo | Mean AP | Recall de positivos en la mitad superior |
|---|---:|---:|
| torenia 4B Q8_0 | 0,8324 | 89,02% |
| Qwen3.5-4B sin ajuste torenia, misma interfaz de decisión | 0,7674 | 84,76% |
| Ruri v3 310M (similitud de embeddings) | 0,7819 | 83,06% |

Evaluación exploratoria de revisión de afirmaciones (204 afirmaciones de 135 preguntas; dos jueces de IA y un tercer adjudicador etiquetaron 48 como insuficientemente respaldadas y 3 como contradichas). Revisando las 102 puntuaciones más bajas se encontraron 47 de esas 51 con Q8_0 frente a 45 con el modelo base; intervalo de confianza del 95% emparejado para la diferencia de recall: −2,33 a +18,52 puntos porcentuales. GGUF BF16 encontró 47 y Q4_K_M encontró 48. Las tres versiones de torenia pasaron por alto una contradicción. La model card califica esta evidencia como exploratoria y señala que el ahorro de tiempo humano y la aprobación automática no están verificados.

## Requisitos de hardware

- Inferencia en BF16: aproximadamente 9 GiB para pesos más memoria de inferencia, según la model card.
- GPU recomendadas: no se especifican modelos concretos; la guía indica usar `--device cuda` en una GPU compatible.
- CPU: el ejemplo de inicio rápido funciona con `--device cpu --bf16`.
- Consumer GPU: no se indica de forma explícita; con ~9 GiB en BF16 el margen en GPUs de 12 GB o menos es ajustado, y las variantes GGUF Q8_0 y Q4_K_M del repositorio `tkhshtsh0917/torenia-4B-GGUF` reducen el requisito de memoria.
- Opciones de despliegue: interfaz de decisión de torenia (scripts `examples/rank_passages.py` y `examples/review_evidence.py` con `uv`) y llama.cpp mediante los GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Mean AP en MIRACL ja dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| torenia 4B Q8_0 | 4,84B | 2.048 tokens | 0,8324 | Apache 2.0 | Hugging Face (Transformers y GGUF) |
| Qwen3.5-4B sin ajuste con interfaz torenia | 4B | No disponible | 0,7674 | No disponible en esta ficha | Hugging Face (modelo base) |
| Ruri v3 310M (embeddings) | 310M | No disponible | 0,7819 | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El modelo puntúa un pasaje cada vez; una puntuación alta para un pasaje no garantiza que se cubran todos los requisitos de la pregunta. La model card recomienda comprobar todos los requisitos antes de usar un pasaje.
- No debe emplearse para asignar etiquetas de corrección automáticas ni para decidir la detención de la búsqueda en la versión general v0.3.0. La detención solo aplica a la configuración original de la versión v0.1.0, que debe fijarse con `--revision v0.1.0` en un directorio separado.
- Las puntuaciones de la revisión de afirmaciones no están calibradas y tienen un significado distinto de las puntuaciones de relevancia de pasajes; la detección de evidencia ausente y de contradicciones puede producir puntuaciones bajas.
- La evaluación de revisión de afirmaciones es exploratoria, con intervalos amplios y contradicciones no detectadas en los tres formatos evaluados; el ahorro de tiempo humano y la aprobación automática no están verificados.
- Riesgo de exposición previa durante el preentrenamiento del modelo base: la model card lo señala como posible en la evaluación de MIRACL.
- El modelo está orientado exclusivamente al japonés; el resto de idiomas no están soportados según los metadatos.
- La ventana máxima es de 2.048 tokens incluyendo prompt y esquema; las entradas que la superen deben rechazarse y no debe recortarse la evidencia de forma silenciosa.
- El repositorio antiguo `tkhshtsh0917/torenia-4B-relevance` pasará a ser privado el 26 de enero de 2027 a las 09:00 UTC; los pesos v0.2.0 ya descargados siguen siendo utilizables.
- Los pipelines estándar de Transformers de generación de texto y clasificación no implementan la interfaz de decisión necesaria.
- La licencia Apache 2.0 permite uso comercial, pero deben cumplirse sus condiciones de atribución y aviso.

## Enlaces

- Hugging Face: https://huggingface.co/tkhshtsh0917/torenia-4B
- Repositorio GGUF: https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF/tree/v0.3.0
- Revisión v0.1.0 (versión de detención de búsqueda): https://huggingface.co/tkhshtsh0917/torenia-4B/tree/v0.1.0
- Proyecto torenia (código v0.8.1): https://github.com/tkhshtsh0917/torenia/tree/v0.8.1
- Guía de relevancia: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/relevance.md
- Guía de selección de evidencia: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/selection.md
- Guía de revisión: https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/review.md
- Guía de servicio (versión de detención): https://github.com/tkhshtsh0917/torenia/blob/v0.8.1/docs/guides/serve.md
- Dataset MIRACL japonés: https://huggingface.co/datasets/miracl/miracl/tree/5be20db9509754dadad47689368639fcec739c00/miracl-v1.0-ja
- Corpus MIRACL: https://huggingface.co/datasets/miracl/miracl-corpus/tree/d921ec7e349ce0d28daf30b2da9da5ee698bef0d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
