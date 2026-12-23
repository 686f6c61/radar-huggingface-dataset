# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix

## Resumen

`Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` es un reempaquetado cuantizado del modelo `openai/gpt-oss-20b` de OpenAI, preparado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn` y el runner propio `tensix-runner`. El modelo base es un transformer de mezcla de expertos (MoE) con 21 000 millones de parametros totales y 3 600 millones activos, entrenado con cuantizacion MXFP4 en los pesos del MoE y disenado para razonamiento, tareas agenticas y generacion de codigo en entornos locales.

El valor diferencial de esta publicacion no es el modelo en si, sino el formato de pesos: Xylolabs empaqueta los tensores en block floating point nativo de Tensix (`bfloat4_b` y `bfloat8_b`), lo que permite cargar el modelo directamente en hardware Tenstorrent sin conversion previa. Se ofrecen dos variantes: `bfp4-packed` (13,246 GB empaquetados, KL media de 0,0636) y `bfp8-packed` (22,802 GB, KL media de 0,0488), ambas con el resto de capas en BF16.

Es relevante ahora porque amplia el ecosistema de hardware alternativo a NVIDIA/AMD para modelos abiertos de razonamiento: el modelo cabe en un unico chip Blackhole p300c (180 W TDP) y alcanza 123,6 tok/s en generacion con `bfp4-packed`, con paridad greedy 32/32 frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base `openai/gpt-oss-20b` |
| Parametros totales | 21B (modelo base); pesos empaquetados en `bfloat4_b`/`bfloat8_b` |
| Parametros activos | 3,6B |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` (expertos enrutados) y `bfloat8_b` (atencion, expertos, LM head); resto en BF16; modelo base entrenado con MXFP4 |
| Idiomas soportados | no disponible (los benchmarks de KL cubren texto en ingles y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; repo de 34,2 GB |

## Arquitectura y entrenamiento

El modelo base `gpt-oss-20b` es un transformer de mezcla de expertos con 21B parametros totales y 3,6B activos por token, entrenado por OpenAI y publicado bajo Apache 2.0. OpenAI indica que el modelo fue post-entrenado con cuantizacion MXFP4 de los pesos MoE, lo que permite ejecutarlo en menos de 16 GB de memoria en el caso del 20B. El modelo se entrena y debe usarse con el formato de respuesta `harmony` de OpenAI; la model card advierte explicitamente que no funciona correctamente fuera de ese formato. Incluye razonamiento configurable (low, medium, high) y cadena de pensamiento completa accesible, marcada con etiquetas think.

Sobre esa base, Xylolabs aplica un pipeline de cuantizacion GPTQ hacia block floating point de Tensix (repositorio `tensix-bfp-gptq`). En `bfp4-packed` los expertos enrutados se almacenan en `bfloat4_b` mientras atencion y LM head quedan en `bfloat8_b`; en `bfp8-packed` atencion, expertos y LM head van en `bfloat8_b`. El resto de tensores permanece en BF16. La evaluacion de calidad reportada es una divergencia KL media sobre 8 188 posiciones de texto plano en ingles y coreano: 0,0636 para `bfp4-packed` y 0,0488 para `bfp8-packed`. Los pesos pueden desempaquetarse a BF16 con `tensix_bfp.packed unpack`.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, medium, high).
- Cadena de pensamiento completa accesible para depuracion (etiquetas think), no pensada para mostrarse al usuario final.
- Capacidades agenticas nativas: function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas.
- Ajuste fino permitido: la model card del base indica que es fine-tuneable.
- Ejecucion en hardware Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner` v0.2.0 o superior, con decodificacion trazada y soporte de tensor paralelismo (TP2, TP4).
- Capacidades multilingues: no disponibles como lista explicita; la evaluacion de KL cubre ingles y coreano.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de razonamiento en hardware Tenstorrent: desplegar el modelo en un TT-QuietBox 2 (Blackhole p300c) usando `bfp4-packed` para obtener 123,6 tok/s con 78,7 W de consumo y 0,569 J/token, util en entornos con restricciones energeticas.
- Agentes autonomos con tool calling: el modelo base soporta function calling y salidas estructuradas, por lo que puede integrarse en bucles multi-paso de agentes que invocan APIs o ejecutan Python.
- Generacion y revision de codigo en pipelines internos: con ejecucion de codigo Python nativa y salidas estructuradas, encaja en tareas de autocompletado, generacion de tests o analisis estatico asistido.
- Atencion al cliente automatizada: el formato `harmony` y el razonamiento configurable permiten ajustar latencia frente a calidad segun el turno de conversacion; la longitud de contexto debe confirmarse en la documentacion del modelo base.
- Prototipado de cuantizacion block floating point: investigadores que estudien el impacto de `bfloat4_b`/`bfloat8_b` en calidad pueden comparar directamente las dos carpetas publicadas usando las metricas KL reportadas.
- Evaluacion de hardware alternativo: equipos que valoren sustituir GPUs NVIDIA por aceleradores Tenstorrent pueden usar este repo como referencia reproducible con benchmarks de pp512, tg128 y consumo energetico.
- Servicio de inferencia con tensor paralelismo: en configuraciones TP2 se alcanzan 183,6 tok/s con `bfp4-packed` y 117,7 W, adecuado para cargas concurrentes moderadas en un nodo de dos chips.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP por chip, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `--kernels`, fuente de `tensix-runner` de 2026-12-15; paridad greedy 32/32):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| `bfp8-packed/` | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| `bfp4-packed/` | 2 (TP2) | 1 146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| `bfp8-packed/` | 2 (TP2) | 1 050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| `bfp4-packed/` | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| `bfp8-packed/` | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Calidad de cuantizacion (KL media sobre 8 188 posiciones de texto plano en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 13,246 | 0,0636 |
| `bfp8-packed/` | 22,802 | 0,0488 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta version cuantizada.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c; la model card menciona Blackhole y Wormhole como marcas). No esta pensado para GPU NVIDIA/AMD en su formato empaquetado.
- Memoria: `bfp4-packed` ocupa 13,246 GB empaquetados y `bfp8-packed` 22,802 GB; el repo completo pesa 34,2 GB. El modelo base `gpt-oss-20b` en MXFP4 cabe en menos de 16 GB de memoria segun OpenAI.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4) en Blackhole p300c a 180 W TDP por chip.
- Consumo: entre 70,5 W (un chip, `bfp8-packed`) y 197,8 W (cuatro chips, `bfp8-packed`); eficiencia de 0,569 a 1,112 J/token.
- Despliegue: `tensix-runner` v0.2.0 o superior, con descarga via `hf download Xylolabs/gpt-oss-20b-Tenstorrent-Tensix --include "bfp4-packed/*"` y ejecucion con `tensix-runner run gpt-oss-20b-Tenstorrent-Tensix/bfp4-packed "..."`.
- Desempaquetado a BF16: herramienta `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- Throughput observado: hasta 186,39 tok/s en regimen estable con TP2 y `bfp4-packed`; 138,46 tok/s con un solo chip.
- No se dispone de datos de despliegue en vLLM, llama.cpp, Ollama o TGI para este formato empaquetado.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` | 21B | 3,6B | no disponible | Apache 2.0 | Tenstorrent Tensix | Cuantizacion BFP `bfloat4_b`/`bfloat8_b`, KL 0,0636/0,0488 |
| `openai/gpt-oss-20b` | 21B | 3,6B | no disponible | Apache 2.0 | GPU (menos de 16 GB) | Version original en MXFP4, mismo modelo base |
| `openai/gpt-oss-120b` | 117B | 5,1B | no disponible | Apache 2.0 | GPU 80 GB (H100, MI300X) | Version grande para produccion y razonamiento alto |

La comparativa con otros modelos de tamano similar fuera de la familia gpt-oss no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base solo funciona correctamente con el formato de respuesta `harmony` de OpenAI; usarlo con otras plantillas de chat puede degradar los resultados.
- La cadena de pensamiento completa es accesible pero no debe mostrarse al usuario final.
- La cuantizacion introduce perdida de calidad medible: KL media de 0,0636 en `bfp4-packed` y 0,0488 en `bfp8-packed` sobre 8 188 posiciones; no hay evaluaciones publicadas en benchmarks estandar para esta version.
- Los pesos estan empaquetados para Tensix; ejecutarlos en GPU requiere desempaquetar a BF16, lo que aumenta el uso de memoria muy por encima de los 13-23 GB empaquetados.
- La evaluacion de calidad KL solo cubre ingles y coreano; el soporte multilingue real no esta documentado.
- La longitud de contexto no aparece en la informacion disponible y debe consultarse en la documentacion del modelo base.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base, con `USAGE_POLICY` y cambios documentados en `NOTICE`; conviene revisar la politica de uso upstream antes de despliegues comerciales.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo grande de la familia: https://huggingface.co/openai/gpt-oss-120b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gpt-oss-20b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guias de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Sitio del modelo: https://gpt-oss.com
- Documentacion de benchmarks del repo: `./BENCHMARKS.md` dentro del repositorio de Hugging Face
