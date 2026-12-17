# vllm-sr/d3-nano-GGUF

## Resumen

d3-nano-GGUF es la versión cuantizada en formato GGUF del modelo d3-nano, publicado por la organización vllm-sr. Se trata de un "decision model" (modelo de decisión) orientado a tareas de clasificación zero-shot, con un pipeline declarado de `zero-shot-classification`. El modelo base cuenta con 2.390.384.448 parámetros (aproximadamente 2,4 mil millones) según los metadatos del Hub, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que el modelo está pensado para ejecutarse con llama.cpp, que incorpora soporte para "Decision 3.0" a partir de la pull request #30383, y se invoca mediante una API específica (`/v1/systemone`) en lugar del endpoint habitual de generación de texto. Además, incluye un codificador de visión (`mmproj-d3-nano-F16.gguf`) que se carga automáticamente con la opción `-hf`, lo que habilita peticiones con imágenes.

El repositorio ocupa 9,6 GB y ofrece tres niveles de cuantización (BF16, Q8_0 y Q4_K_M). La información pública disponible es escasa: no se detallan idiomas soportados, datos de entrenamiento ni resultados de benchmarks, por lo que varios apartados de esta ficha indican "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión, "Decision 3.0" según llama.cpp) |
| Parametros totales | 2.390.384.448 (aproximadamente 2,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con encoder de visión `mmproj-d3-nano-F16.gguf`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base d3-nano. Los metadatos indican que se trata de un "decision model" compatible con el pipeline `zero-shot-classification` y que requiere soporte de "Decision 3.0" en llama.cpp (añadido en la pull request #30383). El ejemplo de ejecución emplea `llama-server` con `-c 8192 -b 8192 -ub 8192 -np 1`, lo que sugiere un contexto de trabajo de 8192 tokens y un único slot de procesamiento paralelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas más allá de la integración con la API `/v1/systemone` y la inclusión de un codificador de visión separado en formato GGUF. La conversión se realizó con `convert_hf_to_gguf.py` y `llama-quantize` del commit `0c93da0` de llama.cpp.

## Capacidades

- Clasificación zero-shot: el pipeline declarado es `zero-shot-classification`, orientado a tareas de decisión.
- Invocación mediante la API `/v1/systemone` de llama.cpp, específica para modelos de decisión.
- Soporte de visión: el encoder `mmproj-d3-nano-F16.gguf` se carga con `-hf` y permite peticiones con imágenes.
- Ejecución local con llama.cpp (`llama-server`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad conversacional (tag `conversational`).
- Tool calling, agentes, razonamiento multi-paso y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Clasificación zero-shot de texto: el modelo puede asignar etiquetas arbitrarias a documentos sin entrenamiento específico, aprovechando su pipeline declarado de `zero-shot-classification`.
- Enrutamiento de peticiones en sistemas de IA: al ser un "decision model" invocado vía `/v1/systemone`, encaja en arquitecturas que necesitan decidir entre rutas o acciones antes de llamar a un modelo generativo mayor.
- Clasificación de imágenes: gracias al encoder de visión `mmproj-d3-nano-F16.gguf`, puede procesar peticiones con imágenes para tareas de decisión visual.
- Despliegue en entornos con recursos limitados: con 2,4 mil millones de parámetros y cuantización Q4_K_M, es viable en hardware de consumo mediante llama.cpp.
- Filtrado y moderación de contenido: la clasificación zero-shot permite etiquetar contenido entrante con categorías definidas en tiempo de inferencia.
- Pipelines de decisión en local: la ejecución con `llama-server` y `-np 1` facilita integrarlo como servicio local en flujos de decisión con contexto de hasta 8192 tokens.
- Prototipado de sistemas de decisión multimodal: la combinación de texto e imagen en un único servidor llama.cpp simplifica la experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un modelo de 2,4 mil millones de parámetros en Q4_K_M ocupa del orden de 1,5-2 GB de pesos, en Q8_0 del orden de 2,5-3 GB y en BF16 del orden de 4,8 GB; estas cifras son estimaciones y no aparecen en la model card.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 4-8 GB de VRAM en cuantizaciones Q4_K_M o Q8_0, aunque no se confirma en la documentación.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte para `-hf`, `-c`, `-b`, `-ub` y `-np`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría de "decision models" con API `/v1/systemone` es específica de esta implementación de llama.cpp, por lo que no se identifican alternativas directas con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| d3-nano-GGUF | 2,4 mil millones | no disponible (ejemplo con 8192) | Apache 2.0 | GGUF | Modelo de decisión, soporte de visión |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información muy escasa: no se documentan idiomas, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad.
- Requiere una versión de llama.cpp con soporte de "Decision 3.0" (PR #30383); versiones anteriores no podrán cargarlo.
- La API `/v1/systemone` es específica y no sigue el endpoint estándar de chat completions, lo que limita la compatibilidad con clientes habituales.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de aviso.
- El repositorio ocupa 9,6 GB, aunque cada cuantización individual es mucho menor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/vllm-sr/d3-nano-GGUF
- Modelo base: https://huggingface.co/vllm-sr/d3-nano
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de soporte Decision 3.0: https://github.com/ggml-org/llama.cpp/pull/30383
- Commit de conversión: https://github.com/ggml-org/llama.cpp/commit/0c93da0d76cbbb62489684e048407cfeff73bd31
