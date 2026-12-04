# yhfgyyf/loop-Qwen3.8-27B-FP8

## Resumen

loop-Qwen3.8-27B-FP8 es un adaptador de razonamiento latente recurrente (LoopUS) desarrollado por el usuario yhfgyyf sobre el modelo base Qwen/Qwen3.8-27B-FP8, un transformer de 64 capas con atencion hibrida GatedDeltaNet + Full Attention cuantizado en FP8. El adaptador no modifica los pesos del modelo base: anade un nucleo de razonamiento recurrente de 16 capas (capas 24 a 39) que se reutiliza varias veces en profundidad (K pasadas) para incrementar la capacidad de razonamiento sin aumentar el numero de parametros del backbone.

El adaptador es muy ligero (~164 MB, 42,98 millones de parametros entrenables) y consta de puertas residuales selectivas dependientes de la entrada (in_gate, out_gate), embeddings de paso (step_embed) y un LoRA compartido de rango 16 sobre las capas 24 a 39. Se sirve de forma nativa con SGLang en FP8, con caches KV independientes por pasada y RadixAttention.

Su relevancia radica en que demuestra una mejora medible en tareas de matematicas olimpicas y codigo dificil (hasta +4 puntos porcentuales en BeyondAIME y +2,5 pp en LiveCodeBench v6 Hard) con un coste de almacenamiento minimo y manteniendo intactos los pesos FP8 del modelo base. La profundidad K es dinamica en inferencia (K = 1, 2, 3, 4), lo que permite ajustar el equilibrio entre latencia y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (GatedDeltaNet + Full Attention) de 64 capas con adaptador de razonamiento recurrente LoopUS (nucleo de 16 capas, capas 24-39) |
| Parametros totales | 27B en el modelo base (no disponible el desglose exacto); adaptador de 42,98M parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos del modelo base); adaptador en punto flotante segun el checkpoint .pt |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador en PyTorch (.pt, 213 tensores); modelo base en FP8 |

## Arquitectura y entrenamiento

El adaptador LoopUS se inserta sobre un backbone congelado de 64 capas FP8 con atencion hibrida GatedDeltaNet + Full Attention. El nucleo de razonamiento recurrente ocupa las capas 24 a 39 (16 capas) y se ejecuta de forma iterativa en profundidad K veces; en cada pasada se aplican puertas residuales selectivas dependientes de la entrada (in_gate, out_gate), un embedding de paso (step_embed) que codifica la iteracion actual y un LoRA compartido de rango 16 y alpha 32 sobre dichas capas. Los pesos FP8 originales permanecen completamente intactos, de modo que el adaptador actua como un modulo adicional de computo latente.

El entrenamiento se centra exclusivamente en los 42,98 millones de parametros del adaptador (puertas, embedding de paso y LoRA), manteniendo el backbone congelado. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. La innovacion principal es el razonamiento latente recurrente en profundidad con profundidad dinamica en inferencia (K = 1, 2, 3, 4), servido mediante SGLang con kernels FP8 nativos, caches KV independientes por pasada, Radix Prefix Caching y CUDA Graphs.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos en modo thinking.
- Razonamiento matematico avanzado, incluyendo problemas de olimpiada (evaluado en BeyondAIME).
- Generacion de codigo, con mejoras en tareas dificiles (LiveCodeBench v6 Hard, BigCodeBench-Hard).
- Razonamiento latente recurrente con profundidad configurable en inferencia (K = 1, 2, 3, 4).
- Soporte de modo thinking mediante etiquetas think (flag --thinking en el demo de chat).
- Servicio compatible con la API de OpenAI a traves de SGLang.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: el adaptador mejora un 33% relativo en BeyondAIME con K=3, por lo que resulta adecuado para resolver problemas de olimpiada o derivaciones formales donde cada punto porcentual de acierto importa.
- Generacion de codigo en tareas dificiles: con +2,5 pp en LiveCodeBench v6 Hard y +1,63 pp en BigCodeBench-Hard, encaja en pipelines de asistencia a programacion que priorizan la correccion en problemas complejos sobre la latencia.
- Servicio de inferencia de alto rendimiento: al ejecutarse con SGLang en FP8 y alcanzar ~390 tok/s con K=3 en una GPU de 96 GB, es apto para despliegues con requisitos de throughput elevados.
- Investigacion en razonamiento latente: su diseno de profundidad recurrente dinamica permite experimentar con distintos valores de K para estudiar el equilibrio entre computo y calidad.
- Evaluacion comparativa de adaptadores: al no modificar los pesos base, facilita la comparacion controlada entre el modelo base (K=1) y el adaptado (K>1) en el mismo entorno de serving.
- Razonamiento en dominios cientificos y de conocimiento general: las mejoras en HLE-Text-MC y SuperGPQA-Hard lo hacen util para preguntas de opcion multiple de alta dificultad en ingles y chino.

