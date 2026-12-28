# Xylolabs/Ling-3.2-flash-GGUF

## Resumen

Ling-3.2-flash-GGUF es la publicacion de cuantizaciones GGUF del modelo base inclusionAI/Ling-3.2-flash, preparada por Xylolabs para su uso con llama.cpp. El modelo base es un modelo de generacion de texto de gran escala, con 563.946.483.520 parametros segun los metadatos del Hub, disenado para tareas conversacionales y compatible con endpoints.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de este tamano en hardware limitado mediante cuantizaciones que van de 264 GB (IQ3_M) a 599 GB (Q8_0), combinadas con offload parcial a CPU y sidecars MTP para decodificacion especulativa. Incluye datos de calidad (KL divergence frente a WikiText-2 y conjuntos de chat) y guias de ajuste a hardware concreto, desde una GPU de 24 GB hasta B300.

La model card indica que el modelo base soporta entradas de texto, imagen y video con una ventana de contexto de 1M tokens, aunque la cuantizacion GGUF esta orientada a generacion de texto con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base no detalla arquitectura en la informacion proporcionada; se mencionan sidecars MTP de capa 72) |
| Parametros totales | 563.946.483.520 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (modelo base, segun la model card) |
| Tipos de cuantizacion | IQ3_M, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q8_0, B200-RAM192 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp b13072+) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. La model card de la cuantizacion menciona sidecars MTP de capa 72 para decodificacion especulativa (`--spec-type draft-mtp`), lo que indica soporte de multi-token prediction. Los metadatos del Hub reportan 563.946.483.520 parametros totales.

Tampoco se detallan los datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La informacion disponible se centra en el proceso de cuantizacion: se ofrecen metricas de divergencia KL respecto al modelo original en WikiText-2, un conjunto de chat y un conjunto held-out, con valores de KL medio que van de 0.08702 (Q8_0) a 0.19750 (IQ3_M).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de entradas multimodales en el modelo base: texto, imagen y video (segun la model card).
- Ventana de contexto de 1M tokens en el modelo base.
- Decodificacion especulativa mediante sidecars MTP de capa 72 con llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion con llama.cpp desde la version b13072.
- Soporte de offload parcial: capas no expertas en GPU y expertos enrutados en RAM del host (`-ot 'exps=CPU'`).
- No se dispone de informacion sobre tool calling, agentes o modo thinking en la informacion proporcionada.

## Casos de uso

- Inferencia local de gran modelo con offload parcial: usar `llama-cli -hf Xylolabs/Ling-3.2-flash-GGUF:Q4_K_M -ngl 99 -ot 'exps=CPU' -c 4096` para ejecutar el modelo manteniendo las capas no expertas en GPU y los expertos enrutados en RAM, adecuado para hosts con 256 GB o mas de memoria.
- Despliegue en servidor con decodificacion especulativa: usar `llama-server` con `--spec-type draft-mtp` y sidecars MTP para acelerar la generacion; la model card reporta 1.25x de speedup en configuracion IQ3_M en CPU y 1.05x en B200-RAM192 sobre H200.
- Evaluacion de calidad de cuantizaciones: los datos de KL divergence por cuantizacion permiten elegir el equilibrio entre tamano y fidelidad al modelo original, por ejemplo Q5_K_M (415.23 GB, KL medio 0.09418) frente a IQ3_M (264.06 GB, KL medio 0.19750).
- Hosts con memoria limitada: la cuantizacion IQ3_M (264.06 GB) permite ejecutar el modelo en configuraciones con 256 GB de RAM o con una GPU de 24 GB mas 256 GB de RAM mediante offload parcial.
- Servidores de gran capacidad: en B300 (288 GB) la cuantizacion IQ3_M cabe en una sola GPU; en B200 (180 GB) se usa la variante B200-RAM192 (344.88 GB) con 192 GB de RAM del host.
- Integracion en pipelines de generacion de texto compatibles con endpoints: el tag endpoints_compatible y el formato GGUF permiten servirlo mediante llama-server como API compatible con clientes tipo OpenAI.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad de cuantizacion:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio |
|---|---:|---:|---:|---:|---:|
| Q4_K_M | 345.84 GB | 0.052324 | 0.249029 | 0.034438 | 0.11193 |
| IQ4_XS | 317.92 GB | 0.059013 | 0.256225 | 0.039121 | 0.11812 |
| Q5_K_M | 415.23 GB | 0.036748 | 0.218555 | 0.027223 | 0.09418 |
| IQ3_M | 264.06 GB | 0.126236 | 0.391846 | 0.074430 | 0.19750 |
| Q3_K_M | 286.54 GB | 0.097887 | 0.331764 | 0.058487 | 0.16271 |
| Q8_0 | 599.64 GB | 0.030200 | 0.208566 | 0.022288 | 0.08702 |
| B200-RAM192 | 344.88 GB | 0.069172 | 0.303341 | 0.043053 | 0.13852 |

