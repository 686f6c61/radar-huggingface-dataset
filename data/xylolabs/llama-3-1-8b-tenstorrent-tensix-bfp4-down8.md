# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 es una version cuantizada de meta-llama/Llama-3.1-8B redistribuida por Xylolabs exclusivamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Los pesos se almacenan como mosaicos Tensix empaquetados (`packed`) con una precision por carpeta: la variante BFP4 usa `bfloat4_b` para atencion y gate/up del MLP, `bfloat8_b` para el down del MLP y `bf16` para el resto (6,985 GB empaquetados, KL media 0,03860); la variante BFP8 usa `bfloat8_b` en atencion y MLP con `bf16` en el resto (9,535 GB, KL media 0,00095). La KL se mide sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano.

El modelo hereda la arquitectura y las capacidades del Llama 3.1 8B original (transformer denso, 8B parametros, ventana de 128.000 tokens, soporte multilingue en ocho idiomas) pero no se ejecuta con `transformers` estandar ni con llama.cpp: requiere el stack `tt-metal`/`ttnn` mediante `tensix-runner`. Su relevancia es practica: permite desplegar un 8B en hardware Tenstorrent con 79,8 W en un chip Blackhole (2.767,92 tok/s en prefill pp512 y 57,48 tok/s en decodificacion tg128) y escalar a 4 chips con 8.649,45 tok/s de prefill y 124,96 tok/s en regimen estable.

La licencia es la Llama 3.1 Community License, con las obligaciones de atribucion y politica de uso aceptable que impone a cualquier derivado, y las modificaciones se documentan en `NOTICE`. El proyecto es comunitario e independiente, sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B) con cuantizacion en bloque de punto flotante (BFP) por capa |
| Parametros totales | 8B (modelo base meta-llama/Llama-3.1-8B); el recuento del repo no esta verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del Llama 3.1 8B base) |
| Tipos de cuantizacion | `bfloat4_b` + `bfloat8_b` + `bf16` (carpeta `bfp4-packed`); `bfloat8_b` + `bf16` (carpeta `bfp8-packed`) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | Mosaicos Tensix empaquetados (repo safetensors/packed); incluye script de desempaquetado a BF16 con `tensix-bfp-gptq` |
| Tamano del repo | 14,4 GB (paquete completo con ambas carpetas); 6,985 GB (bfp4-packed) y 9,535 GB (bfp8-packed) empaquetados |
| Hardware objetivo | Tenstorrent Tensix: Wormhole y Blackhole (probado en TT-QuietBox 2, p300c con limite de placa de 180 W) |
| Software requerido | TT-NN 0.83.0, `tt-metal`, `ttnn`, `tt-forge`, `tensix-runner` |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B sin cambios estructurales: transformer denso basado en atencion con RoPE, normalizacion RMSNorm, activacion SwiGLU en el MLP y atencion grouped-query (GQA). La capa diferencial de este repo es la cuantizacion: BFP en bloque sobre mosaicos Tensix, con precision granular por parametro. En la carpeta `bfp4-packed`, las proyecciones de atencion y las matrices gate/up del MLP usan `bfloat4_b`, la proyeccion down del MLP usa `bfloat8_b` y el resto de tensores permanece en `bf16`; este tensor "Down8" es el que da nombre variante y penaliza menos la fidelidad numerica que cuantizar todo el MLP a 4 bits. En `bfp8-packed`, atencion y MLP completos usan `bfloat8_b`, con el resto en `bf16`.

La calibracion y cuantizacion se realizaron con `tensix-bfp-gptq` (proyecto de Xylolabs), que empaqueta los pesos en el formato de mosaico que consumen los nucleos Tensix via `ttnn`. No hay informacion en la model card sobre datos de preentrenamiento, fase de RLHF/DPO ni ajuste adicional: el autor indica que son pesos cuantizados del modelo base y no documenta reentrenamiento. La fidelidad se reporta como divergencia KL media de 0,03860 (BFP4) y 0,00095 (BFP8) sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano; en las configuraciones 1c, 2c y BFP4 4c la decodificacion greedy-32 coincide con `transformers` 32/32 con un minimo de correlacion PCC por capa de 0,999978.

## Capacidades

