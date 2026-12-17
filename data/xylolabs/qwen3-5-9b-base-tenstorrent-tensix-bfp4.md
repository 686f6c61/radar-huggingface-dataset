# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 es una cuantizacion de los pesos de Qwen/Qwen3.5-9B-Base preparada especificamente para aceleradores Tenstorrent Tensix (arquitectura Blackhole, chips p300c). El modelo base es un modelo causal de lenguaje de 9.000 millones de parametros con codificador de vision, desarrollado por el equipo Qwen (Alibaba), que combina Gated Delta Networks con un Mixture-of-Experts disperso y fusion temprana de tokens multimodales. Esta variante no es un modelo nuevo: es un empaquetado de pesos en formatos de punto flotante en bloque propietarios de Tenstorrent (`bfloat4_b` y `bfloat8_b`) para ejecutarse sobre `tt-metal`/`ttnn` mediante el runtime `tensix-runner`.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 9B con capacidades de vision y lenguaje sobre hardware Tenstorrent, con metricas de rendimiento y consumo energetico publicadas por el autor. El repositorio ofrece dos carpetas de cuantizacion: `bfp4-packed/` (9,377 GB empaquetados, KL media de 0,02453 frente a BF16) y `bfp8-packed/` (12,833 GB, KL media de 0,00064). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; Gated Delta Networks combinadas con Mixture-of-Experts disperso (segun el modelo base) |
| Parametros totales | 9B (segun model card del modelo base); parametros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point de Tensix), empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; resto de tensores en BF16/FP32 |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |
| Dimension oculta | 4096 (modelo base) |
| Vocabulario | 24.832 tokens (modelo base) |
| Tamano del repositorio | 16,7 GB |
| Pipeline declarado | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base es un modelo causal de lenguaje con codificador de vision que emplea una arquitectura hibrida: Gated Delta Networks (una forma de atencion lineal con estado recurrente) combinadas con capas de Mixture-of-Experts disperso. Segun la model card del modelo base, el entrenamiento incluye fusion temprana sobre tokens multimodales, lo que permite paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual, superando a los modelos Qwen3-VL en esos benchmarks. El entrenamiento se completa con pre-entrenamiento y post-entrenamiento, e incluye RL escalado sobre entornos con millones de agentes.

Esta variante de Xylolabs no entrena el modelo: aplica cuantizacion de punto flotante en bloque (block floating point) especifica de Tensix. En `bfp4-packed/`, las capas de atencion, MLP y DeltaNet (excepto los parametros `a`/`b`) se cuantizan a `bfloat4_b`, los parametros `a`/`b` de DeltaNet a `bfloat8_b`, y el resto de tensores permanecen en BF16/FP32. En `bfp8-packed/`, atencion, DeltaNet y MLP se cuantizan a `bfloat8_b`. La calidad de la cuantizacion se mide con divergencia KL sobre 8.188 posiciones de texto plano en ingles y coreano.

## Capacidades

- Generacion de texto y razonamiento en el modelo base (Qwen3.5-9B-Base).
- Comprension de imagen y texto combinados (pipeline `image-text-to-text`; el runtime `tensix-runner` soporta el flag `--image` en Blackhole a partir del commit `75a66da`).
- Capacidades de codigo, matematicas y agentes heredadas del modelo base segun su model card.
- Soporte multilingue amplio en el modelo base (201 idiomas y dialectos declarados).
- Ejecucion en hardware Tenstorrent Blackhole mediante `ttnn` y `tensix-runner`.
- Decodificacion greedy verificada: coincidencia 32/32 tokens con Transformers en todas las filas medidas, y PCC >= 0,999993 en las capas 0, 16 y 31.
- Soporte de MTP (multi-token prediction) desactivado en las mediciones publicadas; no se detalla si el runtime lo habilita.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent: el modelo se ejecuta con `tensix-runner` sobre chips Blackhole p300c, con throughput medido de hasta 131,32 tok/s en decodificacion sostenida con 4 chips en formato `bfp4-packed/`.
- Despliegue con restricciones energeticas: el consumo medido es de 70,6 W (1 chip, bfp4) a 234,9 W (4 chips, bfp4), con 1,108 J/token en el caso de 1 chip, lo que lo hace adecuado para entornos donde la eficiencia energetica es critica.
- Procesamiento de imagenes y texto: al soportar el pipeline `image-text-to-text` y el flag `--image` en `tensix-runner`, puede emplearse en tareas de descripcion de imagenes o preguntas visuales sobre hardware Tenstorrent.
- Evaluacion de cuantizacion en bloque: el repositorio publica metricas KL frente a BF16, por lo que sirve como referencia para estudiar el impacto de `bfloat4_b` frente a `bfloat8_b` en modelos de 9B.
- Investigacion y experimentacion con modelos base: al ser un modelo pre-entrenado (no instruct), es adecuado para fine-tuning, experimentos de in-context learning y desarrollo, segun la model card del modelo base.
- Integracion en pipelines de investigacion sobre arquitecturas hibridas: permite estudiar el comportamiento de Gated Delta Networks y MoE en hardware no-GPU.
- Prototipado de despliegues multi-chip: las mediciones con 1, 2 y 4 chips permiten dimensionar despliegues escalables en Blackhole.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.772,18 | 56,03 | 56,25 | 63,78 | 70,6 | 1,108 |
| `bfp4-packed/` | 2 | 4.510,68 | 87,98 | 86,00 | 94,57 | 134,4 | 1,421 |
| `bfp4-packed/` | 4 | 5.064,60 | 120,18 | 117,64 | 131,32 | 234,9 | 1,789 |
| `bfp8-packed/` | 1 | 1.602,25 | 40,95 | 42,34 | 45,62 | 74,0 | 1,622 |

