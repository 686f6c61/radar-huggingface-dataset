# Trecto/Qwen4-35B-A3B-BCQ-M

## Resumen

Qwen4-35B-A3B-BCQ-M es una cuantizacion de terceros del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Trecto bajo el formato propietario BCQ (v3) y orientada especificamente a la placa AMD BC-250 (RADV GFX1013, 40 CU) mediante el runtime PreonStar. No es un modelo entrenado desde cero, sino una version comprimida del modelo base: los pesos residen en GPU con un presupuesto de 12,43 GiB (13.351.920.920 bytes) y los expertos enrutados se codifican a 2,836 bpw (frente a 2,670 bpw de la variante BCQ-S).

Se trata de un modelo MoE con 35B parametros totales y 3B activos (segun la nomenclatura A3B del nombre), aunque los metadatos del Hub declaran 20.480.458.752 parametros de pesos completos. El repositorio ocupa 47,3 GB, de los cuales la mayor parte corresponde a la tabla PLE de n-gramas en formato mmap (10,13 GiB en q4 o 20,27 GiB en Q8_0). La relevancia actual radica en que demuestra una via de despliegue de un MoE de gran tamano en hardware de gama baja con memoria unificada, con metricas de calidad medidas frente al profesor BF16 y con decodificacion especulativa mediante cabecera MTP.

