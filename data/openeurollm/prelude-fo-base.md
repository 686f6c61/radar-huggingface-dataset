# openeurollm/prelude-fo-base

## Resumen

Prelude 9B Faroese Base (`openeurollm/prelude-fo-base`) es un checkpoint de preentrenamiento continuado (CPT) sobre el modelo base `openeurollm/prelude-base`, de 9.093.567.488 parámetros y arquitectura Qwen3, desarrollado por el proyecto OpenEuroLLM. Su objetivo es adaptar un modelo multilingüe de propósito general al feroés (`fo`), una lengua germánica insular con recursos digitales limitados, manteniendo el inglés (`en`) como idioma de soporte. El modelo se distribuye bajo licencia Apache 2.0 y está pensado como base para posteriores fases de ajuste supervisado (SFT) y alineación conversacional.

El repositorio no contiene un único modelo, sino una suite de ablaciones de CPT organizadas por ramas Git. La rama `main` apunta siempre al mejor checkpoint base según la evaluación interna del equipo: `openeurollm-faroese-lr1e5-3ep`, entrenado durante 3 épocas sobre una mezcla del 30 % de corpus feroés y 70 % de datos FLAG (inglés), con un total de 4,93 mil millones de tokens vistos y un learning rate máximo de 1e-5 con decaimiento hasta 1e-6.

El interés del modelo reside en su carácter abierto y reproducible: cada ablación documenta corpus, mezcla, learning rate, épocas y tokens, y publica métricas de evaluación detalladas (8-task average, FLORES, BOUQuET, GSM-Symbolic, bits-per-byte sobre FLORES y HPLT4). Esto lo convierte en un recurso útil tanto para investigadores interesados en adaptación de lenguas de bajos recursos como para desarrolladores que necesiten una base feroesa-inglesa sobre la que construir sistemas conversacionales o de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags del repositorio) |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se recomienda bfloat16 en los ejemplos de uso) |
| Idiomas soportados | feroés (`fo`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 309,3 GB, incluye múltiples ramas de ablación) |

## Arquitectura y entrenamiento

El modelo parte de `openeurollm/prelude-base`, un transformer de 9,09B parámetros con arquitectura Qwen3, y se somete a preentrenamiento continuado para incorporar feroés. El entrenamiento se organiza como una suite de ablaciones (`base-cpt-suite-v3`) en la que se varían corpus, proporción de mezcla, learning rate y número de épocas. La configuración de referencia de la rama `main` combina un 30 % de corpus feroés (`V4ldeLund/OpenEuroLLM-faroese`) con un 70 % de datos FLAG en inglés, durante 3 épocas, con 4,93B tokens totales y un pico de learning rate de 1e-5 que decae a 1e-6.

Las ablaciones comparan dos fuentes de corpus feroés: `OpenEuroLLM-faroese` y HPLT v4.0 clean, además de MegaCrawl con filtrado HPLT. También se exploran mezclas alternativas (45/55), learning rates entre 1e-5 y 3e-4, y un experimento con padre "pre-context". Los resultados muestran que learning rates altos (1e-4 y 3e-4) degradan gravemente el rendimiento en tareas de razonamiento y matemáticas (el 8-task average cae hasta 46,50 con 3e-4), mientras que 1e-5 ofrece el mejor equilibrio. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto en feroés e inglés, con especial énfasis en la calidad del feroés tras el CPT.
- Capacidades de razonamiento y matemáticas heredadas del modelo base, medidas con GSM-Symbolic (`v2`) en variantes original y sintética.
- Traducción automática inglés→feroés, evaluada con FLORES (53,8 de media en la rama `main`).
- Generación y evaluación de texto feroés mediante BOUQuET (oraciones y párrafos).
- Modelado de lenguaje medido en bits-per-byte sobre FLORES (1,271) y HPLT4 (0,617), útil para evaluación intrínseca y perplejidad.
- Capacidad multilingüe limitada a `fo` y `en` según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- El modelo es una base de CPT, no un modelo conversacional afinado; para diálogo se remite a `openeurollm/prelude-fo-sft`.

## Casos de uso

- Traducción inglés→feroés en producción: la rama `main` alcanza 53,8 en FLORES EN→FO, por lo que puede integrarse en pipelines de traducción de documentación técnica o administrativa donde el feroés sea el idioma destino y se disponga de revisión humana.
- Generación de contenido en feroés: redacción asistida de artículos, descripciones de producto o textos divulgativos, aprovechando el CPT sobre corpus feroés y la cobertura del inglés como idioma puente.
- Investigación en adaptación de lenguas de bajos recursos: la suite de ablaciones permite reproducir experimentos variando corpus, mezcla y learning rate, y comparar métricas como FLORES BPB o HPLT4 BPB.
- Evaluación intrínseca de modelos feroeses: el modelo sirve como referencia para calcular bits-per-byte sobre FLORES y HPLT4 y comparar futuros checkpoints del ecosistema OpenEuroLLM.
- Base para SFT y ajuste conversacional: al ser un checkpoint base, es el punto de partida natural para el modelo `prelude-fo-sft`; los equipos pueden aplicar sus propios datos de instrucciones en feroés sin partir de cero.
- Sistemas de normalización y corrección de texto feroés: dado su modelado de lenguaje sobre `fo`, puede emplearse para puntuar y reordenar candidatos en correctores ortográficos o en sistemas de reconocimiento de voz.
- Prototipado de asistentes bilingües fo/en en entornos controlados: aunque no está afinado para diálogo, permite validar pipelines de inferencia con vLLM o Transformers antes de pasar a la versión SFT.

