# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tenstorrent-Tensix-BFP4 es una versión cuantizada en bloque de punto flotante (block floating point) del modelo multimodal Qwen/Qwen3.5-4B, adaptada por Xylolabs para su ejecución nativa sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base lo desarrolla el equipo Qwen de Alibaba y se presenta como un modelo nativo para agentes multimodales, con pipeline image-text-to-text. Esta variante no añade capacidades nuevas: su propósito es reducir la huella de memoria y adaptar los pesos al formato de datos que consumen las NPU de Tenstorrent a través de tt-metal y TTNN.

El repositorio contiene dos carpetas de cuantización, `bfp4/` y `bfp8/`, que aplican `bfloat4_b` y `bfloat8_b` respectivamente a las capas de atención, DeltaNet y MLP, dejando el resto de tensores en bf16 o float32. El tamaño empaquetado pasa de 8,41 GB en BF16 a 3,281 GB en bfp4 y 5,065 GB en bfp8, con una divergencia KL media frente a BF16 de 0,04447 y 0,00084 respectivamente. Es relevante porque demuestra que un modelo de 5.295 millones de parámetros reales puede desplegarse en hardware Tensix con pérdida de calidad controlada y medida objetivamente.

La ficha se centra en lo que la información disponible permite afirmar. Los detalles sobre arquitectura interna del modelo base, composición del dataset de entrenamiento y resultados de benchmarks no están publicados en la model card, por lo que se indican como no disponibles en lugar de inferirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B, con capas de atención, DeltaNet y MLP segun la model card); pesos empaquetados para Tensix con tt-metal/TTNN |
| Parametros totales | 5.295.564.288 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la demo de Tensix menciona una variante `traced_128` y excluye `traced_128k`, pero no se especifica la ventana oficial) |
| Tipos de cuantizacion | bfloat4_b (bfp4), bfloat8_b (bfp8), BF16 y Q4_K_M (referencia llama.cpp, no incluida en el repo) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado Tensix; carpetas `bfp4/` y `bfp8/`; scripts `pack_tensix.py` y `verify_grid.py` |
| Tamano del repo | 17,7 GB |
| Tamano empaquetado | 3,281 GB (bfp4), 5,065 GB (bfp8), 8,41 GB (BF16), 2,783 GB (Q4_K_M) |
| Divergencia KL media vs BF16 | 0,04447 (bfp4), 0,00084 (bfp8), 0,03981 (Q4_K_M) |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal del equipo Qwen, presentado en el blog "Qwen3.5: Towards Native Multimodal Agents" (febrero de 2026). La model card de esta variante menciona explicitamente capas de atención, capas DeltaNet y bloques MLP como las secciones que se cuantizan, lo que sugiere una arquitectura híbrida con mecanismos de atención lineal o recurrente junto a atención estándar. No se detalla el número de capas, la dimensión oculta ni la composición del dataset de preentrenamiento, y tampoco se confirma si hubo RLHF, DPO u otra fase de alineamiento.

