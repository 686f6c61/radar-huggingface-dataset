# tkhshtsh0917/torenia-4B-relevance

## Resumen

torenia 4B relevance v0.2.0 es un modelo de reranking para recuperación de información en japonés desarrollado por tkhshtsh0917. Parte del modelo base Qwen/Qwen3.5-4B y se ha ajustado mediante LoRA para emitir decisiones binarias de relevancia entre una pregunta y un pasaje, utilizadas como señal de ordenación.

El modelo no implementa la interfaz estándar de text-generation ni de sequence-classification de Transformers, sino una interfaz propia de decisión (decision inference) descrita en el repositorio del proyecto. Su propósito es priorizar pasajes candidatos para revisión humana, no sustituir a un sistema de retrieval completo ni asignar etiquetas automáticas.

Es relevante ahora porque cubre la fase de reranking en pipelines de búsqueda en japonés con un modelo de 4,84 mil millones de parámetros, licencia Apache 2.0 y una ventana máxima de 2.048 tokens (incluyendo prompt y esquema). El autor indica que los pesos de v0.2.0 son idénticos a los de v0.3.0 y recomienda descargar la revisión v0.3.0 para nuevas integraciones.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B como backbone de texto, tag `qwen3_5_text`) |
| Parámetros totales | 4.841.450.496 (4,84B) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens máximo, incluyendo prompt y esquema |
| Tipos de cuantización | BF16 en este repositorio; Q8_0 GGUF en el repositorio GGUF |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (export BF16 de Transformers); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B en la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. El autor fusionó los exports finales de cuatro ejecuciones LoRA de una época (semillas 42, 7, 1 y 2), promediando pesos en float32 y volviendo a BF16. Configuración LoRA: rango 16, alpha 32, dropout 0,05, learning rate 0,00005, con la cabeza de decisión congelada. La función de pérdida combina entropía cruzada más 0,5 veces un término Brier.

El conjunto de entrenamiento contiene 16.500 decisiones agrupadas en 1.870 grupos: 1.000 ejemplos de relevancia, 4.001 decisiones de suficiencia, 750 de subpreguntas, 750 de soporte de oraciones, 4.999 comprobaciones de afirmaciones de tres vías y 5.000 valoraciones de utilidad en cuatro niveles. De ellos, 2.195 ejemplos usan objetivos solo de profesor con medio peso y 1.158 mezclan etiquetas de construcción y objetivos de profesor a partes iguales. No se añadieron juicios de MIRACL ni etiquetas de evaluación web al conjunto de entrenamiento.

## Capacidades

- Scoring de pares pregunta–pasaje: emite una decisión binaria y una puntuación para ordenar pasajes candidatos en consultas en japonés.
- Detección de respuesta parcial explícita: el modelo comprueba si el pasaje responde explícitamente a alguna parte de la pregunta, sin garantizar que se cubran todos los requisitos.
- Decisiones auxiliares en el entrenamiento: suficiencia, subpreguntas, soporte de oraciones, comprobaciones de afirmaciones de tres vías y valoraciones de utilidad en cuatro niveles.
- Soporte de tool calling y function calling: no disponible.
- Razonamiento multi-paso y modo agente: no disponible.
- Capacidades multilingües: solo japonés.
- Capacidades especiales: requiere la interfaz de decisión del proyecto torenia; no funciona con los pipelines estándar de Transformers.

## Casos de uso

- Reranking de resultados de búsqueda interna en japonés: tras una primera fase de recuperación con un modelo de embeddings (por ejemplo, Ruri v3 310M), torenia puntúa cada par pregunta–pasaje y reordena los candidatos para que el revisor humano vea primero los más probables, respetando el límite de 2.048 tokens por par.
- Supervisión de soporte documental en bases de conocimiento japonesas: el modelo ayuda a priorizar pasajes que responden explícitamente a consultas de empleados, manteniendo la revisión humana sobre las etiquetas finales.
- Sistemas de búsqueda jurídica o administrativa en japonés: ordenación de pasajes normativos o judiciales por probabilidad de respuesta directa, con revisión posterior de los rangos bajos.
- Evaluación asistida de respuestas en pipelines de QA: comprobación de si un pasaje de contexto respalda una afirmación del candidato, útil para filtrar antes de la validación manual.
- Verificación de afirmaciones con una única fuente: el autor documenta una guía de revisión de afirmaciones (single-source claim review) experimental disponible con el código de v0.3.0, sobre los mismos pesos de v0.2.0.
- Filtrado previo en sistemas de generación aumentada por recuperación (RAG) en japonés: reordenar fragmentos antes de pasarlos al generador, reduciendo el ruido en el contexto con un modelo extraíble y desplegable en hardware de consumo.
- Investigación sobre reranking: base para experimentos de decisión binaria con modelos de 4B frente a modelos de embeddings más pequeños en el benchmark MIRACL japonés.

## Benchmarks y rendimiento

Evaluación sobre 7.663 pasajes juzgados (1.594 positivos) para 738 preguntas en la partición dev de Japanese MIRACL. Se excluyeron preguntas no mixtas, posibles solapamientos con trabajos previos y un caso de exceso de longitud. La exposición previa durante el preentrenamiento del base es posible.

