# skundu42/inkling-2-mini-omni-writer

## Resumen

inkling-2-mini-omni-writer es un adaptador LoRA de preferencias (DPO) publicado por el usuario skundu42 sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo independiente: es un ajuste fino ligero que se carga junto al modelo base mediante la librería PEFT. Su objetivo es especializar al modelo en escritura de contenido largo y social (blogs técnicos, posts de LinkedIn, tuits e hilos de X) y en la reescritura de borradores generados por IA para eliminar lo que el autor denomina "slop": cadencias estructurales típicas de LLM, clichés, abuso de guiones largos y cierres en tres partes.

El adaptador se entrenó con DPO puro anclado al modelo base, sin fase de SFT previa, sobre un conjunto de 4.677 pares de preferencia que combina el dataset human-writing-posttrain con negativos duros sintetizados a partir del propio Inkling-2-Mini. La innovación principal no está en la arquitectura (el adaptador no cambia el transformer subyacente) sino en la metodología de datos: negativos on-policy construidos específicamente para penalizar patrones retóricos de IA, más un sobrepeso explícito de ejemplos de reescritura "De-Slop".

Es relevante para desarrolladores que quieran un generador de contenido editorial con un estilo menos reconocible como generado por IA, manteniendo supuestamente la capacidad de razonamiento y la fidelidad factual del modelo base. El repositorio ocupa 4,5 GB y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible (el adaptador LoRA usa r=32, lora_alpha=32, target_modules="all-linear"; el total depende del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha del adaptador; el entrenamiento usó max_length=3072 y la referencia al base indica 65536 |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion aplicable es la del modelo base) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 32 y alpha 32 aplicado a todas las capas lineales del modelo base Inkling-2-Mini. El entrenamiento se realizó con Tinker y tinker-cookbook mediante DPO puro anclado al modelo base (load_checkpoint_path=None, sin SFT), con beta=0.18, learning rate 1e-5 con decaimiento lineal, batch size 32, max_length 3072 y una época completa de 146 batches. El checkpoint publicado es v6_000100 (paso 100 de 146), seleccionado mediante una evaluación de 4 suites sobre 5 modelos.

El conjunto de entrenamiento contiene 4.677 pares: 3.240 pares base del dataset skundu42/human-writing-posttrain, 650 pares limpios adicionales de De-Slop (el 41,99% del total son reescrituras deslop_rewrite) y 787 negativos duros on-policy sintetizados con el propio Inkling-2-Mini: 150 de antítesis ("It's not X, it's Y"), 200 de bloques promesa/realidad, 198 de cierres en tres partes y 239 de reescrituras corporativas de IA. La evaluación compara el modelo base con los checkpoints v5_000035, v6_000050, v6_000100 y v6_final midiendo tics estructurales por post, clichés por 1.000 palabras, guiones largos por 100 palabras, emojis, hashtags, relleno y longitud.

## Capacidades

- Generación de texto largo en inglés: blogs técnicos en seis subtipos declarados, con retención de enlaces Markdown.
- Redacción de posts de LinkedIn con control de longitud y reducción de hashtags (de 2,75 por post en el base a 0 en el checkpoint publicado).
- Redacción de tuits y hilos para X con ajuste al límite de 280 caracteres (100% de cumplimiento en la suite de evaluación frente al 91,7% del base).
- Reescritura "De-Slop": transformación de borradores generados por IA para eliminar cadencias estructurales, clichés y relleno, preservando hechos y enlaces.
- Reducción de patrones retóricos concretos: antítesis "no es X, es Y", bloques promesa/realidad y cierres en tres partes.
- Conservación declarada de la capacidad de razonamiento y precisión técnica del modelo base.
- Soporte de tool calling, agentes o multimodalidad: no disponible en la información proporcionada (depende del modelo base, no documentado aquí).

## Casos de uso

