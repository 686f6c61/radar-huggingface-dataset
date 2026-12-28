# Xylolabs/gemma-4-31B-Tensix-BFP8

## Resumen

Xylolabs/gemma-4-31B-Tensix-BFP8 es una cuantizacion especializada de google/gemma-4-31B en formato block floating point empaquetado en tiles para los aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole), preparada para ejecutarse con tensix-runner. El modelo base es un modelo multimodal de entrada de imagen y texto (pipeline image-text-to-text) de 31 mil millones de parámetros. Xylolabs, proyecto comunitario independiente no afiliado a Tenstorrent Inc., publica los pesos en dos variantes: BFP8 (atención y MLP en bfloat8_b, resto en bf16) y BFP4 (MLP en bfloat4_b, atención en bfloat8_b, resto en bf16).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31B en hardware NPU de Tenstorrent con cuantizacion de bloque verificada frente al modelo de referencia en BF16. La variante BFP8 declara un error KL medio de 0,00154 frente a BF16 sobre 8.184 posiciones en inglés y coreano (WikiText-2 y Wikipedia coreana), y la BFP4 declara 0,02813 sobre el mismo conjunto de evaluación. Los pesos se distribuyen empaquetados en tiles y requieren el stack tensix-runner junto con tensix-kernels; no son pesos GGUF ni safetensors estándar de transformers, por lo que su uso está restringido a este entorno de inferencia.

La licencia del paquete es Apache 2.0, con los cambios listados en el archivo NOTICE. El modelo base google/gemma-4-31B se referencia como origen de la cuantizacion, y el repositorio ocupa 58,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base google/gemma-4-31B; los pesos se distribuyen en formato block floating point empaquetado en tiles Tensix (bfloat8_b y bfloat4_b) |
| Parametros totales | 31B segun el nombre del modelo base; el recuento no esta verificado en el repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (se cita una cache para 32K contexto en el model card; no se especifica el maximo oficial) |
| Tipos de cuantizacion | BFP8: atencion y MLP en bfloat8_b, resto en bf16; BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | Tiles Tensix empaquetados (bfp8-packed, bfp4-packed); se pueden desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de google/gemma-4-31B realizada por Xylolabs mediante block floating point con empaquetado en tiles para el formato de datos de los nucleos Tensix. No se trata de un entrenamiento nuevo, sino de una transformacion post-entrenamiento de los pesos del modelo base: la atención y el MLP se almacenan en bfloat8_b o bfloat4_b segun la variante, y el resto de los tensores permanece en bf16. Los pesos resultantes se organizan en tiles para reducir la sobrecarga de conversion durante la ejecucion en tt-metal/ttnn/tt-forge.

El model card no detalla el proceso de calibracion ni los datos empleados para la cuantizacion; solo reporta la calidad numerica frente al modelo BF16 mediante la divergencia KL media sobre 8.184 posiciones de WikiText-2 y Wikipedia coreana (0,00154 para BFP8 y 0,02813 para BFP4). El paquete no incluye plantilla de chat: el autor lo describe como modelo pretrained sin chat template. No hay informacion en la model card sobre datos de entrenamiento del modelo base, uso de RLHF/DPO ni innovaciones arquitectonicas propias del modelo cuantizado.

## Capacidades

- Generacion de texto autoregresiva en el path de texto (el model card reporta resultados de tg128 y tg512 en el path de texto).
- Procesamiento multimodal de entrada de imagen y texto segun el pipeline declarado (image-text-to-text).
- Ejecucion con kernels trazados y paralelismo tensorial (TP1, TP2, TP4) en chips Tenstorrent Blackhole y Wormhole.
- Inferencia por lotes de 1 con decodificacion simple (batch 1, plain decode) en las medidas publicadas.
- Sin plantilla de chat incluida: requiere proporcionar el prompt con el formato adecuado manualmente.
- No se declara soporte de tool calling, function calling, modo razonamiento ni agentes en la informacion disponible.

## Casos de uso

- Evaluacion y desarrollo en NPU Tenstorrent: ejecutar un modelo multimodal de 31B sobre Blackhole o Wormhole con tensix-runner permite validar prototipos de inferencia en hardware alternativo a GPU, con las cifras de throughput y energia publicadas en el model card.
- Inferencia de baja energia en black hole: las medidas indican 4,585 J/token a 83,6 W en un chip con BFP4 y 6,559 J/token a 152,6 W con BFP8 en dos chips, lo que es adecuado para despliegues donde el consumo importa.
- Despliegue de alto throughput en cuatro chips: con BFP4 en TP4 se miden 1.444,11 tok/s en pp512 y 44,55 tok/s en tg512 sostenido, util para servir peticiones en un entorno de clúster NPU.
- Investigacion sobre cuantizacion block floating point: comparar BFP4 y BFP8 con la divergencia KL publicada (0,02813 y 0,00154) frente a BF16 permite estudiar la degradacion por cuantizacion en modelos multimodales de 31B.
- Evaluacion de paridad de decodificacion: el model card reporta paridad 32/32 greedy (0,999993) en BFP4 TP1 y 31+1/32 en configuraciones TP2/TP4, util para tests de regresion de implementaciones.
- Integracion en pipelines de imagen y texto: el pipeline image-text-to-text declarado permite construir aplicaciones de descripcion de imagenes o VQA sobre el modelo base, sujeto a las limitaciones de chat template del paquete.
- Pruebas de contexto largo: con 32K contexto, BFP8 requiere al menos cuatro chips Blackhole (67,5 GB con cache) y BFP4 al menos dos (57,1 GB), util para experimentar con prompts extensos.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole p300c a 180 W TDP, decodificacion trazada con `--kernels`, batch 1, `max_seq=4224`, path de texto:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| bfp4-packed | 1 | 696,48 | 17,27 | 16,22 | 18,23 | 83,6 | 4,585 | 32/32 greedy (0,999993) |
| bfp4-packed | 2 (TP2) | 1.321,09 | 30,07 | 28,04 | 31,08 | 157,1 | 5,055 | 31+1/32 greedy (0,999991) |
| bfp8-packed | 2 (TP2) | 679,21 | 22,39 | 21,36 | 23,27 | 152,6 | 6,559 | 32/32 greedy (0,999992) |
| bfp4-packed | 4 (TP4) | 1.444,11 | 40,57 | 38,88 | 44,55 | 277,1 | 6,221 | 31+1/32 greedy (0,999991) |
| bfp8-packed | 4 (TP4) | 741,92 | 30,13 | 28,30 | 34,78 | 278,9 | 8,019 | 31+1/32 greedy (0,999992) |

