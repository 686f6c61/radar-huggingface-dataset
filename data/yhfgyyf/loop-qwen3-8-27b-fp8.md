# yhfgyyf/loop-Qwen3.8-27B-FP8

## Resumen

`loop-Qwen3.8-27B-FP8` es un adaptador de razonamiento latente recurrente en profundidad (denominado LoopUS) desarrollado por el usuario `yhfgyyf` sobre el modelo base `Qwen/Qwen3.8-27B-FP8`. No es un modelo independiente: es un conjunto de pesos adicionales de aproximadamente 164 MB (42,98 M de parametros entrenables) que se acoplan a un backbone congelado de 64 capas en FP8 con arquitectura hibrida GatedDeltaNet + Full Attention, sin modificar los pesos originales.

El adaptador introduce un nucleo de razonamiento recurrente de 16 capas (capas 24 a 39) controlado por compuertas residuales selectivas dependientes de la entrada (`in_gate`, `out_gate`), embeddings de paso (`step_embed`) y un LoRA compartido de rango 16. La idea es permitir que el modelo ejecute varios pasos de computo sobre ese nucleo antes de emitir la respuesta, con una profundidad recomendada de K=3 y soporte dinamico para K=1, 2, 3 y 4 en inferencia.

Su relevancia radica en que demuestra una via de mejora del razonamiento en modelos de 27B sin reentrenar el backbone ni tocar los pesos FP8: solo 42,98 M de parametros adicionales producen incrementos medidos en benchmarks de matematicas olimpicas y codigo, y se sirve de forma nativa con kernels FP8 en SGLang con unos 390 tok/s a K=3 en una GPU de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoopUS sobre backbone hibrido GatedDeltaNet + Full Attention de 64 capas; nucleo recurrente de 16 capas (L24-L39) con compuertas selectivas y LoRA compartido |
| Parametros totales | 42,98 M de parametros entrenables en el adaptador (~164 MB); backbone base de 27B congelado |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 nativo en el backbone base; el adaptador se distribuye en `loopus_adapter.pt` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `loopus_adapter.pt` (checkpoint PyTorch con config y 213 tensores); el modelo base en FP8 |

## Arquitectura y entrenamiento

El adaptador se apoya en el backbone congelado de 64 capas de `Qwen3.8-27B-FP8`, que combina capas GatedDeltaNet (atencion lineal recurrente) con capas de atencion completa. Sobre las capas 24 a 39 se inserta un nucleo de razonamiento recurrente de 16 capas que se ejecuta varias veces segun la profundidad K elegida en inferencia. El flujo se modula mediante dos compuertas residuales selectivas dependientes de la entrada (`in_gate` y `out_gate`), un embedding de paso (`step_embed`) que informa al nucleo de en que iteracion se encuentra, y un LoRA compartido de rango 16 con alpha 32 aplicado a esas capas.

El entrenamiento se limita a esos 42,98 M de parametros: los pesos FP8 originales del backbone permanecen intactos, lo que reduce el coste de entrenamiento y evita degradar el modelo base. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la recurrencia en profundidad con estado latente: el modelo puede gastar mas computo por token iterando el nucleo, y el runtime de SGLang mantiene caches KV de RadixAttention independientes por pasada, estados recurrentes de GatedDeltaNet por pasada, Radix Prefix Caching y CUDA Graphs, con paridad bit a bit verificada frente a PyTorch.

## Capacidades

- Generacion de texto en ingles y chino con modo de razonamiento explicito (etiquetas think) activable o desactivable.
- Razonamiento matematico avanzado, incluidos problemas de nivel olimpiada (BeyondAIME) y preguntas de posgrado (SuperGPQA-Hard).
- Generacion y resolucion de codigo, evaluada en LiveCodeBench v6 (Medium y Hard) y BigCodeBench-Hard.
- Razonamiento latente recurrente en profundidad ajustable en inferencia (K=1, 2, 3, 4), lo que permite intercambiar latencia por precision.
- Servido compatible con la API de OpenAI a traves de SGLang, con soporte de chat completion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos de competicion: con K=3 y modo think activado, el modelo mejora un 33 % relativo en BeyondAIME frente al base (16,00 % vs 12,00 %), por lo que es adecuado para pipelines de evaluacion o generacion de soluciones razonadas en dominios STEM.
- Generacion de codigo en entornos con requisitos de precision: en LiveCodeBench v6 Hard sube de 12,50 % a 15,00 % y en BigCodeBench-Hard de 30,89 % a 32,52 %, lo que lo hace util como generador de codigo en tareas de dificultad alta donde el modelo base falla.
- Servicio de inferencia de alto rendimiento: el runtime SGLang con kernels FP8 nativos alcanza unos 390 tok/s a K=3 en una GPU de 96 GB, adecuado para despliegues con SLA de latencia estrictos y caching de prefijos.
- Razonamiento con presupuesto de computo variable: al soportar K=1, 2, 3 y 4 en inferencia, se puede usar K=1 para consultas simples y K=3 o K=4 para consultas dificiles dentro del mismo despliegue.
- Evaluacion comparativa de tecnicas de razonamiento latente: el adaptador y su runtime permiten reproducir experimentos de recurrencia en profundidad sobre un backbone Qwen3.8-27B congelado, util para investigacion en metodos de test-time compute.
- Despliegue multilingue en ingles y chino: al heredar los idiomas del backbone, sirve para asistentes y generacion de contenido en esos dos idiomas, aunque no se documenta calidad especifica por idioma.
- Ajuste fino ligero sobre modelos existentes: al ser un adaptador de 164 MB sobre un backbone FP8 congelado, se puede distribuir y aplicar sin duplicar el peso completo del modelo de 27B.

