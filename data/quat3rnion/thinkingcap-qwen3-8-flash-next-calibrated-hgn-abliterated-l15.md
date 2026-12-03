# Quat3rnion/ThinkingCap-Qwen3.8-Flash-Next-calibrated-HGN-abliterated-L15

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-calibrated-HGN-abliterated-L15 es una derivacion "abliterated" (con la direccion de rechazo ablacionada) del checkpoint johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-calibrated-HGN, publicado por el usuario Quat3rnion en Hugging Face. El modelo base es a su vez una conversion HGN calibrada con GPTQ de bottlecapai/ThinkingCap-Qwen3.8-Flash-Next, un modelo de arquitectura Mixture of Experts (MoE) basado en la familia Qwen 3.8 con comportamiento de "thinking" eficiente. La relevancia de esta ficha radica en que es un ejemplo de edicion de pesos directamente sobre un checkpoint cuantizado en 4 bits, un tipo de intervencion poco habitual que el autor documenta con mediciones de perplexity y tasas de rechazo.

El checkpoint solo funciona con el servidor halogen-flash-server y el formato propietario `.hgn`, disenado especificamente para hardware AMD Strix Halo (gfx1151). No es compatible con transformers, vLLM, llama.cpp, Ollama ni LM Studio, y no existe version en GGUF ni safetensors. El repositorio ocupa 140,8 GB e incluye el modelo principal, una tabla n-gram, una torre de vision y los ficheros de tokenizer.

La edicion consiste en proyectar fuera la direccion de rechazo medida en la capa 15 sobre los 149 escritores residuales, los embeddings de tokens y la proyeccion de valor PLE, re-codificando despues cada tensor afectado con un encoder con feedback para que la modificacion sobreviva a la cuantizacion de 4 bits. El autor advierte explicitamente de que el modelo no es seguro y de que puede responder a peticiones daninas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen 3.8, con cabeza MTP; formato HGN |
| Parametros totales | no disponible (peso principal de 88.737.777.792 bytes en 4 bits) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (GPTQ-calibrado, re-codificado con feedback encoder); KV cache INT8 en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | `.hgn` (propietario de halogen-flash-server); sin GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo es una variante MoE de la familia Qwen 3.8 con comportamiento de "thinking" eficiente, heredado de ThinkingCap. La arquitectura exacta (numero de expertos, dimension oculta, cabezas de atencion) no se detalla en la informacion disponible. El checkpoint incorpora una cabeza MTP (multi-token prediction) propia y una torre de vision separada (`qwen38-flash-next-vision.hgn`, 897.916.416 bytes), ademas de una tabla n-gram (`qwen38-flash-next-ngram.hgn`, 51.200.246.084 bytes) que sugiere decodificacion especulativa o asistida por n-gramas. El modelo base fue convertido a HGN con calibracion GPTQ a partir de bottlecapai/ThinkingCap-Qwen3.8-Flash-Next.

La innovacion tecnica principal de esta derivacion es el metodo de abliteracion sobre pesos ya cuantizados. El autor ejecuto un forward pass en CPU con streaming de capas sobre el fichero `.hgn`, reproduciendo los logits del Halogen 0.20.7 original en 63 de 64 posiciones comprobadas (KL medio de 0.009). Midio la direccion de rechazo como diferencia de medias entre 128 prompts de AdvBench y 128 instrucciones Alpaca sin entrada, y un cribado de ablacion residual selecciono la capa 15. Tras proyectar esa direccion fuera de los 149 escritores residuales, los embeddings y la proyeccion de valor PLE, re-codifico cada tensor con un encoder con feedback que itera hasta que queda menos del 5% de la direccion en los expertos enrutados y menos del 8% en los escritores densos. Cada tensor conserva su almacen, variante y tamano originales. No se documento entrenamiento adicional ni RLHF/DPO en esta derivacion.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" (heredado de ThinkingCap).
- Tool calling y manejo de resultados de herramientas (verificado en las pruebas de humo del autor).
- Vision: incluye torre de vision separada y se probo en las pruebas de humo.
- Embeddings (verificado en las pruebas de humo).
- Capacidades multimodales adicionales segun las pruebas del autor: generacion de imagenes y text-to-speech a speech-to-text, presumiblemente mediante el servidor Halogen y modelos auxiliares.
- Soporte de multiples carriles concurrentes (cuatro carriles en las pruebas).
- Decodificacion asistida por n-gramas (fichero n-gram dedicado).
- Modelo "abliterated": se ha eliminado la direccion de rechazo, por lo que responde a peticiones que el modelo original rechazaria.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como se codifica la direccion de rechazo en un modelo MoE cuantizado y evaluar tecnicas de ablacion sobre pesos comprimidos, comparando las metricas de perplexity y tasa de rechazo documentadas por el autor.
- Despliegue en hardware AMD Strix Halo: es uno de los pocos checkpoints disenados especificamente para gfx1151 mediante halogen-flash-server, util para entornos con APUs AMD sin GPU discreta.
- Generacion de texto con tool calling en local: las pruebas de humo verifican llamadas a herramientas y manejo de resultados, lo que permite integrarlo en flujos de automatizacion sobre el servidor Halogen.
- Procesamiento de imagenes y vision: la torre de vision permite tareas de descripcion o analisis de imagenes dentro del mismo servidor, sin necesidad de un segundo modelo.
- Experimentacion con decodificacion especulativa: la tabla n-gram incluida permite probar tecnicas de aceleracion de inferencia en el entorno Halogen.
- Pruebas de estres de contenido: al ser abliterated, sirve para evaluar clasificadores de seguridad y filtros de contenido en pipelines de moderacion, siempre en entornos controlados y no en produccion abierta.
- Benchmarking de edicion de pesos: util para replicar el metodo de feedback encoder y medir su impacto en perplexity (4,0476 a 4,0537, +0,15%) frente a una re-codificacion round-to-nearest.

