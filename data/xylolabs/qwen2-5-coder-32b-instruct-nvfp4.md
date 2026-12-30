# Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 es una version cuantizada a NVFP4 (W4A16, formato de 4 bits con activaciones en 16 bits) del modelo Qwen2.5-Coder-32B-Instruct de Alibaba Qwen. La cuantizacion la ha realizado Xylolabs con ModelOpt y reduce el peso en disco a 20,67 GB repartidos en cinco shards, manteniendo `embed_tokens`, `lm_head` y las layer norms en BF16 para preservar la fidelidad numerica.

El modelo resuelve un problema muy concreto en 2026: desplegar un modelo de codigo de 32B parametros con calidad cercana a BF16 en GPUs de 48 GB (como la NVIDIA DGX Spark) o en entornos de inferencia con vLLM, donde la version BF16 completa no cabe comodamente. La cuantizacion mantiene una divergencia KL media de 0,01297 y un acuerdo de top-1 del 95,07% respecto al modelo base, con lo que el coste de calidad es medible y reducido.

Es relevante ahora porque el ecosistema vLLM ya soporta de forma nativa la cuantizacion `modelopt_fp4`, permite servir hasta 32.768 tokens de contexto y el modelo conserva la licencia Apache 2.0 del original, lo que lo hace apto para uso comercial. El modelo base Qwen2.5-Coder-32B-Instruct es un transformer densely autoregresivo con 32.000 millones de parametros, context window de 32.768 tokens y entrenamiento orientado a generacion de codigo e instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densely autoregresivo (familia Qwen2) |
| Parametros totales | 32.000 millones (modelo base Qwen2.5-Coder-32B-Instruct) |
| Parametros activos | No aplica (modelo densely, no MoE) |
| Longitud de contexto | 32.768 tokens (segun la receta de vLLM del autor) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits) via ModelOpt |
| Idiomas soportados | No disponible en la model card de esta ficha (heredados del base; consultar Qwen/Qwen2.5-Coder-32B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,67 GB total) |
| Libreria de carga | transformers (con soporte en vLLM via `--quantization modelopt_fp4`) |
| Revision base | 381fc969f7 (upstream Qwen/Qwen2.5-Coder-32B-Instruct) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-32B-Instruct: un transformer densely con mecanismo de atencion estandar (no hay innovaciones SSM ni linear attention en la informacion disponible), entrenado por Qwen con un pipeline de preentrenamiento sobre corpus de codigo y texto, seguido de instruction tuning (SFT) y alineacion conversacional. La model card de este fork cuantizado no detalla el numero de tokens de entrenamiento ni la composicion del dataset; esa informacion esta en la card upstream de Qwen2.5-Coder-32B-Instruct, aqui solo referenciada.

La innovacion tecnica destacable de este repositorio es el proceso de cuantizacion. Xylolabs aplica NVFP4 (formato float de 4 bits con escalas de bloque) mediante ModelOpt, manteniendo `embed_tokens`, `lm_head` y layer norms en BF16. Las cinco shards resultantes suman 20,67 GB. La model card advierte de que las capas que vLLM fusiona comparten una unica escala, lo que exige redescargar los shards si se dispone de una version anterior al 2026-12-23. No se mencionan tecnicas como decodificacion especulativa ni RLHF/DPO especificos en este fork; hereda las del modelo base.

## Capacidades

- Generacion de texto y de codigo en multiples lenguajes de programacion (heredado de Qwen2.5-Coder).
- Razonamiento a nivel de codigo: explicaciones, depuracion, refactorizacion y generacion de tests unitarios.
- Conversacion multi-turno e instrucciones complejas (variante Instruct).
- Soporte de tool calling / function calling (capacidad del Qwen2.5-Coder-32B-Instruct subyacente).
- Adecuado para agentes de codigo multi-paso (la propia model card propone un quickstart para agentes).
- Capacidades multilingues: no detalladas en esta card; heredadas del base Qwen2.5.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles (modelo solo texto).

## Casos de uso

