# whitebadlabs/GLM-5.3-Flash-HeteroFlash-GGUF

## Resumen

GLM-5.3-Flash-HeteroFlash-GGUF es una cuantizacion GGUF del modelo base zai-org/GLM-5.3-Flash-BF16, publicada por Whitebad Labs dentro de su proyecto Swapocalypse. El modelo original, desarrollado por Z.AI, es un transformer de tipo mixture-of-experts (MoE) con 320.759.404.382 parametros totales y arquitectura denominada `glm5-next` en llama.cpp. Esta publicacion no es un fine-tuning ni un reentrenamiento: es una conversion y cuantizacion del checkpoint BF16 oficial, orientada a servir los expertos enrutados desde CPU mientras la GPU mantiene atencion y expertos compartidos.

La relevancia de esta ficha es doble. Por un lado, documenta un empaquetado GGUF de un modelo de 320B en un unico fichero de 185,7 GB (172,9 GiB) con 1.412 tensores, pensado para que el runtime HeteroFlash direccione los expertos por offset de byte. Por otro, ofrece una mezcla de cuantizacion poco habitual: expertos enrutados en Q4_K con importance matrix, resto de tensores en Q8_0, tensores pequenos en BF16 y normas/sesgos en F32, con una media de 4,63 bits por peso.

