# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 es una cuantizacion weight-only en formato NVFP4 (esquema W4A16) del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs. Se trata de un modelo de lenguaje de arquitectura hibrida Nemotron-H que combina capas de atencion, capas Mamba-2 y capas MoE (Mixture of Experts), con un total de unos 30.000 millones de parametros de los cuales aproximadamente 3.000 millones estan activos por token. El modelo base fue desarrollado por NVIDIA y esta distribuido bajo la licencia nvidia-nemotron-open-model-license.

La version cuantizada reduce el peso en disco de 63,157 GB (BF16) a 19,326 GB repartidos en 5 shards en formato safetensors de ModelOpt, lo que facilita su despliegue en GPUs con memoria limitada. Las 5.888 proyecciones de expertos enrutados del MoE, las 46 proyecciones de expertos compartidos y las 34 proyecciones Mamba-2 se almacenan en FP4 E2M1 con escalas de grupo de 16 en E4M3, mientras que las 6 capas de atencion, las 6 capas Mamba-2 previas a la atencion, los 23 routers MoE, los embeddings, las normas y la `lm_head` se mantienen en BF16/FP32 sin cambios respecto al modelo original.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 30B con solo 3B activos en GPUs NVIDIA Blackwell o Hopper mediante vLLM, con una perdida de fidelidad medida muy baja (KL medio de 0,0257 frente a 0,0275 de una cuantizacion Q4_K_M de llama.cpp) y un tamano de repositorio notablemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H hibrida (atencion + Mamba-2 + MoE) |
| Parametros totales | 18.237.772.608 segun metadatos del Hub (denominacion comercial 30B-A3B) |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16): E2M1 FP4 con escalas E4M3 de grupo 16; capas criticas en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (ModelOpt), 5 shards, 19,326 GB |
| Libreria | transformers (custom_code) |
| Pipeline | text-generation |
| Tamano del repositorio | 19,3 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 |

## Arquitectura y entrenamiento

La arquitectura Nemotron-H es hibrida: intercala capas de atencion con capas Mamba-2 (state space model) y capas MoE. En esta cuantizacion concreta, la model card detalla que hay 6 capas de atencion, 6 capas Mamba-2 previas a la atencion, 23 routers MoE, 5.888 proyecciones de expertos enrutados, 46 proyecciones de expertos compartidos y 34 proyecciones Mamba-2. La cuantizacion se aplica solo a las proyecciones lineales de los expertos MoE (enrutados y compartidos) y a las proyecciones Mamba-2, dejando intactas las capas de atencion, los routers, embeddings, normas y `lm_head`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable es el esquema NVFP4 weight-only con escalas de grupo 16 en E4M3, que permite comprimir a 4 bits los pesos de las capas mas grandes manteniendo la fidelidad del resto de componentes en precision original. La cuantizacion se realizo con ModelOpt y se sirve con vLLM mediante `--quantization modelopt`.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Nemotron-3 Nano, aunque no se detallan en la model card de esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la model card.
- Inferencia eficiente en GPUs NVIDIA Blackwell y Hopper mediante vLLM.

## Casos de uso

- Despliegue de un modelo MoE de 30B en GPUs con 24-48 GB de VRAM: la cuantizacion NVFP4 reduce el peso a 19,3 GB, permitiendo ejecutar el modelo en una unica GPU consumer de gama alta o en GPUs de centro de datos con vLLM y `--quantization modelopt`.
- Servicio de generacion de texto conversacional en produccion: el modelo esta etiquetado como `conversational` y `endpoints_compatible`, lo que facilita su integracion en endpoints de inferencia compatibles con la API de transformers.
- Razonamiento y generacion de codigo en pipelines de desarrollo: al estar basado en Nemotron-3 Nano, hereda las capacidades del modelo base para tareas de codigo y razonamiento, con la ventaja de un menor consumo de memoria.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye datos de KL y accuracy frente a Q4_K_M de llama.cpp, util para investigadores que comparan esquemas de cuantizacion en modelos MoE hibridos.
- Prototipado en entornos con memoria limitada: el tamano de 19,3 GB permite cargar el modelo en estaciones de trabajo con una sola GPU de 24 GB (por ejemplo, RTX 4090) usando vLLM o transformers con cuantizacion ModelOpt.
- Investigacion sobre arquitecturas hibridas Mamba-2 + MoE: el modelo permite estudiar el comportamiento de capas SSM y MoE cuantizadas en FP4 sin necesidad de disponer del modelo BF16 completo.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de la cuantizacion medidas en NVIDIA H200 (referencia PyTorch BF16) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33+7 |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 | W4A16 | 19,326 | 0,026927 | 0,020997 | 0,029219 | 0,025714 | 93,20% | 33/33 + 7/7 |
| Stock llama.cpp Q4_K_M | GGUF | 24,515 | 0,026800 | 0,022320 | 0,033280 | 0,027467 | 93,01% | 31/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,3 GB para los pesos en NVFP4, mas overhead de KV cache y activaciones; se recomienda al menos 24 GB de VRAM para contexto moderado.
- GPU recomendadas: NVIDIA Blackwell (serie B200, RTX 50) y Hopper (H100, H200) segun la model card, que indica servir con vLLM en Blackwell o Hopper.
- Cabe en GPU consumer: si, en GPUs con 24 GB o mas (por ejemplo, RTX 4090) siempre que el backend soporte NVFP4/ModelOpt; en GPUs Ampere o anteriores la compatibilidad con NVFP4 no esta garantizada.
- Opciones de despliegue: vLLM con `--quantization modelopt --trust-remote-code`; transformers con `custom_code`. No se menciona soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 | 30B totales / ~3B activos | no disponible | NVFP4 W4A16 (19,3 GB) | nvidia-nemotron-open-model-license | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / ~3B activos | no disponible | BF16 (63,2 GB) | nvidia-nemotron-open-model-license | Hugging Face |
| Version GGUF Q4_K_M (llama.cpp) | 30B totales / ~3B activos | no disponible | Q4_K_M (24,5 GB) | nvidia-nemotron-open-model-license | no disponible como repo concreto |

La comparativa se limita al modelo base y a la cuantizacion GGUF Q4_K_M referenciada en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad medible (KL medio de 0,0257 frente a la referencia BF16), aceptable para la mayoria de usos pero no identica al modelo original.
- Requiere GPUs NVIDIA Blackwell o Hopper y un backend compatible con ModelOpt (vLLM); en hardware mas antiguo o backends sin soporte NVFP4 puede no ser utilizable.
- La licencia nvidia-nemotron-open-model-license es una licencia propia de NVIDIA con condiciones especificas; es necesario revisar el acuerdo antes de uso comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idiomas soportados en la model card de esta cuantizacion.
- El modelo depende de `custom_code` (arquitectura `nemotron_h`), lo que exige `--trust-remote-code` en los backends.
- El numero de parametros reportado en los metadatos del Hub (18.237.772.608) no coincide con la denominacion comercial 30B-A3B; conviene verificar el conteo real antes de planificar recursos.
- Las capas de atencion, routers, embeddings y `lm_head` permanecen en BF16/FP32, por lo que el ahorro de memoria no es proporcional en todos los componentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y accuracy-by-size.csv: referenciados en la model card, sin URL directa disponible.