Rendimiento de decodificacion especulativa con sidecars MTP:

| Sidecar | Tamano | IQ3_M CPU (b13361) | B200-RAM192 en H200 (b13072) |
|---|---:|---|---|
| Q4_K_M | 6.20 GB | 58.0% accept, 1.25x (4.03 -> 5.03) | 58.8% accept, 1.05x (14.35 -> 15.07) |
| Q8_0 | 10.07 GB | 58.6% accept, 1.24x (4.03 -> 4.99) | 60.8% accept, 1.01x (14.35 -> 14.48) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el tamano de las cuantizaciones va de 264.06 GB (IQ3_M) a 599.64 GB (Q8_0); hay que sumar espacio para la cache KV y el sidecar MTP (6.20 GB para Q4_K_M, 10.07 GB para Q8_0).
- GPU de 24 GB: cuantizacion IQ3_M con offload parcial y 256 GB o mas de RAM.
- H100 (80 GB): IQ3_M con 192 GB de RAM y offload parcial.
- NVIDIA H200 (141 GB): IQ3_M con 192 GB de RAM y offload parcial.
- B200 (180 GB): variante B200-RAM192 (344.88 GB) con 192 GB de RAM, contexto de 32K.
- B300 (288 GB): IQ3_M cabe en una sola GPU.
- Host con 256 GB de RAM: IQ3_M ocupa 245.9 GiB, muy justo en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) desde b13072+; decodificacion especulativa con `--spec-type draft-mtp`.
- Latencia y throughput: en IQ3_M en CPU, 4.03 tokens/s en decodificacion plana que suben a 5.03 con MTP; en B200-RAM192 sobre H200, 14.35 tokens/s que suben a 15.07 con MTP (1.05x).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La unica referencia disponible es el modelo base sin cuantizar inclusionAI/Ling-3.2-flash, del que esta publicacion es una cuantizacion GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs/Ling-3.2-flash-GGUF | 563.946.483.520 | 1M (modelo base) | MIT | GGUF |
| inclusionAI/Ling-3.2-flash (base) | no disponible | 1M | MIT | no disponible |

## Limitaciones y advertencias

- El modelo es muy grande (563.946.483.520 parametros); incluso la cuantizacion mas pequena (IQ3_M, 264.06 GB) requiere 256 GB o mas de RAM o GPU de gama profesional.
- Las cuantizaciones por debajo de 4.5 bits por peso (IQ3_M y Q3_K_M) estan destinadas a hosts con memoria limitada y presentan mayor degradacion: KL medio de 0.19750 y 0.16271 frente a 0.08702 de Q8_0.
- La model card advierte de que hay que mantener todos los shards juntos; el repositorio ocupa 2590.4 GB.
- La ventana de contexto de 1M tokens corresponde al modelo base; en llama.cpp hay que configurar la cache con `-c` y el ejemplo usa 4096, y en B200-RAM192 se documenta un ajuste a 32K.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la informacion proporcionada.
- La licencia MIT del modelo base permite uso comercial; la model card remite a LICENSE y NOTICE.
- La decodificacion especulativa con MTP solo aporta ganancias modestas en GPU de alta gama (1.01x-1.05x en H200) frente a CPU (1.24x-1.25x).
- No se han publicado resultados de benchmarks de tareas; la calidad se documenta solo mediante KL divergence.
- La informacion de la model card que menciona entradas de imagen y video esta marcada como verbatim del modelo base; no se detalla su soporte en la cuantizacion GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/MANIFEST
- B200-RAM192-FIT.json: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/B200-RAM192-FIT.json
- COMMAND-B200-RAM192.txt: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/COMMAND-B200-RAM192.txt
- LICENSE: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF/blob/main/NOTICE
