# Xylolabs/Pebble-25M-Chat-Tenstorrent-Tensix

## Resumen

Pebble-25M-Chat-Tenstorrent-Tensix es un export cuantizado del modelo de chat basically-ai/Pebble-25M-Chat, un modelo autoregresivo hibrido Mamba2/Transformer de aproximadamente 25 millones de parametros, publicado por Xylolabs. El modelo base combina bloques de espacio de estados con bloques de atencion en un patron repetido 3:1 (seis bloques Mamba2 y dos de atencion, ocho capas en total, dimension oculta 608) y dispone de una longitud de contexto de 2048 tokens.

Este repositorio concreto no contiene un modelo nuevo, sino una version empaquetada en formato de tiles para hardware Tenstorrent Tensix, con pesos cuantizados en `bfloat8_b` (carpeta `bfp8-packed/`) y `bfloat4_b` (carpeta `bfp4-packed/`). Las 14 matrices lineales de Mamba2 y atencion alineadas a tile se empaquetan; las embeddings (`wte`, `lm_head`), normas, pesos de conv1d y las capas `in_proj` de Mamba2 no alineadas a 32 permanecen sin cuantizar.

Es relevante porque demuestra un flujo reproducible de cuantizacion y empaquetado en formatos propietarios de aceleradores no GPU, con verificacion de paridad en espacio de pesos frente al checkpoint original y una licencia Apache-2.0 compatible con uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 / Transformer (patron 3:1: 6 bloques Mamba2, 2 bloques de atencion) |
| Parametros totales | ~25M (el repositorio describe el modelo como 26M) |
| Parametros activos | No es MoE: no disponible |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Paquetes tile-aligned en `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4, 4.5 bits); resto de pesos sin cuantizar |
| Idiomas soportados | No disponible (modelo entrenado con datos mayoritariamente en ingles segun las fuentes del dataset) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en carpetas `bfp8-packed/` y `bfp4-packed/` (repositorio de 0.1 GB; bfp8 59.00 MB, bfp4 52.34 MB); export adicional a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es un hibrido autoregresivo de estado-recurrente y atencion. Emplea bloques Mamba2 (selective state space) intercalados con bloques de atencion estandar en el patron 3:1, ocho capas y dimension oculta de 608. El vocabulario es reducido (2048 tokens, BPE a nivel de byte), lo que permite un modelo muy compacto orientado a text-generation. El modelo base se entreno con pesos maestros en fp32 y autocast en bf16, y optimizador combinado Muon (para pesos 2D ocultos) y AdamW (embeddings, normas y escalares).

El preentrenamiento uso aproximadamente 25.000 millones de tokens procedentes de FineWeb-Edu (30%, 7.5B), DCLM (20%, 5B), Cosmopedia-v2 (15%, 3.75B), FineMath-4+ (15%, 3.75B), FinePhrase (12%, 3B) y NPset (8%, 2B). La variante Chat anade aproximadamente 250 millones de tokens de SFT de smol-smoltalk. El export de Xylolabs cuantiza las 14 matrices lineales alineadas a tile mediante tecnicas de cuantizacion tipo GPTQ y las empaqueta para la matriz de computo Tensix.

## Capacidades

- Generacion de texto autoregresiva en ingles (el modelo base no documenta multiidioma).
- Razonamiento basico y respuesta conversacional, tras SFT con smol-smoltalk sobre 250M de tokens.
- Matematicas elementales: los datos de entrenamiento incluyen FineMath-4+ (15% del total) y se evalua con ArithMark-2.0 y ArithMark-3.0.
- Generacion de codigo: no disponible explicitamente; FineWeb-Edu y DCLM contienen codigo pero no se documenta capacidad especifica.
- Tool calling / function calling: no disponible.
- Uso en agentes y razonamiento multi-paso: no disponible; el contexto limitado (2048 tokens) restringe flujos largos.
- Ejecucion nativa en hardware Tenstorrent Tensix mediante paquetes `bfp8-packed/` y `bfp4-packed/`, con utilidades `tensix-bfp-gptq` para verificar y desempaquetar.

## Casos de uso

- **Prototipado en hardware Tenstorrent**: usar `bfp8-packed/` como peso de referencia en placa Blackhole o Wormhole para validar pipelines de inferencia de baja latencia sobre un modelo minimo Mamba2/atenccion. El tamano reducido (59 MB) facilita el ajuste en SRAM local.
- **Demostraciones de cuantizacion BFP4/BFP8**: servir como caso reproducible de cuantizacion tile-aligned con metricas de paridad en espacio de pesos (PCC media 0,999970 para BFP8; 0,993769 para BFP4), util para calibrar algoritmos de cuantizacion en formatos propietarios.
- **Generacion de texto embebida o edge**: desplegar la version BF16 desempaquetada o el BFP8 en dispositivos con muy poca memoria, con 2048 tokens de contexto, para tareas cortas como autocompletado, clasificacion generativa o respuesta a preguntas de una sola vuelta.
- **Investigacion sobre arquitecturas hibridas SSM+atencion**: comparar comportamiento frente a modelos transformer puros del mismo orden de parametros, midiendo la contribucion de los bloques Mamba2 en benchmarks cortos (PIQA, ARC, HellaSwag).
- **Base para fine-tuning ligero**: al ser Apache-2.0 y estar entrenado sobre datos de dominio general (educativo y matematico), sirve como punto de partida para adaptaciones especificas (chat corto, dominio academico) con coste de ajuste muy bajo.
- **Evaluacion de toolchains de agentes**: agentes de codigo pueden automatizar el flujo indicado en la model card (descarga, verificacion, unpacking a BF16) sin intervencion manual, sirviendo como prueba de pipelines CI de modelos cuantizados.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (evaluacion zero-shot de eleccion multiple; mayor es mejor):

| Benchmark | Pebble-25M | Pebble-25M Chat | Pebble-10M | BananaMind-2-Mini | Random |
|---|---:|---:|---:|---:|---:|
| PIQA | 59.25% | 53.37% | 58.43% | **59.63%** | 50.00% |
| ARC-Easy | 38.17% | 26.68% | 37.29% | **39.86%** | 25.00% |
| ARC-Challenge | 18.60% | 19.62% | 18.60% | **25.68%** | 25.00% |
| HellaSwag | 27.62% | 25.63% | 26.81% | **29.72%** | 25.00% |
| ArithMark-2.0 | 27.60% | 26.20% | **27.64%** | 27.52% | 25.00% |
| ArithMark-3.0 | 33.80% | 28.80% | 32.80% | **34.90%** | 25.00% |

Nota: ArithMark-2.0 y ArithMark-3.0 se evaluaron sobre su split de entrenamiento al no existir un split de prueba adecuado.

Metricas de paridad de los exports de Xylolabs frente al checkpoint original (espacio de pesos, CPU):

| Carpeta | Tamano | Matrices empaquetadas | Min weight PCC | Mean weight PCC | Mean rel-L2 |
|---|---:|---:|---:|---:|---:|
| BFP8 `bfp8-packed/` | 59.00 MB | 14 | 0.999925 | 0.999970 | 0.00770 |
| BFP4 `bfp4-packed/` | 52.34 MB | 14 | 0.992846 | 0.993769 | 0.11131 |

## Requisitos de hardware

- **GPU convencional**: el modelo base se documento para ejecutarse en GPU CUDA (kernels CUDA/Triton), recomendando Ampere o superior. Su tamano (~25M parametros) permite inferencia en cualquier GPU consumer con mas de 4 GB de VRAM en bf16; los ficheros BFP requieren desempaquetado previo a BF16.
- **Hardware Tenstorrent**: los paquetes `bfp8-packed/` y `bfp4-packed/` estan alineados a tiles para el arreglo Tensix de Tenstorrent (trademarks de Tenstorrent Inc., proyecto comunitario no afiliado). No se detalla la plataforma concreta (Blackhole o Wormhole) en la informacion disponible.
- **VRAM**: memoria estimada de ~50-100 MB en BF16 o int8 para pesos; el contexto de 2048 tiene un coste de KV cache reducido.
- **Opciones de despliegue**: `tensix-bfp-gptq` (comandos `verify` y `unpack`), biblioteca `transformers`; no se documenta integracion directa con vLLM, Ollama ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Pebble-25M-Chat (base) | ~25M | 2048 | Apache-2.0 | Referencia original |
| Pebble-25M-Chat-Tenstorrent-Tensix | ~25M (26M segun card) | 2048 | Apache-2.0 | Export BFP8/BFP4 para Tensix; misma arquitectura |
| Pebble-10M | ~10M | no disponible | no disponible | Mejor en ArithMark-2.0; menor en el resto |
| BananaMind-2-Mini | no disponible | no disponible | no disponible | Lidera PIQA, ARC-Easy, ARC-Challenge, HellaSwag y ArithMark-3.0 |

## Limitaciones y advertencias

- Modelo muy pequeno (25M) y con benchmark debiles (ARC-Challenge 19,62% frente a 25% aleatorio): no apto para tareas que requieran conocimiento factual o razonamiento fiable.
- Alto riesgo de alucinacion y salidas incoherentes en contextos largos o con prompts complejos; ventana de contexto limitada a 2048 tokens.
- Vocabulario muy reducido (2048 tokens), lo que penaliza la fluidez y el rendimiento multilingue; no hay datos de idiomas soportados.
- El chat fine-tuning usa smol-smoltalk (idioma predominante: ingles); no se garantiza calidad en castellano.
- Los exports BFP4 introducen perdida apreciable (rel-L2 media 0,11131, PCC 0,992846): si se necesita precision, usar BFP8 o el export BF16 desempaquetado.
- Los ficheros en formato BFP Tensix no son directamente cargables por `transformers`; requieren `tensix-bfp-gptq` para verificar y desempaquetar antes de inferir en GPU.
- Aunque la licencia Apache-2.0 permite uso comercial, el proyecto es comunitario y no esta avalado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pebble-25M-Chat-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M-Chat (revision `a0ab3a2ea0b8bc1b3fa9ea3bf113ae2f40d5b79e`)
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/pebble-25m-chat-tenstorrent-tensix/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Ficheros de referencia en el repo: `BENCHMARKS.md`, `quant_report.json`, `MANIFEST`, `LICENSE`, `NOTICE`
