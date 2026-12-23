# vanshnawander/Dream-v0-Instruct-7B-SparseGPT-20

## Resumen

Dream-v0-Instruct-7B-SparseGPT-20 es una versión podada estructuralmente del modelo Dream-v0-Instruct-7B de Dream-org, un modelo de difusión para generación de texto de tipo masked diffusion (no autorregresivo) de aproximadamente 7.615 millones de parámetros. La poda se ha realizado con SparseGPT aplicando un patrón de sparsity 2:10 con un objetivo estructurado del 20 %, calibrado sobre WikiText-2 (128 secuencias de 2048 tokens, semilla 42).

El checkpoint ha sido publicado por el usuario vanshnawander y pertenece a una colección que incluye también versiones podadas de checkpoints de LLaDA y Dream Base con la misma configuración de poda. Su interés radica en evaluar hasta qué punto un modelo de difusión de texto tolera sparsity estructurada 2:10 sin degradación severa, dado que la generación por denoising iterativo tiene una dinámica de errores distinta a la de los transformers autorregresivos.

El modelo se carga mediante `transformers.AutoModel.from_pretrained` con `trust_remote_code=True`, requiere código personalizado y está orientado a investigación y experimentación con modelos de difusión podados más que a despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto (masked diffusion / denoising no autorregresivo), código personalizado |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en BF16 según la evaluación publicada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (con código personalizado) |
| Poda | Estructurada, patrón 2:10, objetivo 20 % (SparseGPT, calibración WikiText-2, 128 × 2048 tokens, semilla 42) |
| Modelo base | Dream-org/Dream-v0-Instruct-7B (revisión 05334cb9faaf763692dcf9d8737c642be2b2a6ae) |

## Arquitectura y entrenamiento

El checkpoint deriva de Dream-v0-Instruct-7B, un modelo de difusión para generación de texto que produce secuencias mediante un proceso de denoising iterativo sobre tokens enmascarados, en lugar de decodificación autorregresiva token a token. La poda se ha aplicado con SparseGPT, un método de poda post-entrenamiento basado en reconstrucción de capas, con un patrón estructurado 2:10 (dos pesos no nulos de cada diez) y un objetivo del 20 %. La calibración se realizó con 128 secuencias de 2048 tokens de WikiText-2 y semilla 42, la misma configuración empleada para el resto de checkpoints podados de la colección (LLaDA y Dream Base).

Los pesos y el tokenizador se guardaron y verificaron mediante una pasada forward tras la recarga. No se dispone de información sobre los datos de entrenamiento originales del modelo base ni sobre si se aplicó RLHF o DPO; la model card del checkpoint podado no los detalla.

## Capacidades

- Generación de texto mediante denoising iterativo (difusión de tokens enmascarados), con número de pasos de denoising configurable.
- Evaluación en tareas de razonamiento y conocimiento general: ARC-Challenge, ARC-Easy, BoolQ, OpenBookQA, PIQA y WinoGrande.
- Generación de código evaluada en HumanEval (pass@1 de 0,2134 con 512 tokens generados y 512 pasos de denoising).
- Razonamiento matemático evaluado en tinyGSM8k con 5-shot integrado (exact match de 0,4113).
- Capacidad de instrucciones heredada del modelo base Instruct (no verificada de forma específica en la model card del checkpoint podado).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en poda de modelos de difusión: el checkpoint permite estudiar cómo afecta la sparsity estructurada 2:10 a la calidad del denoising iterativo comparando con el modelo base sin podar y con los checkpoints podados de LLaDA y Dream Base de la misma colección.
- Evaluación de robustez de modelos no autorregresivos: útil para analizar si la acumulación de errores en pasos de denoising amplifica el impacto de la poda frente a modelos autorregresivos.
- Reproducción de experimentos de SparseGPT: la configuración de calibración está documentada (WikiText-2, 128 × 2048 tokens, semilla 42), lo que facilita replicar los resultados y comparar con otros métodos de poda.
- Benchmarking de perplexidad en dominios específicos: el modelo publica perplexidad en C4 (21,30) y WikiText-2 (15,42), lo que permite usarlo como referencia en estudios de compresión de modelos.
- Experimentos de generación de código en entornos de investigación: con HumanEval pass@1 de 0,2134, puede servir como línea base para medir el coste de la poda en tareas de código, aunque no es adecuado para producción.
- Estudio de compromiso calidad/memoria: al reducir pesos no nulos con patrón 2:10, el checkpoint es útil para explorar técnicas de despliegue disperso en hardware que soporte sparsity estructurada.

