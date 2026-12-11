# Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP es una cuantización del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, publicada por Xylolabs y optimizada específicamente para aceleradores Tenstorrent Tensix (NPUs). El modelo base conserva la ventana de contexto de hasta 1 millón de tokens que Qwen introdujo en su variante 1M, y esta versión aplica block floating point (BFP4 en las capas MLP, BFP8 en atención) para reducir el peso del checkpoint de forma drástica manteniendo la fidelidad numérica respecto a BF16.

La relevancia de esta ficha reside en que no es una cuantización genérica tipo GPTQ/AWQ para GPU, sino un formato pensado para el stack tt-metal/ttnn de Tenstorrent: los pesos se almacenan como tiles Tensix y se cargan con el runner propio de Xylolabs. El repositorio incluye carpetas BFP4 y BFP8, tanto desempaquetadas como empaquetadas en formato tile, con scripts de empaquetado y verificación.

El modelo tiene 7.615.616.512 parámetros (7,6 mil millones), licencia Apache 2.0 heredada del modelo base, y está etiquetado únicamente para inglés, aunque el modelo base Qwen2.5 es multilingüe. Está pensado para desarrolladores que despliegan inferencia de texto en hardware Tenstorrent y necesitan un checkpoint de 7B con contexto largo y baja huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en block floating point (BFP4 MLP / BFP8 atención) para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 tokens (heredada del modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atención), resto bf16; carpetas bfp4, bfp4-packed, bfp8, bfp8-packed |
| Idiomas soportados | inglés (etiqueta del autor); el modelo base Qwen2.5 es multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; variantes empaquetadas como tiles Tensix (ttnn TILE_LAYOUT) |
| Tamano del repo | 40,4 GB (incluye todas las carpetas) |
| Tamano de carpeta BFP4 | 6,262 GB empaquetada |
| Tamano de carpeta BFP8 | 9,114 GB empaquetada |
| Libreria | transformers |
| Hardware objetivo | Tenstorrent Tensix NPUs (tt-metal, ttnn, tt-forge) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only de 7,6 mil millones de parámetros con atención causal estándar y extensión de contexto hasta 1M tokens, documentado en el informe técnico arXiv:2501.15383. Esta versión de Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento con block floating point, un esquema en el que bloques de valores comparten un exponente y cada elemento mantiene su mantisa, lo que encaja con la aritmética nativa de los tensores Tensix.

La cuantización se aplica de forma selectiva: en la carpeta BFP4, las capas MLP usan bfloat4_b, la atención usa bfloat8_b y el resto de pesos permanece en bf16; en la carpeta BFP8, tanto atención como MLP usan bfloat8_b. El autor reporta la divergencia KL respecto a BF16 sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,03451 para BFP4 y 0,00154 para BFP8. Las variantes empaquetadas contienen los mismos valores almacenados como bytes de tiles Tensix y se verifican tensor a tensor contra las carpetas desempaquetadas (idénticas salvo el signo del cero).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo instruct de Qwen2.5.
- Contexto largo: soporta entradas de hasta 1M tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- Generación de código y matemáticas, capacidades presentes en Qwen2.5-7B-Instruct.
- Soporte de tool calling / function calling según el formato de chat de Qwen2.5.
- Capacidades multilingües del modelo base (aunque la etiqueta del autor solo declara inglés).
- Modo instruct con plantilla de chat (`apply_chat_template`) para mensajes con roles.
- Inferencia en hardware Tenstorrent Tensix mediante ttnn y el runner de Xylolabs.
- No incluye visión, audio ni modo thinking explícito.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp4 o bfp8 en una NPU Tensix para servir generación de texto con un checkpoint de 6,3 GB o 9,1 GB, reduciendo la presión de memoria DRAM frente a BF16.
- Procesamiento de documentos largos: analizar contratos, informes o bases de código de cientos de miles de tokens aprovechando la ventana de 1M del modelo base, con la advertencia de que la calidad decae en extremos del contexto.
- Asistentes conversacionales con historial extenso: mantener sesiones multi-turno largas sin truncar el contexto, usando la plantilla de chat de Qwen2.5.
- Generación de código en pipelines internos: integrar el modelo en herramientas de autocompletado o revisión de código donde el hardware disponible sea Tenstorrent y no GPU.
- Extracción de información estructurada: resumir o extraer campos de documentación técnica extensa con prompts de sistema y formato JSON.
- Investigación en cuantización: usar las carpetas BFP4/BFP8 y los scripts `pack_tensix.py` y `verify_grid.py` como referencia para estudiar el impacto de block floating point en la fidelidad de un 7B.
- Evaluación de hardware: comparar latencia y throughput de BFP4 frente a BFP8 en la misma NPU Tensix para decidir el compromiso precisión/rendimiento.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; solo reporta divergencia KL respecto a BF16.

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| BFP4 | MLP bfloat4_b, atención bfloat8_b, resto bf16 | 6,262 | 0,03451 |
| BFP4 packed | mismos valores como tiles Tensix | 6,269 | 0,03451 |
| BFP8 | atención y MLP bfloat8_b, resto bf16 | 9,114 | 0,00154 |
| BFP8 packed | mismos valores como tiles Tensix | 9,121 | 0,00154 |

