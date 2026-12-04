# Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix

## Resumen

Cosmos3-Nano-Tenstorrent-Tensix es una cuantización del modelo base nvidia/Cosmos3-Nano, publicada por Xylolabs, orientada específicamente a la ejecución sobre aceleradores Tenstorrent Tensix (NPUs) mediante el stack tt-metal, ttnn y tt-forge. Se trata de una conversión de precisión, no de un modelo nuevo: los pesos del modelo original se han reempaquetado en formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) para que puedan residir y computarse eficientemente en la memoria DRAM de los chips Tensix.

La relevancia de este artefacto es práctica: permite desplegar el modelo de texto de Cosmos3-Nano en hardware Tenstorrent sin necesidad de GPUs NVIDIA, con dos niveles de compromiso entre tamaño y fidelidad numérica. El repositorio incluye únicamente la torre de texto; el codificador de visión, el VAE de vídeo y el tokenizador de audio del modelo base quedan fuera de esta conversión, por lo que no es un sustituto completo del modelo original para tareas multimodales.

El repo ocupa 30,3 GB e incluye scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) bajo licencia Apache-2.0, mientras que los pesos heredan la licencia OpenMDW-1.1 del modelo base. La información pública sobre arquitectura y entrenamiento del modelo original no está incluida en la model card de esta cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (torre de texto del modelo base nvidia/Cosmos3-Nano) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | OpenMDW-1.1 (pesos); scripts bajo Apache-2.0 |
| Formato de pesos | safetensors con metadatos de cuantización por bloque (`quant4.json`, índice de safetensors) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada. La model card de esta cuantización no describe el transformer subyacente, el número de capas, la dimensión oculta ni el esquema de atención. Lo único verificable es que se trata de la torre de texto de nvidia/Cosmos3-Nano, con los componentes de visión, vídeo y audio eliminados.

El proceso de conversión consiste en aplicar cuantización de bloque en coma flotante (block floating point) a las matrices de atención y MLP, dejando el resto de tensores en bf16. Se ofrecen dos variantes: BFP4 con un tamaño empaquetado de 6,397 GB y una divergencia media KL respecto a BF16 de 0,03028; y BFP8 con 9,870 GB y KL de 0,00078. Como referencia, el BF16 original ocupa 16,38 GB y una cuantización Q4_K_M de llama.cpp ocupa 5,028 GB con KL de 0,03370. La métrica KL se calculó sobre 16.272 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia coreana), tanto en texto plano como con la plantilla de chat. No se documenta si el modelo base recibió RLHF, DPO u otro ajuste posterior.

## Capacidades

- Generación de texto autoregresiva en la torre de texto del modelo base.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones con roles.
- Ejecución sobre Tensix mediante ttnn (empaquetado manual de matrices con `ttnn.as_tensor`) y mediante tt-forge con `torch.compile(backend="tt")`.
- Compatibilidad con tt-transformers (requiere tt-metal v0.81.1 y la opción `--use_hf_rope`).
- Capacidades multimodales (visión, vídeo, audio): no incluidas en esta conversión.
- Tool calling, agentes, modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: desplegar la torre de texto en NPUs Tensix para entornos donde no hay GPUs NVIDIA disponibles, usando la variante BFP8 cuando la fidelidad numérica sea prioritaria y BFP4 cuando el espacio en DRAM sea el factor limitante.
- Servicio de chat con contexto conversacional: la plantilla de chat incluida y la evaluación KL en formato de chat indican que el modelo está preparado para diálogo multi-turno, aunque la longitud de contexto no está documentada.
- Prototipado en placas Tenstorrent: usar tt-forge con PyTorch/XLA para compilar el modelo y validar pipelines antes de pasar a despliegues con ttnn de más bajo nivel.
- Evaluación de cuantización en producción: comparar el comportamiento de BFP4 frente a BFP8 con la métrica KL publicada para decidir el nivel de compresión aceptable en una aplicación concreta.
- Investigación en eficiencia de hardware: servir como caso de estudio de cuantización block floating point sobre aceleradores no-GPU, con scripts de verificación reproducibles incluidos en el repo.
- Sustitución parcial de un pipeline multimodal existente: si el sistema ya tiene resuelta la parte de visión o audio con otros componentes, esta torre de texto puede integrarse como generador de lenguaje sobre Tensix.
- Generación de texto en inglés y coreano: los idiomas evaluados en la métrica KL sugieren un uso razonable en ambos, aunque el resto de idiomas no está documentado.

