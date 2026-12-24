# Xylolabs/clef-Tenstorrent-Tensix-BFP4

## Resumen
clef-Tenstorrent-Tensix-BFP4 es una cuantizacion en formato block-floating-point (BFP) de Cloudflare/clef preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante la pila tt-metal/ttnn. El modelo base es un clasificador de texto (pipeline text-classification, etiquetado como decision-model) entrenado para inglés y coreano.

La propuesta resuelve un problema de despliegue: llevar un modelo de decision de gran huella de memoria a NPUs Tensix con precision reducida sin degradar materialmente la distribucion de salida. Los pesos del MLP se empaquetan en `bfloat4_b`, la atencion y DeltaNet en `bfloat8_b` y el resto en `bf16`, con una KL media de 0,00939 frente a BF16. El repo ocupa 23,4 GB y solo está empaquetado para inferencia (no se infiere tamano de pesos a partir del recuento de parámetros sin verificar ni se estima VRAM).

El activo resultante está optimizado para el modelo **Cloudflare/clef** en formato **BFP/Tensix** (`bfp4-packed/`), no en safetensors clásico; el repo declara `safetensors` en sus tags pero el artefacto principal de ejecución son tiles en BFP. Aunque el tag es `text-classification`, la model card describe la ejecución de prompts con `tensix-runner` como modelo generativo de decisión; la documentación del autor es la fuente de verdad para el uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decision (base Cloudflare/clef) con atencion (con DeltaNet) y MLP; empaquetado en tensix BFP (`bfloat4_b`/`bfloat8_b`/`bf16`) |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no aplica |
| Longitud de contexto | 16,384 tokens (maximo documentado en KL con registros de hasta 16,384 tokens; el modelo base puede soportar funciones de contexto) |
| Tipos de cuantizacion | Block-floating-point (`bfloat4_b` para MLP, `bfloat8_b` para atencion/DeltaNet, `bf16` para el resto), formateado como tiles Tensix empaquetados |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 (misma que el modelo base y el codigo de Cloudflare) |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (convertibles a BF16 via `tensix_bfp.packed unpack`); tags de repo safetensors |

## Arquitectura y entrenamiento
La model card describe una arquitectura compuesta por atencion (con DeltaNet) y bloques MLP, cuantizados agresivamente: `bfloat4_b` para MLP, `bfloat8_b` para atencion y DeltaNet, y resto en `bf16`. Los pesos se empaquetan como tiles nativos de Tensix para eliminar cargas de conversión en el dispositivo.

La cuantizacion es de tipo BFP post-entrenamiento (BFP-GPTQ/empaquetado de Xylolabs), medida con KL media de 0,00939 frente a BF16 sobre 44 registros (55 preguntas, 152 a 16,384 tokens). Se reporta coincidencia greedy-32 con transformers (`32/32`) y PCC por capa ≥ 0,999992 entre 1, 2 y 4 chips Blackhole. No hay datos del preentrenamiento del modelo base (tokens, dataset, RLHF/DPO) en la información proporcionada.

## Capacidades
- Clasificacion de texto y decisiones sobre preguntas/opciones propuestas (pipeline `text-classification`, modelo de decision).
- Generacion de texto mediante `tensix-runner` (ejecución de prompts en Tensix).
- Atencion con soporte de contexto largo (registros documentados hasta 16,384 tokens; funcionalidades de contexto efectivo no detalladas).
- Comportamiento tipo "pregunta con opciones" evaluado con distribuciones sobre opciones permitidas (KL de opciones).
- Multilingue limitado: ingles y coreano.
- Ejecucion en Blackhole y Wormhole vía tt-metal/ttnn (Kernels en `tensix-kernels` 2026-12-14, TT-NN 0.83.0).
- Inferencia con paralelismo de dispositivo (1, 2 y 4 chips reportados).
- Desempaquetado a BF16 para uso en transformers/CPU-GPU (`tensix-bfp-gptq`).

## Casos de uso
- Clasificacion en produccion sobre Blackhole/Wormhole: informes o entradas categorizadas en inglés/coreano con un decodificador de opciones permitidas y latencia baja (prefill 972 tok/s en 1 chip), evitando GPU.
- Atencion a bajo consumo en el borde (edge): modelos de decision desplegados en placas Tensix (77,6 W en 1 chip) con eficiencia energética documentada (4,116 J/token) en un Blackhole p300c.
- Filtrado y fallback de consultas: uso como clasificador de elegibilidad antes de llamar a un LLM mayor, aprovechando la extraccion de distribuciones sobre opciones permitidas y baja huella en KL frente a BF16.
- Evaluacion comparativa de cuantizacion: banco para medir KL de BFP frente a BF16 en tareas de decision, con records de 152 a 16,384 tokens (utilidad para investigación en compresión).
- Despliegue multichip escalado: servicios que usan 2 o 4 Blackhole (hasta 2.094,75 tok/s prefill, 45-48 tok/s decodificacion), por ejemplo anotacion de lotes de documentos en inglés y coreano.
- Integracion en pipelines de asistencia con seleccion de accion: elegir entre opciones propuestas (tool calls, intents, categorias) con `tensix-runner` y kernels tensix.
- Punto de control para el porting de Cloudflare/clef a Tensix: verificar fidelidad (PCC ≥ 0,999992, greedy 32/32) antes de sustituir el baseline BF16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks tipo MMLU/HumanEval/GSM8K en la informacion disponible. Se reportan metricas de fidelidad y throughput:

| Metrica | Valor |
|---|---|
| KL media a BF16 (44 registros, 55 preguntas, 152 a 16,384 tokens) | 0,00939 |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC por capa (1c/2c/4c) | ≥ 0,999992 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, limite 180 W, batch 1, decode traced sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 972,41 | 18,39 | 18,03 | 18,86 | 77,6 | 4,116 |
| 2 | 1.426,32 | 28,48 | 28,06 | 29,81 | 143,6 | 4,819 |
| 4 | 2.094,75 | 45,60 | 44,98 | 48,42 | 271,3 | 5,602 |

## Requisitos de hardware
- Inferencia no orientada a GPU: el artefacto estandar son tiles Tensix para Tenstorrent Blackhole y Wormhole; no se proporciona VRAM estimada para CUDA.
- Escalado documentado: Blackhole p300c (180 W) en configuracion de 1, 2 o 4 chips con `tensix-runner` (TT-NN 0.83.0 y `tensix-kernels` fijadas a versiones concretas).
- Consumo y rendimiento: 77,6 W / 18,86 tok/s sostenidos (1 chip), 143,6 W / 29,81 tok/s (2 chips), 271,3 W / 48,42 tok/s (4 chips).
- Prefill: 972,41 tok/s (1c), 1.426,32 tok/s (2c), 2.094,75 tok/s (4c); decode d4096: 18,03 / 28,06 / 44,98 tok/s.
- Opcion alternativa: desempaquetar a BF16 con `tensix-bfp-gptq` y ejecutar en CUDA/CPU con transformers; la VRAM dependerá del tamano real del modelo base (no disponible en la informacion proporcionada).
- Opciones de despliegue documentadas: `tensix-runner` (repo XylolabsInc/tensix-runner) con `tensix-kernels`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Tamaño empaquetado: 23,371 GB para `bfp4-packed/`.

## Comparativa con modelos similares
No se dispone de resultados de benchmarks ni de alternativas BFP para NPUs Tensix en la informacion proporcionada; la model card menciona "rivals" en BENCHMARKS.md sin detallar. Comparativa frente al modelo base:

| Modelo | Formato / Precision | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix-BFP4 | Tensix BFP (`bfloat4_b`/`bfloat8_b`/`bf16`) | Hasta 16,384 tokens en evaluacion | KL media 0,00939 vs BF16; 18,86 tok/s tg (1c Blackhole) | Apache 2.0 | Hugging Face (repo 23,4 GB) |
| Cloudflare/clef (base) | BF16 | No disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de clef | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Solo estan documentados ingles y coreano; no hay garantia de calidad en otros idiomas.
- La cuantizacion es agresiva (`bfloat4_b` en MLP); la fidelidad se reporta como KL media 0,00939, no como igualdad exacta al BF16.
- Se recomienda validar resultados en tareas concretas: la model card reporta PCC ≥ 0,999992 y greedy 32/32 en las pruebas citadas, pero no cubre todas las tareas.
- No se documentan sesgos del modelo base ni del quantizado; al ser un modelo de decision, puede heredar sesgos del entrenamiento de Cloudflare/clef.
- Riesgo de alucinacion no medido en una tarea de decision generativa; las pruebas de coincidencia greedy son limitadas (32 tokens).
- Ejecucion ligada a versiones concretas de `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0; cambios de version pueden romper el formato `bfp4-packed/`.
- Modelo base: el proyecto es comunitario y no esta afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Licencia: Apache 2.0 para el modelo y codigo de Cloudflare; se requieren las notas de modificaciones (`NOTICE`) y las licencias de los scripts auxiliares (`CODE_LICENSE`).
- No usar como estimacion de VRAM el recuento de parametros sin verificar ni el tamano del repo para inferir el tamano real de los pesos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/clef-tenstorrent-tensix/
- Runner (tensix-runner): https://github.com/XylolabsInc/tensix-runner
- Kernels (tensix-kernels): https://github.com/XylolabsInc/tensix-kernels
- Herramienta de empaquetado/desempaquetado (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado (BENCHMARKS.md): https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/BENCHMARKS.md