## Benchmarks y rendimiento

Evaluación publicada en la model card del checkpoint podado (BF16, semilla 42, MC=128, batch size 32, zero-shot salvo GSM8K/tinyGSM8k con 5-shot integrado; HumanEval y tinyGSM8k con 512 tokens generados y 512 pasos de denoising):

| Benchmark | Métrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 21,304015 |
| ppl:wikitext2 | perplexity | 15,416613 |
| arc_challenge | acc | 0,566553 |
| arc_challenge | acc_norm | 0,624573 |
| arc_easy | acc | 0,829125 |
| arc_easy | acc_norm | 0,832492 |
| boolq | acc | 0,877064 |
| humaneval | pass@1 (create_test) | 0,213415 |
| openbookqa | acc | 0,304000 |
| openbookqa | acc_norm | 0,438000 |
| piqa | acc | 0,751360 |
| piqa | acc_norm | 0,768226 |
| tinyGSM8k | exact_match (strict-match) | 0,411349 |
| tinyGSM8k | exact_match (flexible-extract) | 0,411349 |
| winogrande | acc | 0,674033 |

No se publican en la información disponible los resultados del modelo base sin podar para comparar directamente el impacto de la poda. Los benchmarks ausentes están pendientes, no son cero.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos (7,615 mil millones de parámetros × 2 bytes), más overhead de activaciones y del proceso de denoising iterativo.
- El tamaño del repositorio es de 15,3 GB, coherente con pesos en BF16.
- GPU recomendadas: no disponible de forma explícita; por tamaño, encaja en GPUs con 24 GB o más (RTX 4090, A6000, A100 40/80 GB, H100).
- No cabe en GPUs consumer de 8-16 GB en BF16 sin cuantización; no se han publicado versiones cuantizadas de este checkpoint.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y el código personalizado del modelo de difusión limita la compatibilidad con motores de inferencia estándar.
- Latencia y throughput: no disponibles. El coste computacional es mayor que en un modelo autorregresivo equivalente porque requiere múltiples pasos de denoising (la evaluación usó 512 pasos para HumanEval y tinyGSM8k).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Dream-v0-Instruct-7B-SparseGPT-20 | 7,62 B | No disponible | No disponible | Poda 2:10, 20 % objetivo, SparseGPT |
| Dream-org/Dream-v0-Instruct-7B (base) | ~7,6 B | No disponible | No disponible | Modelo original sin podar |
| LLaDA (checkpoint podado en la misma colección) | No disponible | No disponible | No disponible | Misma configuración de poda SparseGPT 2:10 |
| Dream Base (checkpoint podado en la misma colección) | No disponible | No disponible | No disponible | Misma configuración de poda SparseGPT 2:10 |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada en la model card ni en los metadatos del Hub: no se puede asumir uso comercial sin verificar la licencia del modelo base Dream-org/Dream-v0-Instruct-7B.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código antes de ejecutarlo y puede romper la compatibilidad con versiones futuras de `transformers`.
- La poda con patrón 2:10 introduce dispersión estructural; no se han publicado métricas del modelo base para cuantificar la degradación exacta frente al original.
- El proceso de denoising iterativo requiere muchos pasos (512 en las evaluaciones de HumanEval y tinyGSM8k), lo que implica latencia elevada frente a modelos autorregresivos de tamaño similar.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica del checkpoint; el modelo base es de tipo instruct, pero no se documenta su comportamiento en conversación.
- El checkpoint tiene muy pocas descargas y likes (51 y 1 en el momento de la consulta), por lo que no hay validación comunitaria extensa.
- Los benchmarks ausentes en la model card están pendientes de evaluación, no son ceros; no debe interpretarse su ausencia como rendimiento nulo.
- No se ofrecen pesos cuantizados (GGUF, AWQ, GPTQ) ni recetas de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SparseGPT-20
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Repositorio de evaluación y estadísticas de poda: archivos `pruning_statistics.json` y directorio `eval/` dentro del repositorio del modelo en Hugging Face
- Paper de SparseGPT: no disponible en la información proporcionada
- Paper de Dream: no disponible en la información proporcionada
