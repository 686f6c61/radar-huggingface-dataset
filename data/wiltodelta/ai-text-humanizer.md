# wiltodelta/ai-text-humanizer

## Resumen

RAIW Factual AI Text Humanizer 12B (`gemma4-12b-v11-2-dpo`) es un modelo de reescritura de texto en formato GGUF, publicado por el usuario wiltodelta, cuyo objetivo es transformar prosa generada por IA en texto con cadencia humana en un solo paso (one-shot) sin alterar hechos, cifras, fechas ni la estructura Markdown. Deriva del modelo base `wiltodelta/raiw-text-rewriter-12b`, a su vez basado en `google/gemma-4-12B-it` con licencia Apache-2.0, y se distribuye en cuantizaciones Q4_K_M y Q8_0 listas para Ollama, `llama.cpp` y LM Studio.

El modelo cubre nueve idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano) y esta orientado a un caso de uso muy concreto: el "humanizado" de textos para reducir la deteccion por clasificadores tipo GPTZero, manteniendo la fidelidad factual. Con aproximadamente 11.900 millones de parametros, se posiciona como una alternativa de tamano medio que cabe en GPUs de consumo con cuantizacion de 4 bits y en equipos Apple Silicon mediante la variante MLX.

Su relevancia actual radica en la combinacion de tres factores: soporte multilingue amplio, preservacion verificada de numeros y listas en modo API (18/18 en el conjunto de evaluacion del autor) y una licencia permisiva Apache-2.0. No obstante, los resultados declarados son autoinformados y no verificados, y la tasa de exito frente a GPTZero 5.0b en textos largos reales es solo del 50 %, lo que conviene tener en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de `google/gemma-4-12B-it`; el autor lo etiqueta como `gemma4`) |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) y Q8_0 (8 bits); existe variante MLX 4-bit en otro repo |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko (9 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`); pesos bf16 completos en el repo base |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna en la model card. El modelo es una cuantizacion GGUF del checkpoint `wiltodelta/raiw-text-rewriter-12b`, que a su vez parte de `google/gemma-4-12B-it`. La nomenclatura `gemma4-12b-v11-2-dpo` sugiere una version v11 con ajuste por DPO (Direct Preference Optimization), aunque el autor no detalla el pipeline de entrenamiento, el numero de tokens utilizados ni la composicion del dataset.

La innovacion tecnica destacada es el "factual style transfer": reescritura de estilo preservando contenido factual verificable. El autor reporta un modo API con preservacion exacta de numeros y listas (18/18) y una metrica de NLI bidireccional no inglesa de 0,991 medida con mDeBERTa-v3. El modelo se evaluo sobre el dataset propio `wiltodelta/ai-text-humanizer-bench` (suite RAIW v11).

## Capacidades

- Reescritura de texto generado por IA para adoptar cadencia humana en un solo paso (one-shot).
- Transferencia de estilo factual: conserva numeros, fechas, listas y estructura Markdown.
- Soporte multilingue en nueve idiomas (en, ru, de, fr, es, pt, zh, ja, ko).
- Modo API con preservacion exacta de elementos numericos y listas.
- Compatible con Ollama, `llama.cpp` y LM Studio mediante GGUF.
- Etiquetado como `conversational` y `endpoints_compatible` en el Hub.
- Reduccion de marcas de agua de IA (orientado a clasificadores como GPTZero).
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Reescritura de articulos de blog generados con IA: el modelo transforma el borrador manteniendo cifras y estructura, util para editores que quieren publicar texto con estilo mas natural sin revisar manualmente cada dato.
- Adaptacion de documentacion tecnica multilingue: al soportar nueve idiomas y preservar listas y numeros en modo API, puede reescribir guias en espanol, frances o aleman manteniendo bloques de codigo y valores exactos.
- Limpieza de contenido generado en pipelines editoriales: integrado en un flujo previo a publicacion para reducir la deteccion automatica de texto IA en redes sociales o newsletters.
- Generacion de resenas y descripciones de producto: reescritura de fichas generadas automaticamente para que suenen mas humanas antes de subirlas a un e-commerce.
- Preparacion de material didactico: reescritura de apuntes o resumenes generados por IA para que mantengan tono natural en contextos academicos, preservando datos y listas.
- Prototipado local en equipos de consumo: al caber en 10 GB de VRAM con Q4_K_M, permite experimentar con humanizacion de texto en portatiles con GPU de gama media o Apple Silicon (variante MLX 4-bit).
- Evaluacion de robustez de detectores: util para investigadores que quieren generar pares de textos (original IA / humanizado) y medir la tasa de evasion de clasificadores como GPTZero.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el dataset RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11):

| Metrica | Valor | Verificado |
|---|---|---|
| Non-EN Bidirectional NLI (mDeBERTa-v3) | 99,1 % | No |
| API-Mode Exact Numeric & List Preservation (N=18) | 100 % (18/18) | No |
| Live GPTZero 5.0b Human Rate (textos largos reales, N=12) | 50 % (6/12) | No |

La model card anade que 3 de 12 casos cumplen simultaneamente `Human + NLI>=0.80 + num_exact`. No hay comparativas publicadas frente a otros humanizadores en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM recomendada para Q4_K_M (6,9 GiB): 10 GB o mas.
- VRAM/RAM recomendada para Q8_0 (11,8 GiB): 16 GB o mas.
- Cabe en GPUs de consumo con 12-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) usando Q4_K_M.
- En Apple Silicon, el autor ofrece una variante MLX 4-bit en `wiltodelta/raiw-text-rewriter-12b-mlx-4bit`.
- Opciones de despliegue: Ollama (`ollama run wiltodelta/ai-text-humanizer`), `llama.cpp`, LM Studio y `ollama run hf.co/wiltodelta/ai-text-humanizer:Q4_K_M`.
- Existe una variante compacta 4B (`ollama run wiltodelta/ai-text-humanizer:4b`) para equipos con 8 GB.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos frente a otros humanizadores en la informacion proporcionada. Como referencias del propio autor:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `wiltodelta/ai-text-humanizer` (este) | ~11,9 B | No disponible | Apache-2.0 | GGUF, 9 idiomas, base Gemma 4 12B |
| `wiltodelta/raiw-text-rewriter-12b` | ~12 B | No disponible | Apache-2.0 | Pesos bf16 completos, mismo modelo base |
| `wiltodelta/raiw-text-rewriter-9b` | ~9 B | No disponible | No disponible | Variante legacy basada en Qwen3.5-9B |
| `wiltodelta/raiw-text-rewriter-4b` | ~4 B | No disponible | No disponible | Variante compacta para 8 GB |

No se identifican modelos de terceros directamente comparables en la informacion disponible.

## Limitaciones y advertencias

- Todos los benchmarks son autoinformados por el autor y figuran como no verificados.
- La tasa de exito frente a GPTZero 5.0b en textos largos reales es del 50 % (6/12), lo que limita su eficacia como "evasor" de detectores en produccion.
- No se documenta la longitud de contexto soportada; textos muy largos pueden truncarse o degradar la preservacion factual.
- No se especifica el pipeline de entrenamiento (tokens, dataset, uso de RLHF/DPO), lo que dificulta evaluar sesgos.
- Riesgo de alucinacion en reescrituras: aunque el autor reporta preservacion exacta de numeros en modo API, no se garantiza en modo conversacional.
- El modelo esta orientado a un caso de uso eticamente discutible (evasion de detectores de IA); conviene revisar las politicas de uso de la plataforma donde se aplique.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener terminos adicionales que conviene verificar.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/wiltodelta/ai-text-humanizer
- Repo base con pesos bf16 y benchmarks: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Variante MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Variante legacy 9B: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Variante compacta 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Ollama Registry: https://ollama.com/wiltodelta/ai-text-humanizer
- Leaderboard interactivo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Dataset de evaluacion: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- GitHub (CLI y libreria): https://github.com/wiltodelta/remove-ai-watermarks
