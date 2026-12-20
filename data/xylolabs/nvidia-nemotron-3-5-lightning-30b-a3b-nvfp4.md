# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 es una cuantizacion de precision mixta NVFP4 y FP8 del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs. El modelo base emplea la arquitectura nemotron_h, un diseno hibrido que combina capas Mamba-2 con atencion y una mezcla de expertos (MoE) con 30.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B.

El problema que resuelve esta version cuantizada es la reduccion de huella de memoria: pasa de 65,827 GB en BF16 a 21,546 GB repartidos en 5 shards en formato safetensors de ModelOpt, lo que permite desplegar el modelo en GPUs con menos VRAM manteniendo una fidelidad alta respecto al original (93,03 % de top-1 agreement y KL medio de 0,027956 segun los datos publicados por el autor).

Es relevante ahora porque las GPUs Blackwell y Hopper de NVIDIA incorporan soporte nativo para NVFP4, lo que convierte esta cuantizacion en una via practica para servir modelos MoE de 30B con vLLM a coste de memoria significativamente menor que el BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida Mamba-2 + atencion, MoE) |
| Parametros totales | 30B (segun nomenclatura 30B-A3B; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (grupo 16, W4A16) y FP8 (W8A8 / W8A16); embeddings, routers, normas, atencion y lm_head en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (other) |
| Formato de pesos | safetensors (ModelOpt), 5 shards, 21,546 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de tipo nemotron_h que alterna capas Mamba-2 (modelo de espacio de estados) con capas de atencion, y utiliza una mezcla de expertos con expertos enrutados y compartidos. La cuantizacion de Xylolabs aplica FP4 de grupo 16 (W4A16) a los expertos MoE enrutados y compartidos y a la mayoria de proyecciones Mamba-2, mientras que la atencion, los routers, los embeddings, las normas y la cabeza lm_head se mantienen en BF16/FP32. Existe tambien una variante con activaciones FP8 (W8A8) y otra con activaciones BF16 (W8A16).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO. La cuantizacion se realizo con ModelOpt y se valido en una NVIDIA H200 tomando como referencia PyTorch BF16 sobre WikiText-2, conversaciones de chat y texto reservado (held-out). La innovacion destacable de esta ficha es el esquema de precision mixta: se cuantiza agresivamente donde el impacto en calidad es menor (expertos MoE y proyecciones Mamba-2) y se preserva BF16/FP32 en las capas mas sensibles.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Nemotron, aunque no se documentan detalles especificos en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan modos think, vision ni audio en la informacion disponible.
- Inferencia acelerada por hardware: compatible con NVFP4 nativo en GPUs NVIDIA Blackwell y Hopper mediante vLLM con `--quantization modelopt`.

## Casos de uso

- Servicio de chat en produccion con vLLM: el modelo se sirve con `vllm serve ... --quantization modelopt` en GPUs Hopper o Blackwell, reduciendo la VRAM necesaria de 65,8 GB (BF16) a 21,5 GB sin renunciar a un 93 % de acuerdo top-1 con la referencia, lo que lo hace viable en un solo H100/H200 o en configuraciones multi-GPU mas economicas.
- Despliegue en infraestructura limitada por memoria: al ocupar 21,546 GB en pesos, cabe en GPUs de 24 GB solo si se deja margen suficiente para KV cache; en GPUs de 40-48 GB (A100 40GB, L40S, RTX 6000 Ada) deja espacio amplio para contexto y batching.
- Evaluacion comparativa de cuantizaciones: el autor publica KL y top-1 frente a BF16 y frente a GGUF Q4_K_M, por lo que el modelo sirve como referencia reproducible para medir el coste de calidad de NVFP4 frente a otras tecnicas.
- Sustitucion directa de un checkpoint BF16 en pipelines existentes: al mantener el formato safetensors de ModelOpt y el identificador nemotron_h, puede integrarse en flujos de transformers y vLLM sin cambios de arquitectura.
- Fine-tuning ligero o adaptacion con LoRA sobre la base cuantizada: aunque no se documenta soporte explicito, el formato safetensors y la libreria transformers permiten experimentar con adaptadores sobre las capas en BF16 (atencion, routers, embeddings).
- Investigacion sobre cuantizacion de MoE: el esquema de grupo 16 en expertos y la preservacion de routers en BF16 son un caso de estudio util para investigadores que diseñan politicas de cuantizacion por tipo de capa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en NVIDIA H200 frente a referencia PyTorch BF16):

| Cuantizacion | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16+W8A8 | 21,546 | 0,031067 | 0,023407 | 0,029395 | 0,027956 | 93,03 % |
| Xylolabs NVFP4 | W4A16+W8A16 | 21,546 | 0,027920 | 0,020941 | 0,025566 | 0,024809 | 93,39 % |
| Stock llama.cpp Q4_K_M | GGUF | 25,431 | 0,026610 | 0,026080 | 0,029790 | 0,027493 | 93,31 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas de divergencia respecto al modelo BF16, no evaluaciones de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 21,546 GB; a ello hay que sumar KV cache y overhead de runtime, por lo que se recomienda al menos 24 GB para contextos cortos y 40 GB o mas para contextos largos y batching.
- GPUs recomendadas: NVIDIA Hopper (H100, H200) y Blackwell, que tienen soporte nativo de NVFP4 segun la model card. El autor valido en H200.
- Cabe en consumer GPU: en RTX 4090 (24 GB) solo con contexto muy corto y sin batching; en GPUs de 32 GB o mas (RTX 5090 si aplica, o profesionales) con mas margen. No se garantiza soporte NVFP4 en GPUs consumer.
- Opciones de despliegue: vLLM con `--quantization modelopt` (metodo documentado por el autor); transformers como libreria. No se menciona soporte GGUF ni llama.cpp para esta cuantizacion concreta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Mean KL / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3.5-Lightning-30B-A3B NVFP4 (W4A16+W8A8) | 30B totales / 3B activos | no disponible | 0,027956 / 93,03 % | OpenMDW-1.1 | Hugging Face, 21,546 GB |
| Xylolabs Nemotron-3.5-Lightning-30B-A3B NVFP4 (W4A16+W8A16) | 30B / 3B | no disponible | 0,024809 / 93,39 % | OpenMDW-1.1 | Hugging Face, 21,546 GB |
| llama.cpp Q4_K_M del mismo base | 30B / 3B | no disponible | 0,027493 / 93,31 % | OpenMDW-1.1 | GGUF, 25,431 GB |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (referencia) | 30B / 3B | no disponible | referencia (KL 0) | OpenMDW-1.1 | Hugging Face, 65,827 GB |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion de un modelo base de NVIDIA, hereda los sesgos del original.
- Riesgo de alucinacion: no cuantificado en la model card; la cuantizacion introduce una divergencia media de KL de ~0,025-0,028 respecto a BF16, que puede traducirse en degradacion en tareas sensibles.
- Limitaciones de contexto o idioma: no se documentan ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: OpenMDW-1.1 (license: other). Antes de uso comercial hay que revisar LICENSE, NOTICE y MANIFEST del repositorio, ya que la licencia no es Apache 2.0 ni MIT.
- Caveat de produccion: el soporte NVFP4 depende de GPU Hopper o Blackwell y de vLLM con `--quantization modelopt`; en hardware anterior puede no haber kernels optimizados y el rendimiento caera o no funcionara.
- El recuento de parametros de la model card esta marcado como no verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- El modelo tiene muy poca traccion (150 descargas, 0 likes) y fue creado en diciembre de 2026; conviene validar la reproducibilidad de la cuantizacion antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/LICENSE