El resultado practico es un modelo que puede ejecutarse como GGUF convencional en llama.cpp, pero cuyo proposito principal es el despliegue hibrido GPU+CPU descrito por el autor. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm5-next` en llama.cpp), con atencion lineal tipo SSM y MLA |
| Parametros totales | 320.759.404.382 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la launch de ejemplo usa `-c 32768`) |
| Tipos de cuantizacion | Mezcla: Q4_K con importance matrix en expertos enrutados, Q8_0 en el resto, BF16 en tensores pequenos, F32 en normas y sesgos; 4,63 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico fichero de 185.675.260.608 B, 1.412 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 320,7 mil millones de parametros totales. La model card del GGUF menciona componentes de atencion lineal (`ssm_*`), atencion MLA (`attn_k_b`, `attn_v_b`, `attn_kv_a_mqa`) y proyecciones de indexer, lo que indica una arquitectura hibrida con atencion lineal y mecanismos de atencion latente, ademas de expertos compartidos y expertos enrutados (`ffn_*_exps`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; la model card de esta cuantizacion no lo detalla.

Esta publicacion concreta no entrena nada. El proceso documentado es: conversion del checkpoint BF16 `zai-org/GLM-5.3-Flash-BF16` (revision `f9fed3bbc82291073373d67452e9f25317ef7577`) a GGUF BF16 con `convert_hf_to_gguf.py`; calculo de una importance matrix con `llama-imatrix -c 512 --chunks 160` sobre texto de calibracion separado del conjunto de evaluacion; y cuantizacion con `llama-quantize` (commit `31424b7`) aplicando `--tensor-type 'ffn_.*_exps=q4_K'`, `--output-tensor-type q8_0` y `--token-embedding-type q8_0`. El resultado conserva 230 tensores pequenos en BF16 (0,85 GB) y 740 en F32. La innovacion destacable no esta en el modelo sino en el empaquetado: el fichero `q4k_experts.idx` contiene 129 registros de 48 bytes, uno por tensor de experto, con offsets de byte que permiten al servidor de expertos de HeteroFlash leer cada experto directamente del GGUF sin dividir el fichero.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y la pipeline no disponible en la ficha de HF apuntan a uso de chat, aunque no se detallan capacidades especificas.
- Razonamiento y codigo: no disponible en la informacion proporcionada; no se documentan evaluaciones de tarea para este fichero.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta relleno).
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Ejecucion como GGUF estandar en llama.cpp con la arquitectura `glm5-next` (soportada upstream).
- Despliegue hibrido GPU+CPU mediante el runtime HeteroFlash, que sirve expertos enrutados desde CPU.

## Casos de uso

- Despliegue de un modelo de 320B en hardware limitado: la mezcla Q4_K/Q8_0 y el particionado GPU+CPU permiten ejecutar un modelo que en BF16 no cabria en una sola estacion de trabajo, manteniendo atencion y expertos compartidos en GPU y expertos enrutados en RAM de CPU. Es el escenario central del proyecto Swapocalypse.
- Servicio de un unico usuario con batch 1: el autor reporta 29,4 tok/s en modo preciso (KL 0,036) y 44,1 tok/s en modo rapido (KL 0,0996) con la configuracion DGX Spark + workstation, lo que encaja en asistentes interactivos de un solo usuario mas que en serving de alta concurrencia.
- Sustitucion de builds de 2 bits en una DGX Spark: el autor compara con 27,5 tok/s y KL 0,239 para el build estandar de 2 bits en una sola Spark, de modo que este empaquetado ofrece mejor fidelidad a costa de repartir carga entre dos maquinas.
- Evaluacion de tecnicas de cuantizacion: el fichero incluye importance matrix e indice de expertos, lo que permite reproducir mediciones de divergencia KL y top-1 agreement frente a una copia Q8_0, util para investigacion sobre cuantizacion de MoE.
- Ejecucion local como GGUF convencional: con `llama-server -m ... -ngl 99 -ot 'ffn_.*_exps=CPU' -c 32768` se puede levantar un endpoint compatible con la API de llama.cpp, aunque el autor aclara que esa configuracion no fue medida.
- Prototipado de arquitecturas hibridas con atencion lineal y MLA: al conservar los tensores `ssm_*` y MLA en BF16, el fichero sirve para validar implementaciones de la arquitectura `glm5-next` en llama.cpp sin perder fidelidad en esas capas.
- Integracion en pipelines de investigacion que necesitan pesos GGUF de gran tamano con checksums verificables: el repo incluye `SHA256SUMS` para los tres ficheros.

## Benchmarks y rendimiento

Los unicos datos publicados son de fidelidad de cuantizacion (divergencia KL y top-1 agreement frente a una copia Q8_0 de los mismos pesos BF16, sobre un conjunto de evaluacion balanceado de 7 dominios con 41 fragmentos de 2.048 tokens):

| Metrica | Este fichero | Q4_K sin importance matrix | Q6_K (referencia) |
|---|---|---|---|
| KL | 0,0254 | 0,0247 | 0,0099 |
| Top-1 agreement | 95,4% | 95,3% | 97,2% |
| dNLL | +0,0045 ± 0,0013 | +0,0081 ± 0,0013 | -0,0014 ± 0,0008 |

Rendimiento medido por el autor en el setup hibrido (DGX Spark + workstation, batch 1):

| Configuracion | Throughput | KL |
|---|---|---|
| HeteroFlash, modo preciso | 29,4 tok/s | 0,036 |
| HeteroFlash, modo rapido | 44,1 tok/s | 0,0996 |
| Build de 2 bits en una sola Spark | 27,5 tok/s | 0,239 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el fichero completo pesa 185,7 GB y el diseno reparte atencion, expertos compartidos y expertos mas usados en GPU, con el resto de expertos en RAM de CPU.
- GPU recomendadas: el autor usa una DGX Spark en el lado GPU; no se documentan otras GPU.
- Cabe en consumer GPU: no, el modelo completo no cabe en GPU de consumo; solo es viable con el esquema hibrido GPU+CPU o con suficiente RAM de sistema.
- RAM de CPU: debe alojar todos los expertos enrutados del fichero (la mayor parte de los 185,7 GB), mas el coste del servidor de expertos.
- Opciones de despliegue: llama.cpp (soportado upstream, arquitectura `glm5-next`), `llama-server` con `-ot 'ffn_.*_exps=CPU'`, y el runtime HeteroFlash con su servidor de expertos (`runtime/expert_server_gguf.c`).
- Latencia y throughput: 29,4 tok/s en modo preciso y 44,1 tok/s en modo rapido segun el autor, en batch 1.
- Nota: los checkpoints del lado GPU no estan publicados, por lo que este fichero por si solo no reproduce el setup dividido.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-HeteroFlash-GGUF (este) | 320,7B | no disponible | Q4_K + Q8_0 + BF16 + F32 (4,63 bpw) | MIT | GGUF en HF |
| GLM-5.3-Flash-BF16 (base) | 320,7B | no disponible | BF16 | MIT | HF |
| Build de 2 bits en una Spark (referencia del autor) | 320,7B | no disponible | 2 bits | MIT | no disponible como artefacto publico |
| Q6_K de referencia (misma evaluacion) | 320,7B | no disponible | Q6_K | MIT | no disponible como artefacto publico |

No se dispone de datos de benchmarks de tarea para comparar con alternativas de la misma categoria; la comparativa se limita a fidelidad de cuantizacion y throughput segun el autor.

## Limitaciones y advertencias

- La referencia de calidad es una copia Q8_0, no el BF16 original, por lo que las cifras de KL subestiman la divergencia real frente al modelo completo.
- La evaluacion de fidelidad usa solo 41 fragmentos en 7 dominios; no hay numeros de contexto largo ni de precision en tareas para este fichero por separado.
- El modelo no se ha entrenado ni ajustado; cualquier sesgo o alucinacion proviene del modelo base, del que no se documentan sesgos conocidos en esta ficha.
- El campo de idiomas no esta relleno; no hay garantia documentada de cobertura multilingue.
- La longitud de contexto no esta documentada; la launch de ejemplo usa 32.768 tokens, pero no es una especificacion oficial.
- El fichero debe mantenerse unico: dividirlo cambia los offsets que usa `q4k_experts.idx` y rompe el servidor de expertos de HeteroFlash.
- Los checkpoints GPU no estan publicados, asi que el setup dividido no es reproducible solo con este repo.
- El rendimiento reportado (29,4 y 44,1 tok/s) corresponde a batch 1 en un hardware concreto; no extrapola a serving concurrente.
- Licencia MIT: permite uso comercial, pero se hereda del modelo base (Copyright (c) 2026 Z.AI Co., Ltd); conviene revisar el LICENSE del modelo base.
- La cuantizacion Q4_K en expertos apenas mejora KL frente a Q4_K sin importance matrix (0,0254 frente a 0,0247), aunque casi reduce a la mitad el dNLL; no debe interpretarse como una mejora de precision en tareas.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whitebadlabs/GLM-5.3-Flash-HeteroFlash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Repositorio HeteroFlash: https://github.com/whitebadlabs/HeteroFlash
- Informe tecnico (PDF): https://github.com/whitebadlabs/HeteroFlash/blob/main/paper/heteroflash.pdf
- Resultados de evaluacion balanceada: https://github.com/whitebadlabs/HeteroFlash/tree/main/results/2026-11-08-balanced-eval
- Servidor de expertos GGUF: https://github.com/whitebadlabs/HeteroFlash (ruta `runtime/expert_server_gguf.c`)
- Logo del proyecto: https://huggingface.co/whitebadlabs/GLM-5.3-Flash-HeteroFlash-GGUF/resolve/main/assets/logo.png
