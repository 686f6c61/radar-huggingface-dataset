# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Esta ficha describe una cuantizacion del modelo Qwen2.5-14B-Instruct-1M, desarrollada por Xylolabs y optimizada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. El modelo base es un transformer decoder-only de 14.700 millones de parametros con una ventana de contexto de hasta 1.000.000 de tokens, entrenado por el equipo Qwen de Alibaba. La aportacion de Xylolabs consiste en aplicar cuantizacion de bloque en coma flotante (block floating point, BFP) mediante un pipeline propio (tensix-bfp-gptq) para reducir el peso en memoria y adaptar los pesos al formato nativo de las unidades Tensix (tt-metal/ttnn).

El resultado son dos variantes empaquetadas: BFP4 (13,756 GB) y BFP8 (17,154 GB), que rebajan sustancialmente los aproximadamente 29 GB en bf16 del modelo original. La variante BFP8 presenta una divergencia media de KL de 0,00197 frente a bf16, mientras que BFP4 sube a 0,07850, lo que orienta cada variante a escenarios de calidad frente a escenarios de ahorro de memoria. Ambas se distribuyen en safetensors con metadatos de cuantizacion (quant4.json e indice de pesos) y scripts de empaquetado y verificacion.

La relevancia actual reside en que permite desplegar un modelo de 14B con contexto de un millon de tokens sobre hardware NPU alternativo a las GPU, con licencia Apache 2.0 y pesos compatibles tanto con transformers como con el runtime ttnn de Tenstorrent. El repositorio tiene 165 descargas y ningun like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point para Tensix |
| Parametros totales | 14.700 millones (modelo base Qwen2.5-14B-Instruct-1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 de tokens (modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en gate/up del MLP, bfloat8_b en atencion y down del MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | en (segun la model card); el modelo base Qwen2.5 es multilingue, pero la ficha declara solo ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos de cuantizacion (quant4.json, model.safetensors.index.json) y scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2.5, con 14.700 millones de parametros y soporte de contexto extendido hasta 1.000.000 de tokens, segun el informe tecnico Qwen2.5-1M (arXiv:2501.15383). El entrenamiento original incluye ajuste por instrucciones y tecnicas de alineacion propias de Qwen, aunque esta ficha no dispone de detalles sobre el numero exacto de tokens, la composicion del dataset ni las etapas de RLHF o DPO.

La innovacion de esta version es la cuantizacion BFP: en lugar de escalas por tensor o por canal, se agrupan bloques de valores y se comparte un exponente por bloque, lo que encaja con el formato de tiles de las NPU Tensix. La variante BFP8 cuantiza atencion y MLP en bfloat8_b manteniendo el resto en bf16; la BFP4 baja gate y up del MLP a bfloat4_b y mantiene atencion y down en bfloat8_b. La calibracion de KL se midio sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). El repositorio incluye scripts para empaquetar matrices en ttnn (TILE_LAYOUT, DRAM_MEMORY_CONFIG) y verificar el round-trip de valores.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Qwen2.5-14B-Instruct-1M.
- Procesamiento de contextos muy largos, hasta 1.000.000 de tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Generacion de codigo y matematicas, capacidad propia de la familia Qwen2.5-Instruct.
- Soporte de plantilla de chat (apply_chat_template) para conversaciones con roles system, user y assistant.
- Capacidades multilingues del modelo base (aunque la model card declara solo ingles como idioma oficial).
- Ejecucion sobre NPU Tensix mediante ttnn, con empaquetado de matrices en bfloat4_b y bfloat8_b.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Analisis de documentos extensos: el contexto de hasta 1M tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada, con la variante BFP8 para preservar calidad.
- Despliegue en hardware Tenstorrent: equipos con NPU Tensix pueden ejecutar el modelo sin GPU, usando los pesos empaquetados y el runtime ttnn para inferencia local.
- Generacion de codigo en pipelines internos: el modelo base es competente en codigo y la variante BFP8 mantiene una divergencia de KL baja (0,00197), adecuada para tareas de autocompletado y revision.
- Resumen y extraccion de informacion de corpus largos: con contexto de un millon de tokens se pueden resumir informes anuales o transcripciones completas sin trocear.
- Chatbot de soporte con memoria larga: la ventana extendida permite mantener historiales de conversacion muy largos, util en atencion al cliente tecnica.
- Investigacion en cuantizacion: los scripts pack_tensix.py y verify_grid.py y los datos de KL permiten reproducir y comparar estrategias BFP4 frente a BFP8.
- Prototipado en entornos con memoria limitada: la variante BFP4 (13,756 GB) reduce el peso para pruebas en nodos con poca DRAM de NPU.

## Benchmarks y rendimiento

| Variante | Formato de cuantizacion | Tamano empaquetado (GB) | KL medio frente a bf16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en gate/up del MLP; bfloat8_b en atencion y down; resto bf16 | 13,756 | 0,07850 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP; resto bf16 | 17,154 | 0,00197 |

La divergencia de KL se calculo sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas para estas variantes cuantizadas.

## Requisitos de hardware

- VRAM/DRAM estimada: 13,756 GB para BFP4 y 17,154 GB para BFP8 (pesos empaquetados); el modelo base en bf16 ronda los 29 GB.
- Hardware objetivo: NPU Tenstorrent Tensix con runtime tt-metal/ttnn; el empaquetado usa ttnn.open_device, TILE_LAYOUT y DRAM_MEMORY_CONFIG.
- GPU: no es el destino principal de esta cuantizacion; la model card muestra un ejemplo con transformers y device_map="auto", pero no detalla GPUs concretas ni VRAM en GPU.
- Cabe en GPU de consumo solo si se dispone de suficiente memoria para los pesos empaquetados y el runtime; no se especifican modelos concretos en la informacion disponible.
- Despliegue: transformers (AutoModelForCausalLM con dtype bfloat16) y ttnn para Tensix; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix (esta ficha) | 14,7B | 1M | BFP4 / BFP8 | Apache 2.0 | Hugging Face, 165 descargas |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14,7B | 1M | bf16 | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct (sin 1M) | 14,7B | 32.768 tokens (tipico) | bf16 y GGUF/AWQ de terceros | Apache 2.0 | Hugging Face |

La comparativa se limita al linaje Qwen2.5-14B porque la informacion disponible no incluye otros modelos cuantizados para Tensix con los que contrastar. No se dispone de datos de rendimiento por tarea para comparar calidad entre variantes mas alla del KL.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL notable (0,07850) frente a bf16; puede degradar la calidad en tareas sensibles.
- La model card declara solo ingles como idioma soportado, aunque el modelo base es multilingue; el uso en otros idiomas no esta garantizado por el autor de la cuantizacion.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en la variante BFP4.
- El destino principal es hardware Tensix; el uso en GPU o CPU no esta optimizado ni documentado en detalle.
- No se documentan capacidades de tool calling, agentes ni modo thinking para esta variante.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con los cambios realizados por Xylolabs.
- El repositorio tiene un volumen de descargas bajo (165) y ningun like, lo que limita la validacion comunitaria.
- Los scripts pack_tensix.py y verify_grid.py requieren el entorno ttnn y una NPU Tensix para el round-trip completo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
