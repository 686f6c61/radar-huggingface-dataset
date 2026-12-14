# Xylolabs/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de tipo mixture-of-experts (MoE) con vision, disenado por el equipo Qwen para tareas de generacion de texto e imagen-a-texto. Esta ficha cubre exclusivamente los pesos GGUF derivados, que preservan la licencia Apache 2.0 del original.

La relevancia de esta publicacion radica en su ingenieria de cuantizacion: ofrece un espectro muy amplio de niveles (desde Q8_0 hasta IQ1_S), presets especificos para ajustar el modelo completo en VRAM de 12, 16, 24 y 32 GB sin offload a RAM, tablas de engrama (`--ple`) intercambiables, proyectores multimodales `mmproj` y sidecars MTP para decodificacion especulativa nativa. Con 146.461 descargas en diez dias, es una de las distribuciones GGUF mas descargadas de la familia Qwen4.

El repositorio ocupa 806,2 GB e incluye 17 cuantizaciones estandar, 4 presets de VRAM, 2 tablas de engrama, 2 proyectores de vision y 3 sidecars MTP. Los metadatos del Hub reportan 20.480.458.752 parametros de pesos completos, un dato que no concuerda con la nomenclatura "35B-A3B" del nombre y que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con MTP y engramas por capa |
| Parametros totales | 35B segun nomenclatura; 20.480.458.752 segun metadatos del Hub (dato discrepante) |
| Parametros activos | A3B (~3B activos, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, mas presets 32GB-VRAM-FULL, 24GB-VRAM-FULL, 32GB-VRAM-Q8E, 24GB-VRAM-Q8E, 16GB-VRAM-Q8E, 12GB-VRAM-Q8E |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores mmproj en BF16 y Q8_0; sidecars MTP en BF16, Q8_0 y Q4_K_M |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal (pipeline image-text-to-text), lo que implica un codificador visual y un proyector que inyecta representaciones de imagen en el flujo de texto. La nomenclatura "A3B" indica aproximadamente 3.000 millones de parametros activos por token sobre un total de 35.000 millones, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano.

La distribucion de Xylolabs anade tres componentes tecnicos relevantes. Primero, tablas de engrama por capa (`per_layer_token_embd`) que pueden residir en RAM de sistema o en VRAM y sustituirse independientemente del cuerpo cuantizado, permitiendo mantener mayor precision en esas capas con cuantizaciones agresivas del resto. Segundo, sidecars MTP (multi-token prediction) para decodificacion especulativa nativa en `llama-server` con `--spec-type draft-mtp`. Tercero, presets de ajuste exacto a VRAM que combinan engrama Q4_0 o Q2_0 con expertos podados por OBS para encajar en 24 y 32 GB sin offload. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el modelo base, heredadas del Qwen4 original.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante los proyectores `mmproj-BF16` o `mmproj-Q8_0`.
- Decodificacion especulativa nativa con MTP, que acelera la generacion en `llama-server`.
- Ajuste fino de precision por capa mediante tablas de engrama intercambiables (`--ple`).
- Soporte de plantillas de chat Jinja (`--jinja`).
- Compatibilidad con llama.cpp build b12969 o superior.
- Tool calling, capacidades de agente y cobertura multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con 24 GB de VRAM: el preset `24GB-VRAM-FULL` (21,42 GB) permite ejecutar el modelo completo con cero offload a RAM en una RTX 4090 o A10G, usando engrama Q2_0 y expertos OBS.
- Inferencia en GPU de 12 GB: el preset `12GB-VRAM-Q8E` (32,10 GB) mantiene el cuerpo en VRAM y descarga el engrama Q8_0 a RAM con `-ot per_layer_token_embd=CPU`, habilitando el modelo en tarjetas consumer de gama media.
- Servicio multimodal en produccion: con `llama-server`, `--mmproj` y MTP activado, se puede servir un endpoint image-text-to-text con latencia reducida por la decodificacion especulativa.
- Prototipado en CPU o equipos sin GPU dedicada: las cuantizaciones IQ2 e IQ1 (21-27 GB) caben en RAM de sistema de 32 GB y permiten validar el modelo antes de invertir en hardware.
- Evaluacion comparativa de cuantizaciones: la tabla de precision KL frente a BF16 permite elegir el nivel de cuantizacion segun la tolerancia a degradacion (Q4_K_M conserva 91,76% top-1 en WikiText-2, mientras que IQ2_XXS cae al 80,66%).
- Investigacion sobre decodificacion especulativa: los sidecars MTP en tres precisiones permiten medir el impacto del drafter en throughput y calidad sin reentrenar nada.
- Fine-tuning sobre la base original y redistribucion cuantizada: al ser Apache 2.0, los pesos derivados pueden integrarse en productos comerciales con las obligaciones de atribucion correspondientes.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) frente a BF16, sobre WikiText-2, chat y texto retenido. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Retenido KL | Top-1 retenido | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 59,890 GB | 0,028744 | 93,21% | 0,013705 | 0,030294 | 94,05% | 7/7 |
| Q6_K | 51,751 GB | 0,031585 | 92,77% | 0,013721 | 0,032931 | 93,73% | 7/7 |
| Q5_K_M | 42,366 GB | 0,034533 | 92,40% | 0,018050 | 0,039316 | 93,39% | 7/7 |
| Q4_K_M | 35,174 GB | 0,045978 | 91,76% | 0,024647 | 0,058253 | 91,85% | 7/7 |
| Q4_K_S | 33,997 GB | 0,051783 | 90,89% | 0,025724 | 0,063460 | 91,49% | 7/7 |
| IQ4_NL | 32,961 GB | 0,053540 | 90,66% | 0,027098 | 0,066892 | 91,07% | 7/7 |
| IQ4_XS | 31,954 GB | 0,060692 | 90,12% | 0,032506 | 0,075309 | 91,17% | 7/7 |
| Q3_K_M | 30,851 GB | 0,068516 | 89,33% | 0,033526 | 0,082097 | 90,22% | 7/7 |
| IQ3_S | 29,769 GB | 0,080187 | 88,59% | 0,038845 | 0,097043 | 89,48% | 7/7 |
| IQ3_XXS | 28,695 GB | 0,094902 | 87,76% | 0,041497 | 0,111441 | 89,01% | 7/7 |
| Q2_K | 27,646 GB | 0,117958 | 86,95% | 0,053734 | 0,139842 | 87,29% | 7/7 |
| IQ2_M | 26,579 GB | 0,134092 | 85,87% | 0,064952 | 0,161943 | 86,28% | 7/7 |
| IQ2_S | 25,515 GB | 0,160142 | 84,02% | 0,076956 | 0,186577 | 85,14% | 7/7 |
| IQ2_XS | 24,449 GB | 0,198857 | 82,27% | 0,092359 | 0,219902 | 83,70% | 7/7 |
| IQ2_XXS | 23,396 GB | 0,244090 | 80,66% | 0,117616 | 0,279945 | 81,63% | 7/7 |
| IQ1_M | 22,316 GB | 0,298541 | 78,78% | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM para Q8_0: 59,89 GB; requiere A100 80 GB, H100 80 GB o dos GPU de 48 GB.
- VRAM para Q4_K_M: 35,17 GB; encaja en una RTX 6000 Ada (48 GB) o A100 40 GB.
- Preset 24GB-VRAM-FULL: 21,42 GB, cero offload en RTX 4090, RTX 3090 o A10G de 24 GB.
- Preset 32GB-VRAM-FULL: 29,32 GB, cero offload en V100 32 GB, A100 40 GB o RTX 5090.
- Preset 12GB-VRAM-Q8E: 32,10 GB totales con el engrama Q8_0 en RAM; cuerpo en RTX 3060 12 GB o RTX 4070.
- Cuantizaciones IQ2 e IQ1: 21-27 GB, viables en RAM de sistema de 32 GB con CPU o con offload parcial.
- Proyector de vision: 903 MB (BF16) o 614 MB (Q8_0) adicionales de VRAM.
- Sidecar MTP: 1,30-3,76 GB adicionales segun precision.
- Despliegue: llama.cpp build b12969 o superior; `llama-cli` para uso interactivo y `llama-server` para servicio con MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos (segun nomenclatura) | no disponible | Apache 2.0 | GGUF | 17 cuantizaciones, presets de VRAM, MTP y engramas |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Pesos BF16 de referencia, sin cuantizar |
| Otras cuantizaciones GGUF de la comunidad | no disponible | no disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre alternativas de otros fabricantes (por ejemplo, modelos MoE multimodales de Meta, Mistral o Google) en la busqueda realizada, por lo que la comparativa se limita al modelo base y a la propia distribucion.

