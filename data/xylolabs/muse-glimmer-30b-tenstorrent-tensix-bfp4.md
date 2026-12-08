# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo multimodal Muse-Glimmer-30B (desarrollado por el equipo Muse Glimmer y publicado por meta-models) realizada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base es un transformer de 29.776.626.688 parámetros (aproximadamente 30B) con pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. Esta variante concreta aplica cuantización de bloque en coma flotante (block floating point, BFP) en formato bfloat4_b sobre las capas de atención y MLP, manteniendo el resto en bf16.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: pesos ya empaquetados para ttnn/tt-metal, con scripts de empaquetado y verificación incluidos, y con métricas de degradación (KL divergence) frente al modelo en BF16. Para un desarrollador que evalúe hardware no-GPU, esta es la vía práctica de ejecutar un modelo de 30B en NPUs Tensix con una huella de disco de 19,5 GB en BFP4.

El modelo base se distribuye bajo licencia Apache 2.0 y está integrado en transformers 5.x (identificador `muse_glimmer`), cargándose mediante `AutoModelForImageTextToText`. La cuantización mantiene la licencia Apache 2.0 y añade un archivo de política de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos de capas no disponibles |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP, resto bf16); BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY.md adicional) |
| Formato de pesos | safetensors (empaquetados para ttnn; también cargables vía transformers) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B es un transformer multimodal de aproximadamente 30B parámetros orientado a uso agéntico en dispositivo ("An On-Device Agentic Model", según el título del paper asociado, arXiv:2610.24628). La información disponible no detalla el número de capas, dimensión oculta, cabezas de atención ni la composición exacta del dataset de entrenamiento, ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa.

La innovación técnica de esta variante es la cuantización de bloque en coma flotante para Tensix: los pesos de atención y MLP se almacenan en formato bfloat4_b o bfloat8_b, que es el formato nativo de las NPUs Tensix, mientras que el resto de tensores permanece en bf16. El repositorio incluye `pack_tensix.py` (empaquetado de matrices a ttnn) y `verify_grid.py` (verificación de ida y vuelta de los valores empaquetados), además de un `quant4.json` que describe el formato aplicado a cada capa. La integración con transformers 5.22.1 o superior no requiere código remoto.

## Capacidades

- Generación de texto condicionada por imagen y texto (pipeline image-text-to-text).
- Razonamiento y conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Procesamiento de imágenes junto a instrucciones textuales en una misma petición.
- Carga nativa en transformers 5.x como `MuseGlimmerForConditionalGeneration` o `AutoModelForImageTextToText`.
- Ejecución en NPUs Tenstorrent Tensix mediante ttnn/tt-metal (demo con paralelismo de tensor, configuración dp1-tp4-b1-greedy).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: el modelo base se describe como "agentic", pero no se detallan mecanismos concretos.
- Capacidades multilingües: la evaluación KL incluye inglés y coreano; el conjunto completo de idiomas no está disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp4/` en una NPU Wormhole o Blackhole para servir inferencia multimodal sin GPU, con una huella de pesos de 19,5 GB en lugar de los ~60 GB en bf16.
- Asistentes sobre documentos con imágenes: usar el pipeline image-text-to-text para responder preguntas sobre capturas, diagramas o páginas escaneadas junto a contexto textual.
- Evaluación de degradación por cuantización: comparar la divergencia KL de BFP4 (0,03407) y BFP8 (0,00089) frente a BF16 para decidir qué formato usar en producción según tolerancia a errores.
- Prototipado de agentes multimodales en el borde: el modelo se presenta como "on-device agentic", adecuado para flujos donde la inferencia debe residir en el dispositivo y no en la nube.
- Investigación en cuantización de bloque: reutilizar `pack_tensix.py` y `verify_grid.py` como referencia para empaquetar otros modelos en formatos bfloat4_b/bfloat8_b.
- Integración en pipelines de transformers: al cargarse con `AutoModelForImageTextToText` en transformers 5.22.1+, se puede insertar en código existente sin adaptadores propietarios.
- Servicio de chat con plantilla: usar `apply_chat_template` para gestionar conversaciones con roles e historial en aplicaciones de atención al usuario.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización (divergencia KL frente a BF16), no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (bfloat4_b en atención y MLP) | 19,537 | 0,03407 |
| BFP8 (bfloat8_b en atención y MLP) | 32,119 | 0,00089 |

La KL se calcula sobre 15.880 posiciones de texto en inglés y coreano (test de WikiText-2 y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/RAM de acelerador: los pesos BFP4 empaquetados ocupan 19,537 GB; los BFP8, 32,119 GB. El repositorio completo pesa 109,9 GB porque incluye ambos formatos y artefactos auxiliares.
- Hardware objetivo: NPUs Tenstorrent Tensix Wormhole y Blackhole, a través de tt-metal (versión v0.81.1 según las instrucciones de compilación) y ttnn.
- GPU consumer: no es el objetivo de esta variante; no se documenta ejecución en GPUs. La carga vía transformers con `device_map="auto"` es posible en teoría, pero no se aportan requisitos de VRAM para GPU.
- Opciones de despliegue: ttnn/tt-metal con la demo `models/demos/muse_glimmer_30b/demo/text_demo.py` (configuración dp1-tp4-b1-greedy), y transformers 5.22.1+ con `AutoModelForImageTextToText`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 (esta ficha) | ~29,8B | no disponible | BFP4/BFP8 para Tensix; safetensors | Apache 2.0 | Hugging Face, 160 descargas |
| Muse-Glimmer-30B (base) | ~29,8B | no disponible | Pesos completos (bf16 presumiblemente) | Apache 2.0 | Hugging Face (meta-models) |
| Alternativas de ~30B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (30B multimodales cuantizados para NPUs) en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,03407 frente a BF16; puede degradar tareas sensibles a precisión numérica (matemáticas, código) aunque la model card no lo cuantifica por tarea.
- El modelo está diseñado específicamente para NPUs Tensix; el rendimiento en GPU u otros aceleradores no está documentado y puede no ser óptimo.
- No se especifican sesgos conocidos, riesgos de alucinación ni evaluaciones de seguridad del modelo base en la información disponible.
- La longitud de contexto no está publicada, lo que impide planificar cargas de trabajo con contexto largo.
- El conjunto de idiomas soportados no está documentado; la evaluación solo cubre inglés y coreano.
- Licencia Apache 2.0 con política de uso adicional (`USAGE_POLICY.md`); conviene revisarla antes de uso comercial, aunque Apache 2.0 permite uso comercial.
- El repositorio incluye dos formatos (BFP4 y BFP8) en carpetas separadas; descargar el repo completo supone 109,9 GB, por lo que se recomienda usar `--include "bfp4/*"` o `--include "bfp8/*"`.
- Requiere transformers 5.22.1 o superior para prompts solo de texto; versiones anteriores pueden fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Paper (arXiv:2610.24628): https://arxiv.org/abs/2610.24628
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card)
- Licencia: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix/blob/main/LICENSE
