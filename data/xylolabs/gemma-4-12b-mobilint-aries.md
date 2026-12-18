# Xylolabs/gemma-4-12B-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-12B-Mobilint-ARIES` es un paquete de pesos cuantizados de `google/gemma-4-12B` (solo decodificador de texto, modelo base preentrenado) empaquetado en formato `.mxqpack` para su ejecucion en la NPU Mobilint ARIES (MLA100). Lo publica Xylolabs Inc. como proyecto comunitario independiente, sin afiliacion con Mobilint, y va dirigido a desarrolladores que quieren desplegar Gemma 4 de 12B sobre aceleradores NPU en lugar de GPU.

El repositorio no contiene un modelo entrenado desde cero, sino dos variantes cuantizadas del checkpoint base `google/gemma-4-12B` (commit `1a2c772939`): una en W8A16 con agrupacion Global8 (13,07 GB) y otra en W4A16 mixta con pesos W8 selectivos (10,48 GB). Ambas se compilan con `aries-open-compiler` para el runtime `aries-open-runtime` y el driver `aries-open-driver`, y se ejecutan mediante la herramienta `aries-rt`.

Su relevancia es practica: demuestra inferencia de un modelo de 12B parametros sobre hardware NPU de bajo consumo (21,7-22,0 W medidos, 3,59-4,43 J/token) con perdida de calidad cuantificada frente a FP32 mediante KL divergence y tasa de coincidencia top-1. El tamano del repositorio es de 23,5 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `google/gemma-4-12B`) |
| Parametros totales | 12B (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 Global8; W4A16 mixed con pesos W8 selectivos |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario para NPU Mobilint ARIES / MLA100) |
| Tamano de artefactos | 13,07 GB (W8A16) y 10,48 GB (W4A16 mixed) |
| DRAM de NPU requerida | 11,18 GiB (W8A16) y 8,77 GiB (W4A16 mixed) |
| Libreria | `mobilint` |
| Modelo base | `google/gemma-4-12B` (relacion: quantized) |
| Herramientas de compilacion | `aries-open-compiler` (`d234df2`), runtime `>= ffffacf`, driver `a1bfa28` |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-12B`, un transformer decoder-only de 12.000 millones de parametros. Este repositorio no aporta entrenamiento nuevo: es un proceso de cuantizacion post-entrenamiento (PTQ) y empaquetado para la NPU MLA100. La cuantizacion se aplica con agrupacion Global8 en dos configuraciones: W8A16 (activaciones en 16 bits, pesos en 8 bits) y W4A16 mixta (pesos mayoritariamente en 4 bits con capas seleccionadas en W8).

El pipeline usa `aries-open-compiler` para generar los bundles `.mxqpack`, que consumen `aries-open-runtime` y `aries-open-driver`. Las mediciones en vivo se realizaron sobre MLA100 por PCIe 4.0 x8 con firmware `1.2.8`, CPU Ryzen 5 9600X, 64 GB DDR5 y Ubuntu 26.04.1 LTS, con prefill por lotes de `M=128` en 8 nucleos (Global8) y decodificacion greedy. La evaluacion de calidad se hizo sobre WikiText-2 de 256 tokens y prompts en ingles y coreano frente a FP32.

## Capacidades

- Generacion de texto autoregresiva en modo decoder-only, heredada del modelo base Gemma 4 de 12B.
- Soporte multilingue con enfasis en ingles y coreano, segun los metadatos del repo.
- Inferencia sobre NPU Mobilint ARIES (MLA100) mediante el runtime `aries-rt`.
- Prefill por lotes (`M=128`) y decodificacion greedy sobre 8 nucleos (Global8).
- Diferentes compromisos calidad/eficiencia segun el bundle elegido: W8A16 prioriza fidelidad al modelo FP32; W4A16 mixed reduce tamano y DRAM a costa de mayor divergencia.
- Tool calling, modo thinking, vision, audio y razonamiento multi-paso: no disponibles en la informacion proporcionada (el paquete es solo decodificador de texto del modelo base preentrenado, no una version instruct).

## Casos de uso

- Despliegue en edge con NPU de bajo consumo: el bundle W4A16 mixed ocupa 8,77 GiB de DRAM de NPU y consume 22,0 W en decodificacion, lo que permite ejecutar un modelo de 12B en un dispositivo con presupuesto termico y electrico reducido.
- Prototipado de pipelines de texto sobre MLA100: el runtime `aries-rt pack-llm` permite lanzar prompts directamente desde linea de comandos, util para validar integraciones antes de construir un servicio completo.
- Evaluacion de cuantizacion en produccion: las metricas de KL divergence y coincidencia top-1 (98,8% en W8A16 frente a 94,9% en W4A16 sobre WikiText-2) permiten elegir el bundle segun la tolerancia a degradacion del caso de uso.
- Generacion de texto en ingles y coreano: los prompts de evaluacion cubren ambos idiomas, por lo que es adecuado para aplicaciones bilingues en esos idiomas.
- Servicios de inferencia con restricciones de energia: el consumo medido de 3,59-4,43 J/token es relevante para despliegues donde el coste energetico por token importa, como nodos remotos o alimentados por bateria.
- Base para fine-tuning o destilacion posterior: al ser el modelo base preentrenado, puede servir como punto de partida para tareas especificas una vez validado el rendimiento en NPU.

## Benchmarks y rendimiento

Datos medidos en MLA100 en vivo (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, Global8, prefill `M=128`, decode greedy) frente a FP32:

| Bundle | Precision | Tamano | DRAM NPU | WikiText-2 KL / top-1 | Chat EN+KO KL / top-1 | Throughput | TTFT@512 | Consumo | Energia/token |
|---|---|---:|---:|---|---|---:|---:|---:|---:|
| `gemma4_12b_w8a16o16_global8.mxqpack` | W8A16 (Global8) | 13,07 GB | 11,18 GiB | 0,0020 / 98,8% | 0,0019 / 98,4% | 4,89 tok/s | 4,74 s | 21,7 W | 4,43 J/tok |
| `w4a16/gemma4_12b_w4a16o16_mixedw8_global8.mxqpack` | W4A16 mixed (Global8) | 10,48 GB | 8,77 GiB | 0,0521 / 94,9% | 0,0831 / 88,3% | 6,13 tok/s | 4,58 s | 22,0 W | 3,59 J/tok |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES (MLA100) con al menos 11,18 GiB de DRAM para el bundle W8A16 o 8,77 GiB para el W4A16 mixed.
- Interfaz: PCIe 4.0 x8, firmware `1.2.8`.
- Entorno de referencia: CPU Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- No se indica compatibilidad con GPU consumer (RTX 4090, etc.) ni con CUDA; el formato `.mxqpack` es especifico de la NPU MLA100.
- Despliegue: `aries-open-runtime` (`>= ffffacf`) y `aries-open-driver` (`a1bfa28`), con la CLI `aries-rt` para ejecucion.
- Throughput medido: 4,89 tok/s (W8A16) y 6,13 tok/s (W4A16 mixed); TTFT a 512 tokens de 4,74 s y 4,58 s respectivamente.
- Consumo medido: 21,7-22,0 W; 3,59-4,43 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia | Calidad frente a FP32 |
|---|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-Mobilint-ARIES` (W8A16) | 12B | No disponible | `.mxqpack` | NPU MLA100 | Apache 2.0 | KL 0,0020 / 98,8% top-1 (Wiki) |
| `Xylolabs/gemma-4-12B-Mobilint-ARIES` (W4A16 mixed) | 12B | No disponible | `.mxqpack` | NPU MLA100 | Apache 2.0 | KL 0,0521 / 94,9% top-1 (Wiki) |
| `google/gemma-4-12B` | 12B | No disponible | safetensors (base) | GPU/CPU | No disponible en la informacion | Referencia FP32 |
| Otras cuantizaciones de Gemma 4 12B (GGUF, AWQ, GPTQ) | 12B | No disponible | GGUF, etc. | CPU/GPU | No disponible en la informacion | No disponible |