## Limitaciones y advertencias

- La discrepancia entre el nombre "35B" y los 20.480.458.752 parametros de los metadatos del Hub debe resolverse antes de dimensionar infraestructura; el dato de metadatos puede reflejar solo un subconjunto de tensores.
- Las cuantizaciones por debajo de 4,5 bits por peso (marcadas con asterisco en la model card) degradan la fidelidad de forma notable: IQ1_M baja al 78,78% de top-1 en WikiText-2 frente al 93,21% de Q8_0.
- El modelo solo se ha validado con llama.cpp build b12969 o superior; versiones anteriores no soportan `--ple` ni los sidecars MTP.
- Los presets de VRAM dependen de combinaciones especificas de engrama y poda OBS; su calidad frente a la cuantizacion estandar no se documenta con metricas KL en la model card.
- No se especifican sesgos conocidos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero obliga a conservar el aviso de licencia y la atribucion al modelo base Qwen.
- El repositorio de 806,2 GB exige espacio de almacenamiento considerable; conviene descargar solo la cuantizacion necesaria mediante `huggingface-cli download` con patrones de fichero.
- Los enlaces del README apuntan a un repositorio GitHub (`XylolabsInc/tensix-bfp-gptq`) cuya existencia y contenido no se han verificado en la busqueda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio referenciado en el README: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
