# uncloseai/unANDREA-460M

## Resumen

unANDREA-460M es una adaptación de tipo depth-recurrent (transformer con bucle de profundidad) desarrollada por uncloseai sobre el modelo base russellbal/ANDREA-460M, un transformer denso de 20 capas y unos 456,8 millones de parámetros. La propuesta consiste en adaptar las capas L14–L17 (4 capas) para permitir un refinamiento recurrente amortiguado (α = 0,5 y reentrada β = 0,25) sin añadir ni un solo parámetro nuevo a la arquitectura original.

El modelo mantiene compatibilidad total con la inferencia nativa K = 1 (se puede usar como reemplazo directo del base) y añade la opción de ejecutar K = 2 o K = 3 pasadas por el bloque recurrente, lo que aumenta la profundidad efectiva de 20 a 24 o 28 capas. Es relevante porque demuestra una vía de incrementar el test-time compute y la profundidad efectiva en modelos pequeños (sub-1B) sin coste adicional de parámetros, algo útil para investigación en arquitecturas recurrentes y despliegues con presupuesto de memoria muy ajustado.

La evaluación publicada por el autor en 1000 preguntas held-out (ARC-Easy, ARC-Challenge, PIQA y HellaSwag) muestra una mejora sustancial frente al base: 36,50% normalizado frente a 32,30%, con una reducción del bits-per-byte en prosa limpia del 23,73%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas depth-recurrent (looped) en L14–L17 |
| Parametros totales | 456.798.720 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite carga en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

unANDREA-460M parte de russellbal/ANDREA-460M, un transformer denso de 20 capas físicas y 456,8 M de parámetros. La modificación de uncloseai adapta únicamente las capas L14–L17 para que puedan reejecutarse de forma recurrente con un esquema de refinamiento amortiguado: coeficiente de amortiguación α = 0,5 y coeficiente de reentrada β = 0,25. Con K = 1 el comportamiento es idéntico al del modelo base (profundidad efectiva de 20 capas); con K = 2 se alcanzan 24 capas efectivas y con K = 3, 28 capas efectivas.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La adaptación se presenta como una modificación de inferencia/arquitectura sin parámetros extra; el modelo base se distribuye también bajo Apache 2.0. La inferencia en modo bucle requiere el runtime auxiliar `unloop_runtime` (función `generate_looped`) con los parámetros `inner_start=14`, `inner_end=18`, `alpha=0.5` y `beta=0.25`.

## Capacidades

- Generación de texto en inglés con razonamiento básico y respuesta a preguntas de sentido común.
- Inferencia nativa K = 1 como reemplazo directo del modelo base ANDREA-460M.
- Inferencia en bucle K = 2 y K = 3 para aumentar la profundidad efectiva y el test-time compute sin parámetros adicionales.
- Evaluación en tareas de elección múltiple (ARC-Easy, ARC-Challenge, PIQA, HellaSwag).
- Modelado de lenguaje y medición de perplejidad/BPB en prosa limpia.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés según los metadatos.

## Casos de uso

- Investigación en arquitecturas recurrentes: permite comparar K = 1, K = 2 y K = 3 sobre el mismo checkpoint para estudiar el efecto del test-time compute en modelos de ~460 M de parámetros.
- Evaluación de sentido común a pequeña escala: adecuado para prototipar pipelines de evaluación sobre ARC y HellaSwag con un modelo que cabe en una sola GPU de consumo.
- Clasificación y respuesta a preguntas de opción múltiple: el modelo está evaluado específicamente en este formato (4 tareas, 1000 preguntas), por lo que sirve como baseline ligero en benchmarks educativos.
- Modelado de lenguaje y medición de calidad de texto: la métrica BPB en prosa limpia permite usar el modelo como evaluador de perplejidad en corpus en inglés.
- Despliegue en entornos con memoria muy limitada: al ser un modelo denso de ~0,46 B de parámetros, se puede servir en GPUs de gama baja o incluso en CPU con cuantización.
- Experimentos de destilación o fine-tuning sobre modelos pequeños: sirve como punto de partida para adaptaciones posteriores en dominios concretos en inglés.
- Validación de compatibilidad drop-in: útil para verificar que un pipeline construido sobre ANDREA-460M sigue funcionando con K = 1 tras sustituir los pesos.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre n = 1000 preguntas held-out (ARC-Easy, ARC-Challenge, PIQA, HellaSwag) y BPB en prosa limpia:

