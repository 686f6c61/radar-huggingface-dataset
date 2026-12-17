# Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES

## Resumen

Llama-3.2-1B-Instruct-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo meta-llama/Llama-3.2-1B-Instruct, compilado especificamente para el acelerador NPU Mobilint ARIES (MLA100) mediante el compilador `aries-open-compiler`. Lo publica Xylolabs Inc. (Jiyong Youn) como proyecto comunitario independiente, sin afiliacion con Mobilint, y su proposito es ofrecer una version del modelo de 1.000 millones de parametros optimizada para ejecucion en hardware NPU dedicado en lugar de GPU convencional.

La cuantizacion aplicada es W8A8 (pesos y activaciones a 8 bits), lo que reduce el bundle a 1,78 GB y el uso de DRAM en la NPU a 1.196 MiB. El paquete incluye un unico fichero `llama32_1b_w8a8_4core.mxqpack` compilado para una configuracion de 4 nucleos locales, y se ejecuta mediante el runtime `aries-open-runtime` sobre el dispositivo `/dev/aries0`.

Su relevancia radica en que demuestra el flujo completo de despliegue de un LLM instruct pequeno en un NPU PCIe 4.0 x8 con metricas de calidad (KL 0,0134, top-1 92,14 % frente a BF16), rendimiento (36,88 tok/s en generacion, 90,9 % de ocupacion de NPU) y eficiencia energetica (0,601 J/tok) medidas en vivo sobre una tarjeta MLA100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, modelo base meta-llama/Llama-3.2-1B-Instruct) |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A8 (pesos y activaciones a 8 bits), empaquetado en `.mxqpack` |
| Idiomas soportados | en, ko, multilingual |
| Licencia | Llama 3.2 Community License Agreement (con Acceptable Use Policy) |
| Formato de pesos | `.mxqpack` (bundle propietario para NPU Mobilint ARIES; tamano 1,78 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.2-1B-Instruct de Meta, un transformer decoder-only con atencion por grupos de consultas y normalizacion RMSNorm, ajustado para instrucciones. La model card no detalla los datos de entrenamiento originales de Meta (numero de tokens, composicion del dataset ni si hubo RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion no reside en el entrenamiento, sino en el proceso de cuantizacion y compilacion: se aplica cuantizacion W8A8 y se compila con `aries-open-compiler` (commit `09a322d`) para el runtime `aries-open-runtime` (>= `ee28b29`) sobre el driver `aries-open-driver` (`a1bfa28`). El bundle esta optimizado para una configuracion de 4 nucleos locales ("4-core local gang"). El modelo base fijado corresponde al commit `9213176726` de meta-llama/Llama-3.2-1B-Instruct. La evaluacion de calidad se realizo frente a BF16 sobre 2.048 tokens de WikiText-2, obteniendo una divergencia KL de 0,0134 y un top-1 del 92,14 %.

## Capacidades

- Generacion de texto en modo chat e instruct, con plantilla de conversacion integrada (`--chat`).
- Razonamiento basico y respuesta a preguntas de conocimiento general (el benchmark QA obtiene 8/8 frente a 7/8 del modelo FP32 original bajo la misma fecha de chat).
- Capacidades multilingues limitadas: etiquetado como en, ko y multilingual.
- Ejecucion en modo greedy (`tg128`) con control de longitud maxima de tokens (`--max-tokens`).
- Despliegue directo en hardware NPU mediante el runtime `aries-rt` sobre `/dev/aries0`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Inferencia de bajo consumo en dispositivos edge con NPU: el modelo se ejecuta sobre una tarjeta MLA100 PCIe 4.0 x8 con 22,16 W de consumo medio y 0,601 J/tok, lo que lo hace adecuado para entornos donde la eficiencia energetica es critica (sistemas embebidos, cajas industriales, gateways locales).
- Asistentes de chat locales sin conexion: con el modo `--chat` y la plantilla instruct, puede atender conversaciones de un solo turno o multi-turno cortas en ingles y coreano, sin depender de servicios en la nube.
- Clasificacion y extraccion de informacion en pipelines de datos: al ser un modelo de 1B con cuantizacion W8A8 y 1,78 GB de peso, puede ejecutarse en paralelo o en lotes sobre el NPU para tareas de etiquetado, resumen corto o generacion de respuestas breves.
- Prototipado de aplicaciones sobre NPU Mobilint: sirve como referencia para validar el flujo `hf download` + `aries-rt pack-llm` antes de portar modelos mayores o ajustados al mismo hardware.
- Benchmarking de cuantizacion: el paquete incluye metricas reproducibles (KL, top-1, QA, latencia, potencia) que permiten comparar el impacto de W8A8 frente a BF16 en el mismo modelo base.
- Despliegue en entornos con restricciones de memoria: los 1.196 MiB de DRAM en NPU y los 1,78 GB de bundle caben en sistemas con poca RAM dedicada, como placas con 64 GB DDR5 compartida y una tarjeta MLA100.
- Generacion de respuestas cortas y controladas: el ejemplo de la model card (`--max-tokens 32`, pregunta de capital de Francia) muestra su uso para respuestas concisas en tareas de QA simple.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y de `BENCHMARKS.md`, medidos frente a BF16 sobre 2.048 tokens de WikiText-2 y en una tarjeta MLA100 PCIe 4.0 x8 en vivo (firmware 1.2.8, AMD Ryzen 5 9600X, AMD B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, 4-core local gang, greedy `tg128`, fecha de chat por defecto 17 Dec 2026).

| Metrica | Valor |
|---|---|
| Precision | W8A8 |
| Tamano del bundle | 1,78 GB |
| DRAM en NPU | 1.196 MiB |
| Divergencia KL (vs BF16) | 0,0134 |
| Top-1 (vs BF16) | 92,14 % |
| QA | 8/8 (FP32 original: 7/8) |
| Prefill `pp74` | 1.570 ms |
| Generacion `tg128` | 36,88 tok/s |
| Ocupacion de NPU | 90,9 % |
| Potencia media | 22,16 W |
| Eficiencia | 0,601 J/tok |
| SHA-256 (prefijo) | `8d3ea2427d25` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada para inferencia: 1.196 MiB de DRAM en la NPU MLA100 para el bundle W8A8; el fichero `.mxqpack` ocupa 1,78 GB en disco.
- GPU/NPU recomendadas: tarjeta Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8). No esta pensado para GPU convencionales; el formato `.mxqpack` es especifico de la NPU ARIES.
- Cabe en hardware consumer: si, siempre que se disponga de una tarjeta MLA100; el sistema de referencia usa un AMD Ryzen 5 9600X, placa B850 y 64 GB DDR5-5200, con Ubuntu 26.04.1 LTS.
- Opciones de despliegue: `aries-open-driver` + `aries-open-runtime` (`aries-rt pack-llm`) sobre `/dev/aries0`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: prefill `pp74` de 1.570 ms y generacion `tg128` de 36,88 tok/s con 90,9 % de ocupacion de NPU, 22,16 W y 0,601 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-Mobilint-ARIES (este) | 1B | no disponible | `.mxqpack` para NPU MLA100, W8A8 | Llama 3.2 Community License | Hugging Face, 0 descargas, 0 likes |
| meta-llama/Llama-3.2-1B-Instruct (base) | 1B | no disponible | safetensors, BF16/FP32, GPU generica | Llama 3.2 Community License | Hugging Face, oficial de Meta |
| Otros paquetes cuantizados de Llama-3.2-1B-Instruct (GGUF, AWQ, etc.) | 1B | no disponible | GGUF/AWQ/safetensors para CPU o GPU | Llama 3.2 Community License | no disponible en la informacion proporcionada |

La comparativa detallada con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada mas alla del modelo base oficial.

## Limitaciones y advertencias

- Dependencia total de hardware propietario: el bundle `.mxqpack` solo se ejecuta en NPU Mobilint ARIES (MLA100) con el driver y runtime de Xylolabs; no es portable a GPU ni CPU.
- Licencia Llama 3.2 Community License: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"), ademas de la Acceptable Use Policy; es necesario revisar `LICENSE.txt` y `USE_POLICY.md` antes de uso en produccion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Modelo de 1B parametros: capacidad de razonamiento y conocimiento limitada en comparacion con modelos mayores; el propio benchmark muestra 7/8 en QA para el FP32 original (falla `17 x 23`), y el cuantizado alcanza 8/8 bajo la misma fecha de chat, pero con un conjunto de evaluacion muy reducido (8 preguntas).
- Riesgo de alucinacion: inherente a modelos de 1B; no se documentan mecanismos de mitigacion ni modo de razonamiento extendido.
- Contexto e idiomas: la longitud de contexto no se especifica en la informacion disponible; el soporte multilingue se limita a en, ko y la etiqueta generica "multilingual".
- Metricas de calidad medidas sobre solo 2.048 tokens de WikiText-2: la evaluacion de la cuantizacion W8A8 es acotada y puede no reflejar el comportamiento en dominios especializados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion comunitaria ni de soporte a largo plazo.
- El bundle esta compilado para una configuracion concreta de 4 nucleos locales (`4core`); otras configuraciones de NPU pueden requerir recompilacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/9213176726f574b556790deb65791e0c5aa438b6
- Benchmarks: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES/blob/main/BENCHMARKS.md
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Benchmarks cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES/blob/main/LICENSE.txt
- Acceptable Use Policy: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES/blob/main/USE_POLICY.md
- NOTICE: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Mobilint-ARIES/blob/main/NOTICE
