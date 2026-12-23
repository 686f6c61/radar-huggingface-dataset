# sionic-ai/Wasabi-30B-INT4

## Resumen

Wasabi-30B-INT4 es la version cuantizada a 4 bits del modelo multimodal Wasabi-30B de sionic-ai, disenada para transcribir imagenes de paginas de documentos japoneses a Markdown. El modelo genera texto en orden de lectura, tablas, formulas matematicas y furigana (ruby), y esta empaquetado en formato compressed-tensors con cuantizacion W4A16 (pesos INT4 en grupos de 128 con activaciones de 16 bits) para cargarse directamente en vLLM.

El modelo base, Wasabi-30B, ocupa el primer puesto global en el leaderboard MDPBench (a fecha de 2026-11-26). Esta version INT4 reduce el espacio en disco a unos 24,3 GB y permite que un servidor quepa en una GPU de 32 GB, manteniendo un 98,9 % de la puntuacion del modelo en precision completa sobre JP160 (160 paginas japonesas del conjunto publico de MDPBench), una diferencia no significativa. El codigo de inferencia publico ejecuta dos servidores (transcripcion y comprobacion de orientacion), por lo que requiere dos GPUs de ese tamano o una con el doble de memoria.

La relevancia actual radica en que ofrece calidad casi identica al modelo completo con una huella de memoria muy reducida, lo que facilita el despliegue en produccion de pipelines de OCR y transcripcion documental en japones sin necesidad de hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `muse_glimmer`; multimodal image-text-to-text) |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 36.864 tokens (`--max-model-len 36864` en la configuracion de vLLM) |
| Tipos de cuantizacion | INT4 W4A16, GPTQ, grupos de 128, formato compressed-tensors |
| Idiomas soportados | japones (`ja`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la informacion proporcionada. La etiqueta de pipeline `image-text-to-text` y el tag `muse_glimmer` indican un modelo multimodal de tipo vision-lenguaje. El modelo base Wasabi-30B esta entrenado para transcribir paginas de documentos japoneses a Markdown, incluyendo texto en orden de lectura, tablas, matematicas y ruby.

La cuantizacion se realizo con LLM Compressor 0.15.0 mediante `GPTQModifier`: pesos INT4 simetricos en grupos de 128 con activaciones de 16 bits. El codificador de vision, los embeddings de tokens, la cabeza de salida y las capas `gate_proj` se mantienen en BF16. La calibracion uso 512 muestras de los datos de entrenamiento de documentos japoneses del autor, con las transcripciones del propio modelo en precision completa; no se uso ninguna pagina de los conjuntos de test para calibrar. No se indica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Transcripcion de imagenes de paginas de documentos japoneses a Markdown.
- Generacion de texto en orden de lectura, tablas, formulas matematicas y ruby (furigana).
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Soporte de modo de razonamiento mediante el parser `muse_glimmer` en vLLM (etiquetas think).
- Capacidades multilingues limitadas: el modelo esta etiquetado solo para japones, aunque se han evaluado paginas en ingles, coreano y tailandes en MDPBench.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos japoneses: el modelo convierte imagenes de paginas escaneadas en Markdown estructurado, preservando el orden de lectura y el ruby, adecuado para bibliotecas y archivos historicos.
- Extraccion de tablas y formulas en documentos tecnicos japoneses: la capacidad de generar tablas y matematicas en Markdown permite alimentar bases de datos o sistemas de gestion documental.
- Pipelines de OCR en produccion con vLLM: al cargarse directamente en vLLM con formato compressed-tensors, se integra en servicios de inferencia existentes con una sola GPU de 32 GB por servidor.
- Procesamiento de documentos con orientacion variable: el codigo de inferencia publico incluye comprobacion de orientacion, dewarping y reintentos, util para escaneos de calidad irregular.
- Analisis de documentos multilingues en MDPBench: aunque orientado al japones, se han medido resultados en ingles, coreano y tailandes, lo que permite evaluar su uso en corpus mixtos.
- Servicios de transcripcion con presupuesto de memoria ajustado: la version INT4 reduce el peso a 23,07 GiB de carga frente a 55,96 GiB en precision completa, lo que permite desplegar en GPUs de 32 GB.

## Benchmarks y rendimiento

| Conjunto | Diferencia frente a precision completa (puntos) | Intervalo de confianza al 95 % |
|---|---|---|
| JP160 (japones) | -1,1 % (98,9 % de la puntuacion completa) | -3,2 % a +0,7 % |
| Ingles | -0,7 | -1,4 a -0,1 |
| Coreano | -0,7 | -1,7 a +0,1 |
| Tailandes (156 paginas puntuadas) | +2,3 | +0,5 a +4,8 |

La diferencia en JP160 no es estadisticamente significativa. Wasabi-30B ocupa el primer puesto global en el leaderboard MDPBench a fecha de 2026-11-26.

## Requisitos de hardware

- VRAM estimada: un servidor requiere una GPU de 32 GB; con `--gpu-memory-utilization 0.285` en una tarjeta de 96 GB (97.887 MiB) el presupuesto es de 27.898 MiB y el pico medido es de 29.750 MiB.
- Los pesos ocupan 23,07 GiB al cargar (frente a 55,96 GiB en precision completa).
- La cache KV almacena 50.316 tokens para transcripcion y 57.896 para la comprobacion de orientacion.
- Dos servidores en una misma tarjeta alcanzaron un pico de 58.217 MiB.
- GPUs probadas: NVIDIA B300 y NVIDIA RTX PRO 6000 Blackwell.
- El codigo de inferencia publico ejecuta dos servidores, por lo que necesita dos GPUs de 32 GB o una con el doble de memoria.
- Despliegue: vLLM (commit `6adad087` con el parche de procesador de Wasabi-30B), con `--reasoning-parser muse_glimmer` y `--mm-encoder-attn-backend FLASHINFER`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wasabi-30B-INT4 | 30B (no verificado) | 36.864 tokens | INT4 W4A16 (GPTQ) | AGPL-3.0 | Hugging Face, vLLM |
| Wasabi-30B (precision completa) | 30B (no verificado) | no disponible | BF16 | AGPL-3.0 | Hugging Face, vLLM |
| Muse-Glimmer-30B | no disponible | no disponible | no disponible | no disponible | usado como base para la comprobacion de orientacion |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta orientado principalmente al japones; el rendimiento en otros idiomas se ha medido solo en MDPBench y puede degradarse fuera de ese dominio.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso comercial y distribucion de servicios en red; es necesario revisar su compatibilidad con el caso de uso.
- Requiere una version especifica de vLLM (commit `6adad087`) y el parche de procesador del modelo base; no funciona con instalaciones estandar sin esos ajustes.
- El modo `--engine vllm` del codigo de inferencia publico solo carga el modelo en precision completa; para esta version hay que usar el modo endpoint con dos servidores.
- Las puntuaciones de calidad se midieron con un pipeline de evaluacion que incluye pasos no presentes en el codigo publico.
- Riesgo de alucinacion en la transcripcion de documentos degradados o con orientacion incorrecta; el codigo publico mitiga esto con comprobacion de orientacion, dewarping y reintentos.
- No se documentan sesgos conocidos ni limitaciones especificas de contexto mas alla de los 36.864 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sionic-ai/Wasabi-30B-INT4
- Modelo base: https://huggingface.co/sionic-ai/Wasabi-30B
- Coleccion Wasabi-30B: https://huggingface.co/collections/sionic-ai/wasabi-30b-6b12176e03c40ababb36943c
- Leaderboard MDPBench: https://huggingface.co/spaces/Delores-Lin/MDPBench-leaderboard
- Seccion de inferencia del modelo base: https://huggingface.co/sionic-ai/Wasabi-30B#inference
