# Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix

## Resumen

Cosmos3-Nano-Tenstorrent-Tensix es una version cuantizada del backbone de texto de nvidia/Cosmos3-Nano, empaquetada en tiles Tensix para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es hacer viable la inferencia de un modelo de la familia Cosmos 3 sobre hardware Tensix mediante cuantizacion en bloque en punto flotante (block floating point, BFP).

El repositorio contiene unicamente la torre de generacion de texto: se excluyen el encoder de vision, el VAE de video y el tokenizer de audio del modelo base. Se ofrecen dos variantes empaquetadas, una con atencion y MLP en `bfloat4_b` (6,409 GB) y otra con atencion y MLP en `bfloat8_b` (9,881 GB), manteniendo el resto en `bf16`. La relevancia actual radica en que demuestra un pipeline completo de cuantizacion GPTQ adaptado a BFP y al formato de tiles de Tensix, con metricas de fidelidad frente a BF16 y de rendimiento reales sobre un TT-QuietBox 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto de nvidia/Cosmos3-Nano; inicializacion identificada por NVIDIA como Qwen3-VL-8B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` en atencion y MLP (block floating point); resto en `bf16` |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | OpenMDW-1.1 (con terminos Apache 2.0 heredados del upstream Qwen) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`); desempaquetado a `bf16` mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ con cuantizacion en bloque en punto flotante) del backbone de texto de nvidia/Cosmos3-Nano. Las capas de atencion y MLP se almacenan en `bfloat4_b` o `bfloat8_b`, mientras que el resto de los tensores permanece en `bf16`. Los pesos se empaquetan en tiles Tensix compatibles con tt-metal y TT-NN, lo que permite cargarlos directamente en Wormhole y Blackhole sin conversion en tiempo de ejecucion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica principal es el pipeline de cuantizacion BFP especifico para Tensix: el repositorio `tensix-bfp-gptq` implementa GPTQ sobre bloques BFP y el empaquetado en tiles, y se evalua la fidelidad mediante divergencia KL frente a BF16 sobre 16.272 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como con plantilla de chat. La variante BFP8 alcanza una KL media de 0,00078 y la BFP4 de 0,03028. La decodificacion codiciosa de 32 tokens coincide con transformers en 32/32 para BFP4 y 31+1/32 para BFP8, con PCC por capa >= 0,999989.

## Capacidades

