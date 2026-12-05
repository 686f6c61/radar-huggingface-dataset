# Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tensix-BFP4 es una versión cuantizada del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs, optimizada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal y la librería ttnn. Se trata de un transformer decoder-only de 4.411.424.256 parámetros (4,4 mil millones) que hereda la arquitectura y el entrenamiento del Qwen3-4B original, pero cuyos pesos del decoder se han convertido a formatos de coma flotante por bloques (block floating point) bfloat4_b y bfloat8_b, propios del hardware Tensix.

El problema que resuelve es la brecha entre los modelos abiertos de propósito general y el hardware de inferencia no-GPU: la cuantización BFP permite reducir el peso empaquetado a 2,822 GB en el caso bfp4 y a 4,639 GB en bfp8, manteniendo una divergencia KL controlada respecto al BF16 original (0,0672 y 0,0011 respectivamente, medidas sobre 16.240 posiciones puntuadas en textos en inglés y coreano). Esto lo hace relevante para despliegues en NPUs Tenstorrent donde el ancho de banda de memoria y el formato de datos nativo condicionan el rendimiento.

El modelo base Qwen3-4B-SafeRL incorpora el modo de razonamiento de la familia Qwen3, con soporte de etiquetas think y plantilla de chat propia, y está orientado a generación de texto en inglés y coreano. La licencia es Apache 2.0 tanto para los pesos derivados como para el modelo original. El repositorio ocupa 16,1 GB porque incluye ambas variantes de cuantización además de los ficheros auxiliares de empaquetado y verificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B) |
| Parámetros totales | 4.411.424.256 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | bfloat4_b (bfp4), bfloat8_b (bfp8); resto de tensores en bf16 |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con empaquetado Tensix vía ttnn (bfloat4_b / bfloat8_b) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-SafeRL, un transformer decoder-only denso de 4,4 mil millones de parámetros. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base; esos datos deben consultarse en la model card de Qwen/Qwen3-4B-SafeRL. La variante SafeRL del nombre sugiere un ajuste orientado a seguridad, aunque la información disponible no detalla la metodología.

La innovación técnica de esta publicación no está en el entrenamiento sino en la compresión para hardware: Xylolabs aplica una cuantización de coma flotante por bloques (block floating point) con un formato propio del acelerador Tensix. Cada carpeta (bfp4/ y bfp8/) contiene los pesos del decoder en el formato correspondiente y el resto de tensores en bf16, junto con un fichero quant4.json que mapea capa a capa el formato aplicado, un índice safetensors y los scripts pack_tensix.py y verify_grid.py, que permiten empaquetar las matrices en tensores ttnn y verificar la ida y vuelta de los valores empaquetados. La conversión se apoya en la herramienta tensix-bfp-gptq v0.1.0. La calidad de la cuantización se evalúa mediante divergencia KL frente al BF16 original sobre 16.240 posiciones puntuadas en textos en inglés y coreano (cuatro fragmentos de cada tipo, raw y chat).

## Capacidades

- Generación de texto autoregresiva en inglés y coreano, con plantilla de chat propia (apply_chat_template) y control del modo de razonamiento mediante el parámetro enable_thinking.
- Razonamiento multi-paso en modo thinking, heredado de la familia Qwen3, con etiquetas think en la salida cuando se activa.
- Conversación multi-turno con roles system/user/assistant.
- Generación de código y matemáticas, como capacidad general del modelo base Qwen3-4B (no verificada específicamente en esta variante cuantizada).
- Inferencia sobre aceleradores Tenstorrent Tensix mediante ttnn, con tensores en DRAM_MEMORY_CONFIG y layout TILE_LAYOUT.
- Ejecución también en PyTorch/Transformers 5.23.0 en GPU o CPU, cargando la carpeta bfp4 o bfp8 con dtype bfloat16.
- No se documenta soporte explícito de tool calling, function calling, visión ni audio en la información proporcionada.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el caso principal. Cargar la carpeta bfp4/ o bfp8/ en un dispositivo Tensix mediante ttnn permite ejecutar el modelo con un peso empaquetado de 2,822 GB o 4,639 GB respectivamente, aprovechando el formato nativo bfloat4_b/bfloat8_b del acelerador y evitando la conversión en tiempo de ejecución.
- Servicio de chat en inglés y coreano: el modelo soporta la plantilla de chat de Qwen3 y el modo thinking desactivable, lo que permite alternar entre respuestas rápidas (enable_thinking=False) y respuestas razonadas para consultas complejas en ambos idiomas.
- Prototipado en hardware no-GPU: útil en entornos donde no hay GPUs disponibles pero sí aceleradores Tenstorrent, como laboratorios de investigación o clusters con tt-metal ya desplegado.
- Evaluación de cuantización BFP: los scripts pack_tensix.py y verify_grid.py, junto con las métricas KL publicadas, permiten reproducir y auditar la pérdida de calidad de bfp4 frente a bfp8 y frente a Q4_K_M, como base para decidir qué formato usar en producción.
- Generación de texto por lotes con contexto limitado: para tareas de resumen, clasificación o extracción en inglés/coreano donde el throughput importe más que la fidelidad absoluta, la variante bfp4 ofrece el menor peso y la mayor densidad.
- Integración en pipelines de Transformers: al cargarse con AutoModelForCausalLM y dtype bfloat16, puede insertarse en flujos existentes basados en Hugging Face sin reescribir la lógica de inferencia, usando bfp8 cuando se requiera mayor fidelidad (KL de 0,0011).

