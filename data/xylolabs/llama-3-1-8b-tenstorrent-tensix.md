# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix es una version cuantizada de Llama 3.1 8B de Meta, publicada por Xylolabs y empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo no es una arquitectura nueva: mantiene la arquitectura Transformer decoder-only de Llama 3.1 8B con 131.072 tokens de contexto, pero los pesos se almacenan como tiles Tensix empaquetados en formato block floating point (bfloat4_b y bfloat8_b) en lugar de safetensors convencionales.

La relevancia de esta publicacion es de despliegue: permite ejecutar Llama 3.1 8B sobre aceleradores Tenstorrent mediante el stack tt-metal, tt-NN y tt-forge, con dos niveles de precision (BFP4 de 6,985 GB empaquetados y BFP8 de 9,535 GB) y metricas de fidelidad frente al modelo original medidas en KL (0,03860 y 0,00095 respectivamente). El repo ocupa 14,4 GB e incluye un runner y utilidades de desempaquetado a BF16.

El autor es Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc. La distribucion se acoge a la licencia Llama 3.1 Community License con su Acceptable Use Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos en block floating point empaquetados como tiles Tensix |
| Parametros totales | 8.000 millones (modelo base meta-llama/Llama-3.1-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (heredados de Llama 3.1 8B) |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b (BFP4 y BFP8) con capas restantes en bf16 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | tiles Tensix empaquetados (bfp4-packed/, bfp8-packed/); desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B: Transformer decoder-only con atencion completa, RoPE, capas MLP SwiGLU y normalizacion RMSNorm. No hay cambios estructurales; el trabajo de Xylolabs es de cuantizacion y empaquetado para el formato nativo de las NPU Tensix (tt-metal / tt-NN / tt-forge). Los pesos se organizan en dos carpetas segun precision: en `bfp4-packed/` las matrices de atencion y de gate/up del MLP usan bfloat4_b, la proyeccion down del MLP usa bfloat8_b y el resto queda en bf16; en `bfp8-packed/` atencion y MLP usan bfloat8_b y el resto bf16.

No se informa del proceso de entrenamiento original en esta ficha (los datos de preentrenamiento, RLHF y DPO corresponden al Llama 3.1 8B de Meta). Si se publica una evaluacion de fidelidad de la cuantizacion: la divergencia KL media frente al modelo original se mide sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano, con resultados de 0,03860 (BFP4) y 0,00095 (BFP8). El repo incluye `NOTICE` con las modificaciones respecto al modelo base y herramientas de desempaquetado a BF16 mediante tensix-bfp-gptq.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento y matematicas basicas heredadas de Llama 3.1 8B.
- Generacion de codigo en el nivel del modelo base de 8B.
- Soporte de contexto largo: hasta 131.072 tokens, util para resumen y recuperacion sobre documentos extensos.
- Ejecucion en NPU Tenstorrent (Wormhole y Blackhole) a traves de tt-metal/tt-NN con el runner tensix-runner.
- Desempaquetado a BF16 para uso fuera del hardware Tenstorrent con tensix-bfp-gptq.
- Decodificacion trazada en Blackhole; el benchmark se publica por tanto con MTP desactivado, batch 1 y greedy.
- No se reportan capacidades de vision, audio, tool calling ni modo de razonamiento especificas en la informacion disponible.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: despliegue de un asistente de texto sobre una TT-QuietBox 2 con un solo chip Blackhole, alcanzando 57,48 tokens/s en generacion (BFP4, tg128) con 79,8 W.
- Servicio de generacion en racks de varios chips: con 4 chips Blackhole el modelo llega a 118,14 tokens/s en tg128 y 8.649,45 tokens/s en prefill (pp512), adecuado para carga interactiva de varios usuarios.
- Aplicaciones sensibles a eficiencia energetica: el modelo reporta 1,101 J/tok en BFP4 con un chip, dato util para cargas embebidas o con presupuesto termico estricto donde la eficiencia importa mas que el throughput punta.
- Prototipado en entornos sin GPU NVIDIA: deployment en Wormhole o Blackhole como alternativa de hardware para experimentos de NLP sin depender de CUDA.
- Evaluacion de cuantizacion: uso del par BFP4/BFP8 para estudiar el compromiso entre tamano (6,985 GB frente a 9,535 GB empaquetados), fidelidad (KL 0,03860 frente a 0,00095) y throughput en NPU.
- Investigacion en block floating point: el repo sirve como referencia reproducible para experimentos de cuantizacion BFP con tiles Tensix y para validar kernels propios frente a los publicados.
- Resumen de documentos largos en espanol o ingles: el contexto de 131.072 tokens permite procesar contratos, informes o articulos completos en una sola pasada.
- Pipelines de analisis multilingue: clasificacion y generacion en los ocho idiomas soportados para backends regionales (demonstrado en el catalogo de idiomas de la model card).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), board limit p300c de 180 W, batch 1, decodificacion trazada sin MTP, tt-NN 0.83.0:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| `bfp8-packed/` | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| `bfp4-packed/` | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| `bfp8-packed/` | 2 | 4.963,78 | 88,21 | 79,77 | 92,75 | 153,8 | 1,659 |
| `bfp4-packed/` | 4 | 8.649,45 | 118,14 | 105,50 | 124,96 | 236,7 | 1,894 |
| `bfp8-packed/` | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Fidelidad de la cuantizacion (KL medio sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Formato | Tamano empaquetado (GB) | KL medio |
|---|---:|---:|
| BFP4 | 6,985 | 0,03860 |
| BFP8 | 9,535 | 0,00095 |

Se indica que las configuraciones 1c, 2c y BFP4 4c obtienen coincidencia greedy-32 completa frente a transformers (32/32, con PCC minimo por capa >= 0,999978). No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos para este modelo.

## Requisitos de hardware

- Se ejecuta sobre NPU Tenstorrent Tensix (Wormhole y Blackhole), no sobre GPUs NVIDIA o AMD en formato nativo.
- Tamano empaquetado: 6,985 GB para `bfp4-packed/` y 9,535 GB para `bfp8-packed/`; el repo completo con todas las carpetas ocupa 14,4 GB.
- Despliegue verificado en Blackhole p300c con limite de 180 W, en configuraciones de 1, 2 y 4 chips.
- Consumo reportado: 79,8 W (1 chip, BFP4), 153,8 W (2 chips, BFP8) y 236,7 W (4 chips, BFP4).
- Herramientas: `tensix-runner` (runner de inferencia), `tensix-bfp-gptq` (desempaquetado a BF16), tt-metal, tt-NN y tt-forge.
- Entorno del benchmark: tt-NN 0.83.0, batch 1, decodificacion trazada con MTP desactivado.
- No se proporciona VRAM para GPU; si se desempaqueta a BF16, el peso equivalente corresponde al Llama 3.1 8B original (no se indica requisito de memoria en el repo).
- Latencia y throughput: ver tabla de benchmarks; los valores son de batch 1 y no reflejan el comportamiento con batching dinamico.
- No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---:|---:|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix (BFP4) | 8B | 131.072 | llama3.1 | Tenstorrent Tensix | HF, 14,4 GB repo |
| meta-llama/Llama-3.1-8B (original BF16) | 8B | 131.072 | llama3.1 | GPU NVIDIA/AMD/CPU | HF |
| Xylolabs Llama-3.1-8B BFP8 | 8B | 131.072 | llama3.1 | Tenstorrent Tensix | misma ficha, carpeta `bfp8-packed/` |

La comparativa con modelos de otros fabricantes de NPU o con cuantizaciones en GGUF no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion no es neutra: BFP4 eleva el KL medio a 0,03860 frente a 0,00095 de BFP8, lo que se traduce en mayor deriva generativa en tareas sensibles.
- El rendimiento publicado corresponde a batch 1 y decodificacion trazada sin MTP; con lotes mayores o prompts largos hay que volver a medir.
- Requiere hardware Tenstorrent (Wormhole, Blackhole) y el stack tt-metal/tt-NN; no es un checkpoint safetensors estandar para transformers, salvo tras desempaquetar a BF16.
- El proyecto es comunitario e independiente; Tenstorrent no lo respalda ni patrocina. No hay garantia de soporte ni de actualizacion frente a versiones de tt-NN.
- La licencia es Llama 3.1 Community License, con Acceptable Use Policy; existen restricciones de uso comercial y obligaciones de atribucion que deben revisarse antes de produccion.
- Como todo LLM, presenta riesgo de alucinacion y de sesgo de los datos de entrenamiento de Llama 3.1; no se han publicado evaluaciones de sesgo propias del empaquetado.
- El contexto maximo de 131.072 tokens es el del modelo base; no se documenta un test especifico de calidad a contexto largo tras cuantizar.
- Los datos de fidelidad KL se miden sobre texto en ingles y coreano; no se publican mediciones equivalentes para espanol ni para el resto de idiomas soportados.
- Soporte multilingue limitado a los ocho idiomas declarados (en, de, fr, it, pt, hi, es, th).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Benchmark detallado: BENCHMARKS.md (referenciado en el repo de Hugging Face)
