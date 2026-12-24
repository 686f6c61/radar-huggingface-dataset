# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 es una cuantizacion comunitaria de Qwen/Qwen3.5-4B-Base, el modelo base multimodal (image-text-to-text) de la familia Qwen3.5 desarrollada por Alibaba. El trabajo, publicado por Xylolabs, convierte los pesos originales a los formatos de bloque flotante nativos de la arquitectura Tensix de Tenstorrent (`bfloat4_b` y `bfloat8_b`) para ejecutar el modelo sobre aceleradores Blackhole mediante el stack `tt-metal`/`ttnn` y el runner propio `tensix-runner`.

El modelo base Qwen3.5-4B-Base emplea una arquitectura hibrida que combina Gated Delta Networks con Mixture-of-Experts disperso, con fusion temprana de tokens multimodales y soporte declarado de 201 idiomas y dialectos. Al ser un modelo "base" (pre-entrenado, sin post-entrenamiento de instrucciones), su uso previsto es el ajuste fino, el aprendizaje en contexto y la investigacion, no la interaccion directa.

La relevancia de esta ficha radica en que ofrece la primera cuantizacion publica conocida de Qwen3.5-4B-Base especificamente empaquetada para hardware Tenstorrent, con metricas de fidelidad (KL frente a BF16) y de rendimiento (pp512, tg128) medidas sobre TT-QuietBox 2 con hasta 4 chips. Es un ejemplo de portabilidad de modelos abiertos a aceleradores no-NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated Delta Networks + Mixture-of-Experts disperso; multimodal con fusion temprana (image-text-to-text) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento de parametros no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point, tiles Tensix); pesos restantes en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card del modelo base); la ficha de esta cuantizacion no especifica un subconjunto |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tiles empaquetados `bfp4-packed/` y `bfp8-packed/`); tamano del repo 9.3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base combina Gated Delta Networks (una variante de atencion lineal/estado recurrente) con una capa de Mixture-of-Experts disperso, lo que reduce el coste de inferencia a largo contexto. Ademas, integra fusion temprana de tokens multimodales, de modo que el modelo es nativamente image-text-to-text y, segun la model card upstream, iguala o supera a los Qwen3-VL en tareas de razonamiento, codigo, agentes y comprension visual. El entrenamiento de Qwen3.5 incluye RL a escala de entornos multi-agente y cobertura linguistica de 201 idiomas. No se han publicado en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion de Xylolabs aplica GPTQ especifico para tiles Tensix: en `bfp4-packed/` se cuantizan a `bfloat4_b` las proyecciones de atencion, MLP y DeltaNet (salvo las matrices `a`/`b` de DeltaNet, que quedan en `bfloat8_b`), mientras que el resto de tensores permanecen en BF16/FP32. En `bfp8-packed/` todas las capas principales se cuantizan a `bfloat8_b`. La fidelidad se mide frente al BF16 original con KL divergence sobre 8.188 posiciones de texto plano en ingles y coreano: 0.03398 para `bfp4-packed/` y 0.00072 para `bfp8-packed/`.

## Capacidades

- Generacion de texto y modelos base pre-entrenados para fine-tuning, in-context learning e investigacion.
- Comprension visual (image-text-to-text) por fusion temprana de tokens multimodales.
- Razonamiento, codigo, agentes y tareas visuales segun la evaluacion publicada de Qwen3.5 frente a Qwen3 y Qwen3-VL.
- Cobertura multilingue de 201 idiomas y dialectos declarada por el modelo base.
- Tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir PEFT/LoRA eficiente con la plantilla de chat oficial, sin necesidad de reentrenar embeddings.
- Ejecucion en hardware Tenstorrent Blackhole (TT-QuietBox 2) con 1, 2 o 4 chips mediante `tensix-runner` v0.2.0 o superior.
- No se ha documentado en la informacion disponible el soporte de tool calling, thinking mode ni capacidades de audio para esta cuantizacion.

## Casos de uso

