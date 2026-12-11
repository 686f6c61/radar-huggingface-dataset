# philbert440/rivet-1-GGUF

## Resumen

`rivet-1-GGUF` es la familia de cuantizaciones GGUF para `llama.cpp` del modelo `philbert440/rivet-1`, un modelo multimodal de tipo image-text-to-text publicado por el autor philbert440 bajo licencia Apache 2.0. El modelo base cuenta con 55.518.065.792 parametros (aproximadamente 55,5 mil millones) y esta orientado a tareas de memoria de agente y toma de decisiones, segun indican las etiquetas de la model card (agent-memory, memory-worker, decision-index, jev).

Este repositorio no contiene el modelo original en BF16, sino un conjunto de cuantizaciones calibradas con imatrix que van desde IQ4_XS (31,01 GB) hasta Q8_0 (59,40 GB), acompanadas de los proyectores de vision mmproj en BF16 y F16, pesos borrador MTP para decodificacion especulativa y metadatos del endpoint `/v1/decide`. La relevancia de esta publicacion radica en que permite ejecutar un modelo de gran tamano con capacidades multimodales y de razonamiento sobre infraestructura local mediante `llama.cpp`, incluyendo verificacion de calidad por tier con perplejidad y pruebas funcionales.

La model card documenta que cada tier fue validado con `llama-perplexity` sobre WikiText-2 (contexto 512) y con `llama-server` para vision, memoria y decisiones, con resultados de 8/8 en el endpoint `/v1/decide` y 4/4 sin fugas en el memory worker para todos los tiers publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); etiquetas indican qwen4-moe y MTP; detalles de capas y atencion no disponibles |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de `llama-server` con `-c 65536`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MTP-Q8_0 (borrador especulativo); mmproj BF16 y F16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj separado para vision) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como `philbert440/rivet-1` (revision BF16 fijada `a3b6bb302b6428d85c63b0cf55ead5fa82ef5a1f`) y etiqueta la arquitectura con los terminos qwen4-moe y MTP, lo que sugiere una base de tipo mezcla de expertos con soporte de decodificacion especulativa mediante Multi-Token Prediction. No se detalla en la informacion disponible el numero de expertos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica el mecanismo de atencion ni si emplea atencion lineal o hibrida.

El proceso de cuantizacion si esta documentado con detalle: se uso una imatrix mixta compuesta por WikiText-2, prompts de codigo y razonamiento, y prompts limpios del memory worker de RivetHub y del endpoint `/v1/decide`. Se aplico proteccion de tensores sensibles manteniendo en BF16 exacto los pesos `ple_conv1d` y todos los pesos de hiper-conexion (`hc_.*`). Cada tier fue verificado con `llama-perplexity` y con `llama-server --mmproj mmproj-F16.gguf`, y se incluyen checksums SHA256 para todos los ficheros publicados.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) mediante los proyectores mmproj BF16 y F16.
- Memoria de agente: la model card menciona un memory worker con pruebas de 4/4 y cero fugas en todos los tiers.
- Toma de decisiones estructurada mediante el endpoint `/v1/decide` con metadatos JEV (decision_head.json, calibration.json, verbalizer.json), verificado 8/8 en todos los tiers.
- Decodificacion especulativa mediante pesos borrador MTP (`rivet-1-MTP-Q8_0.gguf`).
- Modo thinking configurable a traves de `--chat-template-kwargs '{"enable_thinking":false}'`, lo que implica que el modelo soporta etiquetas think para razonamiento interno.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Capacidades multilingues limitadas al ingles segun el campo language.

## Casos de uso

- Memoria persistente de agentes: el modelo incorpora un memory worker verificado sin fugas, por lo que puede gestionar el almacenamiento y recuperacion de contexto entre turnos en asistentes de larga duracion.
- Toma de decisiones automatizada: el endpoint `/v1/decide` con cabecera de decision y calibracion permite integrar el modelo como arbitro en pipelines de agentes que necesitan elegir acciones con una salida estructurada.
- Analisis de documentos con imagenes: gracias al pipeline image-text-to-text y al proyector mmproj, puede procesar capturas, diagramas o formularios escaneados junto a instrucciones textuales.
- Razonamiento multi-paso con thinking mode: el soporte de etiquetas think y de pesos MTP permite activar razonamiento extendido y acelerar la generacion especulativa en tareas de planificacion.
- Despliegue local en estaciones de trabajo: con el tier IQ4_XS (31,01 GB) y `llama.cpp` es posible ejecutar el modelo en equipos con suficiente VRAM o memoria unificada, sin depender de APIs externas.
- Servicio de inferencia autoalojado: el ejemplo de `llama-server` con `-ngl 99 -fa on -c 65536` permite levantar un endpoint compatible con la API de chat en el puerto 8114 para integrarlo en aplicaciones internas.
- Evaluacion de calidad de cuantizaciones: los datos de perplejidad y las pruebas funcionales publicadas permiten comparar tiers y elegir el equilibrio entre tamano y fidelidad para produccion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos de rendimiento publicados son de perplejidad y pruebas funcionales de las cuantizaciones:

