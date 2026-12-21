# Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (4 bits de punto flotante con escala por bloque, esquema W4A16) del modelo Qwen/Qwen2.5-Coder-7B-Instruct, publicado por Xylolabs. El objetivo es ofrecer una version de 5,851 GB (2 shards en safetensors) del modelo original de 7B orientado a codigo, manteniendo las capas `embed_tokens`, `lm_head` y las layer norms en BF16 para preservar la precision numerica.

El modelo base, Qwen2.5-Coder-7B-Instruct, es un transformer decoder-only de Qwen (Alibaba) especializado en generacion de codigo y conversacion tecnica, con licencia Apache 2.0. Esta variante cuantizada se distribuye con la etiqueta `modelopt` y `nvfp4`, pensada para despliegue en hardware NVIDIA que soporte NVFP4 (por ejemplo, H200 o GPUs Blackwell), y es compatible con `text-generation-inference` y `endpoints_compatible`.

Su relevancia radica en que reduce el peso del checkpoint a menos de 6 GB con una degradacion medida muy baja frente a BF16 (KL de 0,0129 en WikiText-2 y 94,41 % de coincidencia top-1), lo que permite servir el modelo en GPUs con menos memoria manteniendo una calidad cercana al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), cuantizado a NVFP4 W4A16 |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; tamano del repo 5,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16, ModelOpt); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 5,851 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen2.5-Coder-7B-Instruct (revision `c03e6d358207e414f1eca0bb1891e29f1db0e242`). La cuantizacion se realiza con ModelOpt en el esquema `W4A16_NVFP4`: los pesos de las capas lineales se almacenan en NVFP4 (4 bits con escala por bloque) mientras que las activaciones se mantienen en 16 bits (BF16). Las capas `embed_tokens`, `lm_head` y las layer norms se conservan en BF16 para evitar perdida de precision en las partes mas sensibles del modelo.

No se proporcionan detalles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) en la informacion disponible. La model card indica que las mediciones de precision se realizaron en una NVIDIA H200 con PyTorch y `transformers 5.27.0` en modo W4A16, comparando frente a BF16.

## Capacidades

- Generacion de texto y codigo en el dominio de programacion (herencia del modelo base Qwen2.5-Coder-7B-Instruct).
- Conversacion tecnica multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y resolucion de problemas de programacion propios del modelo base.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible` para despliegue como endpoint.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada para esta variante cuantizada.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede generar y completar codigo en un flujo conversacional, aprovechando su especializacion en programacion y su tamano reducido (5,851 GB) para desplegarse en estaciones de trabajo con GPU NVIDIA.
- Generacion de codigo en pipelines de CI/CD: al ser compatible con `text-generation-inference` y endpoints, puede integrarse como servicio de inferencia para revisiones o generacion automatizada de parches.
- Atencion tecnica a desarrolladores: conversaciones multi-turno sobre APIs, errores y documentacion, con la ventaja de un checkpoint ligero que reduce el coste de servido.
- Despliegue en GPUs con memoria limitada: la cuantizacion NVFP4 permite servir el modelo en hardware NVIDIA que soporte este formato con una huella de memoria inferior a la del modelo BF16.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de codigo, dado que la model card publica metricas de KL y coincidencia top-1.
- Prototipado de agentes de codigo: el modelo base soporta generacion conversacional; esta variante permite experimentar con menor consumo de memoria en entornos de desarrollo.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16):

| Metrica | Xylolabs NVFP4 | BF16 (referencia) |
|---|---:|---:|
| Tamano | 5,851 GB | No disponible |
| WikiText-2 KL | 0,012874 | 0 (referencia) |
| WikiText-2 top-1 | 94,41 % | No disponible |
| Chat KL | 0,011796 | 0 (referencia) |
| Chat top-1 | 95,68 % | No disponible |
| Held-out KL | 0,010772 | 0 (referencia) |
| Held-out top-1 | 95,14 % | No disponible |
| Answer check | 27/33 | 29/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para comparaciones completas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 5,851 GB en NVFP4; se requiere hardware NVIDIA con soporte NVFP4 para ejecutar este formato. La VRAM total dependera del contexto y del runtime, no disponible en la informacion proporcionada.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de precision), y GPUs NVIDIA compatibles con NVFP4 (generacion Blackwell). No se especifican otras GPU en la informacion disponible.
- Cabe en consumer GPU: no disponible; el formato NVFP4 requiere soporte de hardware especifico, por lo que no se garantiza su ejecucion en RTX 4090 u otras consumer GPUs.
- Opciones de despliegue: vLLM (se enlaza `vllm-project/vllm`), `text-generation-inference` (etiqueta `text-generation-inference`), y el Model Zoo run guide de Xylolabs.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4 | No disponible (repo 5,9 GB) | No disponible | NVFP4 (safetensors) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct | No disponible | No disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-Coder-7B-Instruct (GGUF, AWQ, GPTQ) | No disponible | No disponible | GGUF / AWQ / GPTQ | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones alternativas del mismo; no se dispone de datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una degradacion menor pero medible frente a BF16 (KL de 0,0108 a 0,0129 y answer check 27/33 frente a 29/33).
- El formato NVFP4 requiere hardware NVIDIA compatible; no es portable a GPUs sin soporte de este formato.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta variante; se heredan las limitaciones del modelo base Qwen2.5-Coder-7B-Instruct.
- La longitud de contexto no se especifica en la informacion proporcionada; conviene consultar la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los terminos del modelo base y las notas de licencia (`LICENSE` y `NOTICE`) del repositorio.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen2.5-coder-7b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
