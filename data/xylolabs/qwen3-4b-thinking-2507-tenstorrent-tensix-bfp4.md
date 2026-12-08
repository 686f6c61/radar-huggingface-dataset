# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base es un transformer denso de 4.411.424.256 parametros (4,4 mil millones) especializado en razonamiento extendido, con una ventana de contexto de 256K tokens y capacidades mejoradas de razonamiento logico, matematicas, ciencia y codigo.

La contribucion de este repositorio no es el modelo en si, sino el formato de pesos: Xylolabs aplica cuantizacion de bloque en coma flotante (block floating point, BFP) con precisiones bfloat4_b y bfloat8_b sobre las capas de atencion y MLP, dejando el resto en bf16. El resultado son dos carpetas independientes, `bfp4/` (2,822 GB empaquetados, KL media de 0,04599 frente a BF16) y `bfp8/` (4,639 GB, KL media de 0,00087), lo que permite desplegar el modelo en hardware Tensix con un coste de memoria muy reducido.

Es relevante ahora porque los NPU de Tenstorrent (familia Wormhole y Blackhole) son una alternativa de inferencia de bajo consumo frente a GPU, y este repositorio ofrece pesos listos para `ttnn`/`tt-metal` con herramientas de empaquetado y verificacion incluidas. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en block floating point para Tensix |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (segun model card del modelo base) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json`/`quant8.json` e indice de shards) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer denso de 4,4 mil millones de parametros con atencion multi-cabeza y capas MLP convencionales, entrenado por Alibaba Qwen con un enfasis explicito en razonamiento de cadena larga (thinking mode). La version 2507 amplia la longitud de pensamiento y mejora instrucciones, uso de herramientas y comprension de contexto largo hasta 256K tokens. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica de este repositorio es la cuantizacion BFP para Tensix: se empaquetan las matrices de atencion y MLP en formatos `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, que comparten un exponente por bloque de valores, y se conserva el resto de pesos en bf16. Las herramientas `pack_tensix.py` y `verify_grid.py` (del proyecto tensix-bfp-gptq v0.1.0) permiten empaquetar y verificar la ida y vuelta de los valores contra el tensor original. La fidelidad se mide con divergencia KL sobre 16.256 posiciones de texto en ingles y coreano, tanto en texto plano como con plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento extendido con modo de pensamiento (etiquetas think), optimizado para tareas de alta complejidad.
- Razonamiento logico, matematicas, ciencia y codigo, con mejoras notables frente a Qwen3-4B en benchmarks academicos segun la model card del modelo base.
- Comprension de contexto largo de hasta 256K tokens.
- Uso de herramientas y function calling mejorado en la version 2507.
- Seguimiento de instrucciones y alineacion con preferencias humanas reforzados.
- Capacidades multilingues: la evaluacion de la cuantizacion cubre ingles y coreano; el conjunto completo de idiomas no esta detallado en la informacion disponible.
- Ejecucion sobre NPU Tenstorrent Tensix mediante `ttnn`, ademas de inferencia estandar con `transformers`.

## Casos de uso

- Razonamiento matematico y cientifico en entornos con NPU: desplegar la variante BFP8 en un Tenstorrent Wormhole para resolver problemas de varios pasos con contexto largo, aprovechando el bajo consumo del acelerador.
- Analisis de documentos extensos: procesar contratos o informes de hasta 256K tokens en una sola pasada gracias a la ventana de contexto del modelo base, con la variante BFP8 para preservar fidelidad.
- Generacion de codigo asistida: integrar el modelo en pipelines de desarrollo para completar funciones y explicar errores, usando el modo de pensamiento en tareas de depuracion complejas.
- Evaluacion de hardware de inferencia: emplear las dos carpetas BFP4 y BFP8 para medir el compromiso entre calidad (KL 0,04599 frente a 0,00087) y huella de memoria (2,822 GB frente a 4,639 GB) en prototipos sobre Tensix.
- Investigacion sobre cuantizacion de bloque: usar los scripts `pack_tensix.py` y `verify_grid.py` como base para experimentar con otros modelos y formatos BFP en `tt-metal`.
- Asistente tecnico con tool calling: construir agentes que consulten APIs externas y encadenen pasos, apoyandose en las mejoras de uso de herramientas de la version 2507.
- Despliegue en entornos con restricciones de memoria: la variante BFP4 de 2,822 GB permite ejecutar un modelo de razonamiento de 4,4 mil millones de parametros en un NPU con DRAM limitada.

## Benchmarks y rendimiento

La informacion proporcionada solo incluye metricas de fidelidad de la cuantizacion, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (atencion y MLP en bfloat4_b) | 2,822 | 0,04599 |
| BFP8 (atencion y MLP en bfloat8_b) | 4,639 | 0,00087 |

La KL se calcula sobre 16.256 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 2,822 GB (BFP4) y 4,639 GB (BFP8) para los pesos empaquetados; el resto en bf16 anade overhead adicional no cuantificado en la informacion disponible.
- GPU recomendadas: no aplica de forma nativa; el destino principal son NPU Tenstorrent con arquitectura Tensix (Wormhole, Blackhole) mediante `ttnn`/`tt-metal`.
- Inferencia estandar: al cargarse con `transformers` en `dtype="bfloat16"` y `device_map="auto"`, requiere aproximadamente 8-9 GB de memoria en GPU o CPU, por lo que cabe en GPUs consumer con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) y en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: `transformers` (referencia), `ttnn`/`tt-metal` sobre Tensix, y potencialmente `vLLM` o `llama.cpp` si se convierte a formatos estandar, aunque no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/destino |
|---|---|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507-Tensix-BFP4 (este) | 4,41 B | 256K | Apache 2.0 | BFP4/BFP8 para Tensix |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,41 B | 256K | Apache 2.0 | safetensors bf16, GPU/CPU |
| Qwen3-4B (version anterior) | 4,0 B aprox. | 128K aprox. | Apache 2.0 | safetensors bf16 |

La comparativa se limita a variantes de la misma familia porque la informacion proporcionada no incluye datos de rendimiento frente a otros modelos de tamano similar. El valor diferencial de este repositorio es el formato BFP para Tensix, no una mejora de capacidad respecto al modelo base.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04599 frente a BF16, lo que puede degradar tareas de razonamiento sensible; para produccion se recomienda BFP8 (KL 0,00087) o el modelo base en bf16.
- El modelo base puede alucinar, especialmente en tareas de conocimiento factual y con contextos muy largos.
- El modo de pensamiento incrementa la longitud de las respuestas y el coste de inferencia; no es adecuado para tareas triviales.
- La evaluacion de fidelidad solo cubre ingles y coreano; el comportamiento en otros idiomas, incluido el castellano, no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar el aviso de licencia y el archivo NOTICE con los cambios realizados.
- El repositorio esta pensado para hardware Tensix; el uso en GPU requiere cargar los pesos con `transformers` en bf16 y pierde la ventaja de memoria del formato BFP.
- No se documentan sesgos especificos del modelo base en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Model card upstream: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/768f209d9ea81521153ed38c47d515654e938aea/README.md
- Codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Chat Qwen: https://chat.qwen.ai/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
