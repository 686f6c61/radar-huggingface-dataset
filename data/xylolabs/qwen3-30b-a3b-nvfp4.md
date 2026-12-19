# Xylolabs/Qwen3-30B-A3B-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits de NVIDIA) del modelo Qwen/Qwen3-30B-A3B, un transformer MoE de Qwen con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La cuantizacion la ha realizado Xylolabs mediante OBS/GPTQ sobre las 48 capas MoE del decoder (192 lineales de atencion y 18.432 lineales de expertos), manteniendo en BF16 los 48 routers (`mlp.gate`), los embeddings, las normalizaciones y el `lm_head`.

El resultado ocupa 18,094 GB en 4 shards de safetensors, lo que permite servir un modelo MoE de 30B en GPUs con soporte nativo de NVFP4 (arquitecturas Blackwell y H200 con kernels adecuados) con una huella de memoria sensiblemente menor que el BF16 original. Segun la model card, la divergencia KL media frente a BF16 es de 0,024896 (WikiText-2: 0,026927; chat: 0,024612; held-out: 0,023149), con un 94,31 % de acuerdo top-1 y una tasa de acierto de 32/33 + 7/7 en la comprobacion de respuestas.

Es relevante ahora porque demuestra que la cuantizacion NVFP4 con GPTQ sobre modelos MoE de Qwen3 mantiene una fidelidad alta respecto a BF16 mientras reduce el peso en disco a 18 GB, lo que acerca la inferencia de un MoE de 30B a entornos de una sola GPU de gama alta con memoria HBM amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3 MoE, `qwen3_moe`) |
| Parametros totales | 30B (modelo base Qwen3-30B-A3B; recuento no verificado) |
| Parametros activos | ~3B (modelo base Qwen3-30B-A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (modelopt); routers, embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,094 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B es un transformer de mezcla de expertos (MoE) con 48 capas de decoder, cada una con su router (`mlp.gate`) y un conjunto de expertos. En esta version cuantizada, Xylolabs aplica cuantizacion NVFP4 con OBS/GPTQ a todos los lineales de atencion y de expertos (192 + 18.432 lineales), dejando en BF16 los componentes sensibles a la precision: routers, embeddings, normalizaciones y `lm_head`. El esquema es W4A16 NVFP4, es decir, pesos en 4 bits NVFP4 con activaciones en 16 bits.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO). La cuantizacion se ha validado en NVIDIA H200 con PyTorch y `transformers` en modo W4A16, comparando frente a BF16 en WikiText-2, chat y texto held-out.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-30B-A3B (no se detallan capacidades especificas en la informacion proporcionada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia eficiente por arquitectura MoE: solo ~3B parametros activos por token, lo que reduce el coste computacional por token frente a un denso de 30B.

## Casos de uso

- Servicio de chat conversacional en produccion: el modelo acepta el pipeline `text-generation` con tag `conversational` y, al ser MoE con ~3B parametros activos, ofrece un coste por token bajo; la cuantizacion NVFP4 reduce el peso a 18 GB, lo que permite desplegarlo en una sola GPU de gama alta con HBM amplia.
- Despliegue en GPUs Blackwell con kernels NVFP4: al estar cuantizado en NVFP4 con `modelopt`, se aprovecha el soporte nativo de 4 bits de las arquitecturas Blackwell para acelerar la inferencia respecto a BF16.
- Evaluacion de fidelidad de cuantizacion: los datos de la model card (KL media 0,024896, top-1 94,31 %) permiten usar este checkpoint como referencia para comparar esquemas de cuantizacion (por ejemplo, frente a `Q4_K_M`, que segun la card tiene 0,83x mean KL).
- Generacion de codigo y asistencia tecnica: hereda las capacidades de Qwen3-30B-A3B para tareas de programacion; la reduccion de peso facilita integrarlo en pipelines de CI/CD o entornos de desarrollo con recursos limitados.
- Razonamiento multi-paso y agentes: el modelo base Qwen3-30B-A3B esta orientado a tareas de razonamiento; la version cuantizada mantiene la arquitectura MoE completa, aunque no hay datos especificos de tool calling en la informacion disponible.
- Experimentacion e investigacion en cuantizacion: el repo incluye `BENCHMARKS.md`, `accuracy-by-size.csv` y `MANIFEST`, utiles para reproducir y auditar el proceso de cuantizacion OBS/GPTQ sobre MoE.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en NVIDIA H200, PyTorch + `transformers`, W4A16, frente a BF16):

| Metrica | Xylolabs NVFP4 |
|---|---|
| Tamano | 18,094 GB |
| WikiText-2 KL | 0,026927 |
| Chat KL | 0,024612 |
| Held-out KL | 0,023149 |
| Mean KL | 0,024896 |
| Mean top-1 | 94,31 % |
| Answer check | 32/33 + 7/7 |

La model card menciona ademas una linea base `Q4_K_M` con 0,83x mean KL y detalles de W4A4 en `BENCHMARKS.md`, pero no se proporcionan los valores numericos completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 18,094 GB en pesos; con overhead de activaciones y KV cache, se requiere una GPU con al menos ~20-24 GB de VRAM para el modelo completo en W4A16.
- GPU recomendadas: NVIDIA H200 (donde se validaron los benchmarks) y GPUs Blackwell con soporte nativo de NVFP4; el formato NVFP4 requiere kernels compatibles.
- Cabe en consumer GPU: no disponible de forma concluyente; el peso de 18 GB supera la VRAM de la mayoria de consumer GPUs de 16 GB, aunque podria caber en GPUs de 24 GB si el runtime soporta NVFP4.
- Opciones de despliegue: PyTorch + `transformers` (validado en la card); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-NVFP4 | 30B totales / ~3B activos | no disponible | Mean KL 0,024896 vs BF16; top-1 94,31 % | Apache 2.0 | Hugging Face (132 descargas) |
| Qwen/Qwen3-30B-A3B (BF16) | 30B totales / ~3B activos | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Cuantizacion `Q4_K_M` del mismo base | 30B totales / ~3B activos | no disponible | 0,83x mean KL segun la card | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce divergencia respecto a BF16 (mean KL 0,024896); en tareas sensibles a la precision puede degradar la calidad.
- El formato NVFP4 requiere hardware y kernels compatibles (H200, Blackwell); no es portable a GPUs sin soporte NVFP4 sin reconvertir los pesos.
- Los routers, embeddings, normalizaciones y `lm_head` se mantienen en BF16, por lo que no todo el modelo esta en 4 bits.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma en la documentacion proporcionada.
- Licencia Apache 2.0 heredada de Qwen/Qwen3-30B-A3B: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repo.
- El modelo tiene solo 132 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion ni de validacion comunitaria.
- No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Repositorio del autor (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/blob/main/MANIFEST
- Licencia: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/blob/main/NOTICE