| Modelo | Politica | Profundidad efectiva | 4-Task Raw | 4-Task Norm | Clean-Prose BPB Δ |
|---|---|---:|---:|---:|---:|
| russellbal/ANDREA-460M (base) | K = 1 | 20L | 30,20% (302/1000) | 32,30% (323/1000) | +0,00% |
| russellbal/ANDREA-460M | K = 2 (zero-shot loop) | 24L | 29,60% (296/1000) | 31,80% (318/1000) | +1,26% |
| unANDREA-460M | K = 1 (nativo) | 20L | 34,60% (346/1000) | 36,50% (365/1000) | -23,73% |
| unANDREA-460M | K = 2 (bucle) | 24L | 34,30% (343/1000) | 36,20% (362/1000) | -22,94% |
| unANDREA-460M | K = 3 (bucle) | 28L | 34,30% (343/1000) | 35,70% (357/1000) | -22,08% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB en bfloat16 (tamaño del repo: 0,9 GB), suficiente para caber en cualquier GPU de consumo moderna.
- GPU recomendadas: RTX 3060/4060 o superiores para inferencia cómoda; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con más de ~1,5 GB de VRAM libre en bfloat16 (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (requiere `trust_remote_code` por el tag custom_code); para el modo bucle es necesario el runtime `unloop_runtime`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se espera que K = 2 y K = 3 multipliquen aproximadamente el coste de cómputo respecto a K = 1 al repetir el bloque L14–L17.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 4-Task Norm | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| unANDREA-460M | 456,8 M | No disponible | 36,50% | Apache 2.0 | Hugging Face |
| russellbal/ANDREA-460M (base) | 456,8 M | No disponible | 32,30% | Apache 2.0 | Hugging Face |
| unSmolLM2-360M (misma familia) | ~360 M | No disponible | No disponible | Apache 2.0 | Hugging Face |
| unQwen3-0.6B-Base (misma familia) | ~0,6 B | No disponible | No disponible | Apache 2.0 | Hugging Face |

Otros modelos comparables de la familia uncloseai: unLlama-3.2-1B (licencia Llama 3.2) y unOLMoE-1B-7B-0924 (MoE disperso, 64 expertos / 8 activos, Apache 2.0).

## Limitaciones y advertencias

- Modelo entrenado únicamente en inglés; no hay evidencia de capacidades multilingües.
- Tamaño reducido (~0,46 B de parámetros): esperable una tasa alta de alucinaciones y errores en tareas complejas de razonamiento o generación de código.
- Solo se han publicado benchmarks de opción múltiple (ARC, PIQA, HellaSwag) y BPB; no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad.
- El modo bucle (K ≥ 2) requiere el runtime `unloop_runtime` y parámetros concretos (`inner_start=14`, `inner_end=18`, `alpha=0.5`, `beta=0.25`); usar otros valores puede degradar el rendimiento.
- No hay datos publicados sobre sesgos, filtrado de seguridad ni evaluación de toxicidad.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar la atribución indicada en el archivo NOTICE respecto al modelo base.
- El autor no ha publicado detalles sobre el dataset de entrenamiento ni el proceso de adaptación, lo que limita la reproducibilidad.
- Descargas y likes en el momento de la ficha: 0, lo que indica un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/uncloseai/unANDREA-460M
- Modelo base: https://huggingface.co/russellbal/ANDREA-460M
- unQwen3-0.6B-Base: https://huggingface.co/uncloseai/unQwen3-0.6B-Base
- unSmolLM2-360M: https://huggingface.co/uncloseai/unSmolLM2-360M
- unLlama-3.2-1B: https://huggingface.co/uncloseai/unLlama-3.2-1B
- unOLMoE-1B-7B-0924: https://huggingface.co/uncloseai/unOLMoE-1B-7B-0924
