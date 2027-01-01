# wiltodelta/raiw-text-rewriter-4b-GGUF

## Resumen

`wiltodelta/raiw-text-rewriter-4b-GGUF` es la distribucion en formato GGUF del modelo `wiltodelta/raiw-text-rewriter-4b`, un "reescritor" o humanizador de texto de 4B derivado de `google/gemma-4-E4B-it` (Apache-2.0). Su proposito es reescribir borradores de texto generados por IA para eliminar marcas de agua estilisticas (frases plantilla, ritmo repetitivo, estructuras tipicas de LLM) manteniendo la fidelidad factual del original. El autor es Victor Kuznetsov (wiltodelta).

El modelo se publica en cuantizaciones Q4_K_M (4,94 GiB) y Q8_0 (7,43 GiB), pensadas para su uso con llama.cpp, Ollama y LM Studio, incluyendo despliegue en equipos de consumo como un Mac de 8 GB. Soporta nueve idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano) y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines de edicion de contenido.

Su relevancia actual radica en la creciente necesidad de "suavizar" textos producidos por LLM en entornos editoriales, de marketing o de atencion al cliente sin reescribir manualmente cada salida, y en que ofrece una alternativa compacta (4B) frente a humanizadores de mayor tamano como el flagship de 12B del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de `google/gemma-4-E4B-it` (familia Gemma 4, E4B); el autor no detalla la configuracion interna en la model card |
| Parametros totales | 7.463.013.674 parametros segun metadatos del Hub (etiquetado como "4B / E4B" por el autor); no disponible el desglose exacto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (heredada de la arquitectura base, valor no especificado por el autor) |
| Tipos de cuantizacion | Q4_K_M (4-bit) y Q8_0 (8-bit) en GGUF; MLX 4-bit en repo separado |
| Idiomas soportados | Ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`raiw-text-rewriter-e4b-v11-Q4_K_M.gguf`, `raiw-text-rewriter-e4b-v11-Q8_0.gguf`) y MLX 4-bit en repositorio independiente |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y ha sido afinado especificamente para reescritura de texto y humanizacion. El checkpoint publicado lleva el identificador `gemma4-e4b-v11-2-dpo`, lo que indica que el ajuste final incluyo una fase de optimizacion con DPO (Direct Preference Optimization) tras un entrenamiento previo (posiblemente SFT), segun la nomenclatura del autor. No se detallan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros.

El autor referencia un dataset de evaluacion propio, `wiltodelta/ai-text-humanizer-bench`, y un espacio de demostracion con benchmark interactivo (`wiltodelta/ai-text-humanizer-leaderboard`). El modelo esta disenado para reescritura conservadora: la model card enfatiza explicitamente la necesidad de preservar entidades, cifras y relaciones temporales (p. ej. distinguir si una accion ya ha ocurrido o esta pendiente) para evitar falsificaciones semanticas durante la humanizacion.

## Capacidades

- Generacion y reescritura de texto en nueve idiomas.
- Humanizacion de salidas generadas por IA: eliminacion de marcas de agua estilisticas (frases plantilla, repeticiones, estructuras "LLM-like").
- Preservacion de fidelidad factual: la model card enfatiza que el modelo debe mantener nombres, fechas y porcentajes del borrador original.
- Conversacional: etiquetado como `conversational` y compatible con endpoints de texto.
- Compatible con llama.cpp, Ollama y LM Studio mediante el archivo `Modelfile` incluido (usa Q4_K_M por defecto).
- No disponible informacion sobre tool calling, function calling, modo agente o capacidades multimodales en la model card.

## Casos de uso

