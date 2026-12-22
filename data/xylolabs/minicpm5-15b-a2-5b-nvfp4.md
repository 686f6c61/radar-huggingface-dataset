# Xylolabs/MiniCPM5-15B-A2.5B-NVFP4

## Resumen

MiniCPM5-15B-A2.5B-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits de punto flotante nativo de NVIDIA) del modelo openbmb/MiniCPM5-15B-A2.5B, realizada por Xylolabs. Se trata de un modelo de lenguaje de tipo Mezcla de Expertos (MoE) con 15.000 millones de parametros totales y 2.500 millones activos, disenado para generacion de texto conversacional y publicado bajo licencia Apache-2.0.

La relevancia de esta version radica en que reduce el peso del modelo a aproximadamente 10,28 GB repartidos en dos shards, manteniendo una fidelidad alta respecto al modelo original en BF16: la divergencia KL media en WikiText-2 es de 0,032656 y la coincidencia top-1 del 91,42%, con una tasa de acierto de 36/40 frente a 38/40 del BF16 en la comprobacion de respuestas. Esto permite desplegar un MoE de 15B en una unica GPU NVIDIA H200 con vLLM 0.35.0 y una ventana de contexto de 32.768 tokens, algo inviable en precision completa con ese presupuesto de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base MiniCPM5-15B-A2.5B, tipo `minicpm5_moe`) |
| Parametros totales | 15B (segun el nombre del modelo base) |
| Parametros activos | 2,5B (segun el nombre del modelo base) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (grupo de 16, `compressed-tensors`); pesos en FP4 y activaciones en W4A16 / W4A4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 10,28 GB en total); compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mezcla de Expertos con 27 capas MoE. La cuantizacion NVFP4 aplica FP4 por grupo de 16 a la MLP de la capa 0 y a los expertos compartidos y enrutados de las 27 capas MoE; las bloques de atencion, los embeddings, la `lm_head`, los routers y las normalizaciones permanecen en BF16/FP32. Esta mezcla de precisiones busca concentrar el ahorro de memoria en las matrices de mayor tamano (los expertos) sin degradar las componentes sensibles a la cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base; esos datos no aparecen en la model card proporcionada. La model card de la cuantizacion incluye evaluaciones de fidelidad frente al BF16 en WikiText-2, chat y texto reservado (held-out), con metricas de divergencia KL y coincidencia top-1.

## Capacidades

- Generacion de texto conversacional (la libreria y el pipeline son `text-generation` y la etiqueta incluye `conversational`).
- Razonamiento y generacion de codigo: no hay documentacion especifica en la model card, pero son capacidades habituales de la familia MiniCPM5; no disponible como dato verificado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue de un MoE de 15B en una sola GPU H200: la cuantizacion NVFP4 reduce el peso a 10,28 GB, lo que permite servir el modelo con vLLM 0.35.0 y `--max-model-len 32768 --max-num-seqs 64` sin necesidad de tensor parallelism.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para historiales largos de cliente y documentacion de soporte.
- Generacion de texto en produccion con requisitos de memoria ajustados: al ocupar aproximadamente 10,3 GB en disco y en VRAM, es adecuado para entornos donde el BF16 (unos 30 GB) no cabe en el presupuesto de memoria.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Evaluacion y prototipado de la familia MiniCPM5: al mantener una coincidencia top-1 superior al 91% respecto al BF16, sirve para validar pipelines antes de pasar a la version completa.
- Chatbots de dominio especifico con fine-tuning ligero: la licencia Apache-2.0 permite uso comercial y modificacion, y el formato `compressed-tensors` es compatible con el ecosistema transformers y vLLM.
- Inferencia en entornos con GPU Blackwell o Hopper: NVFP4 es un formato nativo de las GPU NVIDIA recientes, por lo que el modelo esta orientado a despliegues en H100, H200 o B200.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion frente al modelo BF16, medidos en NVIDIA H200 con PyTorch (`transformers 5.27.0`, W4A16):

| Metrica | Xylolabs NVFP4 |
|---|---|
| Tamano | 10,282 GB |
| WikiText-2 KL | 0,032656 |
| WikiText-2 top-1 | 91,42% |
| Chat KL | 0,073943 |
| Chat top-1 | 91,66% |
| Held-out KL | 0,033454 |
| Held-out top-1 | 91,77% |
| Answer check | 36/40 (BF16: 38/40) |

La model card menciona ademas resultados W4A4 de 37/40 en la comprobacion de respuestas, con detalles en `BENCHMARKS.md` y `accuracy-by-size.csv`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,3 GB solo para pesos en NVFP4; con cache KV y overhead de ejecucion, el despliegue de referencia se ha validado en una unica NVIDIA H200.
- GPU recomendadas: NVIDIA H200 (validada en la model card); por el formato NVFP4, se espera soporte en GPU Hopper y Blackwell (H100, B200), aunque solo H200 esta documentada.
- GPU de consumo: no disponible; NVFP4 requiere hardware NVIDIA con soporte nativo de FP4, por lo que no se garantiza su funcionamiento en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: vLLM 0.35.0 (comando documentado: `vllm serve Xylolabs/MiniCPM5-15B-A2.5B-NVFP4 --max-model-len 32768 --max-num-seqs 64`); tambien compatible con transformers. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-15B-A2.5B-NVFP4 | 15B totales / 2,5B activos | 32.768 | NVFP4 (10,28 GB) | Apache-2.0 | Hugging Face, vLLM 0.35.0 |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | 15B totales / 2,5B activos | no disponible | no disponible | Apache-2.0 | no disponible |

La comparativa se limita al modelo base y a esta cuantizacion; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: la coincidencia top-1 baja al 91,42-91,77% y la comprobacion de respuestas pasa de 38/40 a 36/40 respecto al BF16.
- El formato NVFP4 depende de hardware NVIDIA con soporte nativo de FP4; no es portable a GPU de consumo ni a aceleradores de otros fabricantes.
- No se documentan los idiomas soportados ni el comportamiento multilingue; no se debe asumir cobertura de espanol u otros idiomas.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no se deben asumir en produccion sin validacion.
- Riesgo de alucinacion: no disponible como dato especifico; aplica el riesgo general de los modelos de lenguaje.
- Sesgos conocidos: no disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio.
- El recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Guia de despliegue (Model Zoo): https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/accuracy-by-size.csv
