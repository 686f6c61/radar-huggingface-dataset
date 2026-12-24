# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix

## Resumen
Qwen3.5-9B-Base-Tenstorrent-Tensix es un empaquetado de pesos cuantizados del modelo base Qwen3.5-9B-Base, publicado por Xylolabs, dirigido a hardware de aceleración de Tenstorrent (arquitectura Tensix: Blackhole, Wormhole). El modelo original es un causal language model multimodal (texto + imagen) de Qwen, con 9.000 millones de parámetros nominales y arquitectura híbrida que combina Gated Delta Networks con un Mixture-of-Experts disperso, según la model card upstream.

El problema que resuelve este repositorio concreto es la ejecución eficiente del modelo sobre tarjetas Tenstorrent usando formatos de punto flotante en bloques (block floating point, BFP) nativos de Tensix, específicamente `bfloat4_b` y `bfloat8_b`. Los pesos vienen empaquetados en dos variantes: `bfp4-packed/` (9,377 GB empaquetados, KL media de 0,02453 sobre 8.188 posiciones de texto en inglés y coreano) y `bfp8-packed/` (12,833 GB empaquetados, KL media de 0,00064).

Es relevante ahora porque las mediciones en Blackhole p300c (`180 W` TDP, batch 1, decodificación de texto trazada, MTP desactivado, `ttnn 0.83.0`) muestran hasta 5.064,60 tok/s de prefill y 131,32 tok/s en régimen estable con 4 chips en `bfp4-packed`, lo que demuestra un denso despliegue de alto rendimiento en un payload mucho menor que los formatos BF16 habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrida de Gated Delta Networks (DeltaNet) y Mixture-of-Experts disperso, según la model card upstream |
| Parametros totales | 9B (modelo base Qwen/Qwen3.5-9B-Base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point de Tensix); mezcla BF16/FP32 para el resto. `bfp4-packed`: Attention, MLP y DeltaNet en `bfloat4_b` (excepto `a`/`b`) y DeltaNet `a`/`b` en `bfloat8_b`; `bfp8-packed`: Attention, DeltaNet y MLP en `bfloat8_b` |
| Idiomas soportados | no disponibles en el repo (la model card upstream declara 201 idiomas y dialectos; el test de KL cubre inglés y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados específicamente para Tensix (tt-metal/ttnn), con unpack a BF16 mediante `tensix_bfp.packed unpack` |

Datos adicionales del repo: pipeline `image-text-to-text`, tamaño total del repositorio 16,7 GB, 27 descargas y 0 likes, creado el 2026-11-12 y actualizado el 2026-12-22. Los pesos empaquetados son `bfp4-packed` (9,377 GB) y `bfp8-packed` (12,833 GB).

## Arquitectura y entrenamiento
El modelo base Qwen3.5-9B-Base emplea una arquitectura híbrida de Gated Delta Networks más Mixture-of-Experts disperso, con un vision encoder incluido en un esquema de "unified vision-language foundation" con entrenamiento early fusion sobre tokens multimodales. La model card upstream afirma que este enfoque logra paridad intergeneracional con Qwen3 y supera a los modelos Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual. El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con escalado de reinforcement learning sobre entornos multi-agente (millones de agentes) y una infraestructura de entrenamiento multimodal con una eficiencia cercana al 100 % respecto al entrenamiento solo de texto.

Este repositorio no contiene un entrenamiento nuevo, sino una transformación de pesos cuantizada por Xylolabs con formatos BFP nativos de Tensix. Según la model card, las capas 0, 16 y 31 alcanzan un PCC mayor o igual que 0,999993 y la decodificación greedy coincide con Transformers en 32 de 32 tokens en todas las filas. La métrica de fidelidad se mide como KL media sobre 8.188 posiciones de texto plano en inglés y coreano: 0,02453 para `bfp4-packed` y 0,00064 para `bfp8-packed`. La cuantización emplea una técnica de tipo GPTQ (según el nombre del repositorio `tensix-bfp-gptq`). No se mencionan detalles adicionales de la composición del dataset de pre-entrenamiento original en la información disponible.

## Capacidades
- Generación de texto autoregresiva con decodificación greedy verificada contra Transformers.
- Procesamiento multimodal de imagen y texto: pipeline `image-text-to-text`, ejecutable con `tensix-runner --image` desde el `v0.2.0`.
- Razonamiento, código, matemáticas y agentes: la model card upstream declara mejoras en estos ámbitos frente a Qwen3 y Qwen3-VL.
- Comprensión visual: el vision encoder permite tareas de entendimiento de imágenes.
- Multilingüismo amplio: 201 idiomas y dialectos declarados en el modelo upstream.
- Soporte de LoRA/PEFT: la model card upstream indica que los tokens de control del chat template fueron entrenados para permitir LoRA-PEFT eficiente sin reentrenar embeddings, dado el vocabulario amplio de Qwen3.5.
- Modo "thinking": no disponible en el repo; la model card upstream no lo detalla en la parte citada.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Ejecución multi-chip: escalado a 1, 2 y 4 chips en Blackhole con `FABRIC_1D_RING` en las pruebas reportadas.
- Capacidad de unpack: los pesos empaquetados pueden desempaquetarse a BF16 con `tensix_bfp.packed unpack`.

## Casos de uso
- Inferencia de alto rendimiento en Tenstorrent Blackhole (TT-QuietBox 2): el repositorio está optimizado para la ruta nativa `ttnn 0.83.0`. Con 4 chips en `bfp4-packed` se obtienen 5.064,60 tok/s en pp512 y 131,32 tok/s en régimen estable, lo que lo hace apto para servicios de generación en este hardware.
- Despliegue de modelos en memoria restringida: `bfp4-packed` reduce el peso empaquetado a 9,377 GB y `bfp8-packed` a 12,833 GB, frente a formatos BF16, lo que permite servir el modelo en configuraciones con menos memoria por chip.
- Servicio multimodality de imagen y texto: el pipeline `image-text-to-text` y el soporte `--image` en `tensix-runner` `v0.2.0` permiten usar el modelo como punto de partida para tareas de visión y lenguaje en sistemas Tenstorrent.
- Fine-tuning y experimentación de investigación: el modelo base es explícitamente pre-trained-only y está pensado para fine-tuning, in-context learning y desarrollo; los pesos BFP pueden desempaquetarse a BF16 para integrarse en flujos con Hugging Face Transformers, vLLM o SGLang.
- Evaluación de fidelidad de cuantización: los pares `bfp4-packed`/`bfp8-packed` permiten comparar fidelidad frente a coste de memoria con KL media 0,02453 y 0,00064 sobre 8.188 posiciones de inglés y coreano, útil para calibración de despliegues.
- Procesamiento multilingüe en regiones con requisitos de idioma locales: el modelo base declara 201 idiomas y dialectos, útil para aplicaciones de atención al cliente, localización y análisis de contenido en múltiples lenguas.
- Pipelines de agentes y razonamiento: la model card upstream menciona que el modelo alcanza rendimiento que supera a Qwen3-VL en agentes y razonamiento; servir junto con `tensix-runner` como backend de agentes de código o automatización.
- Investigación de hardware y compiladores: el repositorio se acompaña con `tensix-runner` y las guías de Model Zoo, útil para validar compiladores `tt-forge`/`tt-metal` y experimentar con cuantización BFP.

## Benchmarks y rendimiento
La model card no incluye resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K), pero sí informa de métricas de fidelidad de cuantización y de rendimiento en hardware Tenstorrent Blackhole p300c (`180 W` TDP, relojes stock, batch 1, decodificación de texto trazada, MTP off, `ttnn 0.83.0`; nivel de ejecución: 1 chip el 2026-12-15, BFP4 en 2 y 4 chips el 2026-12-16, BFP8 en 2 y 4 chips con `FABRIC_1D_RING` del 2026-12-17 al 2026-12-18).

