# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4` es una cuantización de pesos del modelo `openai/gpt-oss-20b` empaquetada específicamente para aceleradores Tenstorrent Tensix (arquitectura Blackhole, con soporte de `tt-metal`, `ttnn` y `tt-forge`). El autor, Xylolabs, publica dos variantes empaquetadas en block floating point: `bfp4-packed/` (expertos enrutados en `bfloat4_b`, atención y LM head en `bfloat8_b`, resto en BF16, 13,246 GB) y `bfp8-packed/` (atención, expertos y LM head en `bfloat8_b`, resto en BF16, 22,802 GB).

El modelo base `gpt-oss-20b` es un transformer MoE de OpenAI con 21 000 millones de parámetros totales y 3 600 millones activos, entrenado en el formato de respuesta harmony y con cuantización MXFP4 aplicada en post-entrenamiento. Esta variante no cambia la arquitectura ni el entrenamiento: solo reempaqueta los pesos para el formato nativo de Tensix, de modo que el modelo pueda ejecutarse en hardware Tenstorrent en lugar de GPU NVIDIA o AMD.

Su relevancia es doble: por un lado, demuestra que un modelo MoE de 21B puede ejecutarse en una sola tarjeta Blackhole `p300c` (180 W TDP) con 123,60 tokens/s en decodificación greedy y 721,02 tokens/s en prefill (512 tokens), con una degradación de calidad medida de KL 0,0636 en la variante bfp4; por otro, amplía el ecosistema de hardware alternativo para inferencia local de modelos abiertos bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) del modelo base `openai/gpt-oss-20b`; empaquetado Tensix block floating point (`bfloat4_b` / `bfloat8_b`) |
| Parametros totales | 21B (modelo base) |
| Parametros activos | 3,6B (modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (BFP4), `bfloat8_b` (BFP8) y BF16; el modelo base usa MXFP4 en los pesos MoE |
| Idiomas soportados | no disponible (los benchmarks de KL cubren 8 188 posiciones de texto plano en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; se pueden desempaquetar a BF16 con `tensix_bfp.packed unpack` |

Datos adicionales del repositorio: tamano del repo 34,2 GB, 125 descargas, 0 likes, creado el 2026-11-11 y actualizado el 2026-12-17. Etiquetas relevantes: `tenstorrent`, `tensix`, `tt-metal`, `ttnn`, `tt-forge`, `block-floating-point`, `quantized`, `arxiv:2508.10925`, `base_model:openai/gpt-oss-20b`.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del `gpt-oss-20b` de OpenAI: un transformer con mezcla de expertos (MoE) de 21B parametros totales y 3,6B activos por token. El modelo base fue entrenado con el formato de respuesta harmony (`openai/harmony`), que es obligatorio para que la generacion funcione correctamente, y con cuantizacion MXFP4 aplicada en post-entrenamiento a los pesos MoE. El modelo base soporta razonamiento configurable (esfuerzo bajo, medio y alto), cadena de pensamiento completa accesible y ajuste fino de parametros.

Esta publicacion concreta no entrena nada nuevo: es un proceso de cuantizacion post-entrenamiento y reempaquetado para el formato block floating point de Tensix. Los expertos enrutados se almacenan en `bfloat4_b` (4 bits por bloque) en la variante `bfp4-packed/`, mientras que atencion y LM head se mantienen en `bfloat8_b` y el resto en BF16; la variante `bfp8-packed/` sube atencion, expertos y LM head a `bfloat8_b`. La calidad se mide con divergencia KL sobre 8 188 posiciones de texto plano en ingles y coreano: 0,0636 para bfp4 y 0,0488 para bfp8. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva con razonamiento (esfuerzo configurable bajo, medio y alto).
- Cadena de pensamiento completa accesible para depuracion (no pensada para mostrarse al usuario final).
- Capacidades agenticas nativas: function calling, navegacion web y ejecucion de codigo Python.
- Salidas estructuradas (Structured Outputs).
- Ajuste fino de parametros (fine-tuning) sobre el modelo base.
- Capacidades multilingues: no disponibles de forma explicita en la informacion; los benchmarks de calidad cubren ingles y coreano.
- No se menciona soporte de vision, audio ni modo thinking con etiquetas especificas mas alla del razonamiento configurable del modelo base.

## Casos de uso

- **Inferencia local en hardware Tenstorrent**: el modelo esta empaquetado para ejecutarse en Blackhole `p300c` mediante `tensix-runner` y `ttnn`. Es adecuado cuando se quiere evaluar o desplegar un MoE de 21B sin GPU NVIDIA o AMD, con un consumo de 78,7 W en bfp4 a un chip y 0,569 J/token.
- **Asistentes con razonamiento configurable**: al heredar el esfuerzo de razonamiento bajo, medio y alto del modelo base, permite ajustar latencia frente a calidad en tareas de analisis, resumen o resolucion de problemas segun el presupuesto de computo disponible.
- **Agentes con tool calling y ejecucion de codigo**: el soporte nativo de function calling, navegacion web y ejecucion de Python permite construir agentes multi-paso que consultan APIs, ejecutan scripts y devuelven resultados estructurados.
- **Generacion de codigo en pipelines**: la capacidad de salidas estructuradas y el formato harmony facilitan integrar el modelo en flujos de CI/CD o asistentes de programacion que necesitan respuestas parseables.
- **Despliegue en cluster multi-chip con tensor parallelism**: la model card reporta configuraciones TP2 y TP4 con 1 146,40 tokens/s de prefill (TP2, bfp4) y 186,39 tokens/s en regimen estable, lo que permite escalar throughput en un TT-QuietBox 2.
- **Investigacion en cuantizacion block floating point**: las dos variantes bfp4 y bfp8, con KL medido, sirven como referencia para estudiar el compromiso entre tamano (13,246 GB frente a 22,802 GB) y calidad (KL 0,0636 frente a 0,0488).
- **Prototipado de modelos abiertos bajo Apache 2.0**: la licencia permisiva del modelo base permite experimentacion, personalizacion y despliegue comercial sin restricciones copyleft.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole `p300c` (180 W TDP por chip, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`, `tensix-runner ce67aea`, paridad greedy 32/32):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1 146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1 050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Calidad de cuantizacion (divergencia KL sobre 8 188 posiciones de texto plano en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| `bfp4-packed/` | 13,246 | 0,0636 |
| `bfp8-packed/` | 22,802 | 0,0488 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta variante cuantizada.

## Requisitos de hardware

- **VRAM / memoria**: no aplica directamente, ya que el modelo esta orientado a aceleradores Tenstorrent Tensix. El tamano empaquetado es de 13,246 GB (bfp4) y 22,802 GB (bfp8) en disco; el modelo base `gpt-oss-20b` esta disenado para caber en 16 GB de memoria.
- **GPU recomendadas**: no aplica; el hardware objetivo es Tenstorrent Blackhole `p300c` (TT-QuietBox 2). El modelo base puede ejecutarse en GPU NVIDIA H100 o AMD MI300X (la variante de 120B cabe en 80 GB).
- **Consumer GPU**: no disponible para esta variante Tensix; el modelo base MXFP4 de 20B cabe en 16 GB de memoria.
- **Opciones de despliegue**: `tensix-runner` (>= ce67aea) con `ttnn 0.83.0`, `tt-metal`, `tt-forge`; desempaquetado a BF16 con `tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`). El modelo base soporta Transformers con el chat template de harmony.
- **Latencia y throughput**: ver tabla de benchmarks; en un chip Blackhole bfp4 alcanza 721,02 tokens/s de prefill (512 tokens) y 123,60 tokens/s de decodificacion greedy, con 0,569 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4` | 21B totales / 3,6B activos | no disponible | Apache 2.0 | Hugging Face (125 descargas) | Cuantizacion Tensix BFP4/BFP8 para Blackhole |
| `openai/gpt-oss-20b` | 21B totales / 3,6B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base con MXFP4, orientado a GPU y local |
| `openai/gpt-oss-120b` | 117B totales / 5,1B activos | no disponible | Apache 2.0 | Hugging Face | Version mayor para produccion, cabe en 80 GB |
| Otras cuantizaciones GGUF/AWQ de gpt-oss-20b | 21B totales / 3,6B activos | no disponible | Apache 2.0 | Hugging Face | Orientadas a llama.cpp y GPU consumer; no disponibles en la informacion proporcionada |

La comparativa con modelos de otros fabricantes (Llama, Qwen, Mistral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Dependencia de hardware especifico**: el modelo esta empaquetado para Tenstorrent Tensix y requiere `tensix-runner` y `ttnn`; no es ejecutable directamente en GPU convencional sin desempaquetar a BF16.
- **Formato harmony obligatorio**: el modelo base solo funciona correctamente con el formato de respuesta harmony; usarlo con otro formato produce resultados incorrectos.
- **Riesgo de alucinacion**: no se han publicado evaluaciones especificas de alucinacion para esta variante; el modelo base es un LLM generativo y hereda ese riesgo.
- **Idiomas**: no hay lista explicita de idiomas soportados; los benchmarks de calidad solo cubren ingles y coreano.
- **Contexto**: la longitud de contexto no esta disponible en la informacion proporcionada.
- **Calidad de cuantizacion**: la variante bfp4 introduce una divergencia KL de 0,0636 frente al modelo base, superior a la de bfp8 (0,0488); en tareas sensibles a la precision conviene evaluar bfp8.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base incluye un `USAGE_POLICY` que debe revisarse antes de desplegar.
- **Marca**: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- **Madurez**: 125 descargas y 0 likes en el momento de la consulta; el proyecto es reciente y con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base 120B: https://huggingface.co/openai/gpt-oss-120b
- Model card del modelo base (arXiv): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guias de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Repositorio del modelo base: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Sitio del proyecto: https://gpt-oss.com