- **Edicion de contenido editorial**: reescritura automatica de borradores generados por LLM para publicacion en blogs o newsletters, manteniendo nivel de registro y precision factual.
- **Marketing y redes sociales**: suavizar textos con tono excesivamente "IA" (listas, frases plantilla) y adaptarlos a estilo de marca, en nueve idiomas simultaneamente.
- **Atencion al cliente**: reescritura de respuestas generadas por otro LLM antes de enviarlas al cliente, reduciendo formulaciones repetitivas y detectables como automaticas.
- **Traduccion estilistica posprocesado**: humanizar traducciones automaticas en idiomas como frances, aleman o japones tras un traductor neuronal.
- **Generacion en local en equipos de consumo**: despliegue en Mac con 8 GB (Q4_K_M) o en GPU consumer para prototipos sin depender de APIs externas.
- **Pipelines de contenido a escala**: integracion via Ollama o llama.cpp para reescribir lotes de textos en flujos editoriales con coste fijo por token.
- **Preprocesado para deteccion de IA**: util para generar contraejemplos que permitan calibrar o entrenar clasificadores de texto generado por modelos.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor referencia un benchmark propio, `wiltodelta/ai-text-humanizer-bench`, y un leaderboard interactivo, pero no incluye puntuaciones concretas en la model card.

## Requisitos de hardware

- **Q4_K_M (4,94 GiB)**: recomendado 8 GB+ de RAM/VRAM; cabe en Mac de 8 GB y en GPU consumer de 8 GB o mas.
- **Q8_0 (7,43 GiB)**: recomendado 12 GB+ de RAM/VRAM; encaja en GPUs como RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100, etc.
- **MLX 4-bit (3,94 GiB)**: alternativa para Apple Silicon con 8 GB, segun el autor.
- **Opciones de despliegue**: Ollama (`ollama run wiltodelta/ai-text-humanizer:4b`), llama.cpp, LM Studio, y compatible con endpoints de texto segun tags del Hub.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `wiltodelta/raiw-text-rewriter-4b-GGUF` | 7,46 B (etiquetado 4B/E4B) | no disponible | Apache-2.0 | GGUF, Ollama, LM Studio |
| `wiltodelta/ai-text-humanizer` (flagship 12B) | no especificado en el README, etiquetado 12B | no disponible | Apache-2.0 (heredada del proyecto) | GGUF |
| `google/gemma-4-E4B-it` (modelo base) | E4B (~4B) | no disponible | Apache-2.0 | safetensors, GGUF comunitario |
| `wiltodelta/raiw-text-rewriter-4b-mlx-4bit` | 7,46 B | no disponible | Apache-2.0 | MLX 4-bit (~3,94 GiB) |

La comparativa con modelos de humanizacion de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el modelo **puede cometer errores** y que, aunque preserve todos los numeros, puede alterar el significado (p. ej. cambiar si una accion ya ha ocurrido o esta pendiente). Validacion humana recomendable en uso editorial.
- Riesgo de alucinacion y de "suavizado semantico": el objetivo del modelo es reescribir, no verificar, por lo que puede introducir cambios sutiles de sentido.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El valor de parametros del Hub (7,46 B) no coincide con la etiqueta comercial "4B / E4B"; conviene verificar el desglose exacto antes de dimensionar despliegues.
- No hay informacion sobre marcas de agua criptograficas o mecanismos formales de deteccion que el modelo pretenda eliminar; las etiquetas (`remove-ai-watermarks`) indican el objetivo estilistico, no que el modelo rompa marcas tecnicas de trazabilidad.
- Licencia Apache-2.0: uso comercial permitido con atribucion; revisar terminos de la dependencia base `google/gemma-4-E4B-it` (Apache-2.0 segun la model card).
- Solo disponible en cuantizaciones GGUF (Q4_K_M, Q8_0) y MLX 4-bit en este repo; no hay pesos en safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Modelo base: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Modelo base original: `google/gemma-4-E4B-it` (referenciado en la model card)
- MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Flagship 12B GGUF: https://huggingface.co/wiltodelta/ai-text-humanizer
- Ollama Registry: https://ollama.com/wiltodelta/ai-text-humanizer:4b
- Benchmark interactivo (Space): https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo (Space): https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Dataset de benchmark: `wiltodelta/ai-text-humanizer-bench`
- GitHub: https://github.com/wiltodelta/ai-text-humanizer
- GitHub (proyecto relacionado): https://github.com/wiltodelta/remove-ai-watermarks
- Pagina del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
- Herramientas alojadas: https://raiw.cc