La KL se mide sobre 16.184 posiciones de WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix con el stack tt-metal/ttnn; no está pensado para GPU convencional, aunque los safetensors desempaquetados pueden cargarse con transformers en bfloat16 (requiere ~15 GB de VRAM en GPU).
- VRAM/memoria del acelerador: ~6,3 GB para BFP4 empaquetado y ~9,1 GB para BFP8 empaquetado, más overhead de activaciones y KV cache.
- GPU recomendadas (si se usa la ruta transformers): una RTX 4090 (24 GB) o A100/H100 para contexto largo; el contexto de 1M exige mucha memoria de KV cache y no es viable en consumer sin técnicas adicionales.
- Cabe en consumer GPU solo en la ruta desempaquetada y con contexto moderado; en Tensix el límite lo marca la DRAM de la NPU.
- Despliegue: ttnn/tt-metal con tensix-runner (commit 1cd8d64 o posterior) para las carpetas packed; transformers para las carpetas desempaquetadas; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP | 7,6B | 1M | BFP4/BFP8 para Tensix | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,6B | 1M | BF16 | Apache 2.0 | GPU/CPU |
| Qwen2.5-7B-Instruct (sin 1M) | 7,6B | 32K (aprox.) | BF16, GPTQ, AWQ | Apache 2.0 | GPU/CPU |
| Cuantizaciones GPTQ/AWQ de Qwen2.5-7B | 7,6B | según base | 4/8 bits para GPU | Apache 2.0 | GPU |

La diferencia clave frente a las cuantizaciones convencionales es el formato de destino: BFP con tiles Tensix en lugar de enteros de 4/8 bits para kernels CUDA. En precisión, el KL de BFP8 (0,00154) es muy bajo, mientras que BFP4 (0,03451) es un compromiso más agresivo.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL de 0,03451 frente a BF16; puede degradar tareas sensibles a precisión numérica (matemáticas, código).
- El modelo está etiquetado solo para inglés; el multilingüismo del base no está garantizado en esta variante.
- El contexto de 1M es el del modelo base; la calidad en los extremos del contexto no está validada en esta cuantización.
- Riesgo de alucinación inherente a un 7B instruct; no se han publicado evaluaciones de seguridad específicas.
- Dependencia fuerte del ecosistema Tenstorrent: las carpetas packed requieren tensix-runner 1cd8d64 o posterior y ttnn; no son portables a GPU sin desempaquetar.
- El repo de 40,4 GB incluye todas las variantes; descargar solo la carpeta necesaria para evitar consumo de disco.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios de Xylolabs.
- No hay datos de throughput ni latencia publicados; la idoneidad para producción en Tensix debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe técnico Qwen2.5-1M: https://arxiv.org/abs/2501.15383