## Benchmarks y rendimiento

| Métrica | BFP4 | BFP8 | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|---|
| Tamaño empaquetado (GB) | 6,397 | 9,870 | 16,38 | 5,028 |
| KL media vs BF16 | 0,03028 | 0,00078 | 0 | 0,03370 |
| Posiciones evaluadas | 16.272 (WikiText-2 test + Wikipedia coreana, plano y chat) | ídem | ídem | ídem |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (no GPUs convencionales). El repo está diseñado para tt-metal y tt-forge.
- Memoria: la variante BFP4 requiere al menos 6,4 GB de pesos empaquetados; BFP8, 9,9 GB. Hay que sumar espacio para caché KV, activaciones y el runtime de tt-metal.
- Software: tt-metal v0.81.1, `pjrt-plugin-tt==1.4.0` (índice de Tenstorrent), tt-forge-install y tt-transformers con `--use_hf_rope`.
- Configuración de precisión en tt-transformers: el ejemplo de la model card usa `ff1_3: bfp4, ff2: bfp4, wqkv: bfp4, wo: bfp4, kv_cache: bfp8, activation: mixed`, con ajustes de fidelidad hifi2/lofi por capa.
- GPU consumer: no aplica directamente; el artefacto está pensado para Tensix. La variante Q4_K_M de llama.cpp (5,028 GB) sí sería ejecutable en GPU consumer, pero no forma parte de este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño (GB) | KL vs BF16 | Licencia | Hardware |
|---|---|---|---|---|---|
| Cosmos3-Nano-Tenstorrent-Tensix BFP4 | BFP4 + bf16 | 6,397 | 0,03028 | OpenMDW-1.1 | Tensix |
| Cosmos3-Nano-Tenstorrent-Tensix BFP8 | BFP8 + bf16 | 9,870 | 0,00078 | OpenMDW-1.1 | Tensix |
| nvidia/Cosmos3-Nano (BF16) | bf16 | 16,38 | 0 | OpenMDW-1.1 | GPU/NPU genéricos |
| Cosmos3-Nano Q4_K_M (llama.cpp) | GGUF Q4_K_M | 5,028 | 0,03370 | OpenMDW-1.1 | CPU/GPU con llama.cpp |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo contiene la torre de texto: visión, VAE de vídeo y tokenizador de audio han sido eliminados. No sirve como reemplazo del modelo multimodal original.
- La cuantización BFP4 introduce una divergencia KL de 0,03028, superior a la de Q4_K_M de llama.cpp (0,03370) solo ligeramente menor; puede degradar tareas sensibles a la precisión numérica.
- La evaluación KL se limita a inglés y coreano; el comportamiento en otros idiomas no está verificado.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto del modelo base en esta model card.
- Dependencia estricta de versiones concretas del stack Tenstorrent (tt-metal v0.81.1, pjrt-plugin-tt 1.4.0); incompatibilidades de versión pueden romper la ejecución.
- La licencia OpenMDW-1.1 impone condiciones que deben revisarse antes de uso comercial; los scripts auxiliares son Apache-2.0, pero los pesos no.
- El proceso de empaquetado manual con ttnn requiere conocer el formato por capa (`quant4.json`) y puede fallar si el índice de safetensors no coincide con la estructura esperada.
- No hay información sobre latencia, throughput ni consumo energético en hardware Tensix.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Licencia: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/LICENSE
