# Xylolabs/Qwen3-30B-A3B-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-NVFP4 es una cuantizacion NVFP4 (formato FP4 de cuarta generacion de NVIDIA, implementado via NVIDIA ModelOpt con el esquema W4A16) del modelo Qwen3-30B-A3B de Alibaba Qwen. El modelo base es un transformer MoE con aproximadamente 30 000 millones de parametros totales y en torno a 3000 millones activos por token, disenado para generacion de texto, razonamiento, codigo y conversacion multilingue. Esta version cuantizada pesa 18,09 GB repartida en cuatro shards safetensors.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue mucho mas compacta que el modelo BF16 original, con una divergencia KL media de 0,03130 y un 93,50 % de coincidencia top-1 respecto al BF16 en las ventanas de evaluacion del autor. Segun la model card, los pesos ocupan 18,1 GB y la cache KV para 32K de contexto 3,2 GB, por lo que el despliegue completo cabe en una GPU de 32 GB, como una NVIDIA DGX Spark, ejecutandose en vLLM con el backend de cuantizacion `modelopt_fp4`.

La cuantizacion se aplica a las 48 capas decoder MoE (192 lineares de atencion y 18 432 lineares expertos), mientras que los 48 routers (`mlp.gate`), embeddings, normas y `lm_head` permanecen en BF16. La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_moe`) con cuantizacion NVFP4 W4A16 |
| Parametros totales | ~30B (modelo base Qwen3-30B-A3B; recuento no verificado en esta ficha) |
| Parametros activos | ~3B (modelo base MoE; no verificado) |
| Longitud de contexto | 32 768 tokens (configuracion recomendada en la model card; el modelo base soporta hasta 32K de forma nativa) |
| Tipos de cuantizacion | NVFP4 W4A16 con OBS/GPTQ via NVIDIA ModelOpt; routers, embeddings, normas y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,094 GB totales) |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B es un transformer de mezcla de expertos (MoE) con mas de 100 expertos y activacion de un subconjunto reducido por token; el checkpoint derivado conserva exactamente esa topologia y solo sustituye los pesos de los lineares internos de atencion y de los expertos por versiones cuantizadas en NVFP4. La cuantizacion se hace con ModelOpt en modo `W4A16_NVFP4`: los pesos se almacenan en 4 bits con escalas de grupo NVFP4, mientras que las activaciones se mantienen en BF16. Se aplica OBS/GPTQ sobre las 48 capas MoE (192 lineares de atencion y 18 432 lineares expertos). Los routers `mlp.gate` (48 unidades), los embeddings, las capas de normalizacion y la cabeza de salida `lm_head` no se cuantizan y permanecen en BF16 para preservar la precision en la seleccion de expertos y en la proyeccion final.

El proceso de cuantizacion no modifica los pesos del checkpoint original `Qwen/Qwen3-30B-A3B` (commit `ad44e777bcd1`). La model card documenta el 22 de diciembre de 2026 que los cuatro shards fueron reemplazados para que las capas que vLLM fusiona compartan una unica escala; no se describe ningun entrenamiento adicional, fine-tuning, RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas heredados del modelo base Qwen3-30B-A3B.
- Conversacion multi-turno y modo conversacional (`pipeline_tag: text-generation`, etiquetas `conversational`).
- Capacidades multilingues: la model card no especifica la lista, pero Qwen3 cubre decenas de idiomas en su documentacion original (no verificado en esta ficha).
- Compatible con el servidor vLLM mediante `--quantization modelopt_fp4`; la model card propone el uso con agentes de codigo que lancen el modelo directamente.
- Soporte de tool calling y function calling: heredado del modelo base Qwen3 (no detallado en la model card de esta cuantizacion).

## Casos de uso

- Despliegue en GPU compacta (32 GB): el modelo ocupa 18,1 GB de pesos mas 3,2 GB de cache KV para 32K de contexto, por lo que puede servirse integro en una NVIDIA DGX Spark o en una GPU de 32 GB sin offload obligatorio.
- Atencion al cliente automatizada: la ventana de 32K tokens permite mantener conversaciones multi-turno con historial extenso, lo que reduce el numero de recortes y perdidas de contexto en sesiones largas.
- Asistente de programacion local con Tool Calling: el modelo base Qwen3 soporta function calling, de modo que esta cuantizacion puede integrarse en pipelines de agentes que ejecuten herramientas y codigo en un servidor propio.
- Razonamiento en servidor dedicado o periferico: funciones mixtas de chat y analisis documental sobre lotes de hasta 32K tokens, con un coste de memoria inferior al BF16 original.
- Prototipado rapido de aplicaciones de agentes: la model card incluye un prompt listo para que un agente de codigo lance `vllm serve Xylolabs/Qwen3-30B-A3B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`, lo que facilita pruebas reproducibles.
- Evaluacion de impacto de cuantizacion: los datos de divergencia KL y coincidencia top-1 respecto a BF16 permiten comparar el comportamiento de la cuantizacion NVFP4 frente a alternativas como FP8 o GPTQ en tareas concretas.
- Analisis de codigo y generacion de pruebas: el modelo base Qwen3-30B-A3B rinde bien en tareas de codigo; la cuantizacion W4A16 preserva calidad suficiente (perplejidad 12,8 frente a 12,5 de BF16 en WikiText-2) para generacion de codigo en produccion interna.
- Despliegue en entornos con memoria restringida: 18,09 GB frente a los aproximadamente 60 GB del BF16 reduce el coste de alojamiento y permite compartir la GPU con otros servicios.

## Benchmarks y rendimiento

La model card publica diversa informacion de calidad respecto al BF16 en ventanas de 512 tokens (80 ventanas de WikiText-2, 39 de chat y 40 held-out), aplicando las escalas de peso que usa vLLM:

| Metrica | Valor |
|---|---|
| Tamano | 18,09 GB |
| KL WikiText-2 | 0,03297 |
| KL Chat | 0,03133 |
| KL Held-out | 0,02961 |
| KL media | 0,03130 |
| Coincidencia top-1 | 93,50 % |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Configuracion | Cuantizacion | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---|---|
| Xylolabs NVFP4 | weights only | 12,8 | 10,2 |
| BF16 | - | 12,5 | 10,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para el resto de cuantizaciones y numeros brutos.

## Requisitos de hardware

- VRAM para inferencia: 18,1 GB de pesos mas 3,2 GB de cache KV para un contexto de 32K tokens; con los buffers de vLLM se recomienda una GPU de 32 GB. La model card indica `--gpu-memory-utilization 0.8` en DGX Spark, donde CPU y GPU comparten memoria.
- GPUs recomendadas: NVIDIA DGX Spark (validada en la model card); en general, GPU Blackwell con soporte NVFP4 nativo. En arquitecturas previas, el rendimiento de kernels NVFP4 puede degradarse o requerir emulacion.
- Cabe en GPU consumer de gama alta (24-32 GB), como RTX 4090 o RTX 5090, siempre que el backend vLLM soporte NVFP4 en esa arquitectura.
- Opciones de despliegue: vLLM (con `--quantization modelopt_fp4`) es la ruta documentada oficialmente; no se confirma soporte en llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible. La model card solo indica que el ejemplo de vLLM arranca en `vllm 0.35.0rc1.dev1031` sobre una DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-NVFP4 | ~30B / ~3B | 32 768 | NVFP4 W4A16 | Apache 2.0 | 18,09 GB en 4 shards; KL media 0,03130 frente a BF16 |
| Qwen/Qwen3-30B-A3B (BF16) | ~30B / ~3B | 32 768 nativos | BF16 | Apache 2.0 | Modelo base; perplejidad 12,5 en WikiText-2 segun la model card |
| Otras cuantizaciones de Qwen3-30B-A3B (FP8, GPTQ, AWQ) | ~30B / ~3B | 32 768 | FP8 / 4 bits | Apache 2.0 | La model card referencia `accuracy-by-size.csv` para comparar; no disponible el detalle |

Los datos de comparativa detallados frente a cuantizaciones alternativas no se han publicado de forma agregada en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion NVFP4 reduce la precision numerica: la coincidencia top-1 con BF16 es del 93,5 %, de modo que aproximadamente el 6,5 % de las generaciones divergen respecto al modelo original.
- Los kernels NVFP4 dependen de GPU NVIDIA con soporte nativo (Blackwell, DGX Spark); en hardware anterior el rendimiento puede ser muy inferior o no estar soportado por vLLM.
- Los shards fueron reemplazados el 22 de diciembre de 2026 para que las capas que vLLM fusiona compartan escala; hay que volver a descargar si se usaba una copia anterior.
- La model card no especifica la lista de idiomas soportados ni datos de sesgo o alucinacion; se heredan los del modelo base Qwen3-30B-A3B, no auditados en esta ficha.
- Licencia Apache 2.0, sin restricciones adicionales para uso comercial por parte de este autor; las obligaciones del modelo base se mantienen (atribucion y NOTICE).
- El alcance del recuento de parametros no esta verificado; los tamanos se basan en la nomenclatura del modelo base y en el repo (18,094 GB, 4 shards).
- Contexto recomendado en la model card: 32 768 tokens; superar ese limite requiere ampliar la cache KV y el presupuesto de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-30b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio del proyecto Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks y numeros brutos: BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo
- Graficas de precision: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/resolve/main/accuracy-top1-dark.png
