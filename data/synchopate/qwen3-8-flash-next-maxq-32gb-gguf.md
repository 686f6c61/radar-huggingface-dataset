# Synchopate/Qwen3.8-Flash-Next-MaxQ-32GB-GGUF

## Resumen

Qwen3.8-Flash-Next-MaxQ-32GB-GGUF es una cuantización GGUF de tercera parte del modelo Qwen3.8-Flash-Next, publicada por el usuario Synchopate. Se trata de una edición orientada a equipos con 32 GB de RAM que ejecutan inferencia en CPU, construida sin modelos donantes a partir de los pesos originales de Qwen. El modelo base es un transformer MoE con atención híbrida Gated DeltaNet, 189.206.616.704 parámetros totales según los metadatos del Hub y capacidad de procesamiento image-text-to-text.

La relevancia de esta ficha radica en su arquitectura de dos shards: un tronco residente de 24,98 GiB en RAM DDR5 y un shard PLE (Per-Layer Embedding) de 10,73 GiB paginado bajo demanda desde NVMe mediante `mmap`. Según el autor, ninguno de los 18 checkpoints GGUF publicados por Unsloth e ISTA-DASLab para este modelo base cabe en 32 GB de RAM, porque solo la tabla PLE sin comprimir en IQ4_NL ocupa 26,82 GiB. Esta cuantización reduce el tronco a 1,63 bpw y comprime las filas PLE a una representación Q1_0 en un subespacio de dimensión 256.

El checkpoint requiere `llama-modchip v4.2.0+` (mínimo v3.1.1), un fork Apache 2.0 de llama.cpp, porque incluye 42 tensores de sesgo `ffn_down_exps.bias` en F32 que el llama.cpp upstream, Ollama y LM Studio no cargan. Para hosts de 64 GB con llama.cpp estándar existe una variante gemela, MaxQ-64GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida Gated DeltaNet y módulo NextN MTP (Multi-Token Prediction) |
| Parametros totales | 189.206.616.704 (metadatos del Hub); 180,0B en safetensors upstream incluyendo visión y MTP; 176,5B en GGUF de texto con PLE de 10,73 GiB; 152,3B almacenados y 4,6B activos tras compresión de anchura a 32 GB |
| Parametros activos | 4,6B (MoE con 512/512 expertos enrutados) |
| Longitud de contexto | 32K verificado en 32 GB de RAM; el autor indica que 248K escala el KV RAM adicionalmente |
| Tipos de cuantizacion | GGUF propio MaxQ a 1,63 bpw en el tronco; PLE en Q1_0 (tipo 41) con compresión de subespacio D=256; `max_type = 42` |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community 1.0 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (35,71 GiB en disco, 39,2 GB de tamaño de repo) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE con atención híbrida Gated DeltaNet. La cuantización MaxQ-32GB conserva los 512 expertos enrutados repartidos en 42 capas interiores comprimidas en anchura (K = 640 a 512), cada una con sesgo `ffn_down_exps.bias` en F32, más 7 capas de frontera a anchura completa K = 640. Incluye el módulo `blk.48` NextN MTP del modelo base.

