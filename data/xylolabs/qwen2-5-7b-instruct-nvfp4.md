# Xylolabs/Qwen2.5-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 del modelo Qwen/Qwen2.5-7B-Instruct, publicada por Xylolabs. La cuantizacion se ha realizado con ModelOpt aplicando group-16 FP4 E2M1 en modo W4A16 (pesos en 4 bits, activaciones en 16 bits) mediante OBS/GPTQ sobre las 28 capas del decoder. Las embeddings, las normas y la cabeza lm_head se mantienen en BF16.

El modelo conserva el pipeline de text-generation y la licencia Apache 2.0 del checkpoint original de Qwen. Su relevancia actual radica en que ofrece una alternativa de despliegue con un peso en disco de 5.851 GB (frente a los ~15 GB en BF16 de un modelo de 7B), lo que reduce los requisitos de memoria y permite servir el modelo en GPU con mayor eficiencia sin sacrificar demasiada fidelidad respecto al original.

La model card reporta metricas de fidelidad (KL y top-1 agreement) frente al modelo BF16 en WikiText-2, chat y texto held-out, con un answer check de 30/33. No se proporcionan datos sobre el numero de parametros, la longitud de contexto ni los idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (base: Qwen/Qwen2.5-7B-Instruct) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt, group-16 FP4 E2M1, W4A16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 5.9 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5 de Alibaba. Sobre ese checkpoint (revision `a09a35458c702b33eeacc393d103063234e8bc28`) Xylolabs aplica una cuantizacion post-entrenamiento en formato NVFP4 con ModelOpt, usando cuantizacion de grupo de 16 elementos en FP4 E2M1 y esquema W4A16 (pesos de 4 bits, activaciones de 16 bits). La cuantizacion se aplica a las 28 capas del decoder mediante OBS/GPTQ; las embeddings, las capas de normalizacion y la cabeza lm_head permanecen en BF16.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales mas alla de la propia cuantizacion NVFP4 y el uso de OBS/GPTQ para preservar la fidelidad frente al modelo BF16.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-7B-Instruct (no se detallan capacidades especificas en la informacion disponible).
- Compatible con text-generation-inference y endpoints_compatible segun las etiquetas del repositorio.
- Soporte de cuantizacion NVFP4 para inferencia en GPU NVIDIA con W4A16.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling, function calling y modo agente: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un asistente conversacional en GPU con memoria limitada: al ocupar 5.851 GB en disco en formato NVFP4, el modelo puede servirse en una unica GPU consumer o de gama media, reduciendo el coste de infraestructura frente a la version BF16.
- Inferencia de baja latencia en produccion: el esquema W4A16 reduce el ancho de banda de memoria necesario para cargar los pesos, lo que puede mejorar el throughput en GPUs con ancho de banda limitado.
- Evaluacion de cuantizacion en pipelines de investigacion: las metricas de fidelidad (KL y top-1 agreement) permiten comparar el impacto de NVFP4 frente a BF16 y otros formatos en tareas de generacion.
- Servicio con text-generation-inference: las etiquetas del repositorio indican compatibilidad con TGI y endpoints_compatible, facilitando su integracion en infraestructuras de serving existentes.
- Prototipado rapido de aplicaciones de generacion de texto: el menor tamano del checkpoint acelera la carga del modelo y reduce el consumo de VRAM en entornos de desarrollo.
- Fine-tuning o adaptacion ligera sobre el modelo cuantizado: al mantener embeddings, normas y lm_head en BF16, es posible trabajar sobre esas capas o aplicar adaptadores sin tocar los pesos cuantizados.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad medidas en NVIDIA H200 (PyTorch, transformers 5.27.0, W4A16) frente al modelo BF16:

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 5.851 GB | 0.031770 | 92.42% | 0.058661 | 92.73% | 0.021591 | 93.81% | 30/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden la divergencia respecto al modelo BF16, no el rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para los pesos en NVFP4, mas overhead de activaciones y KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: NVIDIA H200 fue la plataforma de medida reportada; al ser un formato NVFP4, requiere GPUs NVIDIA con soporte para FP4 (generaciones recientes).
- Cabe en GPU consumer: si, en principio, dado el tamano de 5.851 GB, aunque la compatibilidad con NVFP4 depende del soporte hardware de la GPU.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vllm-project/vllm (referenciado en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-NVFP4 | no disponible (base 7B) | no disponible | NVFP4 W4A16 | apache-2.0 | Cuantizado con ModelOpt/OBS-GPTQ |
| Qwen/Qwen2.5-7B-Instruct | 7B (segun nombre) | no disponible en esta ficha | BF16 | apache-2.0 | Modelo base sin cuantizar, ~15 GB |
| Otros modelos de 7B cuantizados (p. ej. GPTQ/AWQ) | 7B | no disponible | INT4/INT8 | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad respecto al modelo BF16, reflejada en las metricas KL y top-1 agreement reportadas (top-1 entre 92.42% y 93.81% segun el conjunto).
- El answer check de 30/33 indica que un pequeno porcentaje de respuestas evaluadas difiere del modelo original.
- La compatibilidad con NVFP4 depende de GPU NVIDIA con soporte hardware para FP4; no es portable a hardware sin ese soporte.
- No se dispone de informacion sobre sesgos, idiomas soportados ni limitaciones de contexto en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar el NOTICE y la licencia del modelo base Qwen/Qwen2.5-7B-Instruct.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
