# RiverRider/motherlode-code-small-en-v0.1

## Resumen
motherlode-code-small-en-v0.1 es un modelo de embeddings (feature extraction y sentence similarity) desarrollado por RiverRider, orientado a búsqueda y recuperación de código y texto en inglés. Se trata de un fine-tune de BAAI/bge-small-en-v1.5 de 33,4 millones de parámetros, con la misma arquitectura, tokenizador y salida CLS de 384 dimensiones que el modelo base, por lo que es intercambiable donde ya se use bge-small.

Su rasgo diferencial es que combina, mediante un model soup (media parámetro a parámetro), dos fine-tunes: uno entrenado para localizar el código que un issue de GitHub necesita modificar y otro entrenado para reproducir la geometría de gte-modernbert-base, un modelo 4,5 veces mayor. Está pensado para pipelines de code-search, code-retrieval y sistemas de memoria de agentes, y se distribuye con pesos safetensors, ONNX y GGUF f16.

Su relevancia reciente deriva de su uso como encoder de ranking en Sunstone Memory, un servicio presentado en la segunda edición del Agent Memory Leaderboard (publicado el 19 de noviembre de 2026), que quedó empatado en tercer puesto entre 11 productos comerciales en dos métricas de código. No obstante, la puntuación corresponde al sistema completo (encoder fusionado con BM25), no al modelo aislado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (fine-tune de BAAI/bge-small-en-v1.5, pooling CLS) |
| Parámetros totales | 33,4 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en transformers.js) |
| Tipos de cuantización | f16 (GGUF) y fp32 (ONNX y transformers.js); no se documentan otras |
| Idiomas soportados | Inglés (en) |
| Licencia | BUSL-1.1 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors, ONNX, GGUF (f16) |

## Arquitectura y entrenamiento
El modelo parte de BAAI/bge-small-en-v1.5, un encoder BERT pequeño con salida CLS de 384 dimensiones. Sobre esa base se han realizado dos fine-tunes independientes que después se fusionan mediante una media ponderada parámetro a parámetro (model soup): uno destinado a encontrar el código que un issue de GitHub necesita cambiar y otro destinado a aproximar la geometría de representación de gte-modernbert-base. La ficha no documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

Un detalle técnico destacable es el tratamiento de la longitud de contexto y del token [SEP]: en transformers.js 3.7.1, los textos de más de 512 tokens se truncan tras añadir los tokens especiales y se pierde el [SEP], mientras que en Python se conserva; las diferencias de coseno entre ambas salidas son mínimas. Además, el autor distribuye tres vectores de centrado (`centring/`): `mean_shipped.json`, `mean_code_pilot64k.json` y `mean_captions_coco20k.json`. Restar la media antes del coseno es importante cuando importa la magnitud del score: el coseno medio crudo en 20.000 pasajes de código es 0,2192 para este modelo y 0,6233 para bge-small; tras centrar con la media distribuida baja a 0,1314.

## Capacidades
- Generación de embeddings de 384 dimensiones para texto y código (feature extraction y sentence similarity).
- Recuperación de código y búsqueda semántica de pasajes de código y documentación.
- Localización de archivos afectados por un issue de GitHub (SWE-bench Verified, recall@1).
- Búsqueda de código evaluada con CoIR (nDCG@10).
- Integración en sistemas de memoria de agentes (uso del encoder como ranker de pasajes fusionado con BM25 en Sunstone Memory).
- Compatibilidad con transformers.js 3.7.1, ONNX y llama.cpp (GGUF f16) con pooling CLS y normalización.
- Sin prompt de consulta ni de pasaje, al igual que bge-small en las mediciones publicadas.
- No soporta tool calling, generación de texto, visión ni audio.

## Casos de uso
- Búsqueda de código en repositorios grandes: indexar funciones y archivos y recuperar los pasajes relevantes para una consulta en lenguaje natural, aprovechando que el modelo está afinado para code-retrieval (0,5758 de nDCG@10 en la sonda CoIR frente a 0,4673 de bge-small).
- Agentes de resolución de issues: localizar los archivos que un issue de GitHub necesita modificar como paso previo a un agente de parcheo, con recall@1 de 178 frente a 145 de bge-small en los 411 casos de SWE-bench Verified de la comprobación de contaminación (gate 1).
- Memoria de agentes en producción: ranking de pasajes de código y documentación dentro de un sistema de memoria (caso del servicio Sunstone Memory, cuarto de 11 en el tablero de código, 57,67 %), previa sustracción del vector de centrado.
- Asistentes de documentación: enlazar preguntas en lenguaje natural con fragmentos de documentación técnica o comentarios de código, con el modelo ejecutándose en navegador vía transformers.js.
- Indexación de código integrada en CI: generación de embeddings de repositorios Python y otros lenguajes con ONNX o GGUF f16, con una ventana de 512 tokens adecuada para funciones y bloques de código.
- Recuperación aumentada bilingüe solo en inglés: pipelines RAG sobre documentación técnica en inglés, dado que el modelo solo está entrenado para inglés.
- Reranker ligero en pipelines existentes de bge-small: sustitución directa sin cambios de arquitectura ni de dimensiones, por compartir tokenizador y salida CLS de 384 dimensiones.

## Benchmarks y rendimiento

Los resultados publicados se comparan con bge-small-en-v1.5 en los mismos casos pareados:

| Evaluación | motherlode v0.1 | bge-small-en-v1.5 | Comparación |
|---|---|---|---|
| SWE-bench Verified recall@1, gate 1, 411 instancias | 178 | 145 | 61 victorias, 28 derrotas, p = 0,00061 |
| SWE-bench Verified recall@1, ruta publicada del motor Black Window (con media propia) | 230 | 192 | 67 victorias, 29 derrotas, p = 0,00013 |
| SWE-bench Verified recall@1, motor versión a3738ff sin bonus léxico | 221 | 194 | 59 victorias, 32 derrotas, p = 0,0061 |
| CoIR nDCG@10 (sonda, 144.461 consultas) | 0,5758 | 0,4673 | +0,1085 |

Además, el Agent Memory Leaderboard (segunda edición, productos comerciales, pista de código) registra para el servicio Sunstone Memory:
- Todas las tareas con memoria ruidosa (150 tareas): 59,33 %, empatado en 3.º lugar con otros dos.
- Corrección de bugs con memoria relevante (99 tareas): 52,53 %, empatado en 3.º lugar con otro.
- Total del tablero comercial de código: 57,67 %, 4.º de 11. El servicio se cerró el 22 de diciembre de 2026 y usaba el encoder en la revisión `10c3db34` con la media descontada, fusionado con BM25; la puntuación no debe atribuirse al encoder aislado.

## Requisitos de hardware
- Al ser un BERT de 33,4 M de parámetros con salida de 384 dimensiones, se ejecuta en CPU y GPU de consumo; la ficha no publica cifras de VRAM, latencia ni throughput.
- Por tamaño (0,4 GB de repositorio con safetensors, ONNX y GGUF), cabe en cualquier GPU consumer, incluida una CPU moderna, aunque no se especifica VRAM concreta; las GPU recomiendas como A100 o H100 no tienen justificación para este tamaño.
- Opciones de despliegue: sentence-transformers 5.1.0 y 6.0.1 (probadas), transformers.js 3.7.1, llama.cpp (commit `465e49b9c` del conversor, GGUF f16), ONNX, y etiquetas `text-embeddings-inference` y `endpoints_compatible`.
- Precisión verificada: en transformers.js, la diferencia frente a PyTorch es de coseno mínimo 0,99640 en los 13 de 200 textos de más de 512 tokens; con tokenización manual de 510 tokens y [SEP] conservado, el coseno mínimo es 0,99999988 en los 200 textos. En llama.cpp a f16 con CLS normalizado, coseno mínimo 0,9999957 en 2.000 textos.
- Se recomienda restar la media de `centring/` antes de calcular cosenos cuando se usen umbrales o comparaciones entre consultas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench recall@1 (gate 1) | CoIR nDCG@10 | Licencia |
|---|---|---|---|---|---|
| motherlode-code-small-en-v0.1 | 33,4 M | 512 tokens | 178 | 0,5758 | BUSL-1.1 |
| BAAI/bge-small-en-v1.5 (base) | 33,4 M | 512 tokens | 145 | 0,4673 | MIT (según modelo base; no se indica en la ficha) |
| gte-modernbert-base | ~4,5 veces mayor | no disponible | no disponible | no disponible | no disponible |

El único comparable con datos en la ficha es bge-small-en-v1.5, que comparte arquitectura y tokenizador; gte-modernbert-base solo se menciona como referencia geométrica del entrenamiento.

## Limitaciones y advertencias
- Solo inglés: no hay soporte multilingüe documentado.
- Ventana de 512 tokens: los textos más largos se truncan, y en transformers.js además se pierde el [SEP] al truncar con tokens especiales ya añadidos.
- Licencia BUSL-1.1: restringe usos comerciales y de producción según los términos de Business Source License; no es una licencia de código abierto permisiva y debe revisarse antes de desplegar comercialmente.
- Los scores deben interpretarse con cautela: sin centrar con el vector de media, los cosenos crudos son altos (0,2192 de media en código) y los umbrales pueden ser engañosos.
- La puntuación de los benchmarks prueba frente a bge-small en los mismos casos pareados, pero el resultado de Sunstone Memory en Agent Memory Leaderboard corresponde al sistema completo (encoder + BM25 + ranking), no al encoder aislado.
- Sin datos publicados sobre sesgos, alucinación (no aplica a generación de texto) ni número de tokens de entrenamiento.
- El modelo es un encoder: no genera texto, no hace tool calling y no sirve como modelo de razonamiento o agente por sí mismo.

## Enlaces
- Hugging Face: https://huggingface.co/RiverRider/motherlode-code-small-en-v0.1
- Dataset de evidencia (ficheros por instancia y claims ledger): https://huggingface.co/datasets/RiverRider/motherlode-code-small-en-v0.1-evidence
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Agent Memory Leaderboard: https://agentmemoryleaderboard.ai/
- Paper citado en los tags (arXiv:2407.02883): https://arxiv.org/abs/2407.02883
- Gráfico AML ciclo 2, código con memoria ruidosa: https://huggingface.co/RiverRider/motherlode-code-small-en-v0.1/resolve/main/assets/aml-cycle2-coding-noisy-resolved.png
- Gráfico AML ciclo 2, bug fixes con memoria relevante: https://huggingface.co/RiverRider/motherlode-code-small-en-v0.1/resolve/main/assets/aml-cycle2-coding-relevant-bugfix.png
