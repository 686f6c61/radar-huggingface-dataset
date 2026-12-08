# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4

## Resumen

Este repositorio contiene los pesos de Qwen2.5-7B-Instruct-1M cuantizados por Xylolabs para su ejecución sobre NPUs Tenstorrent Tensix. El modelo base es el Qwen2.5-7B-Instruct-1M del equipo Qwen, una variante del Qwen2.5-7B-Instruct con ventana de contexto extendida hasta 1 millón de tokens, publicado en enero de 2025 junto con su informe técnico (arXiv:2501.15383). Xylolabs ofrece aquí dos formatos de cuantización propios, BFP4 y BFP8, basados en block floating point y empaquetados con las herramientas tt-metal y ttnn.

El interés de esta ficha no reside en el modelo lingüístico en sí, sino en la cuantización específica para hardware: los formatos bfloat4_b y bfloat8_b que consumen las NPUs Tensix de Tenstorrent. El paquete BFP4 ocupa 6,262 GB empaquetado y el BFP8 9,114 GB, frente a los aproximadamente 15 GB de los pesos en bf16, lo que permite desplegar un modelo de 7.615.616.512 parámetros en aceleradores con memoria limitada. La divergencia respecto al modelo en bf16 se mide con divergencia KL sobre 16.184 posiciones de texto en inglés y coreano.

La relevancia actual es doble: por un lado, demuestra un flujo de cuantización reproducible para silicio no-GPU (Tenstorrent) con scripts de empaquetado y verificación incluidos; por otro, mantiene la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial. El repositorio acumula 172 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado a block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b, atención en bfloat8_b, resto bf16) y BFP8 (atención y MLP en bfloat8_b, resto bf16) |
| Idiomas soportados | en (según la model card; el modelo base Qwen2.5 es multilingüe, pero la ficha del autor declara solo inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetables a ttnn TILE_LAYOUT con bfloat4_b/bfloat8_b) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2.5, con 7.615.616.512 parámetros y atención con RoPE, normalización RMSNorm y MLP con activación SwiGLU. La variante 1M extiende la ventana de contexto hasta 1 millón de tokens mediante técnicas de escalado de posición descritas en el informe técnico Qwen2.5-1M (arXiv:2501.15383). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

La aportación de Xylolabs es la cuantización post-entrenamiento a block floating point para las NPUs Tensix. El formato BFP4 asigna bfloat4_b a las matrices del MLP y bfloat8_b a las de atención, dejando el resto en bf16; el BFP8 asigna bfloat8_b tanto a atención como a MLP. El repositorio incluye `pack_tensix.py` y `verify_grid.py` para empaquetar matrices a ttnn y verificar el round-trip de los valores empaquetados, además de un fichero `quant4.json` que describe el formato por capa. La calidad se evalúa con divergencia KL frente a bf16 sobre 16.184 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento y matemáticas heredados del modelo base Qwen2.5-7B-Instruct.
- Generación de código y soporte de tool calling, según las capacidades del modelo base.
- Procesamiento de contextos muy largos (hasta 1 millón de tokens) gracias a la variante 1M.
- Capacidades multilingües del modelo base, aunque la model card de esta cuantización declara únicamente inglés.
- Ejecución sobre NPUs Tenstorrent Tensix mediante ttnn, con layouts TILE_LAYOUT y memoria DRAM.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el paquete BFP4 permite ejecutar un modelo de 7,6B parámetros en NPUs Tensix con solo 6,262 GB de pesos empaquetados, útil en entornos sin GPU NVIDIA.
- Procesamiento de documentos largos: con contexto de 1 millón de tokens, el modelo puede resumir o extraer información de libros completos, bases de código extensas o expedientes legales en una sola pasada.
- Análisis de repositorios de código: la ventana de 1M tokens permite cargar múltiples ficheros y realizar tareas de revisión o refactorización con contexto global.
- Investigación en cuantización: los scripts `pack_tensix.py` y `verify_grid.py` sirven como referencia para replicar flujos de cuantización BFP en otros modelos.
- Evaluación comparativa de hardware: el par BFP4/BFP8 con divergencia KL medida (0,03451 y 0,00154) permite estudiar el compromiso entre memoria y calidad en aceleradores Tensix.
- Prototipado de asistentes conversacionales en inglés: el modelo mantiene la plantilla de chat de Qwen2.5 y puede integrarse en pipelines con transformers usando `device_map="auto"`.
- Servicio de atención al cliente con historial largo: la ventana de 1M tokens permite conservar conversaciones y documentación de soporte sin truncar.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16) | 6,262 | 0,03451 |
| Xylolabs BFP8 (atención y MLP bfloat8_b, resto bf16) | 9,114 | 0,00154 |

La divergencia KL se calcula sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización concreta.

## Requisitos de hardware

- VRAM o memoria de acelerador estimada: 6,262 GB para BFP4 y 9,114 GB para BFP8, solo pesos empaquetados; hay que añadir caché KV para el contexto, que crece linealmente con la longitud (crítico con ventanas de hasta 1M tokens).
- Hardware objetivo: NPUs Tenstorrent Tensix con soporte de tt-metal y ttnn; no está pensado para GPU convencional, aunque los safetensors pueden cargarse con transformers en bf16.
- Cabe en GPU de consumo (por ejemplo, RTX 4090 de 24 GB) solo en la variante bf16 o tras de-cuantizar; los formatos BFP4/BFP8 requieren empaquetado a ttnn para su uso nativo.
- Opciones de despliegue: transformers con `device_map="auto"` para los safetensors; ttnn para ejecución en Tensix mediante `pack_tensix.py` y `verify_grid.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M Tensix BFP4 | 7,6B | 1M | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,6B | 1M | bf16 | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (sin 1M) | 7,6B | 128K | bf16, GPTQ, AWQ | Apache 2.0 | Hugging Face |

La comparativa directa con cuantizaciones GPTQ o AWQ de Qwen2.5-7B no está disponible en la información proporcionada; los formatos BFP de Xylolabs son específicos de Tensix y no son intercambiables con kernels de GPU.

## Limitaciones y advertencias

- La model card declara únicamente inglés como idioma soportado, pese a que el modelo base Qwen2.5 es multilingüe; el uso en otros idiomas no está validado por el autor de la cuantización.
- La cuantización BFP4 introduce una divergencia KL media de 0,03451 frente a bf16, notablemente superior a la de BFP8 (0,00154); puede degradar tareas sensibles a precisión.
- El modelo base puede alucinar y presenta los sesgos de su dataset de entrenamiento, no documentados en la información disponible.
- El contexto de 1M tokens exige una caché KV muy grande; en la práctica, la longitud efectiva está limitada por la memoria del acelerador.
- Los formatos BFP4/BFP8 requieren empaquetado con ttnn y hardware Tensix; no son directamente utilizables en GPU sin conversión.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero NOTICE con los cambios de Xylolabs.
- El repositorio tiene 0 likes y 172 descargas, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe técnico Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- Documentación de Tenstorrent: https://docs.tenstorrent.com
