# Xylolabs/Mistral-7B-v0.3-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tensix-BFP4 es una versión cuantizada del modelo Mistral-7B-v0.3 de Mistral AI, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante la pila de software tt-metal y TTNN. El autor de la conversión es Xylolabs, que publica los pesos junto con las herramientas de empaquetado y verificación (tensix-bfp-gptq) para garantizar que los tensores cuantizados se cargan de forma idéntica en el hardware.

El modelo conserva la arquitectura transformer decoder-only del Mistral-7B original, con 7.248 millones de parámetros, y aplica cuantización en bloque de coma flotante (block floating point, BFP) sobre las capas de atención y MLP, dejando el resto en bf16. Se ofrecen dos variantes en el repositorio: bfp4 (bfloat4_b en atención y MLP) y bfp8 (bfloat8_b), con tamaños empaquetados de 4,463 GB y 7,953 GB respectivamente.

La relevancia de esta ficha radica en que es una de las pocas publicaciones que documenta explícitamente la degradación de calidad (KL divergence) frente al modelo en BF16 y frente a una cuantización estándar de llama.cpp (Q4_K_M), además de proporcionar scripts reproducibles para validar el empaquetado en el dispositivo. Es un modelo preentrenado, sin plantilla de chat, orientado a continuación de texto y a servir como base para ajustes posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) con cuantización block floating point en atención y MLP |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Mistral-7B-v0.3, no confirmada en la model card) |
| Tipos de cuantizacion | bfloat4_b (bfp4) y bfloat8_b (bfp8) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la model card menciona evaluación KL sobre inglés y coreano, no una lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con índice model.safetensors.index.json y metadatos quant4.json) |

## Arquitectura y entrenamiento

El modelo base es Mistral-7B-v0.3, un transformer decoder-only de 7.248 millones de parámetros con atención de ventana deslizante y RoPE, preentrenado por Mistral AI sobre un corpus multilingüe no detallado en esta ficha. Esta publicación no reentrena ni ajusta el modelo: parte de los pesos originales y aplica una cuantización post-entrenamiento de tipo block floating point (BFP) sobre las matrices de atención y MLP, manteniendo el resto de tensores en bf16.

La innovación técnica principal es el formato BFP con exponente compartido por bloque, implementado nativamente en las NPU Tensix de Tenstorrent mediante los tipos ttnn.bfloat4_b y ttnn.bfloat8_b. Xylolabs publica scripts (pack_tensix.py y verify_grid.py) que empaquetan cada matriz en el layout TILE_LAYOUT y verifican la ida y vuelta (round-trip) contra los valores en torch, asegurando que la decuantización en hardware coincide con la representación esperada. La model card reporta la divergencia KL media frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de 1,5 veces la KL de la referencia Q4_K_M de llama.cpp.

## Capacidades

- Generación de texto y continuación de texto: es un modelo preentrenado, sin plantilla de chat ni instrucciones.
- Razonamiento y conocimiento general heredados de Mistral-7B-v0.3.
- Generación de código y matemáticas básicas, limitadas por el tamaño del modelo base.
- Soporte de tool calling / function calling: no disponible de forma nativa en esta versión preentrenada.
- Soporte de agentes y razonamiento multi-paso: no disponible sin ajuste posterior.
- Capacidades multilingües: heredadas del modelo base, no documentadas explícitamente en esta model card.
- Capacidades especiales: ejecución nativa en NPU Tensix (Wormhole, Blackhole) con los formatos bfloat4_b y bfloat8_b; verificación de empaquetado reproducible.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar el modelo en una NPU Wormhole o Blackhole usando TTNN para inferencia de texto con bajo consumo energético y latencia controlada, aprovechando el soporte nativo de bfloat4_b.
- Investigación en cuantización BFP: usar las dos variantes (bfp4 y bfp8) para estudiar el compromiso entre tamaño, velocidad y divergencia KL frente a BF16 en un modelo de referencia conocido.
- Validación de pipelines de empaquetado: emplear pack_tensix.py y verify_grid.py como caso de prueba para verificar que una nueva versión de tt-metal o TTNN decuantiza correctamente los tensores.
- Generación de texto en inglés y coreano: la model card documenta evaluación KL sobre ambos idiomas, por lo que es adecuado para tareas de continuación de texto en esos idiomas.
- Base para fine-tuning: al ser un modelo preentrenado con licencia Apache 2.0, sirve como punto de partida para ajustes supervisados o DPO orientados a tareas concretas.
- Benchmarking de aceleradores: comparar throughput y latencia de la variante bfp4 (4,463 GB) frente a bfp8 (7,953 GB) y frente a Q4_K_M en llama.cpp para caracterizar el rendimiento de la NPU.
- Prototipado de asistentes de texto sin instrucciones: integrar el modelo en pipelines de generación de texto donde no se requiera plantilla de chat, como resumen extractivo o completado de documentos.

