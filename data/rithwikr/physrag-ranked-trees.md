# RithwikR/physrag-ranked-trees

## Resumen

PhysRAG ranked-lookup trees es un conjunto de tres ficheros de árboles entrenados con LightGBM que implementan el componente de búsqueda con reordenación de PhysRAG, una herramienta de recuperación aumentada (RAG) para declaraciones de Mathlib y Physlib en Lean 4. El modelo no es una red neuronal generativa: es un sistema de learning-to-rank que, dado un índice de declaraciones matemáticas y sus vectores de Qwen3-Embedding-0.6B, decide qué candidatos enviar a un cross-encoder (`gte-reranker-modernbert-base`) y en qué orden presentarlos.

El autor es RithwikR y los pesos se publican bajo licencia Apache 2.0 en formato propio de LightGBM (`choose.txt`, `order.txt` y `ranker.json`) en lugar de safetensors o GGUF. Su relevancia radica en que mejora de forma medible la recuperación estricta MRR@10 frente a la búsqueda combinada simple: entre +5,6 y +7,7 puntos en tres conjuntos de evaluación distintos.

Los árboles se entrenaron sobre el índice de Mathlib del 28 de diciembre de 2026 (commit `58f6e1ab`) y no han visto los conjuntos de evaluación. Es un artefacto pequeño y específico, pensado para integrarse en el pipeline de PhysRAG mediante `physrag dense fetch --model ranked-trees`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Árboles de decisión potenciados por gradiente (LightGBM), learning-to-rank en dos etapas |
| Parametros totales | no disponible (tres ficheros de árboles: `choose.txt`, `order.txt`, `ranker.json`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Texto plano de LightGBM (`choose.txt`, `order.txt`) y JSON (`ranker.json`) |

## Arquitectura y entrenamiento

El sistema se compone de dos modelos LightGBM encadenados. `choose.txt` decide qué candidatos pasan al cross-encoder, usando como entrada las puntuaciones de recuperación previas con hasta 30 candidatos y el cross-encoder `gte-reranker-modernbert-base`. `order.txt` reordena los candidatos combinando las puntuaciones del cross-encoder con las señalizaciones de los árboles. El índice subyacente es el de Mathlib del 28 de diciembre de 2026 (commit `58f6e1ab`), con conteos de uso y vectores de Qwen3-Embedding-0.6B.

`choose.txt` corresponde al entrenamiento de la ejecución 52556828562. `order.txt` se entrenó con 631 consultas de desarrollo, 995 consultas de un segundo conjunto y preguntas generadas con peso 0,2, a partir de las ejecuciones 52636602599 y 52556828562. Los conjuntos de evaluación no se usaron en entrenamiento.

## Capacidades

- Recuperación y ranking de declaraciones matemáticas de Mathlib y Physlib en Lean 4.
- Selección de candidatos para un cross-encoder, reduciendo el coste de reordenación.
- Reordenación final de candidatos combinando puntuaciones del cross-encoder.
- Integración directa con el pipeline de PhysRAG (`physrag dense fetch --model ranked-trees`).
- Verificación de integridad mediante SHA-256 frente a los valores fijados por PhysRAG.
- No ofrece generación de texto ni tool calling: es un componente de ranking.

## Casos de uso

- Búsqueda de lemas en proyectos Lean 4: el modelo filtra y ordena declaraciones de Mathlib para que el desarrollador encuentre el teorema relevante a partir de una descripción en lenguaje natural, mejorando la recuperación MRR@10 entre 5,6 y 7,7 puntos frente a la búsqueda simple.
- Asistentes de demostración matemática automatizada: integrar el ranking en un pipeline RAG que alimente un LLM con las declaraciones correctas antes de proponer tácticas o pruebas.
- Sistemas de autocompletado de importaciones y referencias en Lean: usar `order.txt` para priorizar las declaraciones más probables según la consulta del usuario.
- Reducción de coste de reordenación con cross-encoders: `choose.txt` selecciona qué candidatos se envían al cross-encoder, evitando evaluar los 30 candidatos completos.
- Evaluación reproducible de estrategias de recuperación: investigadores pueden congelar los árboles y medir MRR@10 en nuevos conjuntos de consultas.
- Indexación y búsqueda en dominios físicos (Physlib): el sistema está entrenado sobre Mathlib pero apunta a declaraciones de Physlib; su rendimiento en PhyslibFrontier no está medido.

## Benchmarks y rendimiento

Evaluación con MRR@10 estricto, árboles congelados y cada conjunto puntuado una sola vez:

| Conjunto | Búsqueda combinada simple | Ranked lookup | Ganancia (intervalo del 95 %) |
|---|---:|---:|---:|
| Consultas no vistas de Mathlib (1.000) | 60,7 | 67,7 | +7,0 (5,3 a 8,6) |
| Consultas no vistas de Physlib (932) | 70,9 | 76,6 | +5,6 (4,1 a 7,2) |
| LeanExplore Bench, split de test (2.560, segundo uso) | 63,8 | 71,4 | +7,7 (6,7 a 8,7) |

## Requisitos de hardware

- Inferencia en CPU: los modelos LightGBM no requieren GPU; el despliegue es viable en portátiles y servidores estándar.
- Memoria: el ranked lookup consume aproximadamente 5,4 GB en su pico, frente a unos 1 GB de la búsqueda simple.
- VRAM de GPU: no aplica; los árboles pueden cargarse en memoria principal y opcionalmente ejecutarse con aceleración LightGBM si hay GPU disponible.
- Modelo consumidor: no hay requisito de GPU, por lo que cualquier equipo con 8 GB de RAM (y margen para el cross-encoder `gte-reranker-modernbert-base` si se usa en la misma máquina) es suficiente.
- Despliegue: a través de PhysRAG (`physrag dense fetch --model ranked-trees`); no hay integración documentada con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysRAG ranked-lookup trees (este) | Learning-to-rank LightGBM | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Búsqueda combinada simple de PhysRAG | Recuperación densa + sparse | no disponible | no aplica | Apache 2.0 | Integrada en PhysRAG |
| No se identifican modelos comparables de learning-to-rank para Mathlib/Physlib en la información disponible | — | — | — | — | — |

## Limitaciones y advertencias

- Entrenado solo con preguntas de Mathlib, antes de que PhyslibFrontier estuviera indexado; el rendimiento de ordenación sobre declaraciones de Frontier no está medido.
- Requiere aproximadamente 5,4 GB de memoria en el pico, cinco veces más que la búsqueda simple (~1 GB), lo que puede ser un cuello de botella en entornos con memoria limitada.
- No es un modelo generativo: no produce texto ni respuestas, solo puntuaciones de ranking.
- Los tres conjuntos de evaluación se han puntuado con árboles congelados y un único uso; las ganancias tienen intervalos de confianza del 95 % que, en el caso de Physlib, llegan hasta 7,2 puntos.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias del índice de Mathlib y de los embeddings Qwen3-Embedding-0.6B que alimentan las entradas.
- No hay información sobre sesgos ni sobre el comportamiento en idiomas distintos del inglés/Lean.

## Enlaces

- Hugging Face: https://huggingface.co/RithwikR/physrag-ranked-trees
- Repositorio PhysRAG: https://github.com/Sudo-RR/PhysRAG
- Registro completo de experimentos: `experiments/EXPERIMENT-LOG.md` en el repositorio de PhysRAG
- Documentación del ranked lookup: `experiments/ranked-lookup/README.md` en el repositorio de PhysRAG
- ADR 0007 (decisión de arquitectura del ranked lookup): referenciada en la model card, sin URL directa disponible
