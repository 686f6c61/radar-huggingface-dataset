# peenerbox/Muse-Glimmer-1.5-30B-Heretic-exl3

## Resumen

Muse-Glimmer-1.5-30B-Heretic-exl3 es una cuantización EXL3 (ExLlamaV3) de 5.0 bits por peso (bpw) del modelo multimodal synthetic0x/Muse-Glimmer-1.5-30B-Heretic, publicada por el usuario peenerbox. El modelo base es una variante "Heretic" (ablación de rechazo) de Muse-Glimmer 1.5 de 30B parámetros con soporte de visión, ocho idiomas y una torre ViT-G/14 de 50 capas y 1.8B parámetros. Esta versión concreta se ha diseñado específicamente para `xe-serve v0.18.0+` sobre GPUs Intel Arc Pro B70 (32 GB y 64 GB) y preserva la torre de visión completa en BF16 sin cuantizar, algo que `xe-serve` desactiva automáticamente cuando encuentra torres de visión cuantizadas en formato `*.trellis`.

La relevancia de esta ficha radica en que ofrece una receta reproducible y verificada en hardware Intel Arc para ejecutar un modelo multimodal de 30B con contexto de hasta 512K tokens (con KV en INT4) en una sola GPU de 32 GB, manteniendo la visión operativa y la decodificación especulativa nativa DFlash-2. El repo ocupa 23.3 GB en disco, con pesos en formato EXL3-mul1 (grupo 128) y BF16 para la torre de visión, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (52 capas: 39 SWA con ventana 2048 y 13 Global NoPE) + torre de visión ViT-G/14 de 50 capas (1.8B parámetros) |
| Parametros totales | 30B (modelo base); 15.6 GiB en EXL3 + 6.1 GiB en BF16 (21.7 GiB totales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 524.288 tokens con KV en INT4 (512K); 256K con KV BF16 (según la model card) |
| Tipos de cuantizacion | EXL3 5.0 bpw (`mul1`, group_size=128), lm_head a 6 bpw, torre de visión en BF16 sin cuantizar, embeddings a 16 bpw; KV cache INT4 o BF16 |
| Idiomas soportados | en, de, fr, es, ru, zh, ja, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (exllamav3, format_version 1.7.4) + safetensors BF16 para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con una torre de visión ViT-G/14 de 50 capas (1.8B parámetros) y un backbone de lenguaje de 52 capas que alterna atención de ventana deslizante (SWA, ventana 2048) en 39 capas con atención global NoPE (sin positional encoding) en 13 capas. Esta combinación de SWA y Global NoPE permite escalar el contexto hasta 512K tokens con KV cache cuantizada en INT4. La variante "Heretic" del modelo base indica una ablación de rechazo (uncensored) sobre el modelo Muse-Glimmer 1.5 original, con soporte para ocho idiomas.

La cuantización EXL3 se ha realizado con `exllamav3 v1.7.4` mediante el comando `convert_model` con parámetros `-b 5.0 -hb 6 -vb 16 -eb 16 -cb mul1 -cr 125 -cc 4096`, lo que produce pesos de texto a 5.0 bpw, lm_head a 6 bpw, visión y embeddings a 16 bpw, y calibración mul1 con grupo 128. La model card reporta 1.019 tensores BF16 (6.09 GiB) y 417 tensores EXL3 (15.60 GiB), con 6.256 bits efectivos por peso. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en ocho idiomas (en, de, fr, es, ru, zh, ja, ar).
- Comprensión de imágenes (pipeline image-text-to-text) con torre de visión ViT-G/14 en BF16 sin cuantizar.
- Razonamiento de largo contexto: la model card verifica una prueba NIAH (passkey) con 6.769 tokens de prompt y recuperación literal de la clave.
- Decodificación especulativa nativa DFlash-2 con drafter externo (`SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw`, `--dflash-k 11`).
- Modo "uncensored" (variante Heretic): el modelo base está ablacionado para reducir rechazos.
- Generación de código y prosa (verificado en la model card con una prueba de prosa alemana + código de 1.024 tokens).
- Compatibilidad con `xe-serve v0.18.0+` y ExLlamaV3.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de producto junto con texto en ocho idiomas, aprovechando la torre de visión BF16 y un contexto de hasta 512K tokens para mantener historiales largos de conversación.
- Análisis de documentos extensos con imágenes: informes técnicos, contratos o manuales con figuras pueden enviarse en un único prompt gracias a la ventana de 512K con KV INT4, y el modelo puede extraer datos de las figuras y del texto simultáneamente.
- Generación de código en pipelines de desarrollo: la model card verifica fluidez en prosa alemana y código; el modelo puede integrarse en flujos de revisión de código con contexto de repositorio largo mediante prefix caching.
- Asistentes de razonamiento en idiomas minoritarios: con soporte para ruso, árabe, japonés, chino, alemán, francés y español, es adecuado para despliegues multilingües en Europa y Asia sin cambiar de modelo.
- Despliegue en hardware Intel Arc: es una de las pocas recetas verificadas para ejecutar un modelo multimodal de 30B en una Intel Arc Pro B70 de 32 GB con visión activa, lo que lo hace apto para entornos con GPUs Intel en lugar de NVIDIA.
- Evaluación de seguridad y red-teaming: la variante Heretic (uncensored) permite estudiar comportamientos sin rechazos en condiciones controladas, útil para investigación sobre alineamiento y filtros de contenido.
- Prototipado de agentes con visión en local: con decodificación especulativa DFlash-2 y KV INT4, se puede ejecutar en una estación de trabajo con una sola GPU de 32 GB, sin depender de APIs externas.

## Benchmarks y rendimiento

La model card proporciona mediciones de rendimiento en hardware concreto (1× Intel Arc Pro B70 32 GB, Ryzen 7 3700X, 80 GB DDR4-3200, `xe-serve v0.18.0`, sampling `--temp 1.0 --top-p 0.95 --top-k 64`, `--kv-quant int4 --max-seq 524288`, drafter DFlash-2 `--dflash-k 11`):

| Prueba | Prompt tokens | Prefill (tok/s) | Decode (tok/s) | DFlash-2 accept | Resultado |
|---|---:|---:|---:|---:|---|
| Prosa alemana + código (1024 tok) | 196 | 899.9 | 61.31 | 24.1% | Razonamiento limpio y fluidez en alemán |
| Prefill de contexto largo + passkey NIAH | 6.769 | 1.434.0 | 76.97 | 36.9% | NIAH_PASS = True (clave recuperada literalmente) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 21.69 GiB de pesos (15.60 GiB EXL3 + 6.09 GiB BF16) más KV cache. La model card indica que cabe en una Intel Arc Pro B70 de 32 GB con KV BF16 hasta 256K tokens o KV INT4 hasta 512K tokens.
- GPU recomendadas: Intel Arc Pro B70 (1× 32 GB o 2× 64 GB con `--tp 2`, que según la model card acelera prefill y decode ~1.7×). La conversión reproducible se verificó en NVIDIA RTX PRO 6000 de 96 GB.
- GPU consumer: no hay datos de ejecución en GPUs consumer NVIDIA o AMD; el formato EXL3 requiere ExLlamaV3 y el soporte de `xe-serve` está orientado a Intel Arc.
- Opciones de despliegue: `xe-serve v0.18.0+` (recomendado, con kernel-pack v0.18.0), ExLlamaV3 (`exllamav3 v1.7.4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 899.9 a 1.434.0 tok/s y decode de 61.31 a 76.97 tok/s según la prueba, con aceptación DFlash-2 entre 24.1% y 36.9% en una sola B70. Con `--tp 2` se espera ~1.7× más rápido según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| peenerbox/Muse-Glimmer-1.5-30B-Heretic-exl3 | 30B (5.0 bpw EXL3) | 512K (KV INT4) | Sí (ViT-G/14 BF16) | Apache 2.0 | Hugging Face, EXL3 |
| synthetic0x/Muse-Glimmer-1.5-30B-Heretic (base) | 30B | no disponible | Sí | Apache 2.0 (según base) | Hugging Face, safetensors |
| SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw | 30B (drafter) | no disponible | no disponible | no disponible | Hugging Face, EXL3 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La variante Heretic está ablacionada para reducir rechazos ("uncensored"); en producción puede generar contenido que un modelo alineado rechazaría, por lo que requiere filtros y políticas de uso adecuadas.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- El modelo está optimizado para `xe-serve v0.18.0+` y ExLlamaV3; no hay garantía de funcionamiento en otros runtimes sin reconversión.
- La torre de visión se mantiene en BF16 para evitar que `xe-serve` desactive la visión; si se recuantiza, la visión puede quedar deshabilitada automáticamente.
- El contexto de 512K requiere KV en INT4; con KV BF16 el límite baja a 256K en una B70 de 32 GB.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada el 2026-12-20) sin validación comunitaria amplia.
- No hay información sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/peenerbox/Muse-Glimmer-1.5-30B-Heretic-exl3
- Modelo base: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Drafter DFlash-2: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Guía de conversión EXL3 de xe-serve: https://github.com/SergiioB/xe-serve/blob/main/docs/EXL3-CONVERSION-GUIDE.md
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