## Benchmarks y rendimiento

| Modelo / formato | Tamano empaquetado (GB) | KL media a BF16 | Notas |
|---|---|---|---|
| bfp4 (atención y MLP bfloat4_b) | 4,463 | 0,01882 | 8.184 posiciones, inglés y coreano |
| bfp8 (atención y MLP bfloat8_b) | 7,953 | 0,00040 | 8.184 posiciones, inglés y coreano |
| BF16 (Mistral-7B-v0.3 original) | 14,50 | 0 | Referencia |
| Q4_K_M (llama.cpp) | 4,373 | 0,01285 | Referencia de cuantización de 4 bits |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: bfp4 requiere aproximadamente 4,5 GB de pesos empaquetados; bfp8, aproximadamente 8 GB; la variante BF16 de referencia, unos 14,5 GB.
- GPU recomendadas: el formato está pensado para NPU Tensix (Wormhole, Blackhole) de Tenstorrent. En GPU convencionales, la carga en transformers con dtype bfloat16 requiere al menos 16 GB de VRAM (por ejemplo, RTX 4090, A100 40 GB, H100).
- Cabe en GPU de consumo: la variante bfp4 empaquetada (4,463 GB) es compatible con GPUs de 8 GB o más si se descuantiza a bf16 en memoria; la variante bfp8 necesita al menos 16 GB.
- Opciones de despliegue: TTNN / tt-metal sobre Tensix; transformers con AutoModelForCausalLM para carga en GPU; no se documenta soporte de vLLM, llama.cpp ni Ollama para estos pesos concretos (la comparación con Q4_K_M es solo de referencia).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tensix-BFP4 (este) | 7,248 M | no disponible | bfp4 / 4,463 GB | Apache 2.0 | Hugging Face, Xylolabs |
| Mistral-7B-v0.3 (BF16) | 7,248 M | no disponible | BF16 / 14,50 GB | Apache 2.0 | Hugging Face, Mistral AI |
| Mistral-7B-v0.3 Q4_K_M (llama.cpp) | 7,248 M | no disponible | GGUF Q4_K_M / 4,373 GB | Apache 2.0 | Hugging Face, comunidad |
| Mistral-7B-v0.3-Tensix-BFP8 | 7,248 M | no disponible | bfp8 / 7,953 GB | Apache 2.0 | Hugging Face, Xylolabs |

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional sin fine-tuning.
- La cuantización bfp4 introduce una divergencia KL media de 0,01882 frente a BF16, superior a la de Q4_K_M (0,01285); puede degradar tareas sensibles a la precisión numérica.
- La evaluación de calidad se limita a 8.184 posiciones de texto en inglés y coreano; no hay datos sobre otros idiomas ni sobre tareas de razonamiento o código.
- No se documentan sesgos específicos del modelo base en esta model card; se heredan los del Mistral-7B-v0.3 original.
- Riesgo de alucinación inherente a un modelo de 7B preentrenado, especialmente en dominios especializados.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con los cambios realizados por Xylolabs.
- El soporte está ligado a la pila tt-metal / TTNN de Tenstorrent; cambios de versión pueden romper la compatibilidad de los tensores empaquetados.
- No se especifica la longitud de contexto efectiva en esta publicación; conviene verificar la del modelo base antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/LICENSE
