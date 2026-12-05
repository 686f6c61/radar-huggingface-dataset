# Xylolabs/flint-Tenstorrent-Tensix-BFP4

## Resumen

flint-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo base RecursiveSI/flint, publicada por Xylolabs y optimizada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura y los parámetros del original (39.785.287.456 parámetros, aproximadamente 39,8 mil millones) y aplica cuantización en bloque de coma flotante (block floating point, formato bfloat4_b) sobre las matrices de atención, las capas MLP y los expertos enrutados y compartidos, dejando el resto de tensores en bf16.

La relevancia de esta ficha radica en que demuestra un flujo de cuantización orientado a hardware no convencional: en lugar de apuntar a GPU de NVIDIA o AMD, el autor empaqueta los pesos para las tarjetas Tensix de Tenstorrent mediante las herramientas tt-metal y ttnn, incluyendo scripts de empaquetado y verificación. El resultado es un checkpoint de 23,299 GB empaquetado que mantiene una divergencia KL media de 0,374 frente a la referencia BF16, ligeramente superior al Q4_K_M de llama.cpp (0,3039), pero dentro del límite declarado por el autor (1,5 veces la referencia Q4_K_M).

El modelo se publica bajo licencia Apache 2.0, igual que el modelo base, y está pensado para generación de texto con plantilla de chat. La información pública no detalla la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo original, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); cuantización block floating point para Tensix |
| Parámetros totales | 39.785.287.456 (≈39,8 mil millones) |
| Parámetros activos | no disponible (no se confirma que sea MoE, aunque la model card menciona "expertos enrutados y compartidos") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (BFP4) en atención, MLP y expertos enrutados/compartidos; bf16 en el resto de tensores |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`, con `quant4.json` y `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo RecursiveSI/flint, no un entrenamiento nuevo. La model card indica que se cuantizan en bfloat4_b las matrices de atención, las capas MLP y los expertos enrutados y compartidos, mientras que el resto de tensores permanece en bf16. La mención de "expertos enrutados y compartidos" sugiere una arquitectura de mezcla de expertos (MoE), aunque el número de parámetros activos y la configuración exacta de los expertos no se detallan en la información disponible.

El proceso de cuantización se apoya en el repositorio tensix-bfp-gptq de Xylolabs y en la librería ttnn de Tenstorrent. El paquete incluye `pack_tensix.py` y `verify_grid.py`, que permiten empaquetar las matrices en el formato tile de Tensix y verificar la ida y vuelta de los valores empaquetados (`--device` para comprobar el round-trip en hardware). La validación de calidad se realizó calculando la divergencia KL sobre 16.320 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con plantilla de chat (`apply_chat_template`).
- Ejecución nativa en NPU Tensix de Tenstorrent (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Ejecución alternativa en GPU/CPU a través de Transformers (versión 5.22.2 o superior) con `device_map="auto"`.
- Cuantización selectiva que preserva capas sensibles en bf16 mientras comprime atención y MLP en BFP4.
- Soporte de empaquetado tile (`TILE_LAYOUT`) y verificación de precisión en dispositivo.
- Capacidades multilingües: la evaluación KL incluye inglés y coreano, aunque no se documenta la lista completa de idiomas.
- Tool calling, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar el modelo en tarjetas Wormhole o Blackhole usando ttnn, aprovechando el formato bfloat4_b para reducir el uso de DRAM y aumentar el rendimiento por vatio frente a bf16.
- Investigación en cuantización block floating point: sirve como referencia reproducible para estudiar la pérdida de calidad (KL media de 0,374) frente a esquemas como Q4_K_M (0,3039) en un modelo de ~40B.
- Prototipado en entornos con Transformers: la carpeta `bfp4/` se puede cargar con `AutoModelForCausalLM` en bf16 para validar prompts y plantillas de chat antes de pasar al hardware Tensix.
- Generación de texto asistida por chat: el modelo acepta mensajes con roles y genera respuestas con `max_new_tokens`, adecuado para asistentes conversacionales básicos.
- Validación de pipelines de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` permiten integrar comprobaciones de round-trip en CI para asegurar que los pesos empaquetados coinciden con los originales.
- Evaluación comparativa de cuantizaciones: útil para equipos que comparan BFP4 frente a GGUF Q4_K_M en términos de tamaño (23,299 GB frente a 24,167 GB) y divergencia KL.
- Docencia y experimentación con NPU: permite ilustrar el flujo completo desde safetensors hasta tiles en memoria DRAM de Tensix con aserciones de igualdad numérica.

## Benchmarks y rendimiento

| Métrica | bfp4/ (BFP4) | BF16 referencia | Q4_K_M (llama.cpp) |
|---|---|---|---|
| Tamaño empaquetado (GB) | 23,299 | 79,57 | 24,167 |
| KL media a BF16 | 0,374 | 0 | 0,3039 |

La KL se calcula sobre 16.320 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. El autor fija un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: el checkpoint empaquetado ocupa 23,299 GB; en bf16 la referencia ocupa 79,57 GB. La inferencia en Tensix usa DRAM del dispositivo, no VRAM de GPU.
- GPU recomendadas para la ruta Transformers: no disponible; se requiere Transformers 5.22.2 o superior y `device_map="auto"`, lo que implica GPUs con suficiente memoria para bf16 (varias A100/H100 o equivalentes) o descarga parcial a CPU.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole con tt-metal y ttnn.
- ¿Cabe en GPU de consumo? No disponible; en bf16 los ~79,6 GB no caben en una RTX 4090 (24 GB) sin offload o cuantización adicional.
- Opciones de despliegue: Transformers (ruta de referencia), ttnn/tt-metal (ruta nativa Tensix), scripts `pack_tensix.py` y `verify_grid.py`. No se documenta soporte de vLLM, llama.cpp u Ollama para esta carpeta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/flint-Tenstorrent-Tensix-BFP4 | 39,8B | no disponible | BFP4 + bf16 | Apache 2.0 | Hugging Face |
| RecursiveSI/flint (base) | 39,8B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Q4_K_M de flint (llama.cpp) | 39,8B | no disponible | Q4_K_M | Apache 2.0 | Referencia en la model card |

No se dispone de datos de benchmarks de tareas para comparar rendimiento cualitativo con alternativas de la misma categoría; la comparación disponible se limita a tamaño y divergencia KL.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,374 frente a BF16, superior a la de Q4_K_M (0,3039); puede degradar tareas sensibles a la precisión numérica.
- La model card no documenta sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- No se especifican la longitud de contexto ni la lista completa de idiomas; la evaluación solo cubre inglés y coreano.
- El soporte nativo requiere hardware Tenstorrent y las librerías tt-metal/ttnn; fuera de ese ecosistema la ruta es Transformers en bf16, lo que anula la ventaja de tamaño.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados por Xylolabs.
- El modelo fue renombrado el 2026-11-27 desde `flint-Tenstorrent-Tensix-BFP4`; los enlaces antiguos pueden redirigir, pero conviene actualizar referencias.
- No hay información sobre el proceso de entrenamiento del modelo base, por lo que no se puede evaluar la calidad de los datos ni posibles sesgos de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/LICENSE
- Referencia BF16 del modelo base: https://huggingface.co/RecursiveSI/flint/tree/2a247be0c0aec895ccb0ac7ca92229ec6df37288