Calidad de cuantizacion (KL media frente a BF16 sobre 8.188 posiciones de texto plano en ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion, MLP y DeltaNet (excepto `a`/`b`) en `bfloat4_b`; DeltaNet `a`/`b` en `bfloat8_b` | 9,377 | 0,02453 |
| `bfp8-packed/` | Atencion, DeltaNet y MLP en `bfloat8_b` | 12,833 | 0,00064 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole p300c (TT-QuietBox 2); no se indica soporte para Wormhole ni para GPU.
- VRAM: no aplica; el modelo se ejecuta sobre memoria de los chips Tensix, no sobre GPU. El tamano empaquetado es de 9,377 GB (`bfp4-packed/`) y 12,833 GB (`bfp8-packed/`).
- GPU recomendadas: no disponible; esta variante esta disenada para aceleradores Tenstorrent.
- Cabe en GPU consumer: no disponible para esta variante; para el modelo base en BF16 se requeriria hardware con capacidad para 9B parametros, pero no se proporcionan datos concretos.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior), `tt-metal`/`ttnn` 0.83.0, `tt-forge`; el modelo base es compatible con Hugging Face Transformers, vLLM y SGLang, pero esta variante cuantizada requiere el runtime de Tensix.
- Latencia y throughput: ver tabla de benchmarks (decodificacion sostenida de 45,62 a 131,32 tok/s segun configuracion).
- Desempaquetado a BF16: posible con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4 | 9B (base) | no disponible | Apache 2.0 | Tenstorrent Blackhole (Tensix) | Hugging Face (103 descargas) |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | Apache 2.0 | GPU (Transformers, vLLM, SGLang) | Hugging Face |
| Otras cuantizaciones de Qwen3.5-9B-Base (GGUF, AWQ, GPTQ) | 9B | no disponible | Apache 2.0 | GPU consumer y servidor | no disponible en la informacion proporcionada |

La comparativa con alternativas cuantizadas para GPU no esta disponible en la informacion proporcionada. La diferencia principal de esta variante es su formato de cuantizacion especifico de Tensix (`bfloat4_b`/`bfloat8_b`) y su runtime asociado, que no son compatibles con ecosistemas GPU como llama.cpp o vLLM.

## Limitaciones y advertencias

- El modelo base es pre-entrenado, no instruct: la model card del modelo base indica que los usos previstos son fine-tuning, in-context learning e investigacion, no interaccion directa.
- La cuantizacion `bfloat4_b` introduce una divergencia KL media de 0,02453 frente a BF16, notablemente superior a la de `bfloat8_b` (0,00064); puede degradar tareas sensibles a precision.
- La evaluacion de calidad KL se limita a 8.188 posiciones de texto plano en ingles y coreano; no hay datos para otros idiomas ni para entradas multimodales.
- El soporte de imagen requiere `tensix-runner` en commit `75a66da` o posterior; versiones anteriores no ejecutan `--image`.
- Las mediciones de rendimiento se realizaron con MTP desactivado y batch 1; el rendimiento con lotes mayores o MTP activado no esta disponible.
- El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La longitud de contexto no esta disponible en la informacion proporcionada; no debe asumirse ningun valor concreto.
- Riesgo de alucinacion y sesgos: no se proporcionan datos especificos para esta variante; deben considerarse los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y las notas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- README del modelo base (version referenciada): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
