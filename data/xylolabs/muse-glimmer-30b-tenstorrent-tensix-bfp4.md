# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo multimodal Muse-Glimmer-30B de meta-models, publicada por Xylolabs y optimizada para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un modelo de imagen-texto-a-texto de 30.000 millones de parámetros, y esta variante convierte las capas de atención y MLP a formato bloque flotante bfloat4_b mediante cuantización GPTQ, manteniendo el resto de los pesos en bf16.

La relevancia de esta publicación radica en que ofrece una ruta de despliegue de un modelo multimodal de 30B sobre hardware alternativo a las GPU de NVIDIA, con un tamaño empaquetado de 23,409 GB en BFP4 y un error de divergencia KL medio de 0,03407 frente a BF16 sobre 15.880 posiciones de texto en inglés y coreano. El repositorio incluye también una variante BFP8 (35,991 GB, KL medio de 0,00089) y herramientas de desempaquetado a rejillas safetensors BF16 para su uso con Transformers.

El modelo se distribuye con licencia Apache 2.0, requiere transformers 5.22.1 o superior y se carga mediante `AutoModelForImageTextToText` o `MuseGlimmerForConditionalGeneration`, no mediante `AutoModelForCausalLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP, resto bf16); BFP8 (bfloat8_b en atención y MLP, resto bf16); GPTQ con block floating point |
| Idiomas soportados | No disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0, con política de uso (USAGE_POLICY.md) |
| Formato de pesos | safetensors empaquetados en tiles (bfp4-packed/, bfp8-packed/); desempaquetables a rejilla BF16 |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B es un modelo multimodal de tipo image-text-to-text desarrollado por meta-models. La model card no detalla la arquitectura interna (tipo de atención, número de capas, composición del dataset de entrenamiento, uso de RLHF o DPO), por lo que estos datos no están disponibles en la información proporcionada.

La contribución técnica de esta variante es la cuantización con block floating point (BFP) y GPTQ orientada específicamente a las NPU Tensix de Tenstorrent, utilizando las pilas tt-metal, ttnn y tt-forge. Las capas de atención y MLP se convierten a bfloat4_b o bfloat8_b, mientras que el resto de los pesos permanece en bf16. Los pesos se almacenan en formato empaquetado por tiles y pueden desempaquetarse a una rejilla BF16 compatible con Transformers mediante la herramienta `tensix_bfp.packed unpack`. La evaluación de fidelidad se realizó midiendo la divergencia KL media frente a BF16 sobre 15.880 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto y genera texto.
- Razonamiento y generación de texto en inglés y coreano (idiomas cubiertos en la evaluación de fidelidad; el conjunto completo de idiomas no está disponible).
- Carga nativa en transformers 5.x sin código remoto, a través de `AutoModelForImageTextToText` o `MuseGlimmerForConditionalGeneration`.
- Ejecución sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante tt-metal v0.81.1 o superior.
- Soporte de tool calling, function calling, agentes, modo de razonamiento, visión avanzada o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal sobre hardware Tenstorrent: despliegue de un modelo de 30B en aceleradores Wormhole o Blackhole, evitando la dependencia de GPU NVIDIA en entornos de borde o centros de datos con NPU Tensix.
- Investigación en cuantización de baja precisión: uso de las variantes BFP4 y BFP8 como referencia reproducible para estudiar el impacto de block floating point en modelos multimodales de 30B, con métricas KL publicadas.
- Evaluación de fidelidad de cuantización: comparación directa entre BFP4 (KL 0,03407) y BFP8 (KL 0,00089) sobre WikiText-2 y Wikipedia en coreano para decidir el compromiso entre tamaño (23,409 GB frente a 35,991 GB) y degradación.
- Prototipado de pipelines image-text-to-text en entornos de desarrollo con Transformers: carga mediante `AutoModelForImageTextToText` en transformers 5.22.1 o superior con prompts solo de texto, y desempaquetado a BF16 para depuración.
- Integración en demos de tt-metal: ejecución del demo `models/demos/muse_glimmer_30b/demo/text_demo.py` con configuraciones como dp1-tp4-b1-greedy para validar el despliegue en malla Tensix.
- Despliegue con memoria reducida: la variante BFP4 empaquetada ocupa 23,409 GB, lo que facilita encajar el modelo en configuraciones de memoria más ajustadas que la variante BFP8 o el modelo en BF16.

## Benchmarks y rendimiento

| Metrica | BFP4 (`bfp4-packed/`) | BFP8 (`bfp8-packed/`) |
|---|---|---|
| Tamano empaquetado (GB) | 23,409 | 35,991 |
| Divergencia KL media frente a BF16 | 0,03407 | 0,00089 |
| Posiciones evaluadas | 15.880 (WikiText-2 test, Wikipedia coreana; texto plano y plantilla de chat) | 15.880 (mismas condiciones) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite a BENCHMARKS.md para el detalle completo de métricas y comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño empaquetado de los pesos es de 23,409 GB (BFP4) y 35,991 GB (BFP8), pero la memoria total de ejecución depende de la arquitectura Tensix y no se especifica.
- GPU recomendadas: no aplica; el modelo está cuantizado para NPU Tensix de Tenstorrent (Wormhole y Blackhole), no para GPU.
- Compatibilidad con GPU de consumo: no disponible; el formato de pesos empaquetado en tiles está orientado a Tensix. Para su uso en Transformers es necesario desempaquetar a BF16, lo que implica un tamaño de rejilla mayor que el empaquetado.
- Opciones de despliegue: tt-metal v0.81.1 o superior con tt-forge/ttnn; Transformers 5.22.1 o superior tras desempaquetar con `tensix_bfp.packed unpack`; descarga mediante `hf download` con el patrón `bfp4-packed/*`.
- Latencia y throughput estimados: no disponibles. La model card menciona configuraciones de demo como dp1-tp4-b1-greedy, pero no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 (este) | 30B (sin verificar) | No disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face (Xylolabs) |
| Muse-Glimmer-30B (base) | 30B (sin verificar) | No disponible | BF16 | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-30B-Tenstorrent-Tensix (BFP8) | 30B (sin verificar) | No disponible | BFP8 para Tensix | Apache 2.0 | Hugging Face (Xylolabs) |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de otros autores; la única comparativa cuantitativa disponible es la divergencia KL frente a BF16 entre las variantes BFP4 y BFP8.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,03407 frente a BF16, aproximadamente 38 veces mayor que la de BFP8 (0,00089); para tareas sensibles a la precisión puede ser preferible BFP8.
- El recuento de parámetros de 30B no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- El modelo está orientado a NPU Tensix; su ejecución en GPU requiere desempaquetar los pesos a BF16, lo que aumenta el espacio en disco y memoria respecto al formato empaquetado.
- Requiere transformers 5.22.1 o superior y carga mediante `AutoModelForImageTextToText` o `MuseGlimmerForConditionalGeneration`; usar `AutoModelForCausalLM` no es correcto.
- La evaluación de fidelidad solo cubre inglés y coreano; el comportamiento en otros idiomas no está documentado.
- Licencia Apache 2.0 con política de uso adicional (USAGE_POLICY.md) que debe revisarse antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No hay datos publicados sobre sesgos, tasas de alucinación, longitud de contexto ni rendimiento en tareas de razonamiento o código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks (referenciado en la model card): ./BENCHMARKS.md
- Documento de política de uso (referenciado en la model card): ./USAGE_POLICY.md
- Documento de cambios (referenciado en la model card): ./NOTICE
- Guía de instalación de tt-metal (referenciada en la model card): INSTALLING.md de tt-metal v0.81.1
