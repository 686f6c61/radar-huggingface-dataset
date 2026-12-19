# Pentar0o/Muse-Glimmer-1.5-30B-assistant-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-assistant-MLX-4bit es una conversión al formato MLX en cuantización de 4 bits del borrador DFlash-2 que Meta publica para el decodificado especulativo de Muse Glimmer 1.5 30B. Lo distribuye el usuario Pentar0o en Hugging Face y ocupa 1,7 GB en el repositorio. No es un modelo de lenguaje autónomo: propone bloques de tokens que el modelo principal valida, acelerando la generación sin alterar qué tokens acepta el modelo principal.

El borrador tiene 2.800 millones de parámetros y 5 capas, y se apoya en el tokenizer y los embeddings del modelo principal. Las capas densas (atención, MLP y proyecciones de los núcleos de convolución) y la proyección de entrada `fc` están cuantizadas a 4 bits afines con grupos de 64 a partir de los pesos BF16 de Meta; las normas, los núcleos base de las convoluciones y las tablas del selector de candidatos permanecen en BF16. Es relevante porque permite ejecutar decodificado especulativo en Apple Silicon con MLX, un mecanismo que reduce la latencia de generación manteniendo la distribución de salida del modelo principal.

La ficha se centra en el artefacto publicado (el borrador cuantizado), no en el modelo principal de 30B, del que solo se conoce su identificador `meta-models/Muse-Glimmer-1.5-30B-assistant` y los datos de contexto que aparecen en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificado especulativo DFlash-2 con 5 capas y proyección de características; no disponible el detalle interno completo |
| Parametros totales | 2.800 millones (según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el borrador; el modelo principal declara una ventana deslizante de 2.048 posiciones según la configuración de Meta |
| Tipos de cuantizacion | 4 bits afines con grupos de 64 en capas densas y proyección `fc`; BF16 en normas, núcleos base de convolución y tablas del selector de candidatos |
| Idiomas soportados | No disponibles (heredados del modelo principal) |
| Licencia | Apache 2.0, con `USAGE_POLICY.md` de Meta adjunta |
| Formato de pesos | Safetensors en formato MLX (`mlx`, `mlx-swift`); tamaño del repo 1,7 GB |

## Arquitectura y entrenamiento

El artefacto es un borrador (drafter) de decodificado especulativo DFlash-2 con 5 capas y 2.800 millones de parámetros. Propone bloques de tokens candidatos que el modelo principal Muse Glimmer 1.5 30B valida en paralelo; el borrador no tiene tokenizer ni embeddings propios y lee los del modelo principal. La conversión a MLX aplica cuantización afín de 4 bits con grupos de 64 sobre las capas densas y la proyección de entrada `fc`, partiendo de los pesos BF16 originales de Meta; no es la variante INT4 reentrenada por Meta. Normas, núcleos base de convolución y tablas del selector de candidatos se mantienen en BF16.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, el proceso de alineación (RLHF/DPO) ni innovaciones de entrenamiento del borrador. La model card indica que el portado Swift aplica atención completa donde la configuración de Meta declara una ventana deslizante de 2.048 posiciones, lo que es equivalente mientras el contexto quepa en la ventana y no se ha medido más allá. El portado Swift utilizado no está publicado y la carga mediante `mlx-lm` en Python no ha sido verificada.

## Capacidades

- Generación de bloques de tokens candidatos para decodificado especulativo junto al modelo principal Muse Glimmer 1.5 30B.
- Validación de propuestas por el modelo principal sin cambiar la distribución de tokens aceptados.
- Soporte de decodificado especulativo con bloques de 16 tokens en las pruebas realizadas.
- Integración con el ecosistema MLX y `mlx-swift` (portado Swift del borrador y de la arquitectura `muse_glimmer`).
- No es un modelo de lenguaje autónomo: no genera respuestas por sí solo ni dispone de tokenizer o embeddings propios.
- Capacidades multilingües, tool calling, agentes, visión o audio: no disponibles en la información proporcionada para este artefacto.

## Casos de uso

- Aceleración de inferencia en Apple Silicon: usar el borrador junto al modelo principal en un Mac con MLX para reducir la latencia de generación mediante decodificado especulativo con bloques de 16 tokens, aprovechando que el borrador ocupa solo 1,7 GB en 4 bits.
- Despliegue local en Mac Studio o Mac con memoria unificada: el borrador en 4 bits permite reservar más memoria al modelo principal de 30B manteniendo el mecanismo de especulación, algo útil en equipos con 64-96 GB de memoria unificada.
- Servicios de generación de texto en producción sobre macOS: integrar el par borrador + modelo principal en pipelines de `mlx-swift` para servir respuestas con menor tiempo por token en aplicaciones nativas de Apple.
- Evaluación de cuantizaciones: comparar los repositorios de 4, 6 y 8 bits del mismo borrador para medir el impacto de la cuantización en la tasa de aceptación de tokens (72-75 % en 8 bits, 74-66 % en 6 bits y 75-65 % en 4 bits según las pruebas de la model card).
- Investigación sobre decodificado especulativo: usar el borrador como referencia para estudiar tasas de aceptación y fidelidad de salida a temperatura 0 frente a la generación sin borrador.
- Prototipado de asistentes conversacionales locales: combinar el borrador con Muse Glimmer 1.5 30B para tareas de cálculo, programación y explicación en francés, que son los escenarios verificados en la model card.

## Benchmarks y rendimiento

La model card incluye tasas de aceptación de tokens propuestos por el borrador, medidas en un Mac Studio M5 Ultra de 96 GB el 19/12/2026 con el portado Swift (`mlx-swift-lm`), bloques de 16, temperatura 0 y tres consultas (cálculo, programación y explicación en francés):

| Modelo principal | Jetones generados procedentes de propuestas |
|---|---|
| 8 bits | 72 %, 63 %, 52 % |
| 6 bits | 74 %, 66 %, 51 % |
| 4 bits | 75 %, 65 %, 54 % |

La model card afirma que las tasas obtenidas con este repositorio son idénticas a las de los pesos BF16 originales cargados directamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para el borrador: 1,7 GB en 4 bits según el tamaño del repositorio; el modelo principal de 30B requiere memoria adicional no especificada en la información disponible.
- GPU recomendadas: el artefacto está en formato MLX, orientado a Apple Silicon (la verificación se hizo en un Mac Studio M5 Ultra de 96 GB); no se indica soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí en equipos Apple Silicon con memoria unificada suficiente para el par borrador + modelo principal; no se dispone de datos para GPUs NVIDIA.
- Opciones de despliegue: MLX y `mlx-swift` (portado Swift no publicado); la carga con `mlx-lm` en Python no ha sido verificada; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo reporta tasas de aceptación de tokens, no tiempos por token ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-MLX-4bit (este) | 2.800 M (borrador) | No disponible (ventana de 2.048 en la configuración de Meta) | MLX safetensors 4 bits | Apache 2.0 + USAGE_POLICY | Hugging Face, 0 descargas |
| Muse-Glimmer-1.5-30B-MLX-6bit | No disponible | No disponible | MLX safetensors 6 bits | Apache 2.0 | Hugging Face (mismo autor) |
| Muse-Glimmer-1.5-30B-MLX-8bit | No disponible | No disponible | MLX safetensors 8 bits | Apache 2.0 | Hugging Face (mismo autor) |
| meta-models/Muse-Glimmer-1.5-30B-assistant (original) | No disponible para el borrador; 30B en el modelo principal | Ventana deslizante de 2.048 según la configuración de Meta | BF16 | Apache 2.0 + USAGE_POLICY | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de las tasas de aceptación de tokens recogidas en la sección de benchmarks.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: sin el modelo principal Muse Glimmer 1.5 30B no puede generar respuestas.
- Las respuestas a temperatura 0 no son siempre idénticas al jeto a las obtenidas sin borrador, según la model card.
- El portado Swift aplica atención completa donde la configuración de Meta declara una ventana deslizante de 2.048 posiciones; la equivalencia solo está verificada mientras el contexto quepa en la ventana y no se ha medido más allá.
- La carga mediante `mlx-lm` en Python no ha sido verificada.
- El portado Swift utilizado para las pruebas no está publicado.
- La cuantización es afín de 4 bits generada por el autor, no la variante INT4 reentrenada por Meta.
- La licencia Apache 2.0 incluye la política de uso de Meta (`USAGE_POLICY.md`), que debe revisarse antes de uso comercial.
- No hay datos sobre sesgos, riesgo de alucinación ni idiomas soportados del borrador; estos dependen del modelo principal.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante 8 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Pentar0o/Muse-Glimmer-1.5-30B-MLX-4bit
