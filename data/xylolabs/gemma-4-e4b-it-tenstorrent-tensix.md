# Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix

## Resumen

Gemma 4 E4B IT es un modelo multimodal (pipeline any-to-any) desarrollado por Google, publicado originalmente en el repositorio google/gemma-4-E4B-it. Esta ficha concreta es una cuantización realizada por Xylolabs para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole), distribuida en dos variantes de precisión de bloque: bfloat4_b (BFP4) y bfloat8_b (BFP8). El objetivo es permitir la inferencia del modelo sobre hardware Tensix mediante las pilas tt-metal, ttnn y tt-forge, en lugar de GPUs convencionales.

La cuantización aplica formatos block-floating-point exclusivamente a las matrices de atención y MLP, manteniendo en bf16 el LM head, los embeddings, las normas, y los módulos de audio y visión. Según la model card, la variante BFP8 conserva un KL medio de 0,00169 frente a BF16 y un top-1 del 98,12 %, mientras que BFP4 sube el KL a 0,09700 y baja el top-1 al 86,56 %, medido sobre 7.968 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia coreana) con la plantilla de chat.

Es relevante para quienes despliegan modelos generativos en aceleradores de Tenstorrent y necesitan pesos ya empaquetados en el layout TILE de ttnn, con scripts de verificación incluidos (pack_tensix.py, verify_grid.py) y licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) del modelo base Gemma 4 E4B IT; cuantizacion block-floating-point para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atención y MLP; bf16 en LM head, embeddings, normas, audio y visión |
| Idiomas soportados | no disponible (evaluación de la cuantización sobre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout Tensix (index.json + quant4.json), cargable con transformers y ttnn |
| Tamano del repo | 25,3 GB (bfp4 empaquetado 9,444 GB; bfp8 empaquetado 11,337 GB; BF16 de referencia 15,04 GB) |
| Modelo base | google/gemma-4-E4B-it |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (NPU Tensix) |

## Arquitectura y entrenamiento

Esta ficha no entrena un modelo nuevo: cuantiza los pesos de google/gemma-4-E4B-it, un transformer multimodal de la familia Gemma 4, para su ejecución sobre NPU Tensix. La cuantización se aplica en formato block-floating-point: cada bloque de valores comparte un exponente y los mantiene con 4 u 8 bits de mantisa (bfloat4_b y bfloat8_b), lo que reduce el espacio respecto a BF16 sin recurrir a escalas por canal. Solo se cuantizan las proyecciones de atención y MLP; el resto de tensores permanece en bf16 para preservar la calidad de la cabeza de salida y de los codificadores de audio y visión.

El proceso se apoya en la herramienta tensix-bfp-gptq (commit 5c52065) de Xylolabs, que incluye los scripts de empaquetado y verificación. La model card no detalla el dataset de calibración ni el número de tokens de entrenamiento del modelo base; únicamente documenta la evaluación de fidelidad de la cuantización: KL medio y top-1 sobre 7.968 posiciones de WikiText-2 y Wikipedia coreana, en plantilla de chat. Como referencia, se incluye una cuantización Q4_K_M generada con llama.cpp v0.9.0 sin importance matrix, con KL 0,19989 y top-1 81,05 %, peor que BFP4 en ambas métricas.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Gemma 4 E4B IT.
- Procesamiento any-to-any: el pipeline declarado incluye entrada y salida multimodal (texto, imagen y audio) a través de AutoModelForImageTextToText.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizador.
- Ejecución en dos precisiones seleccionables por carpeta (bfp4 y bfp8), con round-trip verificable en dispositivo Tensix.
- Carga estándar con transformers (dtype bfloat16, device_map auto) además de la ruta nativa ttnn.
- Capacidades específicas del modelo base como tool calling, agentes o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en NPU Tenstorrent: cargar la carpeta bfp8 en un acelerador Wormhole o Blackhole para servir inferencia multimodal sin GPU, usando ttnn.as_tensor con TILE_LAYOUT y DRAM_MEMORY_CONFIG.
- Validación de fidelidad de cuantización: comparar la salida de bfp4 y bfp8 frente a BF16 con pack_tensix.py y verify_grid.py (añadiendo --device para round-trip en hardware) antes de promover un checkpoint a producción.
- Servicio de chat multimodal en el borde: al ocupar bfp4 unos 9,4 GB empaquetados frente a 15,04 GB en BF16, encaja en escenarios con memoria DRAM limitada en el acelerador.
- Investigación en formatos block-floating-point: usar los pesos como referencia reproducible (KL 0,09700 en BFP4 y 0,00169 en BFP8) para estudiar el impacto de la precisión en tareas de texto inglés y coreano.
- Prototipado con transformers: cargar la carpeta bfp4 con AutoModelForImageTextToText y device_map auto para evaluar el modelo en CPU/GPU antes de portarlo a Tensix.
- Integración en pipelines tt-forge: incorporar los pesos empaquetados a flujos de compilación de modelos para Tenstorrent, aprovechando la estructura quant4.json e index.json.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL medio a BF16 | Top-1 (%) |
|---|---|---|---|
| bfp4 | 9,444 | 0,09700 | 86,56 |
| bfp8 | 11,337 | 0,00169 | 98,12 |
| BF16 (referencia) | 15,04 | 0 | 100 |
| Q4_K_M (llama.cpp) | 5,335 | 0,19989 | 81,05 |

Medición sobre 7.968 posiciones de inglés y coreano (WikiText-2 test y Wikipedia coreana) con la plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole; no está pensado para GPU convencional en su ruta nativa.
- Memoria: bfp4 ocupa 9,444 GB empaquetados y bfp8 11,337 GB; el repo completo son 25,3 GB, por lo que conviene descargar solo la carpeta necesaria con hf download --include.
- Carga con transformers: requiere dtype bfloat16 y device_map auto; el consumo en VRAM no está especificado en la información disponible.
- Despliegue: ttnn (open_device, as_tensor, to_torch) y tt-metal; los scripts pack_tensix.py y verify_grid.py acompañan a cada carpeta.
- GPU consumer: no disponible; la model card no documenta ejecución en RTX 4090 u otras GPU de consumo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix (bfp8) | no disponible | no disponible | Apache 2.0 | Hugging Face | Cuantización BFP8 para Tensix; KL 0,00169, top-1 98,12 % |
| Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix (bfp4) | no disponible | no disponible | Apache 2.0 | Hugging Face | Cuantización BFP4 para Tensix; KL 0,09700, top-1 86,56 % |
| google/gemma-4-E4B-it (BF16) | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; 15,04 GB; referencia de calidad |
| Q4_K_M (llama.cpp, mismo checkpoint) | no disponible | no disponible | Apache 2.0 | Generado localmente | 5,335 GB; KL 0,19989, top-1 81,05 % |

## Limitaciones y advertencias

- La cuantización BFP4 degrada notablemente la fidelidad: top-1 del 86,56 % frente al 100 % de BF16, con KL de 0,09700; no se recomienda para tareas sensibles a la precisión sin evaluación previa.
- La evaluación de fidelidad solo cubre inglés y coreano sobre WikiText-2 y Wikipedia coreana; no hay datos para otros idiomas ni para tareas multimodales.
- La model card no documenta sesgos, riesgo de alucinación ni limitaciones específicas del modelo base; deben consultarse en la ficha de google/gemma-4-E4B-it.
- Los pesos están empaquetados para el layout Tensix; usarlos fuera de ttnn requiere el flujo de transformers indicado y puede no reproducir el rendimiento esperado.
- El repositorio del modelo base no incluye fichero LICENSE según la model card; el LICENSE de esta ficha contiene el texto estándar Apache 2.0 y NOTICE lista los cambios.
- No hay datos publicados de latencia, throughput ni consumo energético en hardware Tensix.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/5c52065fffec88021a0703a1bfe5266e4c674711
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper del modelo base (Gemma 4 Technical Report): https://arxiv.org/abs/2607.02770
