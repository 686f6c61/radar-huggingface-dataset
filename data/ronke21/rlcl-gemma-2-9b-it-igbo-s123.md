# ronke21/rlcl-gemma-2-9b-it-igbo-s123

## Resumen

`ronke21/rlcl-gemma-2-9b-it-igbo-s123` es un ajuste fino (fine-tune) del modelo `google/gemma-2-9b-it` de Google, publicado por el usuario `ronke21` en Hugging Face. El identificador sugiere un experimento de aprendizaje continuo con regularización tipo RLCL (Replay-based Learning with Continual Learning, o similar) orientado al idioma igbo, con una semilla o configuración identificada como `s123`. Los tags del repositorio confirman que se trata de un modelo conversacional derivado de Gemma 2 9B Instruct mediante LoRA fusionada (`lora-merged`) y que el autor lo etiqueta explícitamente con el término `forgetting`, lo que indica que el trabajo estudia el olvido catastrófico al adaptar el modelo a una lengua de bajos recursos.

El modelo conserva la arquitectura y el tamaño del Gemma 2 9B original: 9.241.705.984 parámetros según los metadatos del Hub, pesos en formato `safetensors` y un repositorio de 18,5 GB (compatible con pesos en precisión completa o bfloat16). Es relevante para investigadores interesados en adaptación multilingüe de modelos abiertos, evaluación del olvido catastrófico y experimentos reproducibles de ajuste fino sobre lenguas africanas de bajos recursos. No obstante, el repositorio no incluye model card descriptiva, licencia declarada ni idiomas soportados, y el acceso está restringido (gated), por lo que su uso práctico exige aceptar condiciones en Hugging Face y consultar la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atención alterna local/global y soft-capping; detalles exactos del ajuste no disponibles |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información del repositorio (el modelo base Gemma 2 9B soporta hasta 8192 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponibles (el identificador sugiere igbo; el modelo base es multilingüe) |
| Licencia | No disponible en el repositorio (el modelo base Gemma 2 se distribuye bajo Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-2-9b-it |
| Metodo de ajuste | LoRA fusionada (lora-merged) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2 9B: un transformer decoder-only con 9.241.705.984 parámetros, atención con ventanas locales y globales alternadas, y mecanismos de soft-capping en atención y logits que estabilizan el entrenamiento. Sobre esta base se aplicó un ajuste fino supervisado mediante LoRA, posteriormente fusionada en los pesos finales (`lora-merged`), lo que explica que el repositorio contenga pesos completos en `safetensors` y no adaptadores separados.

Los tags `rlcl`, `forgetting` e `igbo` indican que el entrenamiento se diseñó como un experimento de aprendizaje continuo o regularizado sobre el idioma igbo, con el objetivo declarado de medir y mitigar el olvido de capacidades previas del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO adicional ni hiperparámetros del ajuste. Tampoco se documentan innovaciones técnicas propias más allá de la metodología RLCL sugerida por el nombre del repositorio.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de `google/gemma-2-9b-it`.
- Razonamiento, código y matemáticas en el nivel del modelo base Gemma 2 9B Instruct.
- Capacidad multilingüe del modelo base, potencialmente reforzada en igbo según el propósito del ajuste (no verificable sin model card).
- Soporte de conversaciones multi-turno mediante plantilla de chat de Gemma 2.
- Compatibilidad con `text-generation-inference` y endpoints compatibles, según los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido específicas de este ajuste.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de comparación entre el Gemma 2 9B Instruct original y una versión adaptada al igbo para medir la degradación en tareas generales (MMLU, generación en inglés, código) tras el ajuste.
- Evaluación de métodos de aprendizaje continuo: al estar etiquetado con `rlcl` y `forgetting`, es adecuado para reproducir experimentos de regularización durante el ajuste fino y comparar curvas de retención frente a otros checkpoints de la misma serie.
- Generación de texto en igbo: puede emplearse para probar la calidad de respuestas conversacionales en igbo en entornos de investigación, siempre que se valide manualmente por hablantes nativos.
- Prototipado de asistentes multilingües para lenguas de bajos recursos: permite experimentar con la plantilla de chat de Gemma 2 y medir la fluidez en igbo antes de invertir en ajustes mayores.
- Benchmarking interno de pipelines de evaluación multilingüe: el checkpoint puede integrarse en suites que comparen modelos base frente a fine-tunes sobre el mismo conjunto de tareas.
- Estudio de reproducibilidad: al incluir la semilla `s123` en el nombre, facilita la comparación entre ejecuciones del mismo método con distintas semillas.
- Despliegue experimental con TGI: los tags `text-generation-inference` y `endpoints_compatible` permiten servirlo en infraestructura estándar de Hugging Face para pruebas de latencia y throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18-19 GB de pesos, más overhead de KV cache; se recomienda al menos 24 GB para contexto moderado.
- En cuantización de 8 bits: alrededor de 10-11 GB de VRAM; en 4 bits (si se generan cuantizaciones GGUF o AWQ): aproximadamente 6-7 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto limitado; RTX 3090/4090 con cuantización 4-8 bits para uso en consumer.
- Cabe en GPU de consumo (RTX 3090, RTX 4090, RTX 4080) únicamente con cuantización; en bfloat16 completo no cabe en GPUs de 24 GB con contexto largo.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI) y endpoints compatibles según los tags; `llama.cpp`/Ollama requerirían convertir los pesos a GGUF, no publicados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-9b-it-igbo-s123 | 9,24 B | No disponible (base: 8192) | No disponible | Gated en HF | Fine-tune LoRA fusionada de Gemma 2 9B IT orientado a igbo |
| google/gemma-2-9b-it | 9,24 B | 8192 | Gemma Terms of Use | Abierto (gated) | Modelo base instruct multilingüe |
| google/gemma-2-2b-it | 2,6 B | 8192 | Gemma Terms of Use | Abierto (gated) | Alternativa más ligera de la misma familia |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32768 | Apache 2.0 | Abierto | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- El repositorio carece de model card: no hay información sobre datos de entrenamiento, evaluación ni comportamiento esperado.
- El tag `forgetting` sugiere que el ajuste puede degradar capacidades del modelo base en inglés u otras tareas; debe evaluarse antes de cualquier uso en producción.
- Riesgo de alucinación inherente a los modelos de 9 B, potencialmente agravado por el ajuste a una lengua de bajos recursos con datos limitados.
- La licencia no está declarada en el repositorio; el uso comercial queda sujeto a los Gemma Terms of Use del modelo base y a la aceptación de condiciones en Hugging Face (acceso gated).
- No se han publicado cuantizaciones oficiales; generar GGUF o AWQ requiere trabajo adicional y validación de calidad.
- El propósito del modelo parece ser experimental (investigación sobre olvido catastrófico), no un lanzamiento listo para producción.
- No hay evidencia pública de evaluación por hablantes nativos de igbo ni de benchmarks multilingües.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-9b-it-igbo-s123
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Documentación de Gemma 2: https://ai.google.dev/gemma/docs/gemma_2
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
