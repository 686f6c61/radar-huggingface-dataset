# Xylolabs/Muse-Glimmer-30B-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tensix-BFP4 es una versión cuantizada del modelo multimodal Muse-Glimmer-30B de meta-models, adaptada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original es un image-text-to-text de 30.000 millones de parámetros orientado a uso agéntico en dispositivo, según indica el título del paper asociado (arXiv:2610.24628). La cuantización emplea el formato block floating point bfloat4_b para las capas de atención y MLP, manteniendo el resto en bf16, lo que reduce el peso empaquetado a 19,537 GB frente a los 32,119 GB de la variante bfp8.

La relevancia de esta ficha radica en que es un ejemplo de despliegue de un modelo multimodal de gran tamaño sobre hardware no convencional (NPU en lugar de GPU), con un pipeline de empaquetado propio basado en tt-metal y ttnn. El autor reporta una divergencia media de KL de 0,03407 frente al modelo BF16 de referencia, medida sobre 15.880 posiciones de texto en inglés y coreano, con un límite de 1,5 veces la referencia Q4_K_M.

La licencia es Apache 2.0, heredada del modelo base, con una política de uso adicional (USAGE_POLICY.md) y un archivo NOTICE que documenta los cambios introducidos por Xylolabs. El modelo se distribuye en safetensors y se carga mediante transformers 5.22.1 o superior a través de `AutoModelForImageTextToText`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; no se detalla en la informacion proporcionada) |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point bfloat4_b (atención y MLP) y bfloat8_b; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | apache-2.0 (con USAGE_POLICY.md y NOTICE) |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Muse-Glimmer-30B en la información proporcionada. El pipeline declarado es image-text-to-text, lo que confirma que el modelo acepta entradas de imagen y texto. El identificador `muse_glimmer` está integrado en transformers 5.x sin código remoto, y se carga mediante `AutoModelForImageTextToText` o `MuseGlimmerForConditionalGeneration`. El paper citado (arXiv:2610.24628) lleva por título "Muse Glimmer 30B: An On-Device Agentic Model", lo que sugiere un diseño orientado a agentes ejecutados en dispositivo.

La innovación técnica de esta versión concreta es la cuantización a block floating point para Tensix: cada formato reside en su propia carpeta (`bfp4/` y `bfp8/`), con un archivo `quant4.json` que describe el formato por capa y un índice de safetensors que mapea cada tensor a su shard. El proceso de empaquetado se realiza con `pack_tensix.py` y se verifica con `verify_grid.py`, ambos publicados por Xylolabs bajo la misma licencia. Los pesos se cargan en la NPU mediante `ttnn.as_tensor` con layout TILE_LAYOUT y memoria DRAM, y se comprueba la ida y vuelta con `ttnn.to_torch`. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text, según el pipeline declarado.
- Carga mediante `AutoModelForImageTextToText` y `MuseGlimmerForConditionalGeneration` en transformers 5.x.
- Ejecución sobre NPU Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Soporte de plantilla de chat (`apply_chat_template`) con generación autorregresiva.
- Capacidad agéntica en dispositivo, según el título del paper asociado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: la evaluación KL incluye inglés y coreano; no se detalla el conjunto completo de idiomas.
- Modo thinking, visión o audio: solo se confirma visión por el pipeline image-text-to-text; el resto no disponible.

## Casos de uso

- Despliegue de un modelo multimodal de 30B en hardware Tenstorrent: la variante bfp4 ocupa 19,537 GB empaquetados, lo que permite ejecutar el modelo en NPU Wormhole o Blackhole sin GPU, usando el pipeline de empaquetado y verificación incluido.
- Inferencia de visión y lenguaje en el borde: al ser un modelo image-text-to-text, puede procesar imágenes y texto en un mismo flujo, adecuado para entornos con NPU dedicada y sin acceso a clústeres de GPU.
- Agentes en dispositivo: el paper lo describe como modelo agéntico on-device, por lo que encaja en asistentes locales que ejecutan pasos múltiples sin enviar datos a la nube.
- Evaluación de cuantización block floating point: útil para investigadores que comparan la divergencia KL de bfloat4_b frente a bfloat8_b y BF16 en un modelo de 30B.
- Prototipado con transformers: al estar integrado en transformers 5.x sin código remoto, se puede cargar con `AutoModelForImageTextToText` para pruebas de generación con plantilla de chat.
- Investigación en hardware no convencional: sirve como referencia para medir el rendimiento de tt-metal v0.81.1 y ttnn en demos como `models/demos/muse_glimmer_30b/demo/text_demo.py` con configuraciones dp1-tp4-b1-greedy.
- Despliegue con memoria reducida: la variante bfp8 (32,119 GB) o bfp4 (19,537 GB) permite elegir el equilibrio entre fidelidad y huella de memoria según la NPU disponible.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 19,537 | 0,03407 |
| Xylolabs BFP8 (`bfp8/`) | 32,119 | 0,00089 |

La KL se mide sobre 15.880 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de media KL de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU Tensix de Tenstorrent: Wormhole y Blackhole, según la model card.
- VRAM estimada: no aplica directamente; la huella empaquetada es de 19,537 GB (bfp4) y 32,119 GB (bfp8), más el resto de tensores en bf16.
- GPU: no se documenta soporte de GPU para esta variante; el pipeline de referencia es Tensix.
- Consumer GPU: no disponible; el modelo está orientado a NPU Tensix.
- Despliegue: transformers 5.22.1 o superior con `AutoModelForImageTextToText`; en Tensix, tt-metal v0.81.1, ttnn, tt-forge y los scripts `pack_tensix.py` y `verify_grid.py`.
- Variables de entorno: `MESH_DEVICE`, `HF_MODEL` y `TT_CACHE_PATH` para la demo en Tensix.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tensix-BFP4 (este) | 30B (no verificado) | no disponible | safetensors bfp4/bfp8 | apache-2.0 | Hugging Face, 117 descargas |
| Muse-Glimmer-30B (base) | 30B (no verificado) | no disponible | safetensors bf16 | apache-2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-30B-Tensix-BFP8 | 30B (no verificado) | no disponible | safetensors bfp8 | apache-2.0 | Incluido en el mismo repo (`bfp8/`) |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoría; la comparación se limita a formatos y huella de memoria.

## Limitaciones y advertencias

- La cuantización bfp4 introduce una divergencia media de KL de 0,03407 frente a BF16, muy superior a la de bfp8 (0,00089); para tareas sensibles a la fidelidad numérica, bfp8 es preferible.
- El recuento de parámetros de 30B no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma en la información proporcionada.
- El modelo está orientado a NPU Tensix; no se documenta soporte de GPU ni de backends de inferencia convencionales como vLLM, llama.cpp u Ollama.
- La licencia Apache 2.0 incluye una política de uso adicional (USAGE_POLICY.md) que debe revisarse antes de uso comercial.
- El repo ocupa 109,9 GB, aunque las carpetas empaquetadas son de 19,537 GB y 32,119 GB; conviene descargar solo la carpeta necesaria con `--include`.
- Requiere transformers 5.22.1 o superior y, para Tensix, tt-metal v0.81.1; versiones anteriores pueden no cargar el modelo.
- No se han publicado benchmarks de tareas en la información disponible, por lo que no es posible evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Paper: https://arxiv.org/abs/2610.24628
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
