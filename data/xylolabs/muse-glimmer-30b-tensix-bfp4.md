# Xylolabs/Muse-Glimmer-30B-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tensix-BFP4 es una versión cuantizada del modelo multimodal Muse Glimmer 30B (meta-models/Muse-Glimmer-30B), adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base es un modelo de imagen-texto a texto de aproximadamente 29.800 millones de parámetros, concebido como modelo agéntico para ejecución en dispositivo, según el título del paper asociado (arXiv:2610.24628). Esta variante concreta aplica cuantización de bloque en punto flotante (block floating point, BFP) a las capas de atención y MLP, manteniendo el resto en bf16, con el objetivo de reducir el espacio en memoria y ajustarse a la jerarquía de memoria de los NPU Tensix.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: su interés está en la cuantización BFP4/BFP8 específica para hardware Tenstorrent, no en capacidades nuevas del modelo. El repositorio incluye dos variantes de precisión (bfp4 y bfp8), scripts de empaquetado (`pack_tensix.py`, `verify_grid.py`) y una guía de ejecución sobre tt-metal v0.81.1. El modelo se carga mediante `transformers` 5.22.1 o superior a través de `AutoModelForImageTextToText`, sin código remoto.

El modelo base está publicado bajo licencia Apache 2.0, con una política de uso adicional (`USAGE_POLICY.md`). Su tamaño de repositorio es de 109,9 GB, aunque los pesos empaquetados por variante ocupan entre 19,5 GB (bfp4) y 32,1 GB (bfp8). Las descargas son modestas (160) y no tiene likes, lo que sugiere un artefacto de nicho orientado a usuarios de hardware Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 29.776.626.688 (~29,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atención y MLP; resto en bf16; referencia Q4_K_M (llama.cpp) citada en la model card |
| Idiomas soportados | no disponible oficialmente; la evaluacion KL usa texto en ingles y coreano |
| Licencia | Apache 2.0 (con USAGE_POLICY.md adicional) |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn); carpetas `bfp4/` y `bfp8/` |

## Arquitectura y entrenamiento

El modelo base Muse Glimmer 30B es un modelo multimodal de imagen-texto a texto, integrado de forma nativa en `transformers` 5.x mediante la clase `MuseGlimmerForConditionalGeneration` (equivalente a `AutoModelForImageTextToText`). La model card no detalla la arquitectura interna (número de capas, tipo de atención, mecanismo de fusión visión-lenguaje) ni los datos de entrenamiento del modelo base: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. El paper citado (arXiv:2610.24628) se titula "Muse Glimmer 30B: An On-Device Agentic Model" y es la referencia para obtener esos detalles.

La contribución técnica de esta variante es la cuantización de bloque en punto flotante para Tensix. Se aplica BFP a las matrices de atención y MLP, dejando el resto en bf16. La model card reporta la divergencia KL media frente a BF16 sobre 15.880 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat: 0,03407 para bfp4 y 0,00089 para bfp8, frente a 0,0283 de Q4_K_M de llama.cpp. El límite declarado es 1,5 veces la KL de Q4_K_M. El repositorio incluye scripts para empaquetar matrices en formato ttnn y verificar el round-trip de los valores empaquetados.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Razonamiento y conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades agénticas: el paper del modelo base lo describe como modelo agéntico para ejecución en dispositivo, aunque la model card de esta variante no detalla tool calling ni multi-step reasoning.
- Soporte multilingüe: la evaluación KL incluye inglés y coreano, lo que confirma manejo de al menos esos dos idiomas; el conjunto completo de idiomas no está disponible.
- Ejecución en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Carga estándar en `transformers` 5.22.1+ sin código remoto.
- Capacidades de visión: no se detallan en la model card (solo se declara el pipeline multimodal).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: usar la carpeta `bfp4/` para servir el modelo en Wormhole o Blackhole con menor huella de memoria (19,5 GB empaquetados) y una divergencia KL controlada (0,03407), adecuado para entornos que ya operan NPU Tensix y quieren evitar GPUs.
- Inferencia multimodal en el borde: al ser un modelo de imagen-texto a texto de ~30B pensado para dispositivo, puede emplearse en tareas de descripción de imágenes o respuesta a preguntas visuales en infraestructura local con NPU, siempre que se valide la calidad frente a BF16.
- Evaluación de cuantización: la carpeta `bfp8/` (KL 0,00089) sirve como referencia casi sin pérdida para comparar pipelines de cuantización y validar scripts `pack_tensix.py` y `verify_grid.py` antes de pasar a bfp4.
- Asistente conversacional local: mediante la plantilla de chat y `AutoModelForImageTextToText`, se puede integrar en aplicaciones de asistencia en inglés o coreano con contexto gestionado por el desarrollador (la longitud de contexto no está documentada, por lo que debe medirse).
- Investigación en hardware alternativo: útil para estudiar el impacto de BFP4/BFP8 en la calidad de un modelo multimodal sobre Tensix, comparando KL frente a BF16 y Q4_K_M.
- Prototipado de agentes en dispositivo: dado el carácter agéntico del modelo base, puede emplearse en flujos de razonamiento multi-paso ejecutados localmente en NPU, verificando previamente el soporte real de tool calling.

