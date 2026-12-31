# uncloseai/unSmolLM2-360M

## Resumen

unSmolLM2-360M es una adaptación de tipo "looped transformer" (depth-recurrent) del modelo SmolLM2-360M de HuggingFaceTB, desarrollada por uncloseai. La propuesta técnica consiste en reutilizar dos bandas de dos capas cada una (L04–L05 y L17–L18) como bloques recurrentes que se reejecutan en pasadas adicionales (K), sin añadir ningún parámetro nuevo al modelo base. De este modo, el modelo mantiene compatibilidad directa ("drop-in") con la inferencia nativa estándar (K = 1) y ofrece, de forma opcional, un modo de cómputo adicional en tiempo de inferencia (test-time compute) con K = 2 y K = 3.

El modelo parte de la arquitectura densa de 32 capas de SmolLM2-360M, con 361.821.120 parámetros en pesos y aproximadamente 1,4 GB de tamaño de repositorio. Está orientado a inglés, se distribuye bajo licencia Apache 2.0 y su relevancia radica en explorar si el refinamiento recurrente con parámetros congelados puede mejorar ligeramente la precisión en tareas de elección múltiple sin incrementar el número de parámetros.

La ganancia reportada es modesta pero medible: en una evaluación de 1.000 preguntas held-out (ARC-Easy, ARC-Challenge, PIQA y HellaSwag), la configuración K = 2 alcanza un 53,00 % bruto y un 57,20 % normalizado por longitud, frente al 52,90 % / 56,70 % del modelo base. Con K = 3 y K = 4 el rendimiento decae, lo que sugiere que el beneficio del bucle recurrente es limitado y óptimo en una única pasada adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con adaptación looped / depth-recurrent (32 capas base; bandas recurrentes L04–L05 y L17–L18) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de la model card usa bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

unSmolLM2-360M es una adaptación de SmolLM2-360M (32 capas densas) mediante un esquema de recurrencia en profundidad ("looped transformer"). Se seleccionan dos bandas disjuntas de dos capas cada una —L04–L05 y L17–L18— que se reejecutan en pasadas adicionales con un factor de amortiguación α = 0,5 y una reentrada β = 0,25. Cada pasada extra añade un 12,5 % de profundidad efectiva: K = 2 equivale a 36 capas efectivas, K = 3 a 40 y K = 4 a 44. No se añaden parámetros nuevos; el modelo conserva exactamente el recuento de pesos del base.

La model card no detalla el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO ni datos de ajuste). La innovación principal es la operativa: el modelo funciona como drop-in a K = 1 con la API estándar de transformers, y ofrece un runtime adicional (`unloop_runtime.generate_looped`) para ejecutar las pasadas recurrentes con los hiperparámetros α y β. La familia uncloseai aplica la misma técnica a otros cinco modelos base (Qwen3-0.6B-Base, ANDREA-460M, Llama-3.2-1B y OLMoE-1B-7B-0924).

## Capacidades

- Generación de texto en inglés con la arquitectura SmolLM2-360M subyacente.
- Razonamiento de sentido común y respuesta a preguntas de elección múltiple (evaluado en ARC-Easy, ARC-Challenge, PIQA y HellaSwag).
- Inferencia en modo nativo K = 1 compatible con transformers (`AutoModelForCausalLM`).
- Inferencia looped opcional con K = 2 y K = 3 mediante `unloop_runtime.generate_looped`, con parámetros α y β configurables.
- Capacidad de cómputo adicional en tiempo de inferencia (test-time compute) sin aumentar el número de parámetros.
- Soporte de cuantización: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo de pensamiento (thinking mode), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de investigación sobre looped transformers: el modelo permite comparar directamente K = 1 frente a K = 2 y K = 3 con los mismos pesos, lo que lo hace útil para estudiar si el refinamiento recurrente mejora tareas de razonamiento de sentido común en modelos pequeños.
- Prototipado de pipelines de inferencia con test-time compute: desarrolladores que quieran experimentar con cómputo adicional en inferencia sin reentrenar pueden usar `generate_looped` con α = 0,5 y β = 0,25 y medir el impacto en latencia y precisión.
- Benchmarking de técnicas de profundidad efectiva: al reportar el modelo resultados en ARC-Easy, ARC-Challenge, PIQA y HellaSwag con K = 1 a K = 4, sirve como referencia para comparar otras adaptaciones recurrentes sobre modelos de ~360M.
- Clasificación y respuesta a preguntas de elección múltiple en inglés: el modelo está evaluado específicamente en tareas de multiple-choice, por lo que es adecuado para experimentos de QA con opciones cerradas en inglés.
- Integración como drop-in en código existente que use SmolLM2-360M: al ser compatible a K = 1 con la API estándar de transformers, puede sustituir al modelo base sin cambios de código y activar el modo looped de forma opcional.
- Experimentos educativos sobre arquitecturas recurrentes en profundidad: el modelo ilustra de forma concreta cómo reutilizar bandas de capas existentes para simular mayor profundidad efectiva sin añadir parámetros.
- Evaluación de modelos pequeños en entornos con recursos limitados: con 361M de parámetros y pesos en safetensors, es viable en GPU de consumo para experimentos de inferencia y comparación de configuraciones K.