## Benchmarks y rendimiento

| Benchmark | Base Qwen3.8-27B-FP8 | loop-Qwen3.8-27B-FP8 (K=3) | Delta |
|---|---:|---:|---:|
| BeyondAIME (100, matematicas olimpicas, think=True, 4k) | 12,00% | 16,00% | +4,00 pp (+33% rel) |
| LiveCodeBench v6 Hard (80, think=False) | 12,50% | 15,00% | +2,50 pp |
| BigCodeBench-Hard (Env-Valid 123) | 30,89% | 32,52% | +1,63 pp |
| LiveCodeBench v6 Medium (52, think=True, 4k) | 42,31% | 42,31% | +0,00 pp |
| HLE-Text-MC (513, 100% OOD Direct) | 12,48% (lp=-3,24) | K2 13,06% (Δlp +0,66) | +0,58 pp |
| SuperGPQA-Hard (1.000, Held-Out Direct) | 23,10% (lp=-2,27) | LoopCD_K2 24,20% (Δlp +0,14) | +1,10 pp |

## Requisitos de hardware

- VRAM estimada: el modelo base es de 27B en FP8, por lo que se requiere aproximadamente 27-30 GB solo para pesos; con caches KV y estados recurrentes por pasada, el autor reporta ejecucion en 1 GPU de 96 GB.
- GPU recomendadas: H100 96 GB o A100 80 GB para el despliegue de referencia; no se confirma compatibilidad con GPUs de menor memoria.
- GPU de consumo: no se documenta que quepa en GPUs consumer (RTX 4090 de 24 GB no seria suficiente para el modelo base en FP8 con overhead de serving).
- Opciones de despliegue: SGLang con el parche LoopUS del repositorio (kernels FP8 nativos, RadixAttention, CUDA Graphs); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: ~390 tok/s con K=3 en 1 GPU de 96 GB, con paridad bit a bit verificada frente a PyTorch. No se proporcionan datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loop-Qwen3.8-27B-FP8 (K=3) | 27B base + 42,98M adaptador | no disponible | BeyondAIME 16,00%; LiveCodeBench v6 Hard 15,00% | Apache-2.0 | Hugging Face, ModelScope, GitHub |
| Qwen3.8-27B-FP8 (base, K=1) | 27B | no disponible | BeyondAIME 12,00%; LiveCodeBench v6 Hard 12,50% | Apache-2.0 | Hugging Face |
| Otros adaptadores de razonamiento recurrente | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador solo cubre ingles y chino; no se documenta soporte de otros idiomas.
- La longitud de contexto no esta especificada en la informacion disponible.
- Requiere aplicar un parche especifico a SGLang y usar el repositorio del autor; no es un adaptador plug-and-play en otros runtimes.
- El rendimiento optimo se obtiene con K=3; valores mayores de K no estan evaluados en la model card y aumentan el coste computacional.
- El modelo base puede presentar sesgos y alucinaciones no mitigados por el adaptador; no se documentan evaluaciones de seguridad.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.8-27B-FP8 para uso comercial.
- La model card no detalla el dataset de entrenamiento ni el proceso de alineacion, lo que limita la evaluacion de riesgos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/yhfgyyf/loop-Qwen3.8-27B-FP8
- GitHub (codigo y runtime SGLang): https://github.com/yhfgyyf/looped-Qwen3.8-27B
- ModelScope: https://modelscope.cn/models/yhfgyyf/loop-Qwen3.8-27B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
