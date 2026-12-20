# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 es una cuantizacion weight-only en formato NVFP4 (W4A16) del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs. El modelo base es un transformer hibrido de tipo Nemotron H con arquitectura MoE (30B parametros totales, 3B activos), que combina capas de atencion, capas Mamba-2 y expertos enrutados y compartidos. Esta version reduce el peso de 63,157 GB en BF16 a 19,326 GB repartidos en 5 shards, manteniendo atencion, routers, embeddings, normas y `lm_head` en BF16/FP32.

La cuantizacion aplica FP4 con grupo de 16 a los expertos MoE (enrutados y compartidos) y a la mayoria de proyecciones Mamba-2. El resultado es un checkpoint en formato ModelOpt safetensors que se sirve con vLLM en GPUs NVIDIA Hopper o Blackwell, con una perdida de calidad medida muy contenida: KL media de 0,025714 frente a 0,027467 del Q4_K_M de llama.cpp, y un 93,20% de acuerdo top-1 con la referencia BF16.

Es relevante porque permite desplegar un modelo MoE de 30B en un espacio de memoria cercano a los 20 GB, lo que lo hace viable en una sola GPU de gama alta o en configuraciones multi-GPU modestas, con un formato de cuantizacion nativo para aceleracion FP4 en hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida: atencion + Mamba-2 + MoE) |
| Parametros totales | 30B (18.237.772.608 parametros en pesos del checkpoint cuantizado) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16), grupo 16 en expertos MoE y proyecciones Mamba-2; atencion, routers, embeddings, normas y lm_head en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (ModelOpt), 5 shards, 19,326 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Nemotron H, un diseno hibrido que alterna capas de atencion con capas Mamba-2 (state space model) y una capa MoE con expertos enrutados y compartidos. Con 30B parametros totales y 3B activos por token, el coste computacional por token se mantiene bajo mientras la capacidad total del modelo es alta. Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: los datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada para el modelo base.

La innovacion tecnica de esta version es la cuantizacion NVFP4 weight-only (W4A16) realizada con ModelOpt. Los expertos MoE enrutados y compartidos y la mayoria de las proyecciones Mamba-2 usan FP4 con grupo de 16, mientras que las capas sensibles (atencion, routers, embeddings, normas y `lm_head`) se mantienen en BF16/FP32 para preservar la precision. El checkpoint resultante ocupa 19,326 GB en 5 shards frente a los 63,157 GB del BF16 original.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Nemotron 3 Nano, aunque no se detallan en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Inferencia acelerada en FP4 sobre GPUs NVIDIA Blackwell y Hopper mediante vLLM con `--quantization modelopt`.

## Casos de uso

- Servicio de generacion de texto en produccion con vLLM: el checkpoint se sirve directamente con `vllm serve ... --quantization modelopt --trust-remote-code` en GPUs Hopper o Blackwell, ocupando unos 19,3 GB de pesos, lo que permite desplegarlo en una sola GPU de gama alta.
- Despliegue en una unica GPU de 24 GB: al ocupar 19,326 GB en pesos, el modelo deja margen para cache KV en una RTX 4090 o similar, aunque la aceleracion FP4 nativa requiere Blackwell; en Hopper/Ada se ejecuta con el soporte de ModelOpt de vLLM.
- Evaluacion comparativa de cuantizaciones: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con KL y acuerdo top-1 frente a BF16 y Q4_K_M, util para decidir entre NVFP4 y GGUF en funcion del hardware.
- Prototipado de asistentes conversacionales: el tag `conversational` y el pipeline de text-generation permiten integrarlo en chat multi-turno con transformers.
- Investigacion sobre cuantizacion FP4: sirve como referencia reproducible de cuantizacion W4A16 con grupo 16 en un MoE hibrido Mamba-2 + atencion.
- Inferencia en entornos con memoria limitada: la reduccion de 63,157 GB a 19,326 GB facilita ejecutar un MoE de 30B en nodos con VRAM restringida.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en NVIDIA H200 con referencia PyTorch BF16 sobre WikiText-2, chat y texto held-out:

| Quant | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33+7 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16 | 19.326 | 0.026927 | 0.020997 | 0.029219 | 0.025714 | 93.20% | 33/33 + 7/7 |
| Stock llama.cpp Q4_K_M | GGUF | 24.515 | 0.026800 | 0.022320 | 0.033280 | 0.027467 | 93.01% | 31/33 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 19,3 GB solo en pesos; hay que sumar cache KV y overhead de runtime, por lo que se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de precision), GPUs Hopper (H100/H200) y Blackwell para aceleracion FP4 nativa.
- Cabe en consumer GPU: si en terminos de memoria (RTX 4090 de 24 GB), aunque la aceleracion FP4 nativa requiere Blackwell; en Ada se ejecuta con el soporte ModelOpt de vLLM.
- Opciones de despliegue: vLLM con `--quantization modelopt --trust-remote-code`; tambien transformers con `trust_remote_code`. No se menciona soporte GGUF para esta version NVFP4 (la comparativa usa un Q4_K_M GGUF separado de llama.cpp).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NVFP4 (esta ficha) | 30B totales, 3B activos | no disponible | W4A16 NVFP4, 19,326 GB | nvidia-nemotron-open-model-license | Hugging Face (217 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales, 3B activos | no disponible | BF16, 63,157 GB | nvidia-nemotron-open-model-license | Hugging Face (modelo base) |
| Stock llama.cpp Q4_K_M (GGUF) | 30B totales, 3B activos | no disponible | GGUF Q4_K_M, 24,515 GB | nvidia-nemotron-open-model-license | Referencia en la model card |

## Limitaciones y advertencias

- Es una cuantizacion: introduce divergencia respecto al BF16 (Mean KL 0,025714, acuerdo top-1 del 93,20%), por lo que no es equivalente bit a bit al modelo original.
- La aceleracion FP4 nativa requiere GPUs NVIDIA Blackwell; en Hopper se ejecuta con soporte ModelOpt, sin las ventajas completas de FP4.
- Licencia `nvidia-nemotron-open-model-license`: es una licencia propia de NVIDIA con terminos especificos; hay que revisar el enlace y los archivos NOTICE y MANIFEST antes de uso comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la informacion proporcionada.
- Requiere `trust_remote_code` y codigo personalizado (`nemotron_h`, `custom_code`), lo que implica revisar el codigo remoto antes de ejecutarlo.
- El repo tiene 0 likes y 217 descargas: es una publicacion reciente y de terceros (Xylolabs), no oficial de NVIDIA, por lo que conviene validar su reproducibilidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