La innovación principal es la división en dos shards: el tronco residente de 24,98 GiB permanece en RAM y el shard PLE de 10,73 GiB se pagina bajo demanda desde NVMe con `mmap` y páginas alineadas de 2 MiB con `MADV_HUGEPAGE`, de modo que las páginas PLE frías no se precargan en memoria. La cuantización se realizó sin modelos donantes y con optimización de calibración de expertos. El autor no proporciona detalles sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Procesamiento image-text-to-text (pipeline declarado en el Hub), heredado del modelo base con visión.
- Generación de código y matemáticas (capacidad estándar de la familia Qwen, aunque no se documentan benchmarks específicos en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking y etiquetas think: el autor menciona razonamiento abierto y recomienda parámetros de muestreo específicos para chain-of-thought, pero no detalla el formato de las etiquetas.
- Multi-Token Prediction (NextN MTP) integrado en `blk.48` para decodificación especulativa.

## Casos de uso

- Inferencia local en CPU con 32 GB de RAM: el checkpoint está diseñado para ejecutarse sin GPU en hosts de 32 GB mediante el shard PLE paginado desde NVMe, con un pico medido de 28,26 GiB en Cgroup v2 y 0 B de swap.
- Asistente conversacional de contexto medio: con 32K de contexto verificado y decodificación a 14,58 tok/s en un Zen 5 de 16 núcleos, es adecuado para chat multi-turno en estaciones de trabajo sin GPU.
- Procesamiento de imágenes y texto: el pipeline image-text-to-text permite tareas de descripción de imágenes o preguntas visuales en entornos con recursos limitados.
- Extracción estructurada de JSON y SQL: el autor recomienda temperatura 0 exclusivamente para extracción corta y estructurada, donde el riesgo de bucles de repetición es menor.
- Generación de código asistida en local: con los parámetros de muestreo obligatorios (temperatura 0,6, top_p 0,95, top_k 20, presence_penalty 0,2, repeat_penalty 1,05) puede usarse para autocompletado y revisión de código sin conexión.
- Despliegue en clústeres multi-nodo: llama-modchip soporta clustering multi-nodo, lo que permite escalar la inferencia de este MoE en entornos distribuidos de CPU.
- Pruebas de cuantización extrema: útil para investigadores que evalúan el compromiso entre tamaño (1,63 bpw) y calidad (PPL 5,8120 en wiki-alt) frente a cuantizaciones mayores.

## Benchmarks y rendimiento

| Metrica | MaxQ-32GB | MaxQ-64GB | Competidores podados de 54,40 GiB |
|---|---|---|---|
| Perplejidad wiki-alt (blind) | 5,8120 | 3,4325 | no disponible |
| Mean KLD | 1,0069 | no disponible | 0,9302 |
| Velocidad RouteCrack 2.0 | 14,58 ± 0,32 tok/s | no disponible | no disponible |
| Velocidad N=1 | 10,00 ± 0,01 tok/s | no disponible | no disponible |
| tg128 (v3.0, caché caliente) | 11,45–14,29 tok/s | no disponible | no disponible |
| pp512 (v3.0, caché caliente) | 74,55 tok/s | no disponible | no disponible |
| Pico de RAM (Cgroup v2, 28,5 GiB) | 28,26 GiB | no disponible | no disponible |
| Tamano en disco | 35,71 GiB | no disponible | 54,40 GiB |

Las mediciones se realizaron en un Zen 5 de 16 núcleos sin GPU, con `memory.max = 28.5 GiB`, `MemorySwapMax = 0`, `drop_caches=3`, `pgsteal = 0`, `workingset_refault = 0` y `oom_kill = 0`, con n = 3 reinicios en frío. El autor señala que la calidad es notablemente inferior a la de MaxQ-64GB (5,8120 frente a 3,4325 de PPL) y que la diferencia de Mean KLD frente a competidores de 54,40 GiB es de 0,077.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en el modo CPU puro; el checkpoint está diseñado para RAM del sistema, no para VRAM.
- RAM requerida: 28,26 GiB de pico medido en Cgroup v2 con contexto de 32K; el autor indica que 248K de contexto escala el KV RAM adicionalmente.
- Almacenamiento: 35,71 GiB en disco para los dos shards; se recomienda NVMe para el shard PLE paginado.
- GPU recomendadas: no aplica en el modo CPU; llama-modchip soporta aceleradores híbridos con macOS Apple Silicon Metal y Windows CUDA/CPU, pero no se documentan modelos de GPU concretos.
- Cabe en GPU consumer: no disponible; el diseño es específicamente para CPU con 32 GB de RAM.
- Opciones de despliegue: llama-modchip v4.2.0+ (mínimo v3.1.1), con presets `./install.sh --preset qwen38-32gb`; no funciona en llama.cpp upstream, Ollama ni LM Studio.
- Latencia y throughput: 14,58 ± 0,32 tok/s con RouteCrack 2.0, 10,00 ± 0,01 tok/s con N=1, 74,55 tok/s de prompt processing (pp512) en un Zen 5 de 16 núcleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MaxQ-32GB-GGUF | 189,2B totales / 4,6B activos | 32K verificado (248K escalable) | Qwen Community 1.0 | Hugging Face, requiere llama-modchip | 35,71 GiB en disco, PPL 5,8120 |
| Qwen3.8-Flash-Next-MaxQ-64GB-GGUF | 189,2B totales / 4,6B activos | no disponible | Qwen Community 1.0 | Hugging Face, llama.cpp estándar | PPL 3,4325, gemelo sin `ffn_down_exps.bias` |
| Checkpoints Unsloth / ISTA-DASLab (18 publicados) | 189,2B totales | no disponible | Qwen Community 1.0 | Hugging Face | Entre 54,40 y 329,72 GiB; ninguno cabe en 32 GB de RAM |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Calidad degradada: la PPL de 5,8120 en wiki-alt es notablemente peor que la de MaxQ-64GB (3,4325); el autor lo reconoce explícitamente.
- Bucles de repetición: con temperatura 0 se producen bucles de repetición en razonamiento abierto (2/8 de aprobación estricta con temperatura 0, 3/8 de bucles sin penalizaciones de muestreo). Es obligatorio usar temperatura 0,6, top_p 0,95, top_k 20, presence_penalty 0,2 y repeat_penalty 1,05 para código, chat y chain-of-thought.
- Incompatibilidad con herramientas estándar: no carga en llama.cpp upstream, Ollama ni LM Studio por los 42 tensores `ffn_down_exps.bias`; requiere llama-modchip v4.2.0+.
- Dependencia del `mmap`: el autor exige mantener el `mmap` del sistema operativo activado sobre NVMe; desactivarlo pre-cargaría el shard PLE en RAM y rompería el límite de 32 GB.
- Margen de memoria ajustado: solo 0,24 GiB de holgura a 32K de contexto bajo un límite de 28,5 GiB; contextos mayores escalan el KV RAM y pueden superar el límite.
- Licencia Qwen Community 1.0: las condiciones comerciales y de redistribución deben consultarse en el LICENSE del modelo base; la etiqueta del Hub es `other`.
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe.
- Sesgos y alucinaciones: no disponible en la información proporcionada.
- Cuantización de tercera parte: no es una publicación oficial de Qwen; el mantenimiento y la validación dependen de Synchopate.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-32GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Variante para 64 GB: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-64GB-GGUF
- Repositorio llama-modchip: https://github.com/synchopate/llama-modchip
- Release v4.2.0: https://github.com/synchopate/llama-modchip/releases/tag/v4.2.0
- Benchmarks Cgroup v2: https://github.com/synchopate/llama-modchip/blob/main/benchmarks/results/qwen38_32gb_cgroup28g_v311.json
