# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 es una cuantizacion de solo pesos (weight-only) en formato NVFP4 de 4 bits del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs. El modelo base es un transformer hibrido Nemotron H con mezcla de expertos (MoE), desarrollado por NVIDIA, con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La cuantizacion reduce el repositorio de 63,157 GB en BF16 a 19,326 GB repartidos en 5 shards, manteniendo una calidad numerica muy cercana al original.

El objetivo de esta version es permitir el despliegue del modelo en una unica GPU de 32 GB de VRAM, como una NVIDIA H200, mediante vLLM con el backend modelopt. Es relevante ahora porque las tecnicas de cuantizacion NVFP4 (formato de punto flotante de 4 bits de NVIDIA) permiten aprovechar aceleracion nativa en hardware Blackwell y reducir el coste de memoria de despliegues MoE hibridos sin una perdida apreciable de perplejidad.

La ficha se centra en los datos disponibles en la model card y los metadatos del repositorio. No hay informacion publicada sobre idiomas soportados, tokenizador, longitud de contexto del modelo base ni capacidades especificas mas alla de la generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H hibrida (transformer + Mamba-2) con mezcla de expertos (MoE) |
| Parametros totales | 30.000 millones (30B, segun nomenclatura del ID) |
| Parametros activos | Aproximadamente 3.000 millones (indicado por el sufijo A3B del ID) |
| Longitud de contexto | no disponible (la model card menciona una cache de 0,2 GB para 32K contexto, sin confirmar la longitud oficial) |
| Tipos de cuantizacion | W4A16 NVFP4 weight-only (grupo de 16 en expertos MoE enrutados y compartidos y en la mayoria de proyecciones Mamba-2); attention, routers, embeddings, norms y lm_head permanecen en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors en formato ModelOpt (5 shards, 19,326 GB) |
| Biblioteca | transformers (custom_code, requiere trust_remote_code) |
| Pipeline | text-generation |
| Precisión efectiva de pesos | 4 bits (NVFP4) en modulos cuantizados; BF16/FP32 en el resto |
| Base model | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 |
| Tamaño del repositorio | 19,3 GB |
| Descargas y likes (datos del repositorio) | 662 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Nemotron H, una red hibrida que combina capas de atencion de transformer con capas de espacio de estados (Mamba-2) y mezcla de expertos. Esta combinacion permite mantener una ventana de contexto larga con coste de computo reducido frente a un transformer denso de tamaño equivalente. La nomenclatura 30B-A3B indica 30.000 millones de parametros totales y unos 3.000 millones activos por token, lo que implica que solo una fraccion de los expertos MoE se calcula en cada paso de inferencia.

La version NVFP4 parte de los pesos BF16 de nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 y los cuantiza a formato float de 4 bits (NVFP4) mediante ModelOpt. Los expertos MoE enrutados y compartidos y la mayoria de proyecciones de Mamba-2 se cuantizan con grupos de 16 elementos en FP4; las capas de atencion, los routers de expertos, los embeddings, las normalizaciones y la cabeza lm_head permanecen en BF16/FP32 para proteger la estabilidad numerica. El resultado es una cuantizacion de solo pesos (W4A16): los pesos se almacenan en 4 bits pero las activaciones se computan en 16 bits.

No hay informacion publicada en la model card sobre procedencia del dataset de entrenamiento, tamano del corpus, etapas de RLHF/DPO u otras innovaciones del modelo base. La cuantizacion se valido con KL divergence frente a la referencia BF16: KL medio de 0,024537, KL en WikiText-2 de 0,026548, KL en chat de 0,016574 y KL en texto held-out de 0,030490, con una tasa de coincidencia top-1 del 93,69%.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y el modelo usa el chat template de Nemotron H (requiere trust_remote_code).
- Razonamiento y generacion de codigo: no hay documentacion explicita en la model card, pero las memorias de expertos y Mamba-2 son las mismas del modelo base BF16; la calidad se refleja en las metricas de KL y perplejidad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Capacidad especial: el modelo no documenta modo thinking ni etiquetas think; no hay evidencia de capacidades multimodales (vision o audio).
- Inferencia eficiente: la combinacion de MoE con solo 3B activos y cuantizacion NVFP4 reduce la computa por token y la huella de memoria, lo que permite servir un modelo de 30B en una GPU de 32 GB.

## Casos de uso

