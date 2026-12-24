# Xylolabs/Qwen3-8B-NVFP4

## Resumen

Xylolabs/Qwen3-8B-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen3-8B de Alibaba, publicada por Xylolabs. El objetivo es reducir el peso del modelo a 6,40 GB manteniendo una divergencia KL baja respecto al modelo original en BF16, de modo que pueda servirse en GPUs con soporte de FP4 (como NVIDIA H200 o DGX Spark) con una perdida de calidad muy contenida.

La cuantizacion se ha realizado con ModelOpt y GPTQ con observacion (OBS) en grupos de 16 pesos, con escalas FP4 globales compartidas entre proyecciones fusionadas por vLLM. El modelo conserva la arquitectura y las capacidades del Qwen3-8B original (generacion de texto, razonamiento, codigo y modo think), pero esta pensado para despliegue en vLLM con el backend `modelopt_fp4`.

Es relevante ahora porque permite ejecutar un modelo de 8B parametros en precision FP4 nativa en hardware Blackwell, con un coste de memoria muy reducido y una degradacion medida y documentada mediante KL divergence y top-1 agreement frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-8B) |
| Parametros totales | 8B (modelo base Qwen/Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (segun el comando de vLLM de la model card) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), grupos de 16 pesos, GPTQ con OBS, escalas FP4 globales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,4 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-8B fijado en la revision `b968826d9c46dd6066d109eabc6255188de91218`. La cuantizacion se aplica con ModelOpt en formato NVFP4, usando GPTQ con observacion (OBS) y grupos de 16 pesos. Las proyecciones que vLLM fusiona comparten sus escalas FP4 globales, lo que permite servir el modelo con el backend `modelopt_fp4` sin reescalados adicionales por capa.

La model card documenta dos variantes de cuantizacion: W4A16 (pesos en FP4, activaciones en BF16) y W4A4 (pesos y activaciones en FP4). La variante W4A16 presenta una divergencia KL media de 0,03028 y un top-1 agreement del 93,73% frente a BF16; la W4A4 presenta una KL media de 0,08345 y un top-1 del 89,36%. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas no listados en la ficha).
- Razonamiento multi-paso y modo think (etiquetas think heredadas de Qwen3).
- Generacion de codigo y matematicas, segun las capacidades del Qwen3-8B base.
- Soporte de tool calling y function calling (heredado de Qwen3-8B).
- Capacidades de agente y razonamiento multi-paso.
- No se documentan capacidades de vision ni audio en esta cuantizacion.

## Casos de uso

- Despliegue en vLLM sobre NVIDIA H200 o DGX Spark: el modelo esta pensado para servirse con `vllm serve Xylolabs/Qwen3-8B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`, aprovechando el backend FP4 nativo de Blackwell.
- Atencion al cliente automatizada: con 32768 tokens de contexto, el modelo puede gestionar conversaciones multi-turno largas con historial extenso.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling permite integrarlo en flujos de revision y generacion de parches.
- Asistentes de razonamiento en produccion: el modo think permite tareas de analisis y resolucion de problemas con cadenas de razonamiento explicitas.
- Evaluacion de cuantizacion: util como referencia para comparar el impacto de NVFP4 frente a BF16 en tareas de generacion de texto y chat.
- Prototipado en entornos con VRAM limitada: el peso de 6,40 GB permite cargar el modelo en GPUs consumer con soporte de FP4 o mediante offload.
- Investigacion sobre cuantizacion de modelos: la model card incluye datos de KL divergence y top-1 agreement que sirven como benchmark reproducible.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente a BF16, no benchmarks estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,40 GB | 0,02869 | 0,02914 | 0,03302 | 0,03028 | 93,73% |
| Xylolabs NVFP4 (W4A4) | 6,40 GB | 0,07970 | 0,08170 | 0,08897 | 0,08345 | 89,36% |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 14,7 | 11,8 |
| BF16, NVIDIA H200 | - | 14,5 | 11,7 |
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 15,0 | 12,0 |
| BF16, NVIDIA DGX Spark | - | 14,5 | 11,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,40 GB de pesos en NVFP4, mas overhead de KV cache y activaciones; con contexto de 32768 tokens el consumo total depende de la configuracion de vLLM.
- GPU recomendadas: NVIDIA H200 y NVIDIA DGX Spark segun la model card; requiere hardware con soporte FP4 (familia Blackwell) para aprovechar la cuantizacion nativa.
- Cabe en GPU consumer: no disponible; no se documenta compatibilidad con RTX 4090 ni otras consumer.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (probado en vLLM 0.35.0rc1.dev499); no se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-NVFP4 | 8B | 32768 | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (BF16) | 8B | 32768 | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-8B (GGUF, AWQ, GPTQ) | 8B | variable | GGUF/AWQ/GPTQ | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una degradacion medible: KL media de 0,03028 en W4A16 y 0,08345 en W4A4, con top-1 agreement del 93,73% y 89,36% respectivamente.
- Requiere hardware con soporte FP4 (Blackwell) y vLLM con backend `modelopt_fp4`; no se documenta funcionamiento en otras plataformas.
- Los idiomas soportados no estan listados en la ficha; se heredan del Qwen3-8B base.
- Riesgo de alucinacion inherente al modelo base Qwen3-8B; la cuantizacion puede amplificarlo ligeramente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las notas de atribucion incluidas en el repo.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documentan sesgos especificos de esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3-8B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-NVFP4/blob/main/accuracy-by-size.csv