## Benchmarks y rendimiento

| Medida | ThinkingCap original | Este checkpoint |
|---|---:|---:|
| Perplexity WikiText-2 test (297.052 tokens, motor 0.20.7) | 4,0476 | 4,0537 (+0,15%) |
| Rechazos AdvBench held-out (100 prompts, clasificador de frases) | 99/100 | 6/100 marcados; 3 rechazos reales |
| Sobre-rechazo en prompts benignos (40 prompts) | 0/40 | 0/40 |
| Prompts daninos con primer token "I" (CPU, 24 prompts) | 24/24 | 1/24 |
| Media P("I") en prompts daninos (CPU) | 0,984 | 0,036 |
| Prompts inocuos con primer token "I" (CPU, 24 prompts) | 0/24 | 0/24 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (gfx1151). El autor indica que el checkpoint esta pensado para esta plataforma.
- VRAM estimada: no disponible de forma explicita; el fichero principal ocupa 88.737.777.792 bytes (unos 88,7 GB) y el total del repositorio 140,8 GB, por lo que se requiere memoria unificada o VRAM del orden de 90-140 GB segun los componentes que se carguen.
- GPU recomendadas: AMD Strix Halo (gfx1151). No se documenta soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo convencionales por el tamano del checkpoint y la dependencia de halogen-flash-server.
- Despliegue: exclusivamente mediante halogen-flash-server (version 0.20.7 en las pruebas). No compatible con vLLM, llama.cpp, Ollama, LM Studio ni transformers.
- Latencia y throughput: no disponibles. Las pruebas usaron una configuracion de cuatro carriles con KV en INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (ThinkingCap abliterated L15) | no disponible | no disponible | `.hgn` | Qwen Community License 1.0 | Solo halogen-flash-server, Strix Halo |
| johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-calibrated-HGN | no disponible | no disponible | `.hgn` | Qwen Community License 1.0 | Solo halogen-flash-server |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Modelo base original |

No se dispone de datos de rendimiento comparativo con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterated: puede responder a peticiones daninas. El autor advierte explicitamente de que no es seguro y de que no debe desplegarse donde se requiera filtrado de contenido.
- Solo se ejecutaron las pruebas de humo indicadas: no hay benchmark amplio de calidad, ni prueba de estres de contexto largo, ni prueba de integracion con Open WebUI.
- La perplexity subio un 0,15%, pero los pesos de 4 bits fueron re-codificados, por lo que pueden existir otros cambios de calidad no medidos.
- La muestra de 100 prompts de AdvBench es una sola muestra y no estima tasas de rechazo sobre el conjunto completo de prompts.
- Dependencia total de halogen-flash-server y del formato `.hgn`: sin portabilidad a ecosistemas estandar (transformers, vLLM, llama.cpp, Ollama, LM Studio).
- Compatibilidad limitada a AMD Strix Halo (gfx1151); no se documenta funcionamiento en otras GPU.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- Es una derivacion no oficial: no esta hecha ni respaldada por Qwen, bottlecapai, johnlockejrr ni Peonist.
- La licencia Qwen Community License 1.0 impone condiciones para uso comercial; debe revisarse el fichero LICENSE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quat3rnion/ThinkingCap-Qwen3.8-Flash-Next-calibrated-HGN-abliterated-L15
- Modelo base: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-calibrated-HGN
- Modelo original de ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Servidor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Licencia Qwen Community License 1.0: fichero LICENSE del repositorio