## Benchmarks y rendimiento

Resultados publicados en la model card para la rama `main` (`openeurollm-faroese-lr1e5-3ep`) y comparación con ablaciones representativas:

| Metrica | main (lr1e5, 3ep) | hplt4-lr1e5-3ep | hplt4-lr3e5-3ep | hplt4-lr1e4-3ep |
|---|---:|---:|---:|---:|
| 8-task Avg ↑ | 72,88 | 72,32 | 71,99 | 62,87 |
| MultiBLiMP (%) | 100,0 | no disponible | no disponible | no disponible |
| FLORES EN→FO ↑ | 53,8 | 53,4 | 54,0 | 52,6 |
| BOUQuET sent ↑ | 49,6 | no disponible | no disponible | no disponible |
| BOUQuET para ↑ | 52,3 | 51,2 | 51,8 | 48,8 |
| GSM-Symbolic v2 orig / synth ↑ | 81,0 / 78,0 | 80,0 / 75,3 | 75,0 / 72,6 | 63,0 / 58,9 |
| FLORES BPB ↓ | 1,271 | 1,293 | 1,290 | 1,297 |
| HPLT4 BPB ↓ | 0,617 | 0,655 | 0,619 | 0,609 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU o HumanEval para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18,2 GB solo para pesos (9,09B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más para contexto corto.
- Cuantización a 8 bits: en torno a 9-10 GB de pesos; a 4 bits: en torno a 5-6 GB, aunque la model card no publica recetas de cuantización oficiales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para producción en bfloat16; RTX 4090 (24 GB) puede alojar el modelo en bfloat16 con contexto limitado, y GPUs de 16 GB o menos requerirían cuantización.
- Despliegue: los ejemplos oficiales usan Transformers (`AutoModelForCausalLM` con `torch_dtype="bfloat16"` y `device_map="auto"`) y vLLM (`vllm serve ... --dtype bfloat16`). No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota sobre el repositorio: el tamaño total es de 309,3 GB porque incluye todas las ramas de ablación; conviene descargar solo la revisión necesaria para evitar consumir espacio en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `openeurollm/prelude-fo-base` | 9,09B | no disponible | fo, en | Apache 2.0 | CPT feroés sobre Qwen3; suite de ablaciones pública |
| `openeurollm/prelude-base` | 9,09B (según modelo base) | no disponible | no disponible | no disponible | Modelo base previo al CPT feroés |
| `openeurollm/prelude-fo-sft` | no disponible | no disponible | fo, en | no disponible | Versión post-entrenada (SFT/chat) del mismo linaje |

No se dispone en la información proporcionada de comparaciones con modelos de otros proyectos (por ejemplo, variantes de Qwen3 o Llama adaptadas al feroés), por lo que la comparativa se limita al linaje OpenEuroLLM.

## Limitaciones y advertencias

- Es un checkpoint base de CPT, no un modelo conversacional: no está afinado para seguir instrucciones ni para diálogo; para esos usos debe emplearse `openeurollm/prelude-fo-sft`.
- Cobertura lingüística restringida a feroés e inglés; el rendimiento en otras lenguas no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en feroés por el menor volumen de datos de entrenamiento en comparación con el inglés.
- Los sesgos del corpus feroés y de los datos FLAG en inglés se trasladan al modelo; no se documenta un proceso de mitigación de sesgos.
- La longitud de contexto no se especifica en la información disponible, lo que impide garantizar ventanas largas en producción.
- El learning rate es crítico: las ablaciones con 1e-4 y 3e-4 degradan el 8-task average hasta 46,50, por lo que cualquier reentrenamiento debe mantenerse en el rango 1e-5.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `prelude-base` y los corpus de origen deben verificarse por separado antes de un despliegue comercial.
- El repositorio de 309,3 GB incluye todas las ramas; descargar la rama `main` por defecto puede no ser suficiente si se necesita una ablación concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-fo-base
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Versión SFT/chat: https://huggingface.co/openeurollm/prelude-fo-sft
- Repositorio de experimentos y evaluación: https://github.com/OpenEuroLLM/faroese-collection
- Resultados completos: https://github.com/OpenEuroLLM/faroese-collection/blob/main/docs/results.md
- Recetas de CPT: https://github.com/OpenEuroLLM/faroese-collection/blob/main/docs/cpt-experiments.md
- Corpus feroés: https://huggingface.co/datasets/V4ldeLund/OpenEuroLLM-faroese
