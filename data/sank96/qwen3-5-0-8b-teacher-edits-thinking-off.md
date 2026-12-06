# sank96/qwen3.5-0.8b-teacher-edits-thinking-off

## Resumen

Qwen3.5-0.8B teacher-edits (thinking off) es un conjunto de checkpoints de investigación publicados por el usuario sank96 en Hugging Face. No se trata de un modelo entrenado para uso general, sino de un artefacto experimental que documenta un estudio de destilación: un estudiante de 0,8 mil millones de parámetros (Qwen3.5-0.8B) entrenado a partir de las respuestas de un profesor Qwen3.5-9B sobre problemas del conjunto de datos MATH. El objetivo del estudio es medir si las ediciones del profesor sobre las respuestas mejoran la transferencia al estudiante, comparando SFT clásico, destilación on-policy (OPD) y un control.

El repositorio contiene siete carpetas de checkpoint seleccionadas (una por ejecución) más todos los checkpoints intermedios guardados durante cada ejecución, en formato bfloat16 y compatible con Transformers. El autor advierte explícitamente de que es material experimental y no apto para producción. La ventana de contexto no se documenta en la model card, y los pesos son únicamente de texto.

La relevancia es metodológica más que práctica: el paquete permite reproducir y auditar un experimento de destilación con múltiples semillas, incluido un brazo de escalado, y ofrece métricas internas de precisión sobre un conjunto de validación de 200 problemas MATH. Para desarrolladores que evalúan modelos pequeños de razonamiento matemático, sirve como referencia de hasta dónde llega un estudiante de 0,8B destilado de un profesor de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B) |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de 0,8B parámetros, y se afina mediante destilación desde un profesor Qwen3.5-9B. El estudio compara tres regímenes: SFT supervisado sobre respuestas del profesor (ejecuciones `sft-s0` y `sft-s1`), destilación on-policy (OPD) que parte de los checkpoints SFT y genera respuestas propias que luego se corrigen con el profesor (ejecuciones `opd-s0` y `opd-s1`), y un brazo de control entrenado durante más pasos sobre el SFT inicial (ejecuciones `ctl-s0` y `ctl-s1`). Además, la ejecución `scale` aplica SFT a mayor escala (304 pasos frente a 43). Todos los entrenamientos se hicieron con el modo thinking desactivado en cada respuesta de entrenamiento.

El conjunto de datos es MATH, y la evaluación interna usa 200 problemas retenidos del split de desarrollo del estudio, fuera de todos los pools de entrenamiento. La decodificación de evaluación emplea temperatura 0,6, top-p 0,95, top-k 20, penalización de presencia 1,5 y un máximo de 8.192 tokens nuevos. Cada carpeta publicada corresponde al checkpoint con mayor precisión `select` de su ejecución (se guardaron seis por ejecución), por lo que las cifras favorecen a los checkpoints elegidos. El autor señala que los checkpoints tardíos de las ejecuciones OPD rindieron peor (29-43 %), con respuestas más largas que agotaban el presupuesto de 8.192 tokens.

## Capacidades

- Generación de texto y razonamiento matemático sobre problemas tipo MATH, con el modo thinking desactivado.
- Resolución de problemas de matemáticas escolares y de competición en formato de respuesta directa.
- Destilación de razonamiento: el estudiante imita el estilo y los pasos del profesor Qwen3.5-9B.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo thinking está desactivado por diseño.
- Capacidades multilingües: no documentadas.
- Capacidades especiales: ninguna declarada; es un artefacto de investigación, no un asistente general.

## Casos de uso

