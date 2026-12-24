# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix-BFP4 es una version cuantizada en bloque (block floating point) de meta-llama/Llama-3.2-3B, publicada por Xylolabs y empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El repositorio ofrece pesos organizados en "tiles" Tensix con una precision por carpeta: BFP4 (bfloat4_b en atencion y MLP, bf16 en el resto) y BFP8 (bfloat8_b en atencion y MLP, bf16 en el resto).

El modelo resuelve un problema concreto de despliegue: ejecutar un LLM de 3B parametros de forma eficiente sobre aceleradores Tenstorrent usando el stack tt-metal/ttnn y el runner tensix-runner, en lugar de tarjetas graficas convencionales. La cuantizacion BFP4 reduce el peso empaquetado a 2,383 GB frente a 3,792 GB en BFP8, con una divergencia media KL respecto a BF16 de 0,0440 (frente a 0,0009 en BFP8).

Es relevante ahora por la aparicion de hardware NPU alternativo (Blackhole p300c de 180 W TDP) y porque el repositorio incluye mediciones de rendimiento, consumo energetico y J/tok, ademas de verificacion de coincidencia greedy-32 frente a transformers. La arquitectura subyacente es la de Llama 3.2 3B (transformer denso), con contexto y vocabulario heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B), con pesos empaquetados en tiles Tensix |
| Parametros totales | No disponible en la informacion proporcionada (el recuento no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; bf16 en el resto de capas |
| Idiomas soportados | en, ko |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`); desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (formato block floating point, BFP) del Llama-3.2-3B de Meta. Las capas de atencion y MLP se almacenan en bfloat4_b o bfloat8_b segun la carpeta, mientras que el resto de tensores permanecen en bf16. Los pesos se empaquetan como tiles nativos Tensix para ejecutarse sobre Wormhole y Blackhole mediante tt-metal/ttnn (TT-NN 0.83.0 en las mediciones publicadas). La calibracion y los detalles completos se documentan en `BENCHMARKS.md` del repositorio.

No se describen en la informacion proporcionada detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO: esos datos corresponden al modelo base de Meta y no se reproducen aqui. La innovacion tecnica destacable es el esquema de cuantizacion BFP4/BFP8 especifico para Tensix, con verificacion de fidelidad: la coincidencia greedy-32 frente a transformers es de 32/32 (salvo BFP8 con 4 chips, 31+1/32) y el PCC minimo por capa es >= 0,999961.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation) sobre NPU Tensix.
- Razonamiento y generacion de codigo heredados del Llama 3.2 3B base.
- Soporte multilingue limitado a ingles y coreano segun la metadata del modelo.
- Ejecucion de decodificacion trazada (plain traced decode) con MTP desactivado en las mediciones publicadas.
- Inferencia en configuraciones de 1, 2 y 4 chips Blackhole (TT-QuietBox 2).
- No se documentan en la informacion proporcionada capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar Llama 3.2 3B en Wormhole o Blackhole usando tensix-runner y tt-metal, sin depender de GPU NVIDIA o AMD.
- Inferencia de bajo consumo energetico: con 81,0 W y 0,503 J/tok en 1 chip Blackhole (BFP4), es adecuado para entornos con limites estrictos de potencia.
- Servicio de chat en ingles o coreano: generacion de texto conversacional con el modelo base Llama 3.2 3B en un acelerador dedicado.
- Escalado multi-chip: pasar de 1 a 2 o 4 chips incrementa el throughput (por ejemplo, pp512 de 4.354,96 a 10.880,26 en BFP4), util para lotes mayores o mayor concurrencia.
- Evaluacion de cuantizacion BFP4 frente a BFP8: comparar calidad (KL 0,0440 vs 0,0009) y rendimiento (tg128 136,73 vs 90,25 en 1 chip) para decidir el compromiso precision/velocidad.
- Investigacion en aceleradores: usar el repositorio como referencia para estudiar la ejecucion de transformers en NPU Tensix con tiles empaquetados.
- Prototipado de pipelines con verificacion de fidelidad: la coincidencia greedy-32 frente a transformers permite validar la correccion de la implementacion antes de pasar a produccion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c de 180 W TDP, batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.354,96 | 136,73 | 113,53 | 161,29 | 81,0 | 0,503 |
| `bfp4-packed/` | 2 | 10.316,53 | 197,30 | 163,06 | 220,50 | 129,1 | 0,585 |
| `bfp4-packed/` | 4 | 10.880,26 | 181,65 | 155,59 | 201,38 | 200,3 | 0,994 |
| `bfp8-packed/` | 1 | 3.437,27 | 90,25 | 81,56 | 112,12 | 74,7 | 0,667 |
| `bfp8-packed/` | 2 | 8.596,69 | 164,77 | 139,00 | 176,90 | 139,0 | 0,786 |
| `bfp8-packed/` | 4 | 11.718,49 | 165,49 | 143,26 | 179,63 | 223,5 | 1,244 |

Calidad frente a BF16:

| Carpeta | Formato | Tamano empaquetado (GB) | Mean KL a BF16 |
|---|---|---:|---:|
| BFP4 `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto `bf16` | 2,383 | 0,0440 |
| BFP8 `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 3,792 | 0,0009 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole); las mediciones publicadas usan Blackhole p300c (180 W TDP) y TT-QuietBox 2 de 1, 2 y 4 chips.
- No se indica soporte para GPU consumer (RTX 4090, etc.) ni VRAM estimada en la informacion proporcionada; los pesos estan empaquetados como tiles Tensix, no como tensores estandar listos para GPU.
- Tamano de pesos empaquetados: 2,383 GB en BFP4 y 3,792 GB en BFP8; el repo completo ocupa 5,4 GB.
- Despliegue: tensix-runner sobre tt-metal/ttnn (TT-NN 0.83.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tg128 de 136,73 tok/s en BFP4 con 1 chip y 197,30 tok/s con 2 chips; en BFP8, 90,25 tok/s con 1 chip. Consumo de 81,0 W (BFP4, 1 chip) y 0,503 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B Tenstorrent Tensix BFP4 (este) | No verificado; base 3B | No disponible | Tiles Tensix BFP4/BFP8 + bf16 | Llama 3.2 Community | HF (20 descargas) |
| meta-llama/Llama-3.2-3B (base) | 3B (segun denominacion del modelo) | No disponible en esta ficha | BF16 safetensors | Llama 3.2 Community | HF (modelo oficial de Meta) |
| Llama-3.2-3B en BFP8 (misma familia, `bfp8-packed/`) | No verificado; base 3B | No disponible | Tiles Tensix BFP8 + bf16 | Llama 3.2 Community | Mismo repositorio |

La comparativa con otros modelos cuantizados para NPU o con alternativas de 3B en formatos estandar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion BFP4 con divergencia media KL de 0,0440 frente a BF16: degradacion de calidad medible frente a BFP8 (0,0009); no usarlo donde se exija maxima fidelidad.
- Solo dos idiomas declarados (en, ko); rendimiento en otros idiomas no garantizado ni documentado.
- El modelo se empaqueta como tiles Tensix: no es directamente utilizable en GPUs convencionales sin desempaquetar a BF16 con tensix-bfp-gptq.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Licencia Llama 3.2 Community con Acceptable Use Policy: existen restricciones de uso comercial y de casos de uso permitidos que deben revisarse antes de produccion.
- Riesgo de alucinacion inherente al modelo base Llama 3.2 3B; no se documentan mitigaciones adicionales.
- En las pruebas de coincidencia greedy-32, la configuracion BFP8 con 4 chips obtuvo 31+1/32, es decir, una discrepancia frente a transformers.
- El recuento de parametros no esta verificado en la informacion proporcionada; no deben inferirse tamano ni VRAM a partir del tamano del repo.
- Solo 20 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-tenstorrent-tensix/
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE y USE_POLICY.md en el repositorio del modelo
