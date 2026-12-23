# qleap/gemma-4-E2B-it-oQ4e

## Resumen

`qleap/gemma-4-E2B-it-oQ4e` es una conversión cuantizada en formato MLX del modelo `google/gemma-4-E2B-it`, publicada por el usuario qleap. Se trata de una cuantización mixta de precisión `oQ4e` (4 bits con calibración mediante imatrix de oMLX) pensada para ejecución en Apple Silicon a través del stack MLX, con un tamaño en disco de 3,50 GB. El modelo base es la variante instruct de la familia Gemma 4 en su tamaño E2B, desarrollada por Google.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Gemma 4 en hardware Apple con requisitos de memoria reducidos respecto al checkpoint original en precisión completa, manteniendo compatibilidad con `mlx-vlm`, `mlx-lm`, `oMLX` y `mlx-swift-lm`. El repositorio no incluye datos adicionales sobre arquitectura, contexto, benchmarks ni composición del entrenamiento más allá de la información de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E2B-it) |
| Parametros totales | no disponible (la nomenclatura E2B sugiere ~2B, sin confirmar en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (cuantizacion mixta de 4 bits con calibracion imatrix de oMLX) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | MLX (compatible con mlx-vlm, mlx-lm, oMLX, mlx-swift-lm) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `google/gemma-4-E2B-it` en la documentación proporcionada. La model card únicamente indica que se trata de una conversión cuantizada del checkpoint original de Google mediante cuantización mixta `oQ4e` con calibración imatrix de oMLX, con un tamaño resultante de 3,50 GB en disco.

Tampoco se detallan datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas específicas. Toda esta información debería consultarse en la model card del repositorio `google/gemma-4-E2B-it`, que no forma parte de la información disponible.

## Capacidades

- Generación de texto en modo instruct, heredada del modelo base `gemma-4-E2B-it`.
- Ejecución en Apple Silicon mediante el stack MLX (`mlx-lm`, `mlx-vlm`, `mlx-swift-lm`, `oMLX`).
- Compatibilidad con `mlx-vlm`, lo que sugiere soporte de entrada multimodal (visión) en el modelo base, aunque no se detalla en la información disponible.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.
- No se mencionan modos especiales (thinking mode, audio, etc.) en la model card.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamaño de 3,50 GB permiten cargar el modelo en equipos con memoria unificada moderada (por ejemplo, Mac con 8-16 GB) usando `mlx-lm` o `mlx-vlm`, sin necesidad de GPU dedicada.
- Prototipado de aplicaciones de visión-lenguaje en macOS: al ser compatible con `mlx-vlm`, puede integrarse en pipelines de descripción de imágenes o VQA ejecutados localmente en un Mac.
- Aplicaciones de escritorio nativas en Swift: la compatibilidad con `mlx-swift-lm` permite incrustar el modelo en apps macOS/iOS que requieran inferencia on-device sin conexión.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la degradación de calidad de una cuantización oQ4e frente al checkpoint original `google/gemma-4-E2B-it` en tareas de generación de texto.
- Asistentes conversacionales locales con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, resulta adecuado para escenarios donde los datos no pueden salir del equipo.
- Investigación en eficiencia de inferencia: sirve como base para experimentos sobre cuantización mixta de 4 bits con calibración imatrix en el ecosistema MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3,50 GB de pesos en disco; en ejecución se requiere algo más de memoria para buffers y contexto (estimación no confirmada en la información).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para GPUs NVIDIA/CUDA.
- Cabe en equipos consumer: sí, en Mac con memoria unificada de 8 GB o superior (estimación basada en el tamaño de 3,50 GB, no confirmada).
- Opciones de despliegue: `mlx-lm`, `mlx-vlm`, `mlx-swift-lm`, `oMLX`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qleap/gemma-4-E2B-it-oQ4e | no disponible (~2B por nomenclatura) | no disponible | MLX (oQ4e, 3,50 GB) | gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | safetensors (precisión original) | gemma | Hugging Face |
| Otras cuantizaciones GGUF de Gemma 4 E2B | no disponible | no disponible | GGUF | gemma | no disponible en la información |

La única comparación directa posible con los datos proporcionados es frente al checkpoint original `google/gemma-4-E2B-it`: misma licencia y familia, pero el modelo de qleap ofrece una versión cuantizada a 4 bits en formato MLX (3,50 GB) orientada a Apple Silicon, mientras que el original está en precisión completa y orientado a otros runtimes.

## Limitaciones y advertencias

- Repositorio sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que no permite avalar su calidad frente a otras cuantizaciones.
- La cuantización `oQ4e` de 4 bits introduce pérdida de precisión respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa degradación.
- Restricciones de licencia: la licencia `gemma` impone términos de uso específicos (aceptación de la Gemma Terms of Use, políticas de uso prohibido); es necesario revisarlos antes de uso comercial.
- Dependencia exclusiva del ecosistema MLX: no es directamente utilizable en entornos CUDA, vLLM, llama.cpp u Ollama sin conversión adicional.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; estos aspectos deben consultarse en la model card del modelo base.
- El repositorio se creó y actualizó el 2026-12-23, sin historial de mantenimiento posterior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qleap/gemma-4-E2B-it-oQ4e
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