## Benchmarks y rendimiento

| Benchmark | Base `Qwen3.8-27B-FP8` | `loop-Qwen3.8-27B-FP8` (K=3) | Delta |
|---|---:|---:|---:|
| BeyondAIME (100, matematicas olimpiada, think=True, 4k) | 12,00 % | 16,00 % | +4,00 pp (+33 % rel) |
| LiveCodeBench v6 Hard (80, think=False) | 12,50 % | 15,00 % | +2,50 pp |
| BigCodeBench-Hard (Env-Valid 123) | 30,89 % | 32,52 % | +1,63 pp |
| LiveCodeBench v6 Medium (52, think=True, 4k) | 42,31 % | 42,31 % | +0,00 pp |
| HLE-Text-MC (513, 100 % OOD Direct) | 12,48 % (lp=-3,24) | K2 13,06 % (Δlp +0,66) | +0,58 pp |
| SuperGPQA-Hard (1.000, Held-Out Direct) | 23,10 % (lp=-2,27) | LoopCD_K2 24,20 % (Δlp +0,14) | +1,10 pp |

Las mejoras son consistentes en matematicas y codigo de dificultad alta, mientras que en LiveCodeBench v6 Medium no hay ganancia. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa unos 164 MB adicionales sobre el backbone de 27B en FP8. El autor reporta pruebas en 1x GPU de 96 GB.
- GPU recomendadas: GPU de 96 GB (por ejemplo H100 80 GB no alcanza los 96 GB citados; el dato apunta a una GPU de 96 GB como H20 o similar); no se documentan pruebas en A100, RTX 4090 ni otras consumer.
- Encaje en GPU consumer: no disponible; no se proporcionan mediciones en GPUs de 24 GB o menos.
- Opciones de despliegue: SGLang con el parche LoopUS del repositorio GitHub (kernels FP8 nativos, RadixAttention, Radix Prefix Caching, CUDA Graphs). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 390 tok/s a K=3 en 1x GPU de 96 GB, segun el autor, con paridad bit a bit frente a PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loop-Qwen3.8-27B-FP8` | 27B base + 42,98 M adaptador | No disponible | BeyondAIME 16,00 %, LCB v6 Hard 15,00 % | Apache-2.0 | Hugging Face, ModelScope, GitHub |
| `Qwen/Qwen3.8-27B-FP8` (base) | 27B | No disponible | BeyondAIME 12,00 %, LCB v6 Hard 12,50 % | Apache-2.0 (heredada) | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.8-27B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos disponibles es frente al modelo base, del que el adaptador mejora entre 0,58 y 4,00 puntos porcentuales segun benchmark. No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador depende de un parche especifico de SGLang del repositorio del autor; sin ese parche no se puede servir con los kernels y caches por pasada descritos.
- La licencia Apache-2.0 del adaptador no cubre necesariamente los terminos del modelo base `Qwen/Qwen3.8-27B-FP8`; conviene revisar la licencia del backbone antes de uso comercial.
- Solo se declaran ingles y chino como idiomas soportados; el rendimiento en otros idiomas no esta documentado.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El modelo es un adaptador de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Las mejoras en benchmarks son modestas en algunos casos (0,58 pp en HLE-Text-MC, 0,00 pp en LiveCodeBench v6 Medium) y se miden sobre conjuntos de evaluacion pequenos (80 a 1.000 muestras), por lo que la significancia estadistica no esta reportada.
- La longitud de contexto no se especifica; no se puede asumir la del backbone sin verificarla.
- El requisito de memoria del backbone FP8 de 27B implica GPUs de alta gama; no hay datos de cuantizacion alternativa (GGUF, AWQ, GPTQ) para el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/yhfgyyf/loop-Qwen3.8-27B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Codigo y runtime SGLang (GitHub): https://github.com/yhfgyyf/looped-Qwen3.8-Qwen4
- Espejo en ModelScope: https://modelscope.cn/models/yhfgyyf/loop-Qwen3.8-27B-FP8