| Modelo | Mean AP | Recuperación de positivos en la mitad superior |
|---|---:|---:|
| torenia 4B relevance Q8_0 | 0,8324 | 89,02% |
| Qwen3.5-4B antes del entrenamiento torenia, misma interfaz de decisión | 0,7674 | 84,76% |
| Ruri v3 310M (similitud de embeddings) | 0,7819 | 83,06% |

La comparación predeclarada con el modelo base arrojó +0,0650 MAP (intervalo pareado del 95%: +0,0476 a +0,0823, con 4.000 remuestreos sobre 647 grupos de preguntas conectadas). La comparación con Ruri fue exploratoria. La métrica calcula el average precision agrupando puntuaciones iguales y da el mismo peso a cada pregunta.

El autor indica que estos resultados miden reranking dentro de un conjunto fijo de pasajes juzgados y no evaluan recuperación sobre el índice completo, latencia ni ahorro de tiempo humano. La revisión de la mitad superior por pregunta (redondeando hacia arriba) cubre 3.942 pasajes con desempate aleatorio en el corte: en análisis posterior, se pierden 175 positivos. De las puntuaciones iguales o superiores a 0,9, 878 de 2.134 se juzgaron negativas; de las iguales o inferiores a 0,1, 201 de 4.950 resultaron positivas.

El benchmark de ranking se midió con la conversión Q8_0 GGUF; no se ha medido MAP por separado con el runtime de Transformers.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 9 GiB para los pesos más la memoria de inferencia, según la documentación del autor.
- VRAM con GGUF Q8_0: no disponible en la información proporcionada.
- GPU recomendadas: el autor indica usar `--device cuda` en una GPU compatible, sin especificar modelos concretos. Por volumen de memoria, encaja en GPU de centro de datos (A100, H100) y en GPU de consumo con 16 GB o más (RTX 4090, RTX 4080, RTX 5080).
- Encaje en GPU de consumo: sí en BF16 si dispone de al menos 16 GB de VRAM; para GPU con menos memoria habría que usar el repositorio GGUF.
- Opciones de despliegue: la interfaz de decisión del proyecto torenia mediante el script `examples/rank_passages.py` (con argumentos `--device` y `--bf16`). Para llama.cpp, el repositorio GGUF separado. Los pipelines estándar de Transformers no están soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Once/% | Licencia | Disponibilidad | Rendimiento en MIRACL dev japonés |
|---|---|---|---|---|---:|
| torenia 4B relevance | 4,84B | 2.048 tokens | Apache 2.0 | HF (safetensors BF16 + GGUF) | MAP 0,8324 (Q8_0) |
| Qwen3.5-4B + interfaz de decisión | 4,84B | no disponible | Apache 2.0 (modelo base) | HF | MAP 0,7674 |
| Ruri v3 310M (embedding) | 310M | no disponible | no disponible | HF | MAP 0,7819 |

## Limitaciones y advertencias

- Solo japonés; no hay evaluación en otros idiomas.
- Ventana máxima de 2.048 tokens incluyendo prompt y esquema: los inputs superiores deben rechazarse, no recortarse silenciosamente.
- Las puntuaciones deben tratarse como señales de ordenación, no como etiquetas. De los pasajes con puntuación ≥ 0,9, 878 de 2.134 fueron negativos; de los ≤ 0,1, 201 de 4.950 fueron positivos.
- No usar para asignación automática de etiquetas ni para decide si detener una búsqueda.
- Se deben revisar también los rangos bajos: la revisión de la mitad superior pierde 175 positivos.
- Posible exposición previa de los datos de evaluación durante el preentrenamiento del modelo base.
- La migración a v0.3.0 es necesaria para nuevas integraciones: la revisión por defecto sirve el modelo antiguo de parada de búsqueda. Los servicios existentes con v0.1.0 deben mantenerse separados, con su propio prompt, umbral y configuración de contexto.
- Los pipelines estándar de Transformers (text-generation y sequence-classification) no implementan la interfaz de decisión; la integración requiere el código de torenia.
- No se ha medido MAP con el runtime de Transformers; el benchmark procede de la conversión Q8_0 GGUF.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso.

## Enlaces

- Hugging Face (weights BF16 Transformers): https://huggingface.co/tkhshtsh0917/torenia-4B-relevance
- Repositorio GGUF para llama.cpp: https://huggingface.co/tkhshtsh0917/torenia-4B-relevance-GGUF
- Modelo sucesor recomendado (revisión v0.3.0): https://huggingface.co/tkhshtsh0917/torenia-4B/tree/v0.3.0
- Repositorio de código torenia (rama v0.3.0): https://github.com/tkhshtsh0917/torenia/tree/v0.3.0
- Guía de relevancia: https://github.com/tkhshtsh0917/torenia/blob/main/docs/guides/relevance.md
- Guía de revisión de afirmaciones (experimental): https://tkhshtsh0917.github.io/torenia/guides/review/
- Dataset Japanese MIRACL dev: https://huggingface.co/datasets/miracl/miracl/tree/5be20db9509754dadad47689368639fcec739c00/miracl-v1.0-ja
- Corpus MIRACL usado: https://huggingface.co/datasets/miracl/miracl-corpus/tree/d921ec7e349ce0d28daf30b2da9da5ee698bef0d
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
