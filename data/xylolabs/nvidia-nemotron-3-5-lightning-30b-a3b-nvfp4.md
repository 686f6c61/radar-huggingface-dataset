# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 es una cuantizacion mixta NVFP4/FP8 del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, publicada por Xylolabs el 13 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. El modelo base es un transformer hibrido de NVIDIA con arquitectura `nemotron_h` (bloques Mamba-2 combinados con atencion) y un diseno Mixture-of-Experts de 30B parametros totales con 3B activos, segun la nomenclatura del identificador.

La relevancia de esta version reside en la reduccion de huella: los pesos pasan de 65,827 GB en BF16 a 21,546 GB en 5 shards de safetensors en formato ModelOpt, lo que permite servirlo en una GPU de 32 GB con una ventana de contexto de 32K (la cache de un contexto de 32K ocupa 0,2 GB adicionales). El compromiso de calidad medido frente a la referencia BF16 se situa en una divergencia KL media de 0,027956 (W4A16+W8A8) y 0,024809 (W4A16+W8A16), con una coincidencia top-1 del 93,03% y 93,39% respectivamente.

Se distribuye bajo OpenMDW-1.1, la misma licencia que el modelo base, y esta pensada para despliegue en produccion sobre GPU NVIDIA Blackwell o Hopper mediante vLLM con `--quantization modelopt`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (hibrida Mamba-2 + atencion, Mixture-of-Experts segun nomenclatura del modelo base) |
| Parametros totales | 30B (segun identificador; recuento sin verificar) |
| Parametros activos | 3B (segun identificador; recuento sin verificar) |
| Longitud de contexto | 32K documentada en la seccion de hardware de la model card |
| Tipos de cuantizacion | NVFP4 (grupo-16, W4A16) para expertos MoE enrutados y compartidos y la mayoria de proyecciones Mamba-2; FP8 (W8A8 / W8A16) como variante alternativa; atencion, routers, embeddings, normas y `lm_head` en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiqueta `other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors en formato ModelOpt, 5 shards, 21,546 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `nemotron_h` de NVIDIA, que segun la model card combina capas Mamba-2 (state space models) con atencion y un diseno Mixture-of-Experts que reparte el computo entre expertos enrutados y un experto compartido. La cuantizacion de Xylolabs aprovecha esa estructura: aplica FP4 de grupo 16 a los expertos MoE y a la mayoria de proyecciones Mamba-2, mientras que mantiene en BF16/FP32 las partes sensibles a la precision (atencion, routers, embeddings, normas y cabeza de salida). Esto explica que solo el 32,7% del peso original se conserve a 16 bits o mas sin degradar significativamente la distribucion de salida.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO, porque la model card de esta publicacion cubre unicamente el proceso de cuantizacion. El metodo de cuantizacion se apoya en el flujo de ModelOpt de NVIDIA y en la herramienta `tensix-bfp-gptq` de Xylolabs, y la evaluacion de precision se realizo en una H200 con PyTorch BF16 como referencia, comparando divergencia KL y acuerdo top-1 sobre WikiText-2, conversacion y texto reservado.

## Capacidades

- Generacion de texto conversacional, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y codigo: capacidades heredadas del modelo base Nemotron, aunque no se detallan tareas especificas en la model card de la cuantizacion.
- Capacidades multilingues: no documentadas en esta publicacion.
- Tool calling y function calling: no documentado en esta publicacion.
- Uso en agentes: la model card incluye un flujo de "quickstart con agentes" para que un agente de programacion sirva el modelo en vLLM, lo que indica compatibilidad con despliegue automatizado, no necesariamente capacidades de agente nativas.
- Modo de razonamiento explicito, vision o audio: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con el servicio de inferencia de Hugging Face.
- Despliegue optimizado: soporte nativo de `--quantization modelopt` en vLLM sobre GPU Blackwell y Hopper.

## Casos de uso

- Servicio de chat en produccion sobre una unica GPU de 32 GB: el modelo cabe con 21,5 GB de pesos y 0,2 GB de cache KV para 32K de contexto, lo que permite atender conversaciones multi-turno reales sin fragmentar el despliegue entre varias GPU.
- Sustitucion de un modelo BF16 en entornos con restriccion de memoria: reducir de 65,827 GB a 21,546 GB abilita instalar el modelo en una RTX 5090, una L40S de 48 GB o una RTX 6000 Ada, manteniendo un 93% de coincidencia top-1 con la referencia.
- Asistentes de codigo integrados en editores: vLLM expone una API compatible con OpenAI que se conecta con extensiones tipo Continue o Cline; la ventana de 32K cubre repositorios medianos con contexto de archivos.
- Procesado de documentos largos y resumenes: 32K tokens de contexto permiten ingerir informes, contratos o articulos extensos en una sola pasada, util para pipelines de extraccion de informacion.
- Despliegue como backend de agentes automatizados: el modelo se sirve mediante vLLM y puede consumirse desde frameworks de agentes, aunque no hay documentacion de tool calling nativo en esta publicacion.
- Evaluacion comparativa de tecnicas de cuantizacion: los CSV y graficas publicados (`accuracy-by-size.csv`, `accuracy-mean-kl-dark.png`) sirven para investigar el equilibrio precision-memoria en cuantizacion FP4 de modelos MoE hibridos.
- Prototipado local en estaciones de trabajo con GPU Blackwell: al ser un checkpoint ModelOpt compatible con vLLM, permite iterar rapido en tareas de generacion sin depender de un cluster A100/H100.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16 (PyTorch en H200). No hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion proporcionada.

| Variante | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Media KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16+W8A8 | 21,546 | 0,031067 | 0,023407 | 0,029395 | 0,027956 | 93,03% |
| Xylolabs NVFP4 | W4A16+W8A16 | 21,546 | 0,027920 | 0,020941 | 0,025566 | 0,024809 | 93,39% |
| Referencia BF16 | 16-bit | 65,827 | - | - | - | 0 (referencia) | 100% |

La variante W4A16+W8A16 obtiene sistematicamente menor divergencia KL (0,024809 frente a 0,027956) con el mismo tamano de checkpoint, lo que convierte esa configuracion en la opcion preferida salvo que se necesite el rendimiento adicional de las activaciones en 8 bits.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 21,546 GB y la cache KV de un contexto de 32K anade 0,2 GB. Contando los buffers de vLLM, la model card recomienda planificar una GPU de 32 GB.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 5090, RTX PRO 6000 Blackwell) y Hopper (H100, H200). La model card indica explicitamente "on NVIDIA Blackwell or Hopper GPUs".
- GPU consumer: si cabe en GPU de consumo con al menos 32 GB de VRAM; en tarjetas de 24 GB no encaja sin particionar el despliegue o reducir el contexto.
- Opciones de despliegue: vLLM con el flag `--quantization modelopt`, que es la ruta documentada. TGI, llama.cpp y Ollama no aparecen soportados en la informacion proporcionada, porque el formato ModelOpt NVFP4 no es GGUF.
- Latencia y throughput: no disponibles en la model card; el detalle se remite a `BENCHMARKS.md`.
- Almacenamiento: 5 shards de safetensors que suman 21,6 GB en el repositorio de Hugging Face.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a parametros estructurales del propio base y su version sin cuantizar.

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 (Xylolabs) | 30B totales / 3B activos | 32K | 21,546 GB | OpenMDW-1.1 | Hugging Face (488 descargas) |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | 32K | 65,827 GB | OpenMDW-1.1 | Hugging Face (modelo base oficial) |
| Otras cuantizaciones del mismo base (FP8, int4) | no disponible | no disponible | no disponible | OpenMDW-1.1 (heredada) | no disponible en la informacion |

No se han encontrado en la informacion proporcionada modelos comparables de otros autores con la misma arquitectura hibrida Mamba-2 + MoE, por lo que se recomienda consultar el CSV `accuracy-by-size.csv` del repositorio para contrastar con cuantizaciones del base.

## Limitaciones y advertencias

- Perdida de calidad no nula frente a BF16: incluso la mejor variante mantiene un 6,61% de desacuerdo top-1 y una KL media de 0,0248, lo que puede notarse en tareas de razonamiento largo o codigo de baja probabilidad.
- Solo se ha validado en H200 con PyTorch BF16 como referencia; no hay datos de fidelidad sobre otras GPU ni sobre distribuciones en produccion.
- La licencia OpenMDW-1.1 puede incluir clausulas adicionales al texto estandar de la licencia del modelo base; conviene revisar `LICENSE`, `NOTICE` y `MANIFEST` antes de uso comercial.
- El recuento de parametros (30B totales / 3B activos) procede del identificador del modelo y esta marcado como no verificado por Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Los datos de idiomas soportados no estan documentados, por lo que no se garantiza comportamiento multilingue.
- No hay documentacion en la model card sobre sesgos conocidos, alucinacion, tool calling o modo de razonamiento; estas propiedades dependen del modelo base y no se han reevaluado tras la cuantizacion.
- El despliegue depende de la version de vLLM con soporte de `--quantization modelopt`; versiones anteriores no cargaran el checkpoint.
- Se trata de un repost de terceros (Xylolabs, 0 likes, 488 descargas), no de una publicacion oficial de NVIDIA; las actualizaciones del modelo base no se propagaran automaticamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Modelo base oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas de precision: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
