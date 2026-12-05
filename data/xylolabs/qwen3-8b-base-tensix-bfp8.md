# Xylolabs/Qwen3-8B-Base-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tensix-BFP8 es una cuantización del modelo base Qwen3-8B-Base de Qwen (Alibaba) realizada por Xylolabs para su ejecución en NPUs Tenstorrent de arquitectura Tensix. No se trata de un modelo nuevo, sino de una versión con pesos comprimidos en formato block-floating-point (BFP8 y BFP4) que aprovecha los formatos nativos `bfloat8_b` y `bfloat4_b` del hardware Tensix, accesibles a través de la pila de software tt-metal y ttnn.

El modelo conserva la arquitectura transformer densa de Qwen3-8B-Base, con 8.190.735.360 parámetros totales, y su propósito es permitir inferencia eficiente en aceleradores Tenstorrent (como Grayskull, Wormhole o Blackhole) sin recurrir a GPUs convencionales. La cuantización se aplica selectivamente a las capas de atención y MLP, manteniendo el resto de pesos en bf16, lo que reduce el tamaño del checkpoint de 16,38 GB (bf16) a 9,87 GB (BFP8) o 6,40 GB (BFP4).

La relevancia actual radica en la diversificación del hardware para inferencia de LLMs: este modelo demuestra que es posible ejecutar un modelo de 8B parámetros en NPUs Tensix con una degradación de calidad medida (KL medio de 0,00161 para BFP8 frente a bf16), ofreciendo una alternativa a las GPU para despliegues en producción. Es un modelo base, no ajustado por instrucciones, orientado a continuación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantización en quant4.json e index.json) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-8B-Base, es un transformer denso decoder-only desarrollado por el equipo Qwen, descrito en el Qwen3 Technical Report (arXiv:2505.09388). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; al ser un modelo base, no está ajustado por instrucciones.

La innovación principal de esta ficha es la cuantización block-floating-point para Tensix: las capas de atención y MLP se almacenan en `bfloat8_b` o `bfloat4_b`, formatos nativos del hardware Tenstorrent que comparten exponente por bloque, mientras que el resto de pesos permanece en bf16. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar las matrices en la NPU, y la ejecución se realiza mediante tt-metal v0.81.1 y tt-transformers con `--use_hf_rope`. La calidad de la cuantización se mide con divergencia KL frente a bf16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generación de texto y continuación de texto (modelo base, no instruido).
- Razonamiento y conocimiento general heredados de Qwen3-8B-Base.
- Capacidades multilingües del modelo base (no detalladas en la información disponible).
- No soporta tool calling ni function calling de forma nativa (no es un modelo instruido).
- No incluye modo thinking ni capacidades de visión o audio.
- Ejecución en NPUs Tenstorrent Tensix mediante tt-metal y ttnn.

## Casos de uso

- Investigación en hardware alternativo: evaluar el rendimiento y la calidad de LLMs de 8B en NPUs Tenstorrent frente a GPU, usando las métricas KL publicadas y los scripts de verificación incluidos.
- Despliegue en clústeres con aceleradores Tenstorrent: servir inferencia de continuación de texto en infraestructura Wormhole o Blackhole sin depender de GPU NVIDIA.
- Prototipado de pipelines de generación de texto: usar el modelo como base para fine-tuning posterior en tareas específicas, aprovechando el checkpoint cuantizado como punto de partida de bajo consumo de memoria.
- Benchmarking de cuantización BFP: comparar BFP4 (KL 0,04163) y BFP8 (KL 0,00161) frente a Q4_K_M de llama.cpp (KL 0,04034) para seleccionar el formato adecuado según la tolerancia a la degradación.
- Educación y experimentación: estudiar el empaquetado de matrices en formatos block-floating-point y la verificación round-trip en hardware Tensix con los scripts incluidos.
- Evaluación de eficiencia energética: medir el consumo de un modelo de 8B en NPUs Tensix como alternativa a GPU en entornos con restricciones de potencia.

## Benchmarks y rendimiento

| Modelo / formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BFP4 (bfloat4_b) | 6,397 | 0,04163 |
| BFP8 (bfloat8_b) | 9,870 | 0,00161 |
| BF16 (Qwen3-8B-Base) | 16,38 | 0 |
| Q4_K_M (llama.cpp) | 5,028 | 0,04034 |

La KL se calcula sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM: el checkpoint BFP8 ocupa 9,87 GB y el BFP4 6,397 GB; el modelo completo en bf16 ocupa 16,38 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (Grayskull, Wormhole, Blackhole) mediante tt-metal v0.81.1 y ttnn.
- GPU consumer: no es el objetivo del modelo; la ejecución en GPU requeriría cargar los pesos en bf16 (16,38 GB), lo que exige al menos 24 GB de VRAM para inferencia cómoda.
- Opciones de despliegue: tt-transformers con tt-metal v0.81.1, `--use_hf_rope`, y configuraciones de precisión `precision_cfg` y `fidelity_cfg` indicadas en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-8B-Base-Tensix-BFP8 (este) | 8,19B | no disponible | Apache 2.0 | Hugging Face, para Tensix |
| Qwen/Qwen3-8B-Base (bf16) | 8,19B | no disponible | Apache 2.0 | Hugging Face, GPU/CPU |
| Q4_K_M de llama.cpp (referencia) | 8,19B | no disponible | Apache 2.0 | llama.cpp, CPU/GPU |
| BFP4 de este mismo repo | 8,19B | no disponible | Apache 2.0 | Hugging Face, para Tensix |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado por instrucciones, por lo que no sigue instrucciones ni mantiene conversaciones de forma fiable.
- La cuantización BFP4 introduce una degradación medible (KL 0,04163), superior a la de BFP8 (0,00161); para tareas sensibles a la precisión se recomienda BFP8 o bf16.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados.
- La ejecución requiere hardware Tenstorrent y tt-metal v0.81.1; no es un modelo portable a GPU sin reconversión de pesos.
- Riesgo de alucinación inherente a los modelos de lenguaje base; no se han publicado evaluaciones de sesgo en la información disponible.
- Los idiomas soportados no están documentados en la información proporcionada; la evaluación KL solo cubre inglés y coreano.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