- Generacion de texto autoregresiva en el backbone de Cosmos3-Nano, orientada a inferencia en NPU Tensix.
- Razonamiento y generacion de codigo heredados del modelo base (no se documentan evaluaciones especificas en la model card).
- Soporte de plantilla de chat: la evaluacion KL incluye posiciones con chat template, lo que indica que el tokenizer y la plantilla del base se conservan.
- Capacidades multilingues parciales: la evaluacion cubre ingles y coreano; no hay lista oficial de idiomas.
- No incluye vision, video ni audio: el encoder de vision, el VAE de video y el tokenizer de audio del modelo base estan excluidos del paquete.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia de bajo consumo en TT-QuietBox 2: con la variante BFP4 se obtienen 84,71 tok/s sostenidos con 83,1 W y 0,981 J/token en un solo chip Blackhole p300c, lo que permite desplegar generacion de texto en entornos con limite de potencia de 180 W por placa.
- Servicio de chat en ingles y coreano: la evaluacion KL con chat template y sobre Wikipedia en coreano respalda el uso en asistentes conversacionales en esos dos idiomas, siempre que se acepte la perdida de fidelidad de la cuantizacion BFP4 (KL 0,03028).
- Prototipado de pipelines Tensix: el paquete sirve como referencia para integrar modelos grandes en tt-metal y TT-NN mediante `tensix-runner` y `tensix-kernels`, con kernels ya validados frente a transformers.
- Evaluacion de cuantizacion BFP: los dos niveles (BFP4 y BFP8) permiten comparar en produccion el compromiso entre tamano (6,409 GB frente a 9,881 GB), latencia (80,96 frente a 51,16 tok/s en tg128) y fidelidad (KL 0,03028 frente a 0,00078).
- Desempaquetado a BF16 para inspeccion o reutilizacion: el comando `tensix_bfp.packed unpack` convierte los tiles empaquetados a `bf16`, util para auditar pesos o migrar a otro runtime.
- Prefill de contexto en lote: con 4.247,49 tok/s de prefill pp512 en BFP4, el modelo es adecuado para procesar prompts largos en aplicaciones por lotes donde la fase de prefill domina el coste.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp4-packed/` | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 | 0,03028 |
| `text-bfp8-packed/` | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 | 0,00078 |

Fidelidad: KL calculada sobre 16.272 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. La coincidencia greedy-32 frente a transformers es de 32/32 en BFP4 y 31+1/32 en BFP8, con PCC por capa >= 0,999989. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las mediciones publicadas son sobre un TT-QuietBox 2 con un chip Blackhole p300c y limite de placa de 180 W.
- Tamano en disco: 6,409 GB para `text-bfp4-packed/` y 9,881 GB para `text-bfp8-packed/` (tamano total del repo: 13,8 GB).
- No cabe en GPU consumer: el formato de pesos son tiles Tensix empaquetados, no tensores estandar; la ejecucion requiere tt-metal/TT-NN, no CUDA.
- Despliegue: `tensix-runner` (commit `ce67aea`) con `tensix-kernels` (commit `02d7470`) sobre TT-NN 0.83.0; descarga con `hf download` filtrando por carpeta.
- No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: ver tabla de benchmarks (84,71 tok/s sostenidos en BFP4, 53,98 tok/s en BFP8, con 0,981 y 1,483 J/token respectivamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|---|
| Xylolabs Cosmos3-Nano-Tenstorrent-Tensix (BFP4) | no disponible | no disponible | tiles Tensix BFP4/BF16 | Tenstorrent Wormhole/Blackhole | OpenMDW-1.1 + Apache 2.0 upstream | 84,71 tok/s sostenidos, KL 0,03028 |
| Xylolabs Cosmos3-Nano-Tenstorrent-Tensix (BFP8) | no disponible | no disponible | tiles Tensix BFP8/BF16 | Tenstorrent Wormhole/Blackhole | OpenMDW-1.1 + Apache 2.0 upstream | 53,98 tok/s sostenidos, KL 0,00078 |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | safetensors BF16 | GPU NVIDIA | OpenMDW-1.1 | no disponible en esta ficha |
| Qwen3-VL-8B-Instruct (upstream de inicializacion) | ~8B (segun nombre) | no disponible | safetensors | GPU NVIDIA | Apache 2.0 | no disponible en esta ficha |

No se dispone de datos suficientes para comparar con otras cuantizaciones BFP para Tensix ni con alternativas de la misma categoria en NPU.

## Limitaciones y advertencias

- Solo texto: se excluyen el encoder de vision, el VAE de video y el tokenizer de audio del modelo base, por lo que no reproduce las capacidades multimodales de Cosmos3-Nano.
- La variante BFP4 introduce una divergencia notable frente a BF16 (KL media 0,03028 frente a 0,00078 en BFP8); en tareas sensibles a la fidelidad conviene usar BFP8 o validar con evaluaciones propias.
- La evaluacion de fidelidad se limita a WikiText-2 e Wikipedia en coreano; no hay cobertura documentada de otros idiomas, dominios tecnicos ni tareas de codigo o matematicas.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de factualidad ni de seguridad.
- Licencia OpenMDW-1.1 con terminos Apache 2.0 heredados de Qwen3-VL-8B; es necesario revisar `LICENSE`, `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Dependencia fuerte de versiones concretas: las mediciones se obtuvieron con `tensix-runner` `ce67aea`, `tensix-kernels` `02d7470` y TT-NN 0.83.0; otras versiones pueden alterar el rendimiento o la correccion.
- Proyecto comunitario independiente, sin afiliacion, respaldo ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio de cuantizacion BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Paper de Cosmos 3 (referencia a Qwen3-VL-8B en Tabla 2): https://arxiv.org/html/2606.02800v2#S2.T2
- Upstream Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Benchmarks detallados: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
