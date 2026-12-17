# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 es una version cuantizada de meta-llama/Llama-3.1-8B publicada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (Wormhole y Blackhole). Los pesos se almacenan como tiles Tensix empaquetados, con una precision por carpeta, y se distribuyen en dos variantes: BFP4 (atención y gate/up del MLP en `bfloat4_b`, down del MLP en `bfloat8_b`, resto en `bf16`) y BFP8 (atención y MLP en `bfloat8_b`, resto en `bf16`).

El modelo resuelve la necesidad de ejecutar Llama 3.1 8B sobre aceleradores Tenstorrent con formatos de bloque flotante nativos (block floating point), evitando conversiones a formatos de proposito general. La relevancia actual radica en que Tenstorrent esta desplegando hardware Wormhole y Blackhole en estaciones de trabajo y servidores, y este tipo de checkpoints permite inferencia de baja precision con perdida de calidad medida (KL medio de 0,03860 en BFP4 y 0,00095 en BFP8 frente a BF16).

El checkpoint mantiene la arquitectura y el contexto del modelo base Llama 3.1 8B (128 000 tokens de contexto, 8 idiomas oficiales) y se publica bajo licencia Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos empaquetados en tiles Tensix |
| Parametros totales | 8B (heredados del modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.1 8B; no reespecificada en la model card) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b`; resto en `bf16` |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ, segun el repositorio `tensix-bfp-gptq`) de Llama 3.1 8B, un transformer decoder-only denso con atención por grupos (GQA) y RoPE. No se ha reentrenado el modelo base: la model card no reporta datos de entrenamiento adicionales, RLHF ni DPO propios. La innovacion tecnica reside en el formato de almacenamiento: los pesos se empaquetan en tiles Tensix con precisiones de bloque flotante (`bfloat4_b` y `bfloat8_b`), lo que permite a las NPU Tensix operar directamente sobre esos formatos sin descompresion intermedia.

La variante BFP4 aplica `bfloat4_b` a las proyecciones de atención y a gate/up del MLP, y `bfloat8_b` a la proyeccion down del MLP, dejando el resto en `bf16`. La variante BFP8 usa `bfloat8_b` en atención y MLP. La evaluacion de calidad se midio como divergencia KL frente a BF16 sobre 8 184 posiciones de WikiText-2 test y Wikipedia en coreano (texto plano): 0,03860 para BFP4 y 0,00095 para BFP8.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento y comprension de lenguaje heredados de Llama 3.1 8B.
- Generacion de codigo y matematicas (capacidades del modelo base, no revalidadas en la model card).
- Soporte de tool calling y function calling segun la plantilla de Llama 3.1.
- Uso en pipelines de agentes multi-paso (capacidad del modelo base; no se documenta en la model card).
- Inferencia en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0.
- Desempaquetado a BF16 para inspeccion o conversion mediante `tensix-bfp-gptq`.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Inferencia de baja latencia en estaciones de trabajo Tenstorrent: el checkpoint BFP4 permite ejecutar Llama 3.1 8B en una unica NPU Blackhole p300c con 57,48 tok/s en decodificacion (tg128) y 2 767,92 tok/s en prefill (pp512), con un consumo de 79,8 W y 1,101 J/token.
- Servicio multi-usuario con paralelismo tensorial: con 2 chips Blackhole en TP2, la variante BFP4 alcanza 98,83 tok/s en tg128 y 106,74 tok/s sostenidos, adecuado para atender varias peticiones concurrentes en un nodo TT-QuietBox 2.
- Despliegue con restricciones energeticas: el consumo de 79,8-84,4 W por chip y 1,1-1,56 J/token hace viable la inferencia en entornos con presupuesto termico o electrico limitado.
- Evaluacion de calidad de cuantizacion: investigadores pueden comparar BFP4 (KL 0,03860) y BFP8 (KL 0,00095) frente a BF16 sobre WikiText-2 y otros corpus para decidir el compromiso precision/rendimiento.
- Prototipado en hardware Tenstorrent: desarrolladores que integran `tt-metal`, `ttnn` o `tt-forge` pueden usar el checkpoint como referencia funcional de Llama 3.1 8B en Wormhole y Blackhole.
- Generacion de texto multilingue: el modelo conserva los ocho idiomas de Llama 3.1, lo que permite tareas de traduccion, resumen o atencion al cliente en espanol, frances, aleman, italiano, portugues, hindi y tailandes.
- Recuperacion de conocimiento y resumen de documentos largos: el contexto de 128 000 tokens del modelo base permite procesar documentos extensos, siempre que el runtime de Tenstorrent soporte la longitud completa.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de cuantizacion y de rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W por placa, batch 1, decodificacion trazada sin MTP):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) | KL medio vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2 767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 | 0,03860 |
| `bfp8-packed/` | 1 | 3 594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 | 0,00095 |
| `bfp4-packed/` | 2 | 2 988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 | 0,03860 |
| `bfp8-packed/` | 4 | 7 014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 | 0,00095 |

Las mediciones se realizaron con `tensix-runner` (commits `ce67aea` para 1 chip, `f80b900` para 2 chips TP2 y `c8ea506` para 4 chips TP4) y `tensix-kernels` `02d7470` sobre TT-NN 0.83.0. En configuracion de 1 y 2 chips, la decodificacion greedy de 32 tokens coincide con `transformers` (32/32) y la PCC por capa es mayor o igual a 0,999978.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole); no es un checkpoint para GPU NVIDIA o AMD sin conversion previa.
- Tamano empaquetado: 6,985 GB para `bfp4-packed/` y 9,535 GB para `bfp8-packed/`; el repositorio completo ocupa 14,4 GB.
- Configuracion minima: 1 chip Blackhole p300c para ambas variantes; el modelo cabe en una unica NPU.
- Escalado: 2 chips en TP2 para BFP4 y 4 chips en TP4 para BFP8, segun las mediciones publicadas.
- VRAM en GPU: no disponible; el checkpoint esta empaquetado en tiles Tensix y no se distribuye en formatos GGUF, AWQ o GPTQ estandar.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; despaquetado a BF16 con `tensix-bfp-gptq` para inspeccion o conversion. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (57,48-105,97 tok/s en decodificacion segun chips y variante; 2 767,92-7 014,75 tok/s en prefill).
- Consumo: 79,8-224,1 W segun configuracion; 1,101-2,147 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8 (este) | 8B | 128 000 (heredado) | Tiles Tensix BFP4/BFP8 | Tenstorrent Wormhole/Blackhole | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B | 8B | 128 000 | BF16 safetensors | GPU/CPU | Llama 3.1 Community |
| Llama-3.1-8B en GGUF (p. ej. Q4_K_M) | 8B | 128 000 | GGUF 4 bits | CPU/GPU consumer | Llama 3.1 Community |
| Llama-3.1-8B en GPTQ/AWQ | 8B | 128 000 | 4/8 bits | GPU NVIDIA/AMD | Llama 3.1 Community |

La diferencia principal frente a las alternativas es el formato de pesos y el hardware: este checkpoint solo es directamente ejecutable en NPU Tenstorrent, mientras que GGUF, GPTQ y AWQ apuntan a CPU y GPU. El rendimiento en tok/s no es comparable entre plataformas con los datos disponibles.

## Limitaciones y advertencias

- El checkpoint esta empaquetado en tiles Tensix: no puede cargarse directamente con `transformers`, vLLM, llama.cpp u Ollama sin despaquetar a BF16 con `tensix-bfp-gptq`.
- La variante BFP4 introduce una divergencia KL media de 0,03860 frente a BF16, notablemente mayor que la de BFP8 (0,00095); en tareas sensibles a precision conviene evaluar BFP8.
- La evaluacion de calidad cubre 8 184 posiciones de WikiText-2 test y Wikipedia en coreano; no se reportan benchmarks de tareas (MMLU, HumanEval, GSM8K) ni evaluaciones multilingues completas.
- El recuento de parametros no esta verificado en el repositorio; el tamano de 8B se infiere del modelo base.
- No se documenta soporte de contexto largo (128 000 tokens) en el runtime de Tenstorrent; las mediciones publicadas usan d4096 como maximo.
- Riesgo de alucinacion y sesgos heredados de Llama 3.1 8B; no se han realizado evaluaciones de seguridad especificas sobre el checkpoint cuantizado.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: el uso comercial esta permitido con condiciones (atribucion, limites de usuarios mensuales para titulares de licencia, politica de uso aceptable).
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las mediciones de rendimiento corresponden a commits concretos de `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0; versiones distintas pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia (tensix-runner): https://github.com/XylolabsInc/tensix-runner
- Kernels (tensix-kernels): https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8/blob/main/BENCHMARKS.md
- Licencia Llama 3.1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8/blob/main/LICENSE
- Politica de uso aceptable: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4-Down8/blob/main/USE_POLICY.md
