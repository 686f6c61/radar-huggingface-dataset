# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix

## Resumen

Muse-Glimmer-30B-Tenstorrent-Tensix es una cuantizacion de los pesos del modelo multimodal meta-models/Muse-Glimmer-30B, empaquetada y optimizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (generaciones Wormhole y Blackhole). El modelo base es un image-text-to-text de 30.000 millones de parametros, y esta variante redistribuye sus pesos en formatos de bloque flotante (block floating point) con empaquetado en tiles, de modo que las operaciones de atencion y MLP se ejecutan en `bfloat4_b` o `bfloat8_b` mientras el resto de capas permanecen en `bf16`.

El interes de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue especializado: dos carpetas (`bfp4-packed/` y `bfp8-packed/`) con un formato por carpeta, pensadas para el runtime `tensix-runner` y el stack `tt-metal`/`ttnn`/`tt-forge`. La cuantizacion BFP4 reduce el tamano empaquetado a 23,4 GB frente a los 36,0 GB de BFP8 y los 50,1 GB del repositorio completo, con una divergencia media de KL respecto a BF16 de 0,03407 y 0,00089 respectivamente sobre 15.880 posiciones de texto en ingles y coreano.

Es relevante ahora porque permite ejecutar un modelo de 30B con capacidad de vision sobre hardware no-GPU (cuatro chips Blackhole `p300c` en una TT-QuietBox 2, con un TDP de 180 W por chip), con metricas publicadas de throughput y consumo energetico que interesan a quien evalua alternativas de inferencia fuera del ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; pesos cuantizados en block floating point para Tensix) |
| Parametros totales | 30B (segun el identificador del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atencion y MLP; `bf16` en el resto de capas |
| Idiomas soportados | no disponibles (los benchmarks de KL cubren ingles y coreano) |
| Licencia | Apache 2.0, con politica de uso adicional (`USAGE_POLICY.md`) |
| Formato de pesos | safetensors empaquetados en tiles, un formato por carpeta (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a rejilla BF16 safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF o DPO). Lo que si documenta esta ficha es la transformacion aplicada por Xylolabs: los tensores de atencion y MLP se convierten a formatos de bloque flotante nativos de Tensix (`bfloat4_b` para BFP4, `bfloat8_b` para BFP8) y se empaquetan en tiles con una disposicion de memoria especifica por formato, mientras que las capas restantes se conservan en `bf16`. El resultado son dos carpetas independientes, cada una con un unico formato, que el runtime `tensix-runner` carga directamente sobre chips Wormhole o Blackhole.

La innovacion tecnica destacable es el uso de block floating point como alternativa a la cuantizacion entera: en lugar de escalas por grupo en enteros de 4 u 8 bits, se comparte un exponente por bloque, lo que encaja con la unidad de computo matricial de Tensix. El autor publica la divergencia de KL frente a BF16 como metrica de fidelidad (0,03407 para BFP4 y 0,00089 para BFP8), calculada sobre 15.880 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como dentro de la plantilla de chat. Tambien se ofrece una herramienta (`python -m tensix_bfp.packed unpack`) para reconstruir una rejilla BF16 safetensors y cargar el modelo en Transformers (>= 5.22.1) mediante `AutoModelForImageTextToText`.

## Capacidades

- Generacion de texto y procesamiento de entradas de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento multimodal derivado del modelo base; no se detallan capacidades especificas adicionales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los benchmarks de fidelidad cubren ingles y coreano.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner`, con decodificacion trazada (traced decode) y MTP desactivado en las mediciones publicadas.
- Compatibilidad con Transformers tras desempaquetar a BF16 safetensors.

## Casos de uso

- Inferencia multimodal en hardware no-GPU: despliegue de un modelo de 30B con entrada de imagen y texto sobre cuatro chips Blackhole `p300c` en una TT-QuietBox 2, usando `bfp4-packed/` para maximizar throughput y minimizar huella de memoria (23,4 GB empaquetados).
- Evaluacion de fidelidad de cuantizacion: comparacion de BFP4 y BFP8 frente a BF16 usando la metrica de KL publicada (0,03407 frente a 0,00089) para decidir que formato usar en produccion segun la tolerancia a degradacion.
- Servicio de chat con plantilla de conversacion: el modelo se evalua tanto en texto plano como dentro de la plantilla de chat, por lo que es adecuado para asistentes conversacionales una vez validada la fidelidad en el dominio objetivo.
- Procesamiento de documentos con imagen: al ser un pipeline `image-text-to-text`, puede emplearse para extraer y resumir informacion de capturas, formularios o figuras en flujos internos donde no se dispone de GPUs NVIDIA.
- Prototipado en Transformers: desempaquetando `bfp4-packed/` a una rejilla BF16 safetensors se puede cargar el modelo con `AutoModelForImageTextToText` (Transformers >= 5.22.1) para validar prompts y salidas antes de portar el flujo a Tensix.
- Analisis de eficiencia energetica: las mediciones publicadas (274,2 W y 4,985 J/token en `bfp4-packed/` con cuatro chips) permiten usar este artefacto como referencia en estudios de coste por token en inferencia de 30B.
- Integracion en pipelines de investigacion sobre cuantizacion BFP: el repositorio incluye `BENCHMARKS.md` con ficheros completos y rivales, util como base reproducible para comparar esquemas de cuantizacion en aceleradores Tensix.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en cuatro chips Blackhole `p300c` (limite de 180 W TDP, `FABRIC_1D_RING`), batch 1, decodificacion trazada sin MTP, con `tensix-runner` (fuente de 2026-12-19) y `tensix-kernels` (fuente de 2026-12-17):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 4 | 2.159,54 | 51,01 | 49,92 | 55,00 | 274,2 | 4,985 |

Fidelidad frente a BF16 (KL media sobre 15.880 posiciones de ingles y coreano, texto plano y plantilla de chat):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto `bf16` | 23,409 | 0,03407 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 35,991 | 0,00089 |

No se han publicado en la informacion disponible resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K, ni mediciones de rendimiento para `bfp8-packed/`.

## Requisitos de hardware

- VRAM equivalente en Tensix: 23,409 GB empaquetados para `bfp4-packed/` y 35,991 GB para `bfp8-packed/`; el repositorio completo ocupa 50,1 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, generaciones Wormhole y Blackhole. Las mediciones publicadas usan cuatro chips Blackhole `p300c` con limite de 180 W TDP cada uno.
- GPU consumer: no aplica de forma nativa; el artefacto esta empaquetado para Tensix. Tras desempaquetar a BF16 safetensors, la carga en GPU requeriria aproximadamente el tamano completo en BF16 (no se indica cifra exacta) y no esta documentada en la informacion disponible.
- Opciones de despliegue: `tensix-runner` (runtime principal) con `tensix-kernels`; descarga via `hf download`; desempaquetado a rejilla BF16 para Transformers >= 5.22.1 con `AutoModelForImageTextToText`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido en `bfp4-packed/` con cuatro chips: 2.159,54 tok/s en prefill de 512 tokens, 51,01 tok/s en generacion a contexto 0, 49,92 tok/s a contexto 4096 y 55,00 tok/s en generacion sostenida, con 274,2 W de consumo y 4,985 J/token.
- No hay datos de latencia ni throughput para configuraciones distintas de cuatro chips Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tenstorrent-Tensix (`bfp4-packed/`) | 30B | no disponible | 4x Blackhole `p300c` | Apache 2.0 + politica de uso | Hugging Face, 37 descargas |
| Muse-Glimmer-30B-Tenstorrent-Tensix (`bfp8-packed/`) | 30B | no disponible | Tensix (Wormhole/Blackhole) | Apache 2.0 + politica de uso | Hugging Face |
| meta-models/Muse-Glimmer-30B (modelo base) | 30B | no disponible | GPU/CPU genericos | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato de despliegue. No se han identificado en la informacion disponible otros modelos cuantizados para Tensix con los que comparar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgo del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base es de 30B y no se publican evaluaciones de veracidad.
- Degradacion por cuantizacion: BFP4 presenta una KL media de 0,03407 frente a BF16, unas 38 veces mayor que BFP8 (0,00089); para tareas sensibles conviene validar con BFP8 o con el modelo base.
- Cobertura de la evaluacion de fidelidad: las 15.880 posiciones evaluadas corresponden solo a ingles y coreano, en texto plano y plantilla de chat; no hay datos para otros idiomas ni para entradas de imagen.
- Contexto e idiomas: la longitud de contexto y la lista de idiomas soportados no estan disponibles, lo que impide garantizar comportamiento en ventanas largas o en castellano.
- Restricciones de licencia: Apache 2.0 con una politica de uso adicional (`USAGE_POLICY.md`) que debe revisarse antes de uso comercial; los cambios respecto al modelo base se documentan en `NOTICE`.
- Dependencia de hardware y software especificos: el artefacto solo es directamente utilizable con `tensix-runner` sobre Tensix; requiere versiones concretas de Transformers (>= 5.22.1) tras desempaquetar.
- Madurez del proyecto: 37 descargas y 0 likes en el momento de la consulta, con mediciones ligadas a revisiones concretas de `tensix-runner` y `tensix-kernels` (fechadas en diciembre de 2026), lo que implica que los resultados pueden variar con otras versiones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explicito, por lo que no deben asumirse en produccion sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciado en la model card): `BENCHMARKS.md` dentro del repositorio de Hugging Face