## Benchmarks y rendimiento

La información proporcionada no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El autor únicamente publica métricas de fidelidad de la cuantización:

| Formato | Tamaño empaquetado (GB) | KL media frente a BF16 |
|---|---|---|
| bfp4 (bfloat4_b) | 2,822 | 0,067215654 |
| bfp8 (bfloat8_b) | 4,639 | 0,001148298 |
| BF16 original | No disponible | 0 |
| Q4_K_M equivalente | No disponible | 0,061407450 |

La KL se calcula sobre 16.240 posiciones puntuadas en textos en inglés y coreano (cuatro fragmentos de cada tipo, raw y chat). Nótese que bfp4 presenta una KL ligeramente superior a la de un Q4_K_M comparable (0,0672 frente a 0,0614).

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch: al cargar con dtype bfloat16, los pesos ocupan aproximadamente 8,8 GB (4,41 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB de VRAM para contextos moderados.
- En formato empaquetado Tensix: 2,822 GB (bfp4) o 4,639 GB (bfp8) de peso, más memoria de trabajo del dispositivo.
- GPU recomendadas para la ruta Transformers: RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB); también cabe en GPUs consumer de 16 GB como RTX 4080 o 4060 Ti 16 GB con cuantización adicional.
- Hardware objetivo: aceleradores Tenstorrent Tensix (NPU), con tt-metal y ttnn; el código de ejemplo usa ttnn.open_device y ttnn.as_tensor con DRAM_MEMORY_CONFIG.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch (ruta GPU/CPU), o ttnn sobre Tensix (ruta NPU). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4 | 4,41 mil millones | No disponible | bfloat4_b / bfloat8_b (Tensix) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-SafeRL (base) | 4,41 mil millones | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3-4B (no SafeRL) | 4,41 mil millones | No disponible | BF16, GGUF, AWQ, GPTQ | Apache 2.0 | Hugging Face |

La comparación relevante es frente a su propio modelo base: la variante Tensix sacrifica fidelidad (KL de 0,0672 en bfp4) a cambio de un peso empaquetado tres veces menor y compatibilidad nativa con Tensix. Frente a otras cuantizaciones del mismo Qwen3-4B (GGUF Q4_K_M, AWQ, GPTQ), la diferencia clave es el destino de hardware: BFP4/BFP8 solo son útiles en Tensix, mientras que GGUF y AWQ están pensados para GPU y CPU convencionales. No se dispone de datos de benchmarks que permitan comparar rendimiento de tarea entre estas variantes.

## Limitaciones y advertencias

- La cuantización bfp4 introduce una divergencia KL de 0,0672 frente a BF16, superior a la de un Q4_K_M comparable (0,0614); para tareas sensibles a la fidelidad se recomienda bfp8 (KL 0,0011) o el modelo base en BF16.
- El formato de pesos está pensado para Tensix; fuera de ese hardware debe cargarse la carpeta con Transformers en bfloat16, perdiendo la ventaja de compresión.
- Idiomas soportados limitados a inglés y coreano según la model card; el rendimiento en castellano no está documentado y puede degradarse.
- No se documentan resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K), por lo que no es posible verificar la calidad más allá de la métrica KL.
- Riesgo de alucinación inherente a un modelo de 4,4 mil millones de parámetros; el ajuste SafeRL del modelo base no garantiza ausencia de contenido dañino ni de errores factuales.
- No se documenta soporte de tool calling, agentes, visión ni audio en esta variante.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de cambios (NOTICE) y citarse la release original de Qwen/Qwen3-4B-SafeRL.
- El repositorio incluye scripts de terceros (pack_tensix.py, verify_grid.py) bajo Apache 2.0 con su propia CODE_LICENSE; conviene revisarla antes de redistribuir.
- La fecha de creación del repositorio (2026-11-13) y las actualizaciones (2026-12-04) indican un proyecto reciente; verificar compatibilidad con la versión de tt-metal y Transformers 5.23.0 indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix/blob/main/LICENSE
