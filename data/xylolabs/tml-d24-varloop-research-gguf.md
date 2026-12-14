# Xylolabs/TML-d24-varloop-research-GGUF

## Resumen

TML-d24-varloop-research GGUF es una conversión al formato llama.cpp del modelo base thinkingmachines/TML-d24-varloop-research, publicada por Xylolabs. El modelo original lo desarrolla Thinking Machines, y esta versión cuantizada la distribuye Xylolabs con licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mixture of experts), etiquetado internamente como "inkling", con 26.070.390.272 parámetros totales según los metadatos del Hub.

La relevancia de esta publicación está en que ofrece pesos GGUF ejecutables en llama.cpp con cuantización NVFP4, incluyendo un proyector de visión independiente (mmproj) y omitiendo el drafter MTP del modelo original. Esto permite desplegar un modelo multimodal MoE de ~26B en hardware de consumo como una RTX 4090 o RTX 3090 con 24 GB de VRAM, manteniendo una fidelidad declarada frente a BF16 superior al 97% en top-1 sobre WikiText-2.

La ficha se centra en la versión cuantizada; los detalles de entrenamiento, composición del dataset y benchmarks de capacidad del modelo base no están disponibles en la información proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), etiqueta interna "inkling"; transformer multimodal image-text-to-text |
| Parametros totales | 26.070.390.272 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens según configuración de hardware (32K en 24 GB, 64K en 32 GB, 512K en 48 GB, 1M en 80 GB o más) |
| Tipos de cuantizacion | NVFP4 (22,92 GB) y NVFP4-Lite (17,63 GB); proyector de visión en BF16 (641,81 MB) y Q8_0 (345,91 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 41,5 GB |
| Modelo base | thinkingmachines/TML-d24-varloop-research |
| Version minima de llama.cpp | b12611 o posterior |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal (pipeline image-text-to-text) con 26.070 millones de parámetros totales. La model card de la conversión no detalla el número de expertos, los parámetros activos por token, la composición del dataset ni si hubo fases de RLHF o DPO. La etiqueta "inkling" y el nombre "varloop" sugieren un mecanismo de bucle variable, y la model card confirma que existe un "loop count" configurable (por defecto tres), ajustable en carga mediante `--override-kv inkling2_loop.loop.count=int:N`. Esa es la única innovación arquitectónica documentada en la información disponible.

La conversión a GGUF omite el drafter MTP (multi-token prediction) del modelo original y separa el proyector de visión en un fichero mmproj independiente, lo que permite usar el modelo en modo solo texto sin cargar el proyector. La cuantización NVFP4 aplica escalas por experto; la model card advierte que versiones de llama.cpp anteriores a b12611 ignoran esas escalas y producen salidas incorrectas. No se dispone de datos sobre tokens de entrenamiento ni composición del corpus.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline conversational, soporte `--jinja`).
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante el proyector mmproj.
- Ejecución en modo solo texto omitiendo el proyector de visión.
- Bucle de razonamiento configurable (loop count, por defecto 3) ajustable en tiempo de carga.
- Compatible con endpoints (etiqueta endpoints_compatible del Hub).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo multimodal en una RTX 4090 o RTX 3090: con el fichero NVFP4-Lite (17,6 GB) y 32K de contexto, cabe en 24 GB de VRAM y permite prototipar aplicaciones de visión y lenguaje sin infraestructura cloud.
- Procesamiento de documentos con imágenes en estaciones de trabajo: el proyector mmproj BF16 o Q8_0 permite alimentar capturas, diagramas o páginas escaneadas junto con instrucciones de texto en un servidor llama.cpp.
- Asistentes conversacionales de contexto largo: con 512K de contexto en 48 GB (RTX 6000 Ada o 2 x 24 GB) o 1M en una H100, se pueden mantener conversaciones o análisis sobre corpus extensos en una sola ventana.
- Inferencia en Apple Silicon: los ficheros NVFP4 caben en Mac Studio M5 Max, Ultra o configuraciones con memoria unificada de 128 GB o más, habilitando despliegue local sin GPU NVIDIA.
- Evaluación e investigación de arquitecturas MoE: el bucle configurable y la separación del proyector facilitan experimentos controlados sobre el número de iteraciones de razonamiento.
- Servicio de inferencia ligero con llama-server: la integración con `llama-server` y `--jinja` permite exponer una API compatible con plantillas de chat para aplicaciones internas.
- Comparación de fidelidad de cuantización: los datos de KL y top-1 frente a BF16 permiten decidir entre NVFP4 y NVFP4-Lite según tolerancia a degradación.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 22,92 GB | 0,0026 | 97,8% | 0,0142 | 96,9% | 0,0025 | 97,8% |
| Xylolabs NVFP4-Lite | 17,63 GB | 0,0034 | 97,6% | 0,0194 | 96,4% | 0,0030 | 97,4% |

No se han publicado resultados de benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,6 GB para NVFP4-Lite y 22,9 GB para NVFP4, más el proyector de visión (0,35 GB en Q8_0 o 0,64 GB en BF16) si se usa multimodal.
- GPU de consumo: RTX 4090 y RTX 3090 (24 GB) con NVFP4-Lite y 32K de contexto; RTX 5090 (32 GB) con NVFP4 y 64K de contexto.
- GPU profesionales: RTX 6000 Ada o 2 x 24 GB (48 GB) con NVFP4 y 512K de contexto; H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con NVFP4 y hasta 1M de contexto.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 GB y 512 GB) con NVFP4 y 1M de contexto.
- Opciones de despliegue: llama.cpp (release b12611 o posterior) mediante `llama-server`; no se documentan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card menciona que existe una comparación completa con "rivals" en BENCHMARKS.md, pero su contenido no está incluido en los datos disponibles, por lo que no es posible presentar una tabla comparativa con cifras verificadas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-research GGUF (Xylolabs) | ~26B (MoE) | hasta 1M segun hardware | Apache 2.0 | GGUF | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere llama.cpp b12611 o posterior: versiones anteriores ignoran las escalas NVFP4 por experto y generan salidas incorrectas.
- El drafter MTP del modelo original se omite en esta conversión, por lo que no se dispone de decodificación especulativa integrada.
- La fidelidad frente a BF16 no es perfecta: la variante Lite baja a 96,4% de top-1 en el conjunto Chat, lo que puede afectar a tareas sensibles a la precisión.
- El contexto máximo (1M) solo es alcanzable con 80 GB de VRAM o más; en 24 GB queda limitado a 32K.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo base.
- La licencia Apache 2.0 se complementa con la Model Acceptable Use Policy de Thinking Machines, que puede imponer restricciones adicionales al uso comercial; conviene revisarla antes de producción.
- El modelo base está etiquetado como "research", lo que sugiere que no está necesariamente optimizado para despliegue en producción.
- No se documentan benchmarks de capacidad, por lo que no es posible avalar su rendimiento en tareas concretas con datos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Benchmark completo (referenciado): https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF/blob/main/LICENSE
- Model Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