Calidad frente a BF16 (KL media sobre 8.184 posiciones, WikiText-2 test y Wikipedia coreana):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| bfp4-packed | 27,537 | 0,02813 |
| bfp8-packed | 37,941 | 0,00154 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Chips Tenstorrent Blackhole (p300c) y Wormhole; cada Blackhole tiene 32 GB.
- bfp8-packed: 37,941 GB empaquetado; con cache para 32K contexto (29,5 GB) requiere 67,5 GB y al menos cuatro chips. Con 4.096 tokens funciono en dos chips.
- bfp4-packed: 27,537 GB empaquetado; con cache requiere 57,1 GB y al menos dos chips. Con 4.096 tokens funciono en un chip.
- Paralelismo: TP1, TP2 y TP4 medidas (TT-QuietBox 2 con chips Blackhole p300c a 180 W TDP).
- Despliegue: tensix-runner (version de referencia v0.3.0 de tensix-kernels) y stack tt-metal/ttnn/tt-forge; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks (pp512 de 679,21 a 1.444,11 tok/s; tg128 de 16,22 a 40,57 tok/s segun configuracion).
- No cabe en GPU consumer: el modelo esta empaquetado para Tensix y no se distribuye en formatos GGUF o safetensors estandar ejecutables en GPUs de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-Tensix-BFP8 | 31B (no verificado) | 32K citado en cache | apache-2.0 | Hugging Face, tensix-runner | Cuantizacion block floating point para NPU Tensix; dos variantes BFP8 y BFP4 |
| google/gemma-4-31B | 31B (no verificado) | no disponible | no disponible | Hugging Face | Modelo base multimodal image-text-to-text; la model card del paquete no reproduce su licencia |
| Xylolabs/gemma-4-31B-Tensix-BFP4 | 31B (no verificado) | 32K citado en cache | apache-2.0 | Hugging Face, tensix-runner | Misma cuantizacion con MLP en bfloat4_b; menor huella y mayor error KL |

No hay en la informacion disponible otros modelos comparables de la misma categoria (cuantizaciones para NPU Tensix de un modelo multimodal de 31B), por lo que la comparativa se limita al modelo base y a la variante BFP4 del mismo autor.

## Limitaciones y advertencias

- El paquete es una cuantizacion, no un modelo entrenado por Xylolabs; la calidad final depende del modelo base google/gemma-4-31B.
- La variante BFP4 degrada notablemente la fidelidad frente a BF16 (KL media 0,02813 frente a 0,00154 de BFP8); para tareas sensibles conviene usar BFP8.
- No hay plantilla de chat: el modelo es pretrained y el llamante debe formatear el prompt manualmente.
- Los pesos solo se ejecutan con tensix-runner y tensix-kernels; no son directamente cargables con transformers, vLLM, llama.cpp, Ollama o TGI pese a la etiqueta de libreria transformers en el repositorio.
- Los datos de rendimiento corresponden a batch 1, decodificacion simple y path de texto en Blackhole p300c; el rendimiento con lotes mayores o con la rama de vision no esta documentado.
- Los idiomas soportados no estan declarados; la evaluacion cubre solo ingles y coreano. Riesgo de resultados inferiores en castellano u otros idiomas no verificados.
- Riesgo de alucinacion inherente al modelo base de 31B; no se publican benchmarks de razonamiento, codigo o matematicas para acotar este riesgo.
- La paridad greedy medida es de 32/32 en algunas configuraciones y 31+1/32 en otras, por lo que puede haber divergencias deterministas menores frente a la referencia.
- La licencia Apache 2.0 aplica al paquete de Xylolabs; la licencia del modelo base google/gemma-4-31B no se detalla en la info disponible y debe verificarse antes de uso comercial.
- El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros y la VRAM no deben inferirse del tamano del repositorio (58,7 GB).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Model zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-31b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-31B-Tensix-BFP8/blob/main/BENCHMARKS.md
- Variante BFP4 (referenciada en la model card): https://huggingface.co/Xylolabs/gemma-4-31B-Tensix-BFP4