- Redacción de blogs técnicos: el adaptador genera posts de aproximadamente 400-540 palabras con estructura menos formulaica que el base, útil para equipos de contenido que publican documentación divulgativa y quieren evitar el tono reconocible de LLM.
- Reescritura de borradores generados por IA antes de publicar: la suite deslop reporta fidelidad factual de 0,991 y retención de enlaces de 1,0 en el checkpoint v6_000100, lo que permite pasar un draft por el adaptador sin perder datos ni URLs.
- Gestión de cuentas corporativas en LinkedIn: el modelo reduce hashtags a cero y acorta los textos respecto al base (186 palabras de media frente a 197), manteniendo el formato de post profesional.
- Publicación en X/Twitter: con un 100% de cumplimiento del límite de 280 caracteres en la evaluación, sirve para generar tuits individuales listos para publicar sin recorte manual.
- Estandarización de voz de marca: al penalizar clichés y muletillas concretas, se puede usar como paso de post-procesado en un pipeline editorial para homogeneizar el estilo de varios redactores o herramientas.
- Generación de contenido asistida en CMS: integrable como adaptador PEFT sobre el modelo base en un servicio de text-generation, con prompts de formato chat tml_v0 y effort=0.0.

## Benchmarks y rendimiento

La model card publica una evaluación propia de 4 suites (blogs, LinkedIn, Twitter, De-Slop) sobre 16 o 12 muestras por suite, comparando el modelo base con cuatro checkpoints. No son benchmarks estándar (MMLU, HumanEval, GSM8K) sino métricas de estilo. Resultados del checkpoint publicado (v6_000100) frente al base:

| Suite | Métrica | Base | v6_000100 |
|---|---|---:|---:|
| blogs | Tics estructurales/post | 2,12 | 1,50 |
| blogs | Clichés/1k palabras | 0,93 | 0,56 |
| blogs | Guiones largos/100 palabras | 0,64 | 0,45 |
| linkedin | Tics estructurales/post | 0,38 | 0,19 |
| linkedin | Hashtags/post | 2,75 | 2,06 |
| twitter | Guiones largos/100 palabras | 2,93 | 1,65 |
| twitter | Hashtags/post | 0,25 | 0,00 |
| twitter | Cumplimiento <=280 caracteres | 91,7% | 100,0% |
| deslop | Fidelidad factual | 0,939 | 0,991 |
| deslop | Retención de enlaces | 1,0 | 1,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base Inkling-2-Mini, cuyas dimensiones no se detallan en la información proporcionada. El repositorio del adaptador ocupa 4,5 GB en disco.
- GPU recomendadas: no disponible sin conocer el tamaño del modelo base.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT/LoRA y se carga junto al modelo base; requiere un stack compatible con PEFT (por ejemplo, Transformers + PEFT, o vLLM con soporte de adaptadores LoRA). No se documenta soporte para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa es con su propio modelo base, que se incluye en la tabla de benchmarks anterior: el adaptador mejora los indicadores de estilo (tics estructurales, clichés, guiones largos, hashtags, cumplimiento de límite de caracteres y fidelidad factual en deslop) a costa de respuestas más cortas (442,9 palabras por blog frente a 538,4 del base).

| Modelo | Tipo | Idiomas | Licencia | Contexto |
|---|---|---|---|---|
| inkling-2-mini-omni-writer | Adaptador LoRA DPO | en | no disponible | no disponible (entrenado a 3072) |
| thinkingmachines/Inkling-2-Mini | Modelo base | no disponible | no disponible | no disponible (referencia a 65536 en el tag) |
| Alternativas de escritura especializada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Es un adaptador, no un modelo autónomo: requiere cargar thinkingmachines/Inkling-2-Mini y una librería compatible con PEFT.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; conviene verificar también la licencia del modelo base.
- La evaluación se basa en muestras pequeñas (12-16 generaciones por suite) y en métricas de estilo definidas por el propio autor, no en evaluaciones humanas ni benchmarks estandarizados.
- El adaptador puede degradar capacidades del base no medidas en la evaluación (razonamiento, matemáticas, código); la model card afirma que las conserva, pero no aporta métricas que lo demuestren.
- Riesgo de alucinación factual inherente al modelo base; la métrica de fidelidad de 0,991 solo mide conservación de hechos del borrador de entrada en la tarea de reescritura, no veracidad.
- El entrenamiento a max_length 3072 limita la longitud práctica de los textos generados; no se documenta comportamiento con contextos más largos.
- El checkpoint publicado (v6_000100) no es el que obtiene mejores resultados en todas las suites (v6_final gana en clichés, guiones largos y emojis en deslop), por lo que la elección implica compromisos de estilo.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skundu42/inkling-2-mini-omni-writer
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/skundu42/human-writing-posttrain
- Tinker (plataforma de entrenamiento): https://thinkingmachines.ai/tinker
- tinker-cookbook (repositorio): https://github.com/thinking-machines-lab/tinker-cookbook