La innovación de esta ficha no está en el entrenamiento sino en el proceso de cuantización y empaquetado. Xylolabs aplica block floating point con GPTQ sobre los pesos y genera tensores en formato `bfloat4_b` y `bfloat8_b` listos para TTNN, verificando la ida y vuelta mediante `ttnn.to_torch` en el script de ejemplo. La evaluación de calidad se hace con divergencia KL sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. El repositorio unifica desde el 27 de noviembre de 2026 los antiguos repos separados BFP4 y BFP8.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Procesamiento image-text-to-text: el pipeline declarado es multimodal, por lo que acepta entradas de imagen junto a texto.
- Cuantización selectiva por capas: atención, DeltaNet y MLP en bfp4/bfp8, resto en bf16/float32, lo que preserva precisión en las partes sensibles.
- Ejecución en dos backends: transformers estándar (con `dtype="bfloat16"` y `device_map="auto"`) y Tensix nativo vía ttnn.
- Empaquetado y verificación reproducibles con `pack_tensix.py` y `verify_grid.py`, incluyendo round-trip opcional con `--device`.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: la evaluación KL cubre inglés y coreano; no se declara una lista oficial de idiomas.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4/` o `bfp8/` en una NPU Wormhole o Blackhole y ejecutar inferencia con tt-metal v0.81.1, usando la demo `models/demos/blackhole/qwen36/demo/text_demo.py`. Adecuado cuando el objetivo es aprovechar hardware Tensix en lugar de GPU.
- Prototipado multimodal en local: usar la variante bfp8 con transformers para tareas image-text-to-text donde la fidelidad frente a BF16 importa (KL 0,00084), por ejemplo descripción de imágenes o respuesta a preguntas visuales.
- Evaluación de cuantización: emplear el par bfp4/bfp8 como referencia para medir el impacto de block floating point frente a Q4_K_M en tareas de texto en inglés y coreano, replicando la metodología de KL sobre WikiText-2.
- Investigación en eficiencia de memoria: comparar la huella de 3,281 GB (bfp4) frente a 8,41 GB (BF16) en entornos con DRAM limitada, como placas Tensix de gama baja o configuraciones multi-chip.
- Pipelines de CI para modelos cuantizados: integrar `verify_grid.py` y el round-trip con `--device` en pruebas automáticas que detecten regresiones de empaquetado antes de desplegar.
- Fine-tuning o adaptación posterior sobre el formato bfp8: partir de la variante de mayor fidelidad y aplicar técnicas de adaptación ligera, dado que el resto de tensores permanece en bf16/float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 | Referencia |
|---|---|---|---|
| bfp4 | 3,281 | 0,04447 | Limite 1,5x Q4_K_M |
| bfp8 | 5,065 | 0,00084 | Limite 1,5x Q4_K_M |
| BF16 | 8,41 | 0 | Base |
| Q4_K_M (llama.cpp) | 2,783 | 0,03981 | Referencia externa |

La evaluación cubre 16.312 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No se reportan MMLU, HumanEval, GSM8K ni métricas de throughput o latencia.

## Requisitos de hardware

- VRAM/DRAM estimada: 3,281 GB para bfp4 y 5,065 GB para bfp8 en pesos empaquetados; el repo completo ocupa 17,7 GB.
- Hardware objetivo principal: NPU Tenstorrent Tensix Wormhole y Blackhole, con tt-metal v0.81.1 compilado segun su INSTALLING.md.
- GPU convencionales: la model card muestra carga con transformers y `device_map="auto"`, por lo que puede ejecutarse en GPU con suficiente memoria para bf16 (aproximadamente 10,6 GB solo de pesos, mas overhead de activaciones y cache KV). No se detallan modelos concretos de GPU.
- Consumer GPU: no confirmado en la informacion disponible; por tamano de pesos bf16, encajaria en GPUs de 16 GB o mas, pero no hay validacion publicada.
- Opciones de despliegue: transformers (referencia), tt-metal/TTNN en Tensix, y Q4_K_M mediante llama.cpp como referencia de calidad (no incluido en el repo).
- Latencia y throughput: no disponibles. La demo de Tensix menciona variantes `traced_128` y `traced_128k`, lo que sugiere pruebas con longitudes de secuencia de 128 y 128k tokens, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4 | 5.295.564.288 | no disponible | bfp4, bfp8, BF16 | Apache 2.0 | Hugging Face, 176 descargas |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | BF16 y otras del ecosistema | Apache 2.0 | Hugging Face |
| Q4_K_M de llama.cpp (referencia) | mismo modelo base | no disponible | Q4_K_M | Apache 2.0 | Generado por el usuario |

La comparativa se limita al modelo base y a la referencia Q4_K_M porque la información proporcionada no incluye otros modelos de la misma categoría con datos verificables. No se dispone de comparaciones de rendimiento en benchmarks frente a alternativas.

## Limitaciones y advertencias

- La cuantización bfp4 introduce una divergencia KL media de 0,04447 frente a BF16, superior a la de Q4_K_M (0,03981); para tareas sensibles a la precisión conviene usar bfp8.
- El hardware objetivo es específico de Tenstorrent; fuera de Tensix el modelo se ejecuta como un transformer bf16 convencional, perdiendo la ventaja de eficiencia.
- No se declara una lista oficial de idiomas soportados; la validación de calidad solo cubre inglés y coreano, por lo que el comportamiento en castellano no está medido.
- No hay datos publicados sobre sesgos, tasas de alucinación, tool calling, agentes o modo thinking del modelo base en esta variante.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados por Xylolabs y la atribución al modelo base.
- El repositorio se actualizó el 27 de noviembre de 2026 fusionando los antiguos repos BFP4 y BFP8; verificar rutas y nombres de carpeta al integrar en pipelines existentes.
- El tamaño del repo (17,7 GB) incluye ambas variantes; descargar solo la carpeta necesaria con `--include` para ahorrar ancho de banda y disco.
- No se dispone de cifras de latencia ni throughput, por lo que no es posible garantizar acuerdos de nivel de servicio sin medición previa en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix/blob/main/LICENSE
- Revisión del modelo base citada: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
