# Xylolabs/Ora-BF16-NVFP4

## Resumen

Ora-BF16-NVFP4 es una version cuantizada en ModelOpt NVFP4 (formato FP4 E2M1) del modelo Amazon-FAR/Ora-BF16, un vision-language-action (VLA) de 9B parametros disenado para controlar dos brazos roboticos a 30 Hz razonando en lenguaje natural. La cuantizacion la ha realizado Xylolabs sobre la revision `88b958391a` del modelo base, dejando intactos el encoder de vision, los embeddings, la cabeza de salida, las normas y el tokenizador de acciones de Ora, y cuantizando las 248 proyecciones lineales del decodificador de texto en 32 capas con NVFP4 de grupo 16.

El modelo base deriva de Qwen3.5-9B y se distribuye como policy en BF16 con procesador de camara y tokenizadores de texto y accion. Esta variante NVFP4 reduce el peso a 8,94 GB, lo que permite servirla en vLLM con una ventana de 32 768 tokens sobre una GPU de 16 GB dedicada, y estan documentados los resultados de fidelidad frente a BF16 (KL medio de 0,03029 y 91,58 % de acuerdo top-1 en 159 ventanas de evaluacion).

Es relevante ahora porque combina un modelo de robotica VLA de codigo abierto con una cuantizacion de 4 bits lista para produccion en vLLM, algo habitual ya en LLM y VLM pero todavia poco comun en politicas roboticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language-action basada en Qwen3.5-9B, con encoder de vision y decodificador de texto en 32 capas |
| Parametros totales | 9B (indicado en la model card del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32 768 tokens (valor usado en el ejemplo de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 E2M1 con grupos de 16 en las 248 proyecciones lineales del decodificador; pesos del encoder de vision, `embed_tokens`, `lm_head`, normas y tokenizador de acciones sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo es una policy VLA multimodal: un encoder de vision con 333 tensores y un decodificador de texto/acciones de 32 capas, ambos en BF16 en el modelo original. Admite entrada imagen-texto y genera texto y tokens de accion que controlan dos brazos roboticos a 30 Hz. El pipeline declarado en Hugging Face es `image-text-to-text`.

La cuantizacion de Xylolabs convierte las 248 proyecciones lineales del decodificador a NVFP4 con escala de grupo 16, calibr\\ada sobre un corpus multilingue de texto, codigo y chat de 128x512 sin solapamiento con los conjuntos de evaluacion, manteniendo las capas fusionables de vLLM con una unica escala compartida. Los pesos del encoder de vision, `embed_tokens`, `lm_head`, las normas y el tokenizador de acciones de Ora permanecen sin modificar. El aviso del 2026-12-23 indica que ambos shards de pesos y la configuracion fueron corregidos. No se documentan detalles del entrenamiento original (tokens, RLHF/DPO, datos de robotica) en el material disponible.

## Capacidades

- Razonamiento en lenguaje natural seguido y generacion de texto conversacional.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Generacion de acciones discretizadas para control robotico mediante el tokenizador de acciones de Ora.
- Control simultaneo de dos brazos roboticos a 30 Hz con el modelo base.
- Inferencia cuantizada NVFP4 compatible con vLLM mediante `--quantization modelopt_fp4`.
- Soporte de ventana de 32K tokens en el script de ejemplo.
- Sin datos de tool calling, agentes multi-paso, modo thinking, vision adicional ni audio en la informacion disponible.

## Casos de uso

- Despliegue de una policy VLA en una GPU de 16 GB: el peso ocupa 8,9 GB y la cache de 32K otros 1,1 GB, por lo que cabe junto con los buffers de vLLM en un acelerador consumer o de gama media para laboratorios de robotica.
- Servicio de inferencia con vLLM para prototipos de brazos roboticos: se lanza con `vllm serve Xylolabs/Ora-BF16-NVFP4 --quantization modelopt_fp4 --max-model-len 32768` y se consumen las salidas de texto y de tokens de accion.
- Integracion en pipelines de simulacion o teleoperacion donde el modelo sirve de policy de referencia en BF16 cuantizado y debe aceptar una ventana de 32K para incluir historial de episodios.
- Evaluacion de fidelidad de cuantizacion frente a BF16: la model card publica KL y acuerdo top-1 frente a BF16, util como linea base al probar nuevos calibradores o esquemas de cuantizacion sobre la misma policy.
- Alimentacion de un agente de codigo o un sistema que orquesta la policy via API: el modelo expone el endpoint compatible de vLLM y admite peticiones con imagen y texto.
- Despliegue en NVIDIA DGX Spark u otros equipos con memoria compartida GPU-CPU: se recomienda `--gpu-memory-utilization 0.8` para dejar margen a la CPU.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a BF16 (KL y acuerdo top-1 sobre 80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens, usando las escalas de peso que aplica vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8,94 GB | 0,03203 | 0,03210 | 0,02674 | 0,03029 | 91,58 % |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Modelo servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 22,6 | 696,3 |
| BF16 | - | 22,3 | 681,0 |
| Xylolabs NVFP4 (con activaciones 4 bits) | - | 22,5 | 730,6 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K ni evaluaciones roboticas) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 8,9 GB de pesos; 1,1 GB de cache para 32K de contexto; prever ~16 GB de GPU contando buffers de vLLM.
- GPU recomendada segun el autor: NVIDIA DGX Spark (memoria compartida con la CPU, motivo del `--gpu-memory-utilization 0.8`).
- Cabe en GPU consumer que mida al menos 16 GB de VRAM; no se ofrecen cifras de latencia ni throughput.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (version validada 0.35.0rc1.dev499). El autor no menciona llama.cpp, TGI ni Ollama, y el formato NVFP4 de ModelOpt no es GGUF.
- La cuantizacion NVFP4 requiere aceleracion FP4 en el hardware; en GPUs sin soporte FP4 el modelo puede servirse, pero el throughput se desconoceria y no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/quant | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs Ora-BF16-NVFP4 | 9B | 32 768 | NVFP4 (weights only) | Apache 2.0 | Hugging Face, 210 descargas, 0 likes |
| Amazon-FAR/Ora-BF16 | 9B | no disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Qwen3.5-9B | 9B | no disponible | BF16 y otras | no disponible | Hugging Face |

No se dispone de otros VLA comparables con datos detallados en la informacion proporcionada; la comparacion se limita al modelo base del que deriva.

## Limitaciones y advertencias

- La cuantizacion NVFP4 degrada la policy: KL medio de 0,03029 y 91,58 % de acuerdo top-1 frente a BF16, ademas de un aumento de perplejidad held-out de 681,0 a 696,3.
- La evaluacion de cuantizacion se ha hecho sobre texto (WikiText-2, chat y ventanas held-out), no sobre tareas roboticas; no hay garantias publicadas de que la policy ejecute bien las acciones en el robot.
- El aviso del 2026-12-23 indica que los pesos anteriores estaban corregidos en configuracion y escalas; descargas previas deben repetirse.
- El codigo de entrenamiento, el paper y la infraestructura de RL de Ora estaban "coming soon" en la model card base.
- Los idiomas soportados no se declaran; el corpus de calibracion se describe como multilingue, pero no se especifican idiomas.
- Licencia Apache 2.0, compatible con uso comercial, con la obligacion de conservar el LICENSE y el NOTICE del modelo base.
- No hay datos de sesgos ni de tasas de alucinacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision base `88b958391a`: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Guia de servicio: https://modelzoo.xylolabs.com/m/ora-bf16-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de Amazon FAR: https://github.com/amazon-far/Ora
- README de uso de Ora: https://github.com/amazon-far/Ora#usage
- Web del proyecto: https://ora-omni.github.io
- Demo en Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
