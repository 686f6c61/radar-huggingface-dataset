# PGRG/Qwen3-8B-KK-Alpha0.7-step100

## Resumen

Qwen3-8B-KK-Alpha0.7-step100 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-8B publicado por el usuario PGRG en Hugging Face. Se trata de una variante experimental orientada a la tarea de "Knights and Knaves" (caballeros y escuderos), un tipo de rompecabezas lógico en el que el modelo debe razonar sobre personajes que siempre dicen la verdad o siempre mienten. El entrenamiento consistió en 100 pasos con una tasa de aprendizaje de 1e-6 y semilla 42.

La particularidad técnica del checkpoint es que mezcla las direcciones de Adam del prompt y de la respuesta con un peso de prompt de 0,7, lo que indica una intervención sobre el proceso de optimización más que un ajuste convencional por descenso de gradiente. El modelo tiene 8.190.735.360 parámetros, una ventana de contexto de 32.768 tokens (heredada de Qwen3-8B) y se distribuye en formato safetensors con 16,4 GB de tamaño de repositorio.

Es relevante ahora como ejemplo de experimentación abierta sobre modelos de razonamiento con licencia Apache 2.0, aunque su carácter experimental y su nula tracción (0 descargas y 0 likes en el momento de la consulta) lo sitúan como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B; detalles de atención y capas no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha del ajuste (Qwen3-8B base: 32.768 tokens) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en BF16) |
| Idiomas soportados | No disponibles (heredados de Qwen3-8B, no documentados en este ajuste) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 para inferencia) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8,19 mil millones de parámetros. El ajuste se realizó sobre un conjunto de datos de "Knights and Knaves", tarea clásica de razonamiento deductivo en la que hay que inferir qué personajes son caballeros (siempre dicen la verdad) y cuáles escuderos (siempre mienten) a partir de declaraciones. El entrenamiento duró 100 pasos con una tasa de aprendizaje de 1e-6 y semilla 42.

La innovación declarada por el autor es metodológica: las direcciones de Adam de la parte de prompt y la de respuesta se mezclan con un peso de prompt de 0,7. Es decir, en lugar de aplicar directamente el paso del optimizador Adam, se combina la dirección de actualización asociada al prompt con la asociada a la respuesta, lo que sugiere una técnica de control del olvido catastrófico o de preservación del comportamiento original del modelo base. No se documenta en el README el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; por el tipo de tarea, no se espera una fase de preferencia explícita.

## Capacidades

- Generación de texto conversacional, con soporte multi-turno según la etiqueta `conversational` del Hub.
- Razonamiento lógico y deductivo restringido al dominio del entrenamiento: resolución de acertijos de caballeros y escuderos.
- Modo de pensamiento ("thinking") heredado de Qwen3, activado mediante etiquetas think; no está confirmado que el ajuste mantenga esta capacidad intacta.
- Capacidad multilingüe limitada a lo que conserve del Qwen3-8B base; no se documenta en este checkpoint.
- No se declara soporte de tool calling, function calling, agentes, visión ni audio en la información disponible del ajuste.

## Casos de uso

- Evaluación de técnicas de edición de modelos: el checkpoint sirve como objeto de estudio para comparar el efecto de mezclar direcciones de Adam (peso de prompt 0,7) frente a un fine-tuning estándar sobre un mismo dataset.
- Reproducción de experimentos de razonamiento lógico: la documentación incluye semilla, tasa de aprendizaje y número de pasos, lo que permite replicar el ajuste sobre Qwen3-8B y verificar la reproducibilidad de la intervención.
- Investigación en inhibición de olvido catastrófico: al conservar parcialmente la dirección del prompt en la actualización, el modelo es candidato para analizar cuánto comportamiento del base se preserva tras un ajuste corto en un dominio estrecho.
- Generación de ejercicios de lógica: el ajuste puede utilizarse como generador o resolvedor de puzzles de caballeros y escuderos en entornos educativos o de evaluación de razonamiento.
- Base para ablaciones sobre el hiperparámetro alpha: la nomenclatura "Alpha0.7" indica que existe una familia de checkpoints variando el peso de prompt; los disponibles permiten estudiar el punto de equilibrio entre especialización y retención.
- Validación de integridad de pesos: el repositorio incluye `checksums.json` con digests SHA256, útil en pipelines de verificación de artefactos en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16-17 GB solo para pesos (8,19 mil millones de parámetros a 2 bytes), más memoria para KV cache y activaciones; alrededor de 18-20 GB en la práctica para secuencias moderadas.
- VRAM estimada con cuantización: no documentada por el autor, pero aplicando cuantización estándar de 8 bits rondaría 9-10 GB y en 4 bits unos 5-6 GB (estimación orientativa, no verificada en el repositorio).
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S o RTX 6000 Ada para BF16 sin comprimir; una RTX 4090 (24 GB) permite cargar los pesos en BF16 pero con poco margen para KV cache en contextos largos.
- Consumer GPU: factible en GPUs de 24 GB (RTX 4090, RTX 3090) en BF16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits con herramientas como llama.cpp o bitsandbytes.
- Opciones de despliegue: `transformers` con safetensors (documentado en el README), vLLM o TGI para servir en producción, `llama.cpp`/Ollama requieren conversión previa a GGUF, no realizada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-KK-Alpha0.7-step100 | 8,19 B | No documentado en el ajuste (32.768 en base) | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint experimental del 24-12-2026 |
| Qwen/Qwen3-8B | 8,19 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente descargado | Modelo base oficial, benchmarks publicados |
| Qwen/Qwen3-8B (variantes oficiales, p. ej. instruct) | 8,19 B | 32.768 tokens | Apache 2.0 | Hugging Face | Referencia práctica para despliegue |
| Modelos 7-9 B de razonamiento (p. ej. DeepSeek-R1-Distill-Qwen-7B) | ~7,6 B | 32.768 tokens | MIT / Apache 2.0 | Hugging Face | Alternativa popular en razonamiento; no directamente comparable en tarea |

La comparación se limita al modelo base porque no hay métricas publicadas del ajuste que permitan contrastar rendimiento. Cualquier comparación numérica sería especulativa.

## Limitaciones y advertencias

- Es un fine-tuning experimental de 100 pasos sobre un dataset muy estrecho (caballeros y escuderos); el riesgo de degradación en tareas generales de conversación o código es alto y no se documenta ninguna evaluación fuera del dominio.
- La mayoría de los ajustes cortos con tasas de aprendizaje bajas pueden no cambiar sustancialmente el comportamiento del base; el efecto real de la mezcla de direcciones de Adam no viene cuantificado por el autor.
- Riesgo de alucinación: alto en consultas fuera del dominio, como en cualquier modelo de 8 B sin validación adicional.
- Idiomas y cobertura lingüística no documentados específicamente; la ficha del repositorio indica "no disponibles".
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación comunitaria.
- Licencia Apache 2.0: permite uso comercial siempre que se respeten las condiciones (aviso de copyright, licencia y cambios). No obstante, la calidad del checkpoint no está garantizada.
- No se han publicado checks de sesgo, seguridad ni pruebas de producción; no se recomienda su uso directo en aplicaciones de cara al usuario sin evaluación previa.
- El README advierte de que los pesos son para inferencia; intentar continuar el entrenamiento sin reconstruir el estado del optimizador puede producir resultados no reproducibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-KK-Alpha0.7-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