No se dispone de datos comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es un modelo base preentrenado (no instruct), por lo que no esta alineado para chat ni instrucciones seguidas; requiere fine-tuning o prompting adecuado.
- La cuantizacion W4A16 mixed degrada notablemente la calidad frente a FP32: 94,9% de coincidencia top-1 en WikiText-2 y 88,3% en chat EN+KO, con KL de 0,0521 y 0,0831.
- Los benchmarks publicados se limitan a WikiText-2 de 256 tokens y prompts EN+KO; no hay evaluaciones en tareas de razonamiento, codigo o matematicas.
- El formato `.mxqpack` y el runtime `aries-rt` son especificos de la NPU Mobilint ARIES (MLA100); no hay portabilidad directa a GPU o CPU sin reconversion.
- Requiere versiones concretas de compilador, runtime y driver (`d234df2`, `>= ffffacf`, `a1bfa28`) y firmware `1.2.8`; versiones distintas pueden romper la compatibilidad.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas de Mobilint.
- La licencia Apache 2.0 se declara sobre el paquete, pero el modelo base `google/gemma-4-12B` puede tener condiciones adicionales que deben verificarse antes de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni longitud de contexto en la documentacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-12B/tree/1a2c7729392586f5ecddae8807ee2ef741eabb9a
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas (referenciado en el README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion local del repo: `BENCHMARKS.md`, `MANIFEST`, `NOTICE`