## Benchmarks y rendimiento

Evaluación sobre 1.000 preguntas held-out (250 de ARC-Easy, ARC-Challenge, PIQA y HellaSwag; índices 600..849) y 4 extractos de prosa limpia de Wikipedia (bits-per-byte, BPB, menor es mejor):

| Modelo | Política | Profundidad efectiva | 4-Task Raw (n=1000) | 4-Task Norm (n=1000) | Wikipedia BPB |
|---|---|---:|---:|---:|---:|
| HuggingFaceTB/SmolLM2-360M (base) | K = 1 (nativo) | 32L | 52,90 % (529/1000) | 56,70 % (567/1000) | 0,4132 |
| unSmolLM2-360M | K1 (nativo) | 32L | 52,70 % (527/1000) | 56,50 % (565/1000) | 0,4133 |
| unSmolLM2-360M | K2 (looped) | 36L | 53,00 % (530/1000) | 57,20 % (572/1000) | 0,4179 |
| unSmolLM2-360M | K3 (looped) | 40L | 52,70 % (527/1000) | 55,70 % (557/1000) | 0,4255 |
| unSmolLM2-360M | K4 (looped) | 44L | 52,00 % (520/1000) | 54,20 % (542/1000) | 0,4369 |

Addendum con etiquetas `activity_label:` en HellaSwag y `Question:/Answer:` en PIQA (n = 1.000, índices 600..849, BOS nativo):

| Configuración | Raw (/1000) | Normalizado por longitud (/1000) | Clean Wiki BPB |
|---|---:|---:|---:|
| Base sin cambios (K = 1) | 533 | 583 | 0,4147 |
| Pesos publicados (K = 1) | 534 | 581 | 0,4139 |
| Pesos publicados (K = 2) | 536 | 589 | 0,4181 |
| Pesos publicados (K = 3) | 537 | 576 | 0,4227 |
| Pesos publicados (K = 4) | 526 | 563 | 0,4345 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 361.821.120 parámetros, en bfloat16 los pesos ocupan aproximadamente 0,72 GB, más overhead de activaciones y caché KV.
- GPU recomendadas: no especificadas en la model card. El ejemplo usa `dtype=torch.bfloat16` y `.to("cuda")`.
- Compatibilidad con GPU de consumo: por el tamaño de pesos (menos de 1 GB en bfloat16) es viable en GPU de consumo con al menos 2–4 GB de VRAM, aunque el dato no está confirmado en la información proporcionada.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), más el runtime propio `unloop_runtime.generate_looped` para inferencia looped. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento 4-Task Norm (n=1000) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| HuggingFaceTB/SmolLM2-360M | 361.821.120 | No disponible | 56,70 % (K = 1) | Apache 2.0 | Hugging Face |
| unSmolLM2-360M | 361.821.120 | No disponible | 57,20 % (K = 2) | Apache 2.0 | Hugging Face |
| unQwen3-0.6B-Base | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| unLlama-3.2-1B | No disponible | No disponible | No disponible | Llama 3.2 | Hugging Face |

La comparativa directa más relevante es con SmolLM2-360M, del que deriva: misma arquitectura base, mismos parámetros y misma licencia, con una mejora de +0,5 puntos porcentuales en la métrica normalizada a K = 2 y un ligero empeoramiento de BPB en Wikipedia (0,4179 frente a 0,4132). Los otros modelos de la familia uncloseai (unQwen3-0.6B-Base, unANDREA-460M, unLlama-3.2-1B, unOLMoE-1B-7B-0924) aplican la misma técnica sobre bases distintas, pero no se proporcionan sus resultados de benchmarks en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de SmolLM2-360M, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no evaluado en la información disponible; es un modelo de 361M parámetros orientado a tareas de elección múltiple, no a generación abierta de alta fiabilidad.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información proporcionada.
- Limitaciones de idioma: el modelo está etiquetado únicamente como inglés (`en`); no se garantiza un rendimiento adecuado en otros idiomas.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribución; la model card remite al archivo `NOTICE` para la atribución a SmolLM2-360M.
- Caveat de producción: la ganancia de rendimiento es muy pequeña (+0,5 puntos en normalizado a K = 2) y el BPB empeora con K = 2, 3 y 4; K = 3 y K = 4 degradan el rendimiento respecto a K = 2, por lo que el modo looped debe validarse por tarea antes de usarse en producción.
- Dependencia de runtime propio: el modo looped requiere `unloop_runtime.generate_looped`, incluido en el repositorio descargado mediante `snapshot_download`; no es una funcionalidad estándar de transformers.
- Madurez del modelo: 63 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.
- El modo K = 1 reproduce prácticamente el rendimiento del base (52,70 % frente a 52,90 % raw), por lo que no hay mejora en la configuración nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uncloseai/unSmolLM2-360M
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- unQwen3-0.6B-Base: https://huggingface.co/uncloseai/unQwen3-0.6B-Base
- unANDREA-460M: https://huggingface.co/uncloseai/unANDREA-460M
- unLlama-3.2-1B: https://huggingface.co/uncloseai/unLlama-3.2-1B
- unOLMoE-1B-7B-0924: https://huggingface.co/uncloseai/unOLMoE-1B-7B-0924