Métricas de fidelidad:

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 9.377 | 0.02453 |
| `bfp8-packed/` | 12.833 | 0.00064 |

La KL se mide sobre 8.188 posiciones de texto plano en inglés y coreano. Las capas 0, 16 y 31 alcanzan PCC mayor o igual que 0,999993 y la decodificación greedy coincide con Transformers en 32 de 32 tokens en todas las filas.

Rendimiento en Blackhole (tokens/s, potencia en W, energía en J/tok):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2,772.18 | 56.03 | 56.25 | 63.78 | 70.6 | 1.108 |
| `bfp4-packed/` | 2 | 4,510.68 | 87.98 | 86.00 | 94.57 | 134.4 | 1.421 |
| `bfp4-packed/` | 4 | 5,064.60 | 120.18 | 117.64 | 131.32 | 234.9 | 1.789 |
| `bfp8-packed/` | 1 | 1,602.25 | 40.95 | 42.34 | 45.62 | 74.0 | 1.622 |
| `bfp8-packed/` | 2 | 3,036.41 | 66.31 | 61.09 | 72.48 | 142.7 | 1.969 |
| `bfp8-packed/` | 4 | 4,458.74 | 95.14 | 99.72 | 107.84 | 250.8 | 2.326 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Aceleradores soportados: Tenstorrent Blackhole (chip `p300c`, TT-QuietBox 2). El repo está etiquetado para Tenstorrent/Tensix, `tt-metal`, `ttnn` y `tt-forge`; no hay información sobre soporte en Wormhole o GPU convencionales.
- Memoria: los pesos empaquetados ocupan 9,377 GB (`bfp4-packed/`) y 12,833 GB (`bfp8-packed/`); el repositorio completo ocupa 16,7 GB. No se indica la VRAM/HBM exacta del dispositivo por chip, aunque la TDP de referencia es `180 W` para Blackhole p300c.
- Escalado: configuraciones probadas con 1, 2 y 4 chips. En 4 chips el consumo medido es 234,9 W (`bfp4-packed`) y 250,8 W (`bfp8-packed`).
- Latencia y throughput medidos: 56,03 tok/s de `tg128 d0` con 1 chip en `bfp4-packed` sube a 120,18 tok/s con 4 chips; el régimen estable pasa de 63,78 a 131,32 tok/s. La energía por token va de 1,108 a 2,326 J/tok según variante y número de chips.
- Opciones de despliegue: `tensix-runner` (`v0.2.0` o posterior) para ejecución directa; `ttnn` en versión 0.83.0; unpack a BF16 con `tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para llevar los pesos a flujos compatibles con Hugging Face Transformers, vLLM o SGLang. No se detalla compatibilidad con llama.cpp, Ollama o TGI.
- Uso en GPU de consumo: no disponible. El repositorio está orientado a aceleradores Tenstorrent; los pesos en formato BFP empaquetado no son directamente cargables en CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Base-Tenstorrent-Tensix (este repo) | 9B | no disponible | Hasta 5.064,60 pp512 y 131,32 tok/s steady (4 chips, `bfp4-packed`) | apache-2.0 | Hugging Face, orientado a Tensix |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | No detallado en la información disponible | apache-2.0 | Hugging Face, formato Transformers |
| Qwen3-VL (familia) | no disponible | no disponible | La model card upstream afirma que Qwen3.5 supera a Qwen3-VL en razonamiento, código, agentes y visión | no disponible en la información dada | no disponible |
| Qwen3 (familia) | no disponible | no disponible | La model card upstream afirma paridad intergeneracional con Qwen3 | no disponible en la información dada | no disponible |

## Limitaciones y advertencias
- Repositorio específico de hardware: los pesos están empaquetados en formatos BFP de Tensix y requieren `tensix-runner` (`v0.2.0` o posterior) y `ttnn 0.83.0`; no son cargables directamente por herramientas CUDA estándar salvo tras el unpack a BF16.
- Modelo pre-trained-only: la model card upstream advierte de que el modelo base está pensado para fine-tuning, in-context learning y desarrollo, no para interacción directa. Se necesita post-entrenamiento o un chat template adecuado para uso conversacional.
- Cuantización agresiva en `bfp4-packed`: la KL media de 0,02453 sobre texto en inglés y coreano es más de treinta veces superior a la de `bfp8-packed` (0,00064). Para tareas sensibles a fidelidad conviene usar `bfp8-packed/` o validar por tarea.
- Idiomas: la evaluación de fidelidad de cuantización cubre solo inglés y coreano; el rendimiento en otros idiomas de los 201 declarados no está verificado en este repo.
- Contexto: la longitud de contexto no está documentada en la información proporcionada, por lo que no debe asumirse un valor concreto.
- Riesgo de alucinación: inherente a todo modelo base sin post-entrenamiento conversacional; el modo base favorece la continuación de texto y puede no seguir instrucciones.
- Sesgos: no se ha publicado un análisis de sesgos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar `NOTICE` y la licencia del modelo base por obligaciones de atribución; el proyecto es comunitario y no está afiliado ni respaldado por Tenstorrent Inc.
- Marcas registradas: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; el repo indica que es un proyecto independiente de la comunidad.
- Evaluación de rendimiento con condiciones específicas: los números de throughput se midieron con batch 1, MTP off, decodificación trazada y relojes stock; en otros entornos los resultados variarán.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-tenstorrent-tensix/
- Runner de Tensix: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- Archivo BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
