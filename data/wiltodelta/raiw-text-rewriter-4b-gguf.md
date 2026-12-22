# wiltodelta/raiw-text-rewriter-4b-GGUF

## Resumen

`wiltodelta/raiw-text-rewriter-4b-GGUF` es la version cuantizada en formato GGUF del modelo `wiltodelta/raiw-text-rewriter-4b`, un reescritor de texto especializado en eliminar marcas estilisticas tipicas de texto generado por IA ("humanizer"). Lo desarrolla el usuario wiltodelta y deriva de `google/gemma-4-E4B-it` bajo licencia Apache-2.0, con checkpoint `gemma4-e4b-v11-2-dpo`.

El modelo resuelve una tarea acotada: reescribir borradores para que suenen mas naturales sin alterar hechos, cifras ni entidades. La model card insiste en preservar la distincion semantica (por ejemplo, que un porcentaje se refiere a solicitudes que *necesitan* otra revision, no a que ya la hayan recibido).

Es relevante porque ofrece una alternativa compacta y de baja huella de memoria (4,94 GiB en Q4_K_M) ejecutable en Ollama, llama.cpp y LM Studio, con soporte para nueve idiomas y etiquetas `remove-ai-watermarks`. Aunque el ID indica "4b", los metadatos del Hub reportan 7.463.013.674 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma (derivado de `google/gemma-4-E4B-it`); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (metadatos del Hub); el ID y la model card lo denominan 4B/E4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4-bit) y Q8_0 (8-bit) en GGUF; MLX 4-bit en el repo hermano |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion oficial del checkpoint `gemma4-e4b-v11-2-dpo`, derivado de `google/gemma-4-E4B-it` (Apache-2.0). La nomenclatura "v11-2-dpo" sugiere una iteracion v11 con una segunda fase de optimizacion por preferencias (DPO), aunque la model card no detalla el procedimiento de entrenamiento, el volumen de tokens ni la composicion del dataset.

El uso previsto es la reescritura controlada de texto: transformar un borrador manteniendo intactos nombres, fechas, cantidades y relaciones logicas. Existe un dataset asociado, `wiltodelta/ai-text-humanizer-bench`, y un leaderboard interactivo para evaluar la calidad de las reescrituras.

## Capacidades

- Reescritura de texto para reducir marcas estilisticas de IA (etiquetas `humanizer`, `ai-text-humanizer`, `remove-ai-watermarks`).
- Preservacion de entidades y cifras durante la reescritura (nombres, fechas, porcentajes).
- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Capacidad multilingue en nueve idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Ejecucion local mediante llama.cpp, Ollama y LM Studio; tambien con MLX 4-bit en Apple Silicon.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan tool calling, function calling, modo thinking, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Humanizacion de textos de marketing: reescribir borradores generados por LLM para que no suenen roboticos antes de publicarlos, con Q4_K_M en un portatil de 8 GB de RAM.
- Edicion de articulos periodisticos o blogs: pasar un borrador por el modelo para suavizar frases formulaicas manteniendo nombres propios, fechas y cifras verificables.
- Normalizacion de resenas y respuestas en atencion al cliente: reescribir respuestas automatizadas para que resulten naturales en espanol, portugues o frances, aprovechando el soporte multilingue.
- Traduccion con estilo natural: reescribir traducciones automaticas para eliminar calcos y estructuras repetitivas en cualquiera de los nueve idiomas soportados.
- Preprocesado en pipelines de publicacion: integrar el modelo via Ollama o llama.cpp en un flujo de CI editorial que reescriba automaticamente textos generados antes de su revision humana.
- Generacion de contenido academico o divulgativo: reformular parrafos densos o repetitivos conservando terminologia tecnica y referencias numericas.
- Evaluacion comparativa de humanizadores: usar el modelo junto al leaderboard `ai-text-humanizer-leaderboard` para medir la calidad de reescrituras frente a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona un dataset de evaluacion (`wiltodelta/ai-text-humanizer-bench`) y un leaderboard interactivo, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM/RAM estimada: 8 GB+ para Q4_K_M (4,94 GiB en disco); 12 GB+ para Q8_0 (7,43 GiB en disco).
- Apple Silicon: existe una version MLX 4-bit de 3,94 GiB, recomendada para Mac de 8 GB.
- GPU recomendadas: no disponibles de forma explicita; por tamano, cabe en GPUs consumer como RTX 3060/4060 de 8-12 GB en cuantizacion Q4_K_M.
- Despliegue: Ollama (`ollama run wiltodelta/ai-text-humanizer:4b`), llama.cpp, LM Studio y MLX en Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `wiltodelta/raiw-text-rewriter-4b-GGUF` | 7.463.013.674 (metadatos) | no disponible | Apache-2.0 | GGUF, Ollama, MLX | Especializado en humanizacion, 9 idiomas |
| `wiltodelta/ai-text-humanizer` (12B GGUF) | no disponible | no disponible | no disponible | GGUF | Version flagship del mismo autor |
| `google/gemma-4-E4B-it` | no disponible | no disponible | Apache-2.0 | safetensors y derivados | Modelo base generalista sin fine-tuning de humanizacion |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alteracion semantica: la propia model card advierte de que el modelo puede cambiar el significado aunque conserve las cifras (por ejemplo, convertir "necesitan otra revision" en "ya recibieron otra revision").
- Alucinacion: la model card indica explicitamente que "either model can make mistakes", por lo que requiere revision humana en contenidos sensibles.
- Longitud de contexto no documentada: no se conoce la ventana maxima, lo que limita el uso con documentos largos.
- Discrepancia de parametros: el ID y la model card hablan de 4B/E4B, pero los metadatos del Hub reportan 7.463.013.674 parametros; conviene verificar el modelo base antes de planificar recursos.
- Sin datos de benchmarks publicados: no hay cifras objetivas de calidad frente a alternativas.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base (`google/gemma-4-E4B-it`) impone sus propios terminos que deben revisarse.
- Uso etico: la etiqueta `remove-ai-watermarks` sugiere un proposito de ocultar la procedencia de texto generado por IA, lo que puede entrar en conflicto con normativas de transparencia en determinados contextos.
- Solo se ofrecen cuantizaciones Q4_K_M y Q8_0 en GGUF; no hay versiones de mayor precision en este repo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Modelo base: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Version MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Version flagship 12B GGUF: https://huggingface.co/wiltodelta/ai-text-humanizer
- Ollama Registry: https://ollama.com/wiltodelta/ai-text-humanizer:4b
- Leaderboard: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo interactiva: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Dataset de evaluacion: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