- Generacion de texto y finalizacion de prompts en el pipeline `text-generation`.
- Razonamiento y conversacion multi-turno dentro de la ventana de 128.000 tokens del modelo base.
- Generacion de codigo y matematicas (capacidades heredadas de Llama 3.1 8B).
- Soporte multilingue en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Atencion grouped-query (GQA) con 8 cabezas KV, con impacto directo en el trafico de memoria en decodificacion.
- Ejecucion en decodificacion trazada simple (MTP desactivado), por lo que no hay aceleracion por decodificacion especulativa en las cifras publicadas.
- Desempaquetado a BF16 para reutilizar los pesos en otros entornos, mediante `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking en esta model card; se desconocen si se conservan las utilidades del base y si funcionan sobre `tensix-runner`.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en Wormhole/Blackhole con `tensix-runner`. La carpeta `bfp4-packed` reduce el peso a 6,985 GB y mantiene 57,48 tok/s en un chip Blackhole, lo que encaja en placas con presupuesto de 80 W aproximadamente.
- Servicio de chat con baja latencia: la configuracion de 4 chips Blackhole alcanza 124,96 tok/s en decodificacion estable con batch 1, suficiente para atender usuarios interactivos sin batching complejo.
- Procesado de documentos largos: la ventana de 128.000 tokens permite resumir, extraer datos o seguir instrucciones sobre contratos, informes y ficheros tecnicos, con un prefill de 2.767,92 tok/s por chip que reduce el tiempo hasta el primer token.
- Generacion de codigo en asistentes IDE: el modelo es utilizable como completador y explicador de codigo; para produccion habria que validar aparte herramientas de tool calling, no documentadas en esta ficha.
- Multilingue europeo e indico: los ocho idiomas cubren espanol, frances, aleman, italiano, portugues, hindi y tailandes, lo que permite atender usuarios de distintos mercados con un unico despliegue.
- Evaluacion y prototipado de cuantizacion BFP: la pareja `bfp4-packed`/`bfp8-packed` permite medir el compromiso precision-energia (1,101 frente a 1,564 J/token en 1 chip) con referencia de KL media publicada.
- Investigacion sobre NPU no-GPU: util para reproducir experimentos de decodificacion trazada, PCC por capa y escalado tensor-parallel (1, 2 y 4 chips) sobre `ttnn`.

## Benchmarks y rendimiento

Mediciones publicadas en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada simple, MTP desactivado):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| bfp8-packed | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| bfp4-packed | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| bfp8-packed | 2 | 4.963,78 | 88,21 | 79,77 | 92,75 | 153,8 | 1,659 |
| bfp4-packed | 4 | 8.649,45 | 118,14 | 105,50 | 124,96 | 236,7 | 1,894 |
| bfp8-packed | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Fidelidad frente a `transformers`: KL media de 0,03860 (BFP4) y 0,00095 (BFP8) sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano; decodificacion greedy-32 coincidente 32/32 en 1c, 2c y BFP4 4c con PCC minimo por capa de 0,999978. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en sentido estricto; el modelo corre en memoria de los nucleos Tensix, no en GPU. Los pesos empaquetados ocupan 6,985 GB (BFP4) y 9,535 GB (BFP8); el repo completo suma 14,4 GB.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole; las cifras publicadas corresponden a TT-QuietBox 2 con chips Blackhole p300c limitados a 180 W por placa.
- Configuraciones validadas: 1, 2 y 4 chips con paralelismo tensorial; el repo indica que 1c y 2c tienen datos mas estables (en 4c las cifras y el orden de rendimiento entre BFP4 y BFP8 se invierten respecto a 1c).
- No cabe en GPU de consumo: el formato empaquetado de mosaicos Tensix no es ejecutable por CUDA, ROCm ni llama.cpp. La unica via alternativa es desempaquetar a BF16 con `tensix-bfp-gptq` (por defecto 14,4 GB en BF16 para el modelo de 8B).
- Despliegue: `tensix-runner` sobre `ttnn`/`tt-metal` 0.83.0; descarga con `hf download ... --include "bfp4-packed/*"`. No hay soporte documentado de vLLM, TGI, Ollama ni llama.cpp.
- Potencia y eficiencia: 79,8 W y 1,101 J/token en 1 chip BFP4; 236,7 W y 1,894 J/token en 4 chips BFP4. El escalado a 4 chips mejora throughput de prefill (3,1x en BFP4) pero degrada J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Rendimiento documentado | Licencia |
|---|---:|---:|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix (este) | 8B | 128.000 | Tenstorrent Wormhole/Blackhole | Hasta 8.649 tok/s prefill y 124,96 tok/s steady en 4 chips; KL 0,00095-0,03860 | Llama 3.1 |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128.000 | GPU/CPU convencional | No disponible en esta ficha | Llama 3.1 |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8B | 128.000 | GPU/CPU convencional | No disponible en esta ficha | Llama 3.1 |
| Llama-3.1-8B cuantizado con GPTQ/AWQ en formato GPU | 8B | 128.000 | NVIDIA/AMD GPU | No disponible en esta ficha | Llama 3.1 |

No se han encontrado en la informacion proporcionada modelos comparables con cuantizacion BFP y empaquetado Tensix; el resto de alternativas solo difieren en el formato de cuantizacion y el backend de ejecucion, y no hay cifras directas comparables.

## Limitaciones y advertencias

- El repositorio guarda los pesos en mosaicos Tensix empaquetados; no cargan en `transformers`, llama.cpp ni vLLM sin pasar antes por `tensix-bfp` para desempaquetar a BF16, lo que invalida el ahorro de memoria.
- Las cifras de rendimiento son de batch 1 con decodificacion trazada simple (MTP desactivado); un servidor con batching alto y decodificacion especulativa se comportaria de forma distinta y no hay datos publicados para esos casos.
- La variante BFP4 tiene KL media 0,03860, unos 40x mayor que BFP8 (0,00095); en confirmacion de conocimiento o extraccion sensible a pequenos matices conviene validar con la variante BFP8.
- El modelo base puede alucinar, reproducir sesgos de entrenamiento y fallar en idiomas fuera de los ocho soportados (en, de, fr, it, pt, hi, es, th). Llama 3.1 8B no es el modelo Llama 3.1 Instruct, por lo que su alineacion conversacional es limitada.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking; hay que verificar antes de integrarlo en pipelines agenticos.
- La licencia Llama 3.1 Community impone atribucion ("Built with Llama"), obligaciones sobre trabajos derivados y la Acceptable Use Policy; debe revisarse antes de uso comercial.
- En 4 chips BFP4 el throughput de decodificacion steady (124,96 tok/s) es menor que en 2 chips BFP4 en algunos entornos medidos; el propio repo advierte de que las cifras a 4 chips y BFP8 tienen menos validacion.
- Proyecto comunitario independiente: no hay respaldo, soporte ni afiliacion oficial de Tenstorrent Inc. ni de Meta.
- No se puede inferir el tamano de memoria en tiempo de ejecucion a partir del recuento de parametros del repo; cualquier calculo de VRAM exige medir el uso real de memoria Tensix.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.1-8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Utilidad de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del repo: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8/blob/main/BENCHMARKS.md