- Fine-tuning de dominio en hardware Tenstorrent: al ser un modelo base con tokens de control ya entrenados, se puede aplicar LoRA/PEFT sobre las tareas propias sin tocar embeddings, y ejecutar la inferencia resultante en Blackhole con `bfp4-packed/` para maximizar throughput (hasta 177.85 tg128 con 4 chips).
- Investigacion de arquitecturas hibridas DeltaNet+MoE: Qwen3.5-4B-Base es un caso de estudio accesible para medir el efecto de la atencion lineal y el MoE disperso frente a transformers clasicos, con un modelo de 4B en una sola GPU o un chip Tensix.
- Prototipado multimodal image-text-to-text: la fusion temprana permite experimentar con pipelines que combinan imagen y texto (descriptores, VQA, generacion aumentada) antes de pasar a variantes contrastadas.
- Inferencia de bajo consumo en edge Tenstorrent: `bfp4-packed/` funciona en 1 chip Blackhole p300c con 72.5 W y 0.764 J/token a 70.47 tok/s (tg128), lo que lo hace adecuado para entornos con restricciones de energia.
- Evaluacion comparativa de cuantizacion: la diferencia de KL (0.03398 vs 0.00072) y de tg128 entre `bfp4-packed/` y `bfp8-packed/` permite a equipos de infraestructura decidir entre fidelidad y velocidad con datos medidos.
- Demo y pruebas de agentes en entornos de investigacion: aunque es un modelo base, puede servir como backbone congelado para medir la viabilidad de marcos de agentes en aceleradores no-NVIDIA antes de portar checkpoints de chat.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, clocks de serie, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Folder | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1,666.29 | 70.47 | 87.13 | 95.10 | 72.5 | 0.764 |
| `bfp4-packed/` | 2 | 3,908.79 | 116.80 | 115.53 | 127.38 | 117.2 | 0.920 |
| `bfp4-packed/` | 4 | 5,439.18 | 159.89 | 155.81 | 177.85 | 212.4 | 1.194 |
| `bfp8-packed/` | 1 | 3,022.34 | 69.03 | 67.80 | 69.34 | 73.2 | 1.056 |
| `bfp8-packed/` | 2 | 4,787.49 | 100.29 | 98.40 | 109.26 | 128.1 | 1.173 |
| `bfp8-packed/` | 4 | 4,614.22 | 139.96 | 135.85 | 153.21 | 227.9 | 1.488 |

Fidelidad de la cuantizacion (KL frente a BF16, 8,188 posiciones de texto en ingles y coreano):

| Folder | Tamano empaquetado (GB) | Mean KL a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 5.476 | 0.03398 |
| `bfp8-packed/` | 7.258 | 0.00072 |

Convergencia de decodificacion greedy frente a Transformers: 32/32 en TP2 y TP4 y en 1 chip `bfp4-packed`; 31+1/32 en 1 chip `bfp8-packed` (PCC minimo por capa >= 0.999962). No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), en configuraciones de 1, 2 o 4 chips. Un chip consumio 72.5 W con `bfp4-packed` y 73.2 W con `bfp8-packed` en las pruebas publicadas.
- Tamano de pesos empaquetados: 5.476 GB (`bfp4-packed/`) y 7.258 GB (`bfp8-packed/`); el repositorio completo ocupa 9.3 GB.
- Memoria por chip: no disponible en la informacion proporcionada; las pruebas con 1 chip y `bfp4-packed/` se completaron con exito.
- Despliegue: `tensix-runner` v0.2.0 o superior sobre `tt-metal`/`ttnn` 0.83.0; el repo `tensix-bfp-gptq` permite desempaquetar los tiles a BF16 con `python -m tensix_bfp.packed unpack` para uso fuera de Tenstorrent.
- Throughput observado: hasta 177.85 tok/s en steady state con 4 chips y `bfp4-packed/`; 69.03-70.47 tok/s (tg128) en 1 chip segun formato.
- No hay informacion publicada sobre requisitos de VRAM en GPU NVIDIA ni sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI para esta cuantizacion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `bfp4-packed/` (esta ficha) | 4B | no disponible | Apache 2.0 | Hugging Face, 27 descargas | 5.476 GB, KL 0.03398, 70.47 tok/s en 1 chip |
| `bfp8-packed/` (esta ficha) | 4B | no disponible | Apache 2.0 | Hugging Face | 7.258 GB, KL 0.00072, 69.03 tok/s en 1 chip |
| Qwen/Qwen3.5-4B-Base (original) | 4B | no disponible | Apache 2.0 | Hugging Face, transformers/vLLM/SGLang | BF16 de referencia; no optimizado para Tensix |
| Alternativas de 4B en BFP8 Tensix | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion disponible |

## Limitaciones y advertencias

- Es un modelo base pre-entrenado: no esta alineado para seguir instrucciones ni para chat; el uso directo como asistente producira respuestas poco utiles.
- La cuantizacion `bfp4-packed/` introduce una divergencia apreciable (KL 0.03398) frente a BF16; en aplicaciones sensibles a errores acumulados conviene preferir `bfp8-packed/` (KL 0.00072) o validar con evaluaciones propias.
- En 1 chip con `bfp8-packed/` la coincidencia greedy con Transformers fue de 31+1/32, es decir, un token discrepante; hay que tenerlo en cuenta en pruebas deterministas.
- La licencia Apache 2.0 se hereda del modelo base, pero no se detallan en la informacion disponible las obligaciones de atribucion especificas para la cuantizacion; el autor indica cambios en `NOTICE`.
- El proyecto es comunitario e independiente: no esta afiliado ni respaldado por Tenstorrent Inc., y las marcas Tensix/Blackhole/Wormhole pertenecen a dicho fabricante.
- El soporte de idiomas declarado por el modelo base (201 idiomas) no se ha verificado especificamente sobre esta cuantizacion; las metricas de KL solo cubren ingles y coreano.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion ni comportamiento en produccion de esta cuantizacion concreta.
- Dependencia fuerte del ecosistema `tt-metal`/`ttnn` y de versiones concretas (`ttnn 0.83.0`, `tensix-runner` >= 0.2.0); cambios de version pueden requerir reempaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Guia de ejecucion (model zoo): https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