| Fichero | Tamano | Perplejidad WikiText-2 (c=512) | `/v1/decide` JEV | Memory worker | Vision |
|---|---:|---:|---:|---:|---:|
| rivet-1-IQ4_XS.gguf | 31,01 GB | 6,5215 ± 0,18875 | 8/8 | 4/4, 0 fugas | PASS |
| rivet-1-Q4_K_M.gguf | 36,00 GB | 6,5122 ± 0,18795 | 8/8 | 4/4, 0 fugas | PASS |
| rivet-1-Q5_K_M.gguf | 40,83 GB | 6,4106 ± 0,18532 | 8/8 | 4/4, 0 fugas | PASS |
| rivet-1-Q6_K.gguf | 51,00 GB | 6,3596 ± 0,18320 | 8/8 | 4/4, 0 fugas | PASS |
| rivet-1-Q8_0.gguf | 59,40 GB | 6,3246 ± 0,18190 | 8/8 | 4/4, 0 fugas | PASS |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 31 GB para IQ4_XS, 36 GB para Q4_K_M, 41 GB para Q5_K_M, 51 GB para Q6_K y 59,4 GB para Q8_0, mas unos 0,9 GB adicionales para el proyector mmproj si se usa vision.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU para los tiers altos; una RTX 4090 (24 GB) no puede alojar el modelo completo en un solo dispositivo.
- Cabe en GPU de consumo: no de forma completa en GPUs de 24 GB; es viable en configuraciones con memoria unificada amplia (por ejemplo, Apple Silicon de gama alta) o mediante offload parcial a CPU con `llama.cpp`.
- Opciones de despliegue: `llama.cpp` / `llama-server` (soporte oficial documentado), y variantes del modelo base para vLLM, SGLang, AWQ y MLX publicadas en repositorios separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rivet-1-GGUF | 55,5 mil millones | 65.536 | Apache 2.0 | GGUF, NVFP4, AWQ, MLX |
| rivet-1 (BF16) | 55,5 mil millones | no disponible | Apache 2.0 | safetensors/BF16 en Hugging Face |
| rivet-1-NVFP4 | no disponible | no disponible | Apache 2.0 | NVFP4 para Blackwell, SGLang y vLLM |
| rivet-1-AWQ | no disponible | no disponible | Apache 2.0 | W4A16-AWQ |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otras familias con el mismo tamano o la misma tarea.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- No se han publicado evaluaciones de sesgo, toxicidad o robustez, por lo que el riesgo de sesgos es desconocido.
- Como todo modelo generativo, existe riesgo de alucinacion; las salidas del endpoint `/v1/decide` deberian validarse en produccion.
- El contexto documentado en el ejemplo es de 65.536 tokens; no se especifica el maximo arquitectonico real del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo base es de un autor sin trayectoria publica verificable; conviene auditar los pesos antes de usos criticos.
- La licencia Apache 2.0 permite uso comercial, pero las cuantizaciones derivan de un modelo base cuyos datos de entrenamiento y procedencia no estan documentados en la informacion disponible.
- Los tiers altos requieren hardware de gama alta (mas de 50 GB de memoria para Q6_K y Q8_0), lo que limita el despliegue en equipos de consumo.
- El uso de vision requiere cargar el fichero mmproj correspondiente; sin el, el modelo solo procesa texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/philbert440/rivet-1-GGUF
- Modelo base BF16: https://huggingface.co/philbert440/rivet-1
- Cuantizacion NVFP4: https://huggingface.co/philbert440/rivet-1-NVFP4
- Cuantizacion AWQ: https://huggingface.co/philbert440/rivet-1-AWQ
- MLX 4-bit: https://huggingface.co/philbert440/rivet-1-MLX-4bit
- MLX 6-bit: https://huggingface.co/philbert440/rivet-1-MLX-6bit
- Embedder complementario: https://huggingface.co/philbert440/rh-embed-1
- Pagina del proyecto: https://rivethub.ai/rivet-1.html
- llama.cpp: https://github.com/ggml-org/llama.cpp