- Asistente de programacion en IDE: el modelo puede autocompletar y explicar codigo con 32.768 tokens de contexto, suficiente para trabajar sobre modulos completos de varios ficheros sin recortar historial.
- Agente de codigo autonomo: la card propone explicitamente usar un agente que lance `vllm serve` y consuma el endpoint; es adecuado porque soporta tool calling y mantiene calidad con cuantizacion NVFP4 cercana al BF16 (95,07% de acuerdo top-1).
- Generacion de codigo en pipelines de CI/CD: al servir con vLLM en la DGX Spark o GPU de 48 GB, se puede exponer un endpoint interno que genere parches, tests o documentacion a partir de diffs, con coste de memoria reducido frente a BF16.
- Atencion al cliente tecnica sobre APIs y SDKs: puede responder preguntas detalladas con contexto de documentacion larga (32K tokens) y multi-turno.
- Revision de codigo y explicaciones en pull requests: se integra como servicio de inferencia que analiza el diff y devuelve comentarios con razonamiento paso a paso.
- Localizacion y traduccion de documentacion tecnica de software: el base Qwen2.5 ha sido entrenado en multiples idiomas; no hay garantia especifica en esta card sobre los idiomas concretos.
- Prototipado en entornos con un unico nodo de 48 GB: el modelo cabe (20,7 GB de pesos + 8,6 GB de cache para 32K), lo que permite cargar modelos de mayor tamano sin montar cluster.

## Benchmarks y rendimiento

La model card aporta metricas de fidelidad de la cuantizacion frente al BF16, medidas como divergencia KL y acuerdo top-1 sobre ventanas de 512 tokens (80 de WikiText-2, 39 de chat, 40 de validacion):

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---:|
| Tamano | 20,67 GB |
| WikiText-2 KL | 0,01277 |
| Chat KL | 0,01440 |
| Validacion KL | 0,01174 |
| KL media | 0,01297 |
| Acuerdo top-1 | 95,07% |

| Servido en vLLM (DGX Spark) | Modo | WikiText-2 perplexity | Validacion perplexity |
|---|---|---:|---:|
| Xylolabs NVFP4 | weights only | 10,3 | 13,3 |
| BF16 | - | 10,0 | 13,3 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este fork; la card enlaza a BENCHMARKS.md y accuracy-by-size.csv del repositorio para mas cifras.

## Requisitos de hardware

- VRAM de pesos: 20,7 GB (cinco shards safetensors en NVFP4 W4A16).
- Cache KV para 32.768 tokens de contexto: aproximadamente 8,6 GB (segun la card).
- Buffers de vLLM: adicionales; el autor recomienda planificar una GPU de 48 GB.
- GPU recomendadas: NVIDIA DGX Spark (un nodo, configuracion testeada), cualquier GPU Hopper/Blackwell con 48 GB o mas.
- Cabe en consumer GPU: no en tarjetas de 24 GB (RTX 4090) por pesos + cache; si se reduce el max-model-len y la utilizacion de memoria puede aproximarse, pero no esta documentado en la card.
- Despliegue: vLLM 0.35.0rc1.dev1031 o posterior con `--quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`; compatible con Hugging Face TGI (`text-generation-inference` etiqueta en la card) y con `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Comentario |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 | 32B | 32.768 | NVFP4 W4A16 (20,67 GB) | Apache 2.0 | Fidelidad KL 0,01297, top-1 95,07% frente a BF16 |
| Qwen/Qwen2.5-Coder-32B-Instruct (BF16) | 32B | 32.768 | BF16 (~64 GB) | Apache 2.0 | Upstream de referencia; requiere mas VRAM |
| Versiones GGUF de Qwen2.5-Coder-32B-Instruct | 32B | 32.768 | Q4/Q5/Q8 GGUF | Apache 2.0 | No disponibles como citadas en la informacion; comparar fidelidad KL no documentada aqui |
| Otros forks cuantizados del mismo base | 32B | 32.768 | No disponible | Apache 2.0 | No se dispone de datos comparativos en esta busqueda |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida medible frente a BF16 (KL media 0,01297, top-1 95,07%); aceptable para codigo general pero conviene validar en tareas criticas.
- El acuerdo top-1 del 95% implica que aproximadamente 5 de cada 100 tokens generados pueden diferir del modelo original; en generacion larga esto se acumula.
- Las capas fusionadas por vLLM comparten escala; se han reemplazado los cinco shards el 2026-12-23. Descargas anteriores pueden producir resultados distintos.
- La model card no enumera los idiomas soportados; hay que consultar la card upstream para expectativas multilingues concretas.
- Riesgo de alucinacion de APIs y librerias: habitual en modelos de codigo; no se documenta mitigacion especifica.
- La licencia Apache 2.0 permite uso comercial, pero el fichero NOTICE debe conservarse.
- El modelo esta pensado para text-generation; no hay soporte multimodal.
- El aviso de "recuento de parametros sin verificar" del repo indica que los conteos de parametros no deben usarse para inferir VRAM a partir de ellos; usar los 20,67 GB medidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-coder-32b-instruct-nvfp4/
- Motor vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4/blob/main/NOTICE
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
