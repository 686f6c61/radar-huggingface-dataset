# Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 es una cuantizacion comunitaria del backbone de texto de nvidia/Cosmos3-Nano, empaquetada en tiles Tensix para aceleradores Tenstorrent (Wormhole y Blackhole). La publica Xylolabs como proyecto independiente no afiliado a Tenstorrent Inc. y no incluye el resto del stack multimodal del modelo base: la torre de generacion, el codificador de vision, el VAE de video y el tokenizador de audio quedan excluidos.

El artefacto ofrece dos variantes en punto flotante de bloque: BFP4 (capas de atencion y MLP en `bfloat4_b`, resto en `bf16`, 6,409 GB empaquetados) y BFP8 (atencion y MLP en `bfloat8_b`, resto en `bf16`, 9,881 GB). Segun la model card, la divergencia media respecto a BF16 medida como KL es de 0,03028 para BFP4 y 0,00078 para BFP8 sobre 16.272 posiciones de WikiText-2 y Wikipedia en coreano.

Su relevancia es de nicho pero concreta: permite ejecutar el backbone de texto de Cosmos3-Nano sobre hardware Tenstorrent con kernels propios (`tensix-runner`, `tensix-kernels`) en lugar de GPU NVIDIA, con metricas publicadas de prefill, decode, potencia y energia por token en Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto del modelo base; detalles de capas no disponibles) |
| Parametros totales | no disponible (el recuento del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); capas no cuantizadas en `bf16` |
| Idiomas soportados | no disponible (la evaluacion KL incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | OpenMDW-1.1, con terminos Apache 2.0 heredados de Qwen3-VL-8B |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`) |
| Tamano del repositorio | 13,8 GB |
| Modelo base | nvidia/Cosmos3-Nano (relacion: quantized) |
| Libreria | transformers |
| Pipeline | text-generation |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del backbone de texto de Cosmos3-Nano, no un modelo entrenado desde cero. La cuantizacion emplea punto flotante de bloque (`bfloat4_b` y `bfloat8_b`) aplicada a las capas de atencion y MLP, mientras que el resto de tensores permanece en `bf16`. Los pesos se reorganizan y empaquetan en tiles Tensix para su ejecucion con TT-NN y tt-metal.

NVIDIA identifica Qwen3-VL-8B (Apache 2.0, Qwen Team en Alibaba Cloud) como fuente de inicializacion en la Tabla 2 de Cosmos 3, por lo que los terminos Apache 2.0 heredados aplican junto a OpenMDW-1.1. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card menciona MTP (multi-token prediction) como funcion desactivada en las pruebas de decode trazado.

## Capacidades

- Generacion de texto autoregresiva en modo base, con soporte de plantilla de chat (la evaluacion KL incluye prompts con y sin plantilla de chat).
- Ejecucion nativa sobre NPU Tenstorrent Tensix mediante TT-NN, tt-metal y los repositorios `tensix-runner` y `tensix-kernels`.
- Dos niveles de precision seleccionables: BFP4 para mayor velocidad y menor huella, BFP8 para mayor fidelidad numerica.
- Desempaquetado a `bf16` mediante `tensix_bfp.packed unpack` para inspeccion o reutilizacion fuera del formato empaquetado.
- No incluye vision, video, audio ni torre de generacion: es exclusivamente el backbone de texto.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues declaradas: no disponible.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: desplegar el backbone en Wormhole o Blackhole usando `tensix-runner` con los kernels empaquetados, evitando dependencias de CUDA.
- Evaluacion de cuantizacion en punto flotante de bloque: comparar BFP4 frente a BFP8 con la metrica KL publicada (0,03028 frente a 0,00078) para decidir el compromiso precision/rendimiento en un pipeline propio.
- Servicio de chat de baja latencia en un TT-QuietBox 2: con BFP4 en un solo chip se miden 4.247,49 tok/s de prefill (pp512) y 80,96 tok/s de decode (tg128) a 83,1 W, lo que permite atender cargas interactivas con un presupuesto energetico de 0,981 J/tok.
- Despliegue con restriccion energetica: la variante BFP4 consume 0,981 J/tok frente a 1,483 J/tok de BFP8, adecuada para entornos donde la potencia por token es el criterio principal.
- Investigacion en formatos Tensix: usar los tiles empaquetados como referencia para desarrollar o validar kernels propios de atencion y MLP en `bfloat4_b`/`bfloat8_b`.
- Integracion como componente de texto en un stack multimodal propio: al estar excluidos el VAE de video y el codificador de vision, el backbone puede combinarse con otros modulos en una arquitectura definida por el usuario.
- Validacion de fidelidad numerica: la coincidencia greedy-32 frente a transformers (32/32 en BFP4, 31+1/32 en BFP8, PCC por capa >= 0,999989) sirve como test de regresion al portar el modelo a nuevo hardware.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP, tensix-runner `ce67aea`, tensix-kernels `02d7470`, TT-NN 0.83.0):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp4-packed/` | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| `text-bfp8-packed/` | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |

Fidelidad respecto a BF16 (KL media sobre 16.272 posiciones de WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat):

| Variante | Capas cuantizadas | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4 | Atencion y MLP en `bfloat4_b` | 6,409 | 0,03028 |
| BFP8 | Atencion y MLP en `bfloat8_b` | 9,881 | 0,00078 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole; las metricas publicadas corresponden a un Blackhole p300c en un TT-QuietBox 2 con un solo chip.
- VRAM: no aplica, el modelo no esta pensado para GPU NVIDIA; no se dispone de estimaciones de memoria para GPU.
- Huella en disco: 6,409 GB para BFP4 y 9,881 GB para BFP8 empaquetados; el repositorio completo ocupa 13,8 GB.
- Consumo: 83,1 W con BFP4 y 80,1 W con BFP8 en las condiciones medidas, con limite de placa de 180 W.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download` y desempaquetado a `bf16` con `tensix_bfp.packed unpack`.
- Throughput medido: 4.247,49 tok/s de prefill y 80,96 tok/s de decode (tg128) con BFP4; 3.492,79 tok/s de prefill y 51,16 tok/s de decode con BFP8.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 (este) | no disponible | no disponible | 80,96 tok/s decode tg128 en 1 chip Blackhole; KL 0,03028 a BF16 | OpenMDW-1.1 + Apache 2.0 heredado | Hugging Face, 110 descargas |
| Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP8 | no disponible | no disponible | 51,16 tok/s decode tg128 en 1 chip Blackhole; KL 0,00078 a BF16 | OpenMDW-1.1 + Apache 2.0 heredado | Hugging Face |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | no disponible | OpenMDW-1.1 | Hugging Face |
| Qwen3-VL-8B-Instruct (fuente de inicializacion segun NVIDIA) | 8B (denominacion del modelo) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma categoria en hardware Tenstorrent no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria: no esta afiliada, respaldada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Solo contiene el backbone de texto: quedan excluidos la torre de generacion, el codificador de vision, el VAE de video y el tokenizador de audio, por lo que no reproduce las capacidades multimodales de Cosmos3-Nano.
- La variante BFP4 introduce una divergencia media de KL de 0,03028 frente a BF16, aproximadamente 39 veces mayor que BFP8; en tareas sensibles a la precision conviene validar la salida antes de usarla en produccion.
- En BFP4 la coincidencia greedy-32 con transformers es de 32/32, pero en BFP8 es de 31+1/32, lo que indica que la coincidencia exacta no esta garantizada en todos los casos.
- Las metricas de rendimiento se obtuvieron con batch 1 y decode trazado sin MTP; el throughput con lotes mayores o con MTP activado no esta documentado.
- No hay datos publicados sobre sesgos, riesgo de alucinacion, longitud de contexto efectiva ni cobertura de idiomas; la evaluacion de fidelidad solo cubre ingles y coreano.
- Licencia OpenMDW-1.1 con terminos Apache 2.0 heredados de Qwen3-VL-8B: es necesario revisar `LICENSE`, `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de un uso comercial.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano real del modelo ni requisitos de memoria.
- Depende de versiones concretas del stack (TT-NN 0.83.0, commits especificos de `tensix-runner` y `tensix-kernels`); cambios de version pueden alterar el rendimiento o la correccion numerica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Cosmos 3 (Tabla 2): https://arxiv.org/html/2606.02800v2#S2.T2
- Licencia upstream Qwen3-VL-8B: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia upstream incluida en el repo: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