## Benchmarks y rendimiento

La model card solo publica métricas de divergencia KL frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 19,537 | 0,03407 |
| bfp8 | 32,119 | 0,00089 |
| BF16 (base) | 55,71 | 0 |
| Q4_K_M (llama.cpp) | 16,935 | 0,0283 |

La KL se calcula sobre 15.880 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: la variante bfp4 ocupa 19,5 GB empaquetados y la bfp8 32,1 GB; el modelo base BF16 ocupa 55,71 GB. La memoria real necesaria en Tensix depende de la configuración de malla (`MESH_DEVICE`) y del DRAM del dispositivo.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. No está pensado para GPU convencional, aunque los pesos safetensors podrían cargarse en `transformers` con suficiente memoria.
- GPU de consumo: no aplica como objetivo; para referencia, el modelo base en BF16 no cabe en GPUs de consumo de 24 GB, y bfp4 (19,5 GB) quedaría al límite en una RTX 4090 sin margen para activaciones.
- Despliegue: tt-metal v0.81.1 (compilado según su INSTALLING.md), ttnn, tt-forge; demo `models/demos/muse_glimmer_30b/demo/text_demo.py` con configuración `dp1-tp4-b1-greedy`. Alternativa en `transformers` 5.22.1+.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tensix-BFP4 (esta ficha) | ~29,8B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | KL 0,03407 (bfp4) |
| Muse-Glimmer-30B (base) | ~29,8B | no disponible | BF16 | Apache 2.0 | Referencia de calidad, 55,71 GB |
| Muse-Glimmer-30B-Tensix-BFP8 | ~29,8B | no disponible | BFP8 para Tensix | Apache 2.0 | KL 0,00089, 32,1 GB |
| Q4_K_M (llama.cpp) | ~29,8B | no disponible | GGUF 4-bit | Apache 2.0 (base) | Referencia KL 0,0283, 16,9 GB |

No se dispone de datos de benchmarks de tareas para comparar rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL de 0,03407, superior a la de Q4_K_M (0,0283) aunque dentro del límite declarado de 1,5 veces esa referencia; puede degradar tareas sensibles a precisión.
- La evaluación de calidad se limita a inglés y coreano; el comportamiento en castellano no está validado.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de contexto en la model card; deben asumirse los del modelo base y verificarse con el paper.
- La licencia Apache 2.0 se acompaña de una política de uso (`USAGE_POLICY.md`) que puede imponer restricciones adicionales al uso comercial; es necesario revisarla antes de producción.
- El artefacto está orientado a hardware Tenstorrent; su uso en GPU requiere adaptación y no está soportado oficialmente.
- Requiere `transformers` 5.22.1 o superior y la clase `AutoModelForImageTextToText`; usar `AutoModelForCausalLM` no funciona.
- El repositorio es grande (109,9 GB) porque incluye ambas variantes; conviene descargar solo la carpeta necesaria.
- El número de descargas (160) y la ausencia de likes indican poca validación comunitaria; no hay garantías de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Paper: https://arxiv.org/abs/2610.24628
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix/blob/main/LICENSE
