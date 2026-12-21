# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix es un paquete de pesos cuantizados de Qwen/Qwen3.5-9B-Base publicado por Xylolabs, preparado específicamente para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el runtime tensix-runner. No es un modelo nuevo: es una conversión del modelo base de 9.000 millones de parámetros de Qwen a formatos de bloque en coma flotante (block floating point) propietarios de Tensix, `bfloat4_b` y `bfloat8_b`, empaquetados para su carga directa en hardware Tenstorrent.

El interés de esta ficha es doble. Por un lado, documenta una alternativa de despliegue para quien tenga hardware Tenstorrent y quiera ejecutar un modelo de 9B con cuantización agresiva (4 bits en atención, MLP y DeltaNet) manteniendo una fidelidad medida de KL 0,02453 frente al modelo original. Por otro, sirve como referencia del estado del ecosistema Qwen3.5: arquitectura híbrida con Gated Delta Networks, soporte multimodal de fusión temprana y entrenamiento con RL a gran escala.

El repositorio ocupa 16,7 GB e incluye dos carpetas empaquetadas (`bfp4-packed` de 9,377 GB y `bfp8-packed` de 12,833 GB). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder; híbrido Gated Delta Networks + Mixture-of-Experts disperso |
| Parametros totales | 9B (según el modelo base Qwen3.5-9B-Base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (4 bits block floating point), `bfloat8_b` (8 bits block floating point), BF16, FP32 |
| Idiomas soportados | 201 idiomas y dialectos según el modelo base; el cálculo de KL se hizo sobre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; unpack a BF16 con `tensix_bfp.packed unpack` |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 16,7 GB |
| Modelo base | Qwen/Qwen3.5-9B-Base |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura híbrida que combina Gated Delta Networks con un Mixture-of-Experts disperso, según la model card de Qwen. El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales (visión y texto) y escalado de reinforcement learning sobre entornos de millones de agentes. La model card de Qwen cita una eficiencia de entrenamiento multimodal cercana al 100 % respecto al entrenamiento solo de texto.

Sobre esa base, Xylolabs aplica GPTQ con cuantización en bloque en coma flotante nativa de Tensix. En `bfp4-packed/`, atención, MLP y DeltaNet (excepto las matrices `a` y `b`) usan `bfloat4_b`, mientras que `a` y `b` de DeltaNet usan `bfloat8_b`, y el resto queda en BF16/FP32. En `bfp8-packed/`, atención, DeltaNet y MLP usan `bfloat8_b`. La fidelidad se midió con KL divergence sobre 8.188 posiciones de texto plano en inglés y coreano: 0,02453 para el paquete de 4 bits y 0,00064 para el de 8 bits. Las capas 0, 16 y 31 alcanzan PCC ≥ 0,999993 y la decodificación greedy coincide con Transformers en 32 de 32 tokens en todas las configuraciones probadas.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.5-9B-Base.
- Comprensión de imagen y texto (pipeline `image-text-to-text`); el runner soporta `--image` en Blackhole.
- Capacidades multimodales de fusión temprana heredadas del modelo base, con paridad declarada frente a Qwen3-VL en razonamiento, código, agentes y comprensión visual.
- Cobertura lingüística de 201 idiomas y dialectos según el modelo base.
- Decodificación greedy verificada contra Transformers (32/32 tokens) en Blackhole.
- No es un modelo de chat: es el checkpoint base, pensado para fine-tuning, experimentos de in-context learning e investigación, no para interacción directa.
- Soporte de LoRA/PEFT eficiente mediante tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados en el modelo base.
- Tool calling, agentes y modo de razonamiento: no disponible en la información proporcionada para este paquete.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole: ejecutar un modelo de 9B con pesos `bfloat4_b` en 1, 2 o 4 chips usando `tensix-runner`, con throughput de 56 a 131 tokens/s según configuración. Adecuado para equipos que ya tienen TT-QuietBox 2 y quieren evaluar modelos abiertos sin GPU.
- Evaluación de cuantización en bloque: comparar `bfp4-packed` (KL 0,02453) frente a `bfp8-packed` (KL 0,00064) para decidir el compromiso entre tamaño (9,377 GB frente a 12,833 GB) y fidelidad en una tarea concreta.
- Investigación de arquitecturas híbridas: estudiar el comportamiento de Gated Delta Networks y MoE disperso en un checkpoint de 9B con pesos accesibles, usando el unpack a BF16 para inspección con herramientas estándar.
- Fine-tuning posterior: partir del paquete `bfp8-packed` descomprimido a BF16 y aplicar LoRA con la plantilla de chat oficial, aprovechando los tokens de control ya entrenados.
- Procesamiento de imagen y texto en el borde: usar la ruta `--image` en Blackhole para tareas de descripción o extracción de información sobre documentos, con un consumo medido de 1,108 a 2,326 J/token según paquete y número de chips.
- Benchmarking de eficiencia energética: el repositorio publica medidas de vatios y julios por token (70,6 W y 1,108 J/tok en 1 chip con `bfp4-packed`), útiles para comparar coste energético frente a GPU.
- Validación de pipelines de despliegue: verificar la coincidencia greedy con Transformers (32/32 tokens) como test de regresión antes de adoptar el runtime en producción.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.772,18 | 56,03 | 56,25 | 63,78 | 70,6 | 1,108 |
| `bfp4-packed/` | 2 | 4.510,68 | 87,98 | 86,00 | 94,57 | 134,4 | 1,421 |
| `bfp4-packed/` | 4 | 5.064,60 | 120,18 | 117,64 | 131,32 | 234,9 | 1,789 |
| `bfp8-packed/` | 1 | 1.602,25 | 40,95 | 42,34 | 45,62 | 74,0 | 1,622 |
| `bfp8-packed/` | 2 | 3.036,41 | 66,31 | 61,09 | 72,48 | 142,7 | 1,969 |
| `bfp8-packed/` | 4 | 4.458,74 | 95,14 | 99,72 | 107,84 | 250,8 | 2,326 |

Fidelidad de cuantización (KL divergence sobre 8.188 posiciones de inglés y coreano):

| Carpeta | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| `bfp4-packed/` | 9,377 | 0,02453 |
| `bfp8-packed/` | 12,833 | 0,00064 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole (`p300c`, 180 W TDP). La model card menciona Tensix en general (Blackhole y Wormhole en las marcas registradas), pero las mediciones publicadas son solo de Blackhole en TT-QuietBox 2.
- Configuraciones probadas: 1, 2 y 4 chips. Con 4 chips y `bfp4-packed` se alcanzan 131,32 tokens/s en régimen estable.
- No hay datos de VRAM ni de ejecución en GPU NVIDIA o AMD en la información proporcionada; el paquete está pensado para el runtime `tensix-runner`, no para vLLM, llama.cpp ni Ollama.
- Software necesario: `tensix-runner` (≥ `ce67aea`), `ttnn 0.83.0` y, para descomprimir a BF16, `tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Descarga: `hf download Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Consumo energético medido: de 70,6 W (1 chip, bfp4) a 250,8 W (4 chips, bfp8).
- Latencia y throughput: ver tabla de benchmarks; pp512 entre 1.602,25 y 5.064,60 tokens/s según configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix | 9B | no disponible | `bfloat4_b`, `bfloat8_b` | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | BF16 (original) | Apache 2.0 | GPU / CPU estándar |
| Otros paquetes cuantizados de Qwen3.5-9B-Base | 9B | no disponible | no disponible | Apache 2.0 | no disponible |

La comparación relevante es contra el modelo base sin cuantizar: este paquete reduce el tamaño a 9,377 GB (bfp4) o 12,833 GB (bfp8) a costa de una KL de 0,02453 o 0,00064, respectivamente, y restringe el despliegue a hardware Tenstorrent. No se dispone de datos de otros paquetes cuantizados del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- El paquete está atado al runtime `tensix-runner` y a `ttnn`; no es directamente cargable en vLLM, SGLang, llama.cpp u Ollama sin descomprimir a BF16.
- Las mediciones de rendimiento son solo para Blackhole `p300c` con batch 1 y MTP desactivado; no hay datos de Wormhole ni de otros modelos de chip.
- El modelo base es un checkpoint pre-entrenado, no un modelo de chat: no debe usarse para interacción directa sin ajuste.
- La KL se calculó sobre 8.188 posiciones de inglés y coreano; el comportamiento en los otros 199 idiomas declarados no está verificado en este paquete.
- La cuantización `bfloat4_b` introduce una divergencia medible (KL 0,02453) que puede afectar a tareas sensibles a la precisión, como matemáticas o código.
- El repositorio es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` por los cambios introducidos respecto al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