- Atencion al cliente automatizada: un modelo conversacional de 30B MoE con 3B activos y una huella de 19,3 GB puede desplegarse en una GPU de 32 GB para atender conversaciones multi-turno con un coste de memoria moderado. La perplejidad medida en WikiText-2 (11,5 en NVFP4 frente a 11,4 en BF16) indica que la cuantizacion no degrada de forma apreciable la calidad del chat.
- Asistente de codigo en entorno de desarrollo: el modelo base Nemotron H de NVIDIA esta orientado a generacion de texto y codigo; esta version permite integrarlo en un IDE o API interna desplegada con vLLM, con una sola GPU por instancia y sin necesidad de hardware de 80 GB.
- Copiloto de documentacion tecnica: el sufijo A3B reduce el calculo por token a aproximadamente el 10% de los parametros totales, de modo que un servidor con una H200 puede atender peticiones concurrentes de generacion de documentacion con latencia baja.
- Prototipado de agentes internos: la cuantizacion NVFP4 se sirve con `--quantization modelopt` en vLLM 0.35.0 y `--max-num-seqs 64`, lo que permite exponer el modelo a un framework de agentes sin cambiar el codigo de integracion (usa la misma API OpenAI-compatible de vLLM).
- Evaluacion de cuantizacion en I+D: los ficheros BENCHMARKS.md y accuracy-by-size.csv del repositorio permiten comparar la calidad NVFP4 frente a BF16 con metricas de KL y top-1, utiles para investigadores que estudien la robustez de la cuantizacion W4A16 en arquitecturas MoE hibridas.
- Inferencia en servidores de un solo nodo: el modelo ocupa 19,3 GB de pesos mas 0,2 GB de cache para 32K de contexto; con los buffers de vLLM, encaja en una GPU de 32 GB (H200), lo que reduce el coste por instancia frente a servir el BF16 de 63 GB en dos GPUs de 80 GB.
- Experimentacion con Mamba-2 y MoE: al mantener en BF16 las capas de atencion, routers, embeddings y lm_head, el modelo es util para estudiar el comportamiento de la parte SSM cuantizada frente a la parte no cuantizada.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (KL divergence y coincidencia top-1 frente a la referencia BF16) y perplejidad en WikiText-2 y texto held-out. No publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Valor NVFP4 | Referencia BF16 |
|---|---|---|
| Tamaño del repositorio | 19,326 GB | 63,157 GB |
| KL WikiText-2 | 0,026548 | 0 |
| KL chat | 0,016574 | 0 |
| KL held-out | 0,030490 | 0 |
| KL medio | 0,024537 | 0 |
| Coincidencia top-1 | 93,69% | 100% |
| Perplejidad WikiText-2 | 11,5 | 11,4 |
| Perplejidad held-out | 20,1 | 20,0 |

Medido en NVIDIA H200 con vLLM 0.35.0. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni tareas de razonamiento o codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 19,326 GB y la cache para 32K de contexto 0,2 GB; anadiendo los buffers de vLLM, se recomienda una GPU de 32 GB.
- GPU recomendadas: NVIDIA H200 (32 GB) es la plataforma validada y documentada. En general, cualquier GPU con 32 GB o mas, idealmente Blackwell (H100/H200/B200/RTX 50) por el soporte nativo de NVFP4.
- Cabe en consumer GPU: si, en GPUs con 32 GB o mas (por ejemplo RTX 5090 con 32 GB, si se dispone de soporte NVFP4 en el backend); no cabe en GPUs de 24 GB como RTX 4090 sin descargar buffer o usar offload, ya que los pesos solos son 19,3 GB y vLLM requiere margen adicional.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt --trust-remote-code --max-num-seqs 64` es la unica ruta documentada. No hay instrucciones publicadas para llama.cpp, Ollama, TGI ni transformers sin vLLM.
- Latencia y throughput estimados: no disponibles. La model card no publica cifras de tokens por segundo ni latencia de respuesta con la configuracion `--max-num-seqs 64`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 | 30B / ~3B | no disponible | W4A16 NVFP4 (19,326 GB) | nvidia-nemotron-open-model-license | Hugging Face, vLLM 0.35.0 |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B / ~3B | no disponible | BF16 (63,157 GB) | nvidia-nemotron-open-model-license | Hugging Face |
| Otros modelos MoE de ~30B (p. ej. Mixtral 8x7B, Qwen3 30B-A3B) | distinto | distinto | BF16/FP8/GGUF | distinta | Hugging Face |
| Modelos densos de 30B cuantizados a 4 bits (~16-19 GB) | 30B activos | suele 8K-128K | GGUF Q4 / AWQ | variada | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico frente a modelos similares; la unica comparacion cuantificada es frente al propio modelo base BF16 en KL y perplejidad.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, idiomas soportados ni datos de entrenamiento, por lo que no es posible evaluar riesgos de sesgo antes del despliegue.
- Riesgo de alucinacion: no hay evaluacion publicada de tasas de alucinacion ni benchmarks de fidelidad factual; se recomienda validacion humana en aplicaciones criticas.
- La cuantizacion NVFP4 introduce una divergencia numerica medible (KL medio 0,024537, coincidencia top-1 93,69%); en tareas sensibles a precision, como extraccion de datos o matematicas, conviene comparar con el modelo BF16.
- La documentacion exige `--trust-remote-code` porque el modelo usa codigo personalizado (nemotron_h); esto implica ejecutar codigo del repositorio y debe revisarse antes de desplegar.
- La model card advierte de que configuraciones antiguas de `config.json` (anteriores a 2026-12-22) no cargan en vLLM; es necesario descargar el `config.json` actualizado.
- Requiere vLLM 0.35.0 o superior y una GPU de 32 GB o mas; no hay ruta documentada para llama.cpp, Ollama ni TGI.
- Restricciones de licencia: se hereda `nvidia-nemotron-open-model-license`, con condiciones especificas para uso comercial que deben consultarse antes de producción. No es una licencia Apache/MIT.
- El numero de descargas (662) y likes (0) es bajo, por lo que el modelo tiene poca validacion comunitaria comparada con el release oficial de NVIDIA.
- No hay garantia de que funciona en GPUs sin soporte nativo NVFP4; en hardware Ampere o Ada la cuantizacion puede no aprovecharse o fallar segun el backend.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Guía de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- NOTICE: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/NOTICE
- MANIFEST: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/MANIFEST
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