La licencia es Apache 2.0, heredada del modelo base, y la model card reporta 173 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GDN (gated delta network), hyper-connection y router; cabecera MTP opcional |
| Parametros totales | 35B segun nomenclatura (20.480.458.752 en metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 131K probado en la model card; recomendado hasta ~64K para BCQ-M |
| Tipos de cuantizacion | BCQ v3 propietario: expertos en escalera pv2 (4930), pv25 (4293), pv3 (8709), nf4b (2548); trunk q8r/q6r; head bucketed (q8r caliente + nf4b frio); PLE en q4 o Q8_0; KV cache q8_0 K / q4_0 V |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (expertos por capa, trunk, head, mtp) + bin/GGUF para la tabla PLE + manifiestos bcq.json |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con expertos enrutados y una arquitectura que incorpora GDN (gated delta network) en lugar de atencion estandar en parte de las capas, ademas de hyper-connections y una cabecera de prediccion multi-token (MTP) que permite decodificacion especulativa. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen en esta ficha.

El proceso de cuantizacion BCQ-M, realizado con la herramienta bcq-quant (preset `bcq-m`, por defecto), parte de un corpus de calibracion `cal4a` con pesos de enrutado domain-max (`--lam 0.60 --alpha 0.70`), escalas de experto en u8, GPTQ con `--bs 2` y un presupuesto de 2,836164 bpw para los expertos, elegido como el mayor que mantiene el paquete exacto por debajo de 12,5 GiB junto con trunk y head de la v3.0. El trunk conserva los mismos codecs que BCQ-S, aunque sus matrices GDN difieren porque GPTQ ve las salidas de los nuevos expertos. La cabecera `head.safetensors` es byte-identica a la de v3.0, con 72.700 filas calientes en q8r y 175.620 filas frias en nf4b. Se probo y descarto anadir 36 filas de un segundo conjunto de calibracion al mismo tamano (KL 0,0537 frente a 0,0531, con intervalo de confianza que incluye cero).

## Capacidades

- Generacion de texto y razonamiento en ocho idiomas declarados (en, zh, pt, es, ja, ko, ru, ar).
- Codigo y tareas agenticas: la model card reporta pass@1 de 1,0 en 6 tareas de QA, 5 de codigo y 5 de uso de herramientas.
- Uso de herramientas (tool calling) y razonamiento multi-paso, evaluado en el dominio `tools` con KL 0,0252 y top-1 del 97,12 %.
- Matematicas, con KL 0,0607 y top-1 del 95,20 % en el dominio `math`.
- Decodificacion especulativa mediante cabecera MTP opcional (259,6 MiB), con `--mtp-draft 5` y `--mtp-margin 1.0`.
- Contexto largo de hasta 131K tokens, aunque con margen de memoria unificada reducido en BCQ-M.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en placas AMD BC-250 con memoria unificada: el modelo cabe con 12,43 GiB de pesos residentes en GPU y deja entre 1.222 MiB (2K) y 218 MiB (131K) de UMA libre, lo que permite ejecutar un MoE de 35B en hardware de bajo coste mediante PreonStar.
- Asistente de codigo en local: el dominio `agentic_code` obtiene KL 0,0474 y top-1 del 93,01 %, adecuado para autocompletado y generacion de parches en entornos sin acceso a la nube.
- Automatizacion de agentes con tool calling: el dominio `tools` alcanza top-1 del 97,12 %, lo que lo hace apto para orquestacion de funciones y llamadas a APIs en pipelines internos.
- Razonamiento matematico asistido: el dominio `math` mantiene PPL 1,837 (ligeramente inferior al profesor BF16, 1,846), util para resolucion de problemas paso a paso en entornos educativos o de analisis.
- Chat multilingue en contextos de hasta 64K: el dominio `chat` obtiene KL 0,0608 con top-1 del 91,29 %, adecuado para conversaciones multi-turno en los ocho idiomas soportados.
- Evaluacion y benchmarking de tecnicas de cuantizacion: el repositorio incluye manifiestos, tablas PLE y metricas KL frente a BF16, lo que permite reproducir comparativas entre BCQ-S y BCQ-M con el evaluador `p36-perplexity`.
- Servidor HTTP local: el binario `p36-server` expone el modelo en el puerto 8080 con contexto configurable (`-c 65536`), util para prototipos de API compatibles con clientes locales.

## Benchmarks y rendimiento

Metricas medidas en una AMD BC-250 (RADV GFX1013, 40 CU) el 2026-12-17, con PreonStar `b329f43` y evaluador `p36-perplexity` `629b09c`, tabla PLE Q8_0 y KV cache q8_0 K / q4_0 V.

| Metrica | BCQ-S (v3.0) | BCQ-M |
|---|---:|---:|
| Expertos enrutados (bpw) | 2,670 | 2,836 |
| Pesos residentes en GPU | 11,81 GiB | 12,43 GiB |
| KL asistente eval6 (`p36`) | 0,0631 | 0,0539 |
| Top-1 / top-5 asistente eval6 | 92,91 % / 99,76 % | 93,55 % / 99,80 % |
| KL / top-1 seis dominios | 0,3022 / 86,98 % | 0,2775 / 87,73 % |
| WikiText-2 PPL (BF16: 6,543) | 6,783 | 6,696 |
| pass@1 (6 QA, 5 code, 5 tool) | 1,0 / 1,0 | 1,0 / 1,0 |
| Decode MTP off, 2K (mediana de 3) | 100,9 t/s | 100,1 t/s |
| Decode MTP d5, media 2K/4K/6K/8K | 132,3 t/s | 132,0 t/s |
| Prefill / decode con 131K llenos | 875,8 / 78,1 t/s | 851,8 / 70,9 t/s |
| UMA libre a 2K / 32K / 131K | 1.834 / 1.503 / 758 MiB | 1.222 / 874 / 218 MiB |

Desglose por dominio de BCQ-M (tokens asistente, profesor BF16, top-4096):

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 | KL BCQ-S |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,432 | 1,453 | 0,0252 | 97,12 % | 99,98 % | 0,0291 |
| agentic_code | 10.013 | 2,382 | 2,431 | 0,0474 | 93,01 % | 99,68 % | 0,0525 |
| math | 14.916 | 1,846 | 1,837 | 0,0607 | 95,20 % | 99,85 % | 0,0663 |
| chat | 17.080 | 3,048 | 3,054 | 0,0608 | 91,29 % | 99,78 % | 0,0773 |
| Todos los tokens asistente | 47.398 | 2,268 | 2,279 | 0,0539 | 93,55 % | 99,80 % | 0,0631 |

En el evaluador de torch (sin cuantizacion KV del runtime), el KL asistente pasa de 0,0619 a 0,0531. La ganancia de KL frente a BCQ-S tiene un intervalo de confianza pareado del 95 % de [+0,0076, +0,0110]. No se midieron en esta build la comprobacion de la cabecera en 7 idiomas (los bytes de la cabecera son identicos a v3.0, donde dio KL 0,0021 frente a la cabecera completa) ni la calidad no inglesa de los nuevos expertos.

## Requisitos de hardware

- VRAM/UMA: 12,43 GiB de pesos residentes en GPU, mas la tabla PLE en memoria de host mapeada (10,13 GiB en q4 o 20,27 GiB en Q8_0) y el KV cache.
- UMA libre medida en BC-250: 1.222 MiB con 2K de contexto, 874 MiB con 32K y 218 MiB con 131K.
- GPU objetivo: AMD BC-250 (RADV GFX1013, 40 CU). No se publican datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el formato BCQ y el runtime PreonStar estan orientados a la BC-250 y no se declara soporte para otras GPU.
- Opciones de despliegue: PreonStar `p36-server` (commit `4882b3d` o posterior para la cabecera bucketed; `9c7d94e` o posterior para la tabla PLE Q8_0). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en BC-250: 100,1 t/s en decode a 2K sin MTP; 132,0 t/s de media con MTP d5 entre 2K y 8K; 851,8 t/s de prefill y 70,9 t/s de decode con 131K llenos.
- Latencia: no disponible de forma explicita; puede derivarse del throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL asistente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BCQ-M (este) | 35B MoE (3B activos) | 131K probado, ~64K recomendado | 0,0539 | apache-2.0 | Hugging Face, formato BCQ |
| Qwen4-35B-A3B-BCQ / BCQ-S | 35B MoE (3B activos) | 131K con 758 MiB UMA libre | 0,0631 | apache-2.0 | Hugging Face, formato BCQ |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B MoE (3B activos) | no disponible en la informacion | referencia (profesor) | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El formato BCQ v3 y el runtime PreonStar son propietarios y especificos de la placa AMD BC-250; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- BCQ-M consume mas memoria que BCQ-S: con 131K de contexto lleno solo quedan 218 MiB de UMA libre y se producen mas fallos de pagina en la cache PLE. La model card recomienda BCQ-S para contextos largos.
- La calidad en idiomas distintos del ingles de los nuevos expertos no se ha medido en esta build.
- La comprobacion de la cabecera en 7 idiomas no se ha repetido en esta build; se asume la de v3.0 por identidad de bytes.
- La tabla PLE q4 (descarga por defecto) cuesta +0,0008 de KL asistente frente a Q8_0, segun las mediciones en v3.0.
- Riesgo de alucinacion y sesgos: no se reportan analisis especificos en la informacion disponible; al ser una cuantizacion, la degradacion frente a BF16 es medible pero acotada (PPL WikiText-2 6,696 frente a 6,543).
- La licencia Apache 2.0 permite uso comercial, pero el formato y el runtime son proyectos separados cuyas condiciones no se detallan en la model card.
- El modelo base es Qwen4-35B-A3B; las limitaciones de entrenamiento, sesgos y datos de ese modelo no se reproducen aqui y deben consultarse en su model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Variante BCQ-S (v3.0): https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Herramienta de cuantizacion bcq-quant: https://github.com/Trecto34/bcq-quant
- Documentacion de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