- Reproducción de experimentos de destilación: cargar las carpetas `sft-s0`, `opd-s0` y `ctl-s0` con `subfolder` permite replicar la comparación SFT frente a OPD frente a control con la misma semilla y el mismo conjunto de evaluación.
- Auditoría metodológica: el paquete incluye todos los checkpoints intermedios en `all-checkpoints/<run>/step-NNNN`, lo que permite estudiar la evolución de la precisión `select` a lo largo del entrenamiento y detectar sobreajuste o degradación por longitud de respuesta.
- Estudio de semillas: las ejecuciones `s0` y `s1` permiten medir la varianza entre semillas (por ejemplo, 47,5 % frente a 43,0 % en SFT), un dato relevante para dimensionar experimentos futuros.
- Evaluación de estudiantes pequeños de matemáticas: sirve como línea base de 0,8B destilado para comparar con otros modelos pequeños en MATH-500 o GSM8K, siempre que se respete la advertencia de no producción.
- Investigación sobre longitud de respuesta: los checkpoints OPD tardíos muestran respuestas más largas que agotan el presupuesto de tokens; el paquete permite analizar ese fenómeno con datos reales.
- Docencia y formación: útil para ilustrar en un curso o blog cómo se estructura un estudio de destilación con brazos de control, múltiples semillas y un brazo de escalado, cargando cada checkpoint con Transformers.

## Benchmarks y rendimiento

Los únicos resultados publicados son la precisión `select` interna del estudio (200 problemas MATH retenidos, thinking off, temperatura 0,6, top-p 0,95, top-k 20, penalización de presencia 1,5, máximo 8.192 tokens nuevos). No son benchmarks estándar y el autor advierte que favorecen a los checkpoints elegidos.

| Ejecucion | Checkpoint | Precisión select |
|---|---|---|
| sft-s0 | step 36 de 43 | 47,5 % |
| opd-s0 | step 2 de 64 | 51,5 % |
| ctl-s0 | step 64 de 64 | 48,5 % |
| sft-s1 | step 43 de 43 | 43,0 % |
| opd-s1 | step 4 de 64 | 45,5 % |
| ctl-s1 | step 64 de 64 | 46,5 % |
| scale | step 203 de 304 | 46,5 % |

El autor indica que las puntuaciones en test retenido (MATH-500, GSM8K, MMLU-Pro) estaban en medición en el momento de la subida, por lo que no hay resultados publicados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB para contextos moderados.
- Cabe en cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090), así como en GPUs de datacenter (A100, H100) sin problema.
- Despliegue: Transformers es la vía documentada por el autor, cargando cada checkpoint con `subfolder`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles. El límite de 8.192 tokens nuevos en la evaluación sugiere que las respuestas pueden ser largas, lo que afecta al throughput efectivo.
- El tamaño del repo (63,2 GB) se debe a que contiene todos los checkpoints intermedios; para inferencia basta con descargar una carpeta concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión MATH (interna) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B teacher-edits (este) | 0,8B | no disponible | 43-51,5 % (`select`, 200 problemas) | Apache 2.0 | Hugging Face, experimental |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (profesor) | 9B | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de resultados comparables de otros modelos pequeños destilados en la información proporcionada; la comparación con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Material experimental: el autor indica explícitamente que no es apto para producción.
- Las cifras `select` proceden de un conjunto de 200 problemas internos del estudio, no de benchmarks estándar, y favorecen a los checkpoints elegidos.
- Los checkpoints OPD tardíos degradan (29-43 %) por respuestas más largas que agotan el presupuesto de 8.192 tokens; riesgo de respuestas truncadas en uso real.
- Modo thinking desactivado por diseño: no se debe esperar razonamiento extendido ni etiquetas think en las respuestas.
- Solo texto; sin visión, audio ni tool calling documentados.
- Idiomas soportados no documentados; el entrenamiento se centra en problemas MATH, probablemente en inglés.
- Riesgo de alucinación y de sobreajuste al formato de las respuestas del profesor; no hay evaluación de seguridad ni de sesgos.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial, pero la naturaleza experimental y la falta de evaluación estándar desaconsejan ese uso.
- El repositorio pesa 63,2 GB por incluir todos los checkpoints; conviene descargar solo la carpeta necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sank96/qwen3.5-0.8b-teacher-edits-thinking-off
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del estudio: rama `sft-opd-thinking-off`, archivo `results/teacher-edits/sft-opd-thinking-off-results-2026-12-06.md` (referenciado en la model card; URL no disponible)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
