# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8

## Resumen

Gemma-4-E4B-Tenstorrent-Tensix-BFP8 es una versión cuantizada del modelo google/gemma-4-E4B, adaptada por Xylolabs para su ejecución en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, núcleos Tensix). El modelo original es un transformer multimodal (pipeline any-to-any) de la familia Gemma 4 de Google, con 8.667 millones de parámetros totales según los safetensors del repo. Esta variante aplica cuantización de bloque en coma flotante (block floating point, BFP), concretamente bfloat8_b en las capas de atención y MLP, manteniendo el resto en bf16.

La relevancia de esta ficha reside en que no es un modelo nuevo, sino un artefacto de despliegue: empaqueta los pesos para que puedan cargarse directamente en el hardware Tensix mediante tt-metal y ttnn, con scripts de empaquetado y verificación incluidos. El repo contiene dos carpetas, bfp4 y bfp8, con distintos compromisos entre tamaño y fidelidad numérica respecto al BF16 original.

El modelo base conserva la licencia Apache 2.0 y la model card indica que se trata del modelo preentrenado, sin plantilla de chat, por lo que su uso directo es de continuación de texto salvo que se aplique un post-entrenamiento o una plantilla externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any); detalles internos del base no disponibles en la información proporcionada |
| Parámetros totales | 8.667.245.130 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat8_b (BFP8) y bfloat4_b (BFP4) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con índice model.safetensors.index.json y metadatos quant4.json) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B, un transformer multimodal de la familia Gemma 4 (Gemma Team, 2026, arXiv:2607.02770). La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron fases de RLHF o DPO. El pipeline declarado es any-to-any, lo que implica entradas y salidas multimodales, aunque la model card no especifica qué modalidades concretas cubre.

La innovación de esta variante es la cuantización block floating point orientada al hardware Tensix. Las capas de atención y MLP se almacenan en bfloat8_b (carpeta bfp8) o bfloat4_b (carpeta bfp4), mientras el resto de tensores permanece en bf16. El repo incluye los scripts pack_tensix.py y verify_grid.py, que empaquetan las matrices en formato tile para ttnn y verifican la ida y vuelta de los valores empaquetados. La fidelidad se mide con divergencia KL sobre 8.176 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano): 0,00186 para BFP8 y 0,05101 para BFP4, frente a 0,24892 de una referencia Q4_K_M de llama.cpp con proyecciones en Q8_0.

## Capacidades

- Generación de texto y continuación de texto; la model card indica explícitamente que es el modelo preentrenado y no incluye plantilla de chat.
- Procesamiento multimodal any-to-any según el pipeline declarado, aunque la información disponible no detalla las modalidades exactas.
- Capacidades de razonamiento, código y matemáticas del modelo base: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la evaluación de cuantización cubre inglés y coreano; el conjunto completo de idiomas no está disponible.
- Capacidad especial de despliegue: ejecución nativa en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp8 en una NPU Wormhole o Blackhole para servir inferencia de Gemma 4 E4B sin GPU, usando el script pack_tensix.py para empaquetar las matrices en formato tile.
- Evaluación de cuantización BFP: comparar la fidelidad de bfp8 (KL 0,00186) y bfp4 (KL 0,05101) frente a BF16 y a una referencia Q4_K_M en un pipeline propio, usando verify_grid.py para validar el round-trip de los pesos.
- Investigación en aceleradores alternativos: estudiar el rendimiento de modelos multimodales de 8,6B parámetros sobre núcleos Tensix frente a soluciones GPU equivalentes.
- Prototipado de continuación de texto: al ser un modelo preentrenado sin plantilla de chat, encaja en tareas de completado y generación libre con prompts de texto plano.
- Base para post-entrenamiento: partir de los pesos cuantizados o del BF16 original para ajuste fino o alineación posterior, dado que la licencia Apache 2.0 lo permite.
- Benchmarking de memoria: medir el ahorro de huella (11,337 GB en bfp8 frente a 15,04 GB en BF16) en entornos con DRAM limitada en la NPU.

## Benchmarks y rendimiento

La información proporcionada solo incluye métricas de fidelidad de cuantización (divergencia KL), no resultados de benchmarks de tareas como MMLU, HumanEval o GSM8K.

| Variante | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 9,365 | 0,05101 |
| bfp8 | 11,337 | 0,00186 |
| BF16 (base) | 15,04 | 0 |
| Q4_K_M, blk.N.proj Q8_0 (llama.cpp) | 5,349 | 0,24892 |

La KL se calcula sobre 8.176 posiciones de inglés y coreano, con un límite de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM/DRAM estimada: 11,337 GB para la carpeta bfp8 y 9,365 GB para bfp4 (tamaños empaquetados); el BF16 original ocupa 15,04 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante tt-metal y ttnn.
- GPU consumer: la model card muestra un ejemplo de carga con transformers y dtype bfloat16, pero no se documenta soporte ni rendimiento en GPU consumer concretas; no disponible.
- Opciones de despliegue: ttnn (tt-metal) para Tensix; transformers para carga en bf16; scripts pack_tensix.py y verify_grid.py para empaquetado y verificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-Tenstorrent-Tensix-BFP8 | 8.667.245.130 | no disponible | BFP8 / BFP4 | Apache 2.0 | Hugging Face (167 descargas) |
| google/gemma-4-E4B (base) | 8.667.245.130 | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Q4_K_M de llama.cpp (referencia) | mismo base | no disponible | Q4_K_M con proyecciones Q8_0 | Apache 2.0 | llama.cpp |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de la misma categoría; la comparación se limita a tamaño, formato y fidelidad de cuantización.

## Limitaciones y advertencias

- Es el modelo preentrenado: no incluye plantilla de chat ni alineación conversacional, por lo que puede producir continuaciones incoherentes o no seguir instrucciones.
- La cuantización BFP4 introduce una divergencia KL de 0,05101, notablemente superior a BFP8 (0,00186); para tareas sensibles a la precisión conviene usar bfp8 o BF16.
- La evaluación de fidelidad solo cubre inglés y coreano sobre 8.176 posiciones; el comportamiento en otros idiomas o dominios no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje preentrenados; no se documentan mitigaciones específicas.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Dependencia de hardware Tenstorrent: el formato tile y los scripts de empaquetado están pensados para Tensix; fuera de ese hardware el valor añadido del repo es limitado.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse el aviso de cambios (NOTICE) y las atribuciones correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper de Gemma 4: https://arxiv.org/abs/2607.02770
