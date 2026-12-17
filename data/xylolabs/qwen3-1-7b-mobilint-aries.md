# Xylolabs/Qwen3-1.7B-Mobilint-ARIES

## Resumen

Qwen3-1.7B-Mobilint-ARIES es un paquete de pesos cuantizados en formato `.mxqpack` del modelo Qwen/Qwen3-1.7B, preparado por Xylolabs (Jiyong Youn, hletrd) para ejecutarse en la NPU Mobilint ARIES MLA100. No es un modelo entrenado desde cero, sino una compilación y cuantización del Qwen3-1.7B original (commit `70d244cc86`) mediante el compilador `aries-open-compiler`, con tres variantes de precisión: W8A16, W8A8 y W4A16 mixta.

El objetivo es permitir la inferencia local de un LLM de 1.700 millones de parámetros sobre hardware NPU de bajo consumo (22 W medidos en carga), algo relevante para despliegues en borde o entornos con restricciones energéticas donde una GPU no es viable. El modelo hereda las capacidades de Qwen3-1.7B: generación de texto multilingüe (inglés, coreano y multilingüe), razonamiento y modo "thinking" mediante etiquetas think, con una ventana de contexto propia de la familia Qwen3.

La relevancia actual reside en la combinación de un modelo base pequeño y moderno con un runtime abierto para NPU (`aries-open-runtime`), lo que abre la puerta a inferencia cuantizada de 8 y 4 bits con métricas de calidad y consumo publicadas de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado y compilado para NPU MLA100 |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | W8A16, W8A8 y W4A16 mixta (con capas W8) |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundles para runtime ARIES); repo de 6,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer decoder-only de la familia Qwen3. Sobre ese checkpoint, Xylolabs aplica cuantizacion post-entrenamiento y compilacion con `aries-open-compiler` (commits `09a322d` para W8A16, `ba74607` para W4A16 y `277c94f` para W8A8) para generar bundles `.mxqpack` ejecutables con `aries-open-runtime` (>= `f632dec`) sobre `aries-open-driver` (`a1bfa28`). No se ha realizado entrenamiento adicional ni fine-tuning: la model card no documenta RLHF, DPO ni datos de entrenamiento propios.

La innovacion tecnica principal es el formato `.mxqpack` y el pipeline de compilacion para la NPU MLA100, que permite ejecutar el modelo con cuantizacion W8A16, W8A8 o W4A16 mixta con calidad medida frente a BF16. Los tres bundles ocupan entre 1,98 GB y 2,38 GB en disco y entre 1.315 MiB y 1.699 MiB de DRAM de la NPU, con métricas de fidelidad (KL, top-1) y de rendimiento energético publicadas.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy (el benchmark `tg128` usa greedy puro).
- Razonamiento y modo "thinking" heredados de Qwen3 (etiquetas think en la familia base).
- Capacidades multilingues: ingles, coreano y otros idiomas cubiertos por el modelo base.
- Respuesta a preguntas (8/8 en el conjunto QA de la evaluacion del autor en las tres variantes).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- No se documenta soporte de decodificacion especulativa ni atencion lineal.

## Casos de uso

- Inferencia local en borde con NPU: ejecutar Qwen3-1.7B en un dispositivo con NPU MLA100 y 22 W de consumo medido, util para asistentes embebidos o kioscos sin GPU.
- Asistentes de chat en coreano e ingles: el modelo cubre ambos idiomas y puede gestionar conversaciones simples en entornos con presupuesto energético limitado.
- Clasificacion y respuesta a preguntas de dominio acotado: el bundle W8A16 mantiene un top-1 del 96,14% frente a BF16, adecuado para tareas de QA con requisitos de fidelidad altos.
- Prototipado de pipelines de cuantizacion: el repositorio incluye tres variantes (W8A16, W8A8, W4A16 mixta) con métricas comparadas, util para evaluar el compromiso calidad/consumo antes de desplegar.
- Despliegue en entornos con restricciones de memoria: el bundle W4A16 mixto ocupa 1.315 MiB de DRAM de NPU, la opcion mas ligera de las tres.
- Evaluacion de runtime abierto para NPU: `aries-open-runtime` y `aries-open-driver` son componentes abiertos, lo que permite integrar el modelo en stacks propios sobre `/dev/aries0`.

## Benchmarks y rendimiento

Medido frente a BF16 sobre 2.048 tokens de WikiText-2 en MLA100 (PCIe 4.0 x8, firmware `1.2.8`, Ryzen 5 9600X, B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, greedy `tg128`):

| Bundle | Precision | Tamano | DRAM NPU | Calidad (KL / top-1 / QA) | pp51 | tg128 | Uso NPU | Consumo | Energia |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| `qwen3_1p7b_w8a16o16_s8.mxqpack` | W8A16 | 2,38 GB | 1.699 MiB | KL 0,0086 (0,0134 live), top-1 96,14%, 8/8 QA | 1.707 ms | 24,73 tok/s | 92,2% | 22,18 W | 0,897 J/tok |
| `w8a8/qwen3_1p7b_w8a8_4core.mxqpack` | W8A8 | 2,37 GB | 1.671 MiB | KL 0,0208, top-1 91,55%, 8/8 QA | 1.640 ms | 25,37 tok/s | 91,2% | 22,90 W | 0,903 J/tok |
| `w4a16/qwen3_1p7b_w4a16o16_mixedw8_s8.mxqpack` | W4A16 mixta | 1,98 GB | 1.315 MiB | KL 0,0962 (0,0955 live), top-1 87,99%, 8/8 QA | 1.374 ms | 27,99 tok/s | 89,3% | 21,22 W | 0,758 J/tok |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son las unicas reportadas por el autor.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES MLA100 sobre `/dev/aries0`, con `aries-open-driver` (`a1bfa28`) y `aries-open-runtime` (>= `f632dec`).
- DRAM de NPU necesaria: 1.699 MiB (W8A16), 1.671 MiB (W8A8) y 1.315 MiB (W4A16 mixta).
- Tamano en disco de los bundles: 2,38 GB, 2,37 GB y 1,98 GB respectivamente; el repositorio completo ocupa 6,7 GB.
- No cabe en GPU consumer ni en GPU de datacenter: el formato `.mxqpack` es especifico de la NPU MLA100 y no se distribuyen pesos safetensors ni GGUF en este repositorio.
- Opciones de despliegue: `aries-rt` mediante `aries-rt pack-llm <bundle> --chat --prompt "..." --max-tokens N`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido en el entorno de referencia (Ryzen 5 9600X, 64 GB DDR5-5200, PCIe 4.0 x8): 24,73 tok/s (W8A16), 25,37 tok/s (W8A8) y 27,99 tok/s (W4A16 mixta); prefill de 51 tokens en 1.707 ms, 1.640 ms y 1.374 ms respectivamente.
- Consumo medido: 21,22-22,90 W con 89,3-92,2% de uso de NPU; eficiencia de 0,758-0,903 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-1.7B-Mobilint-ARIES (este) | 1,7B | No disponible | `.mxqpack` | Apache 2.0 | NPU Mobilint MLA100 |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible | safetensors (BF16) | Apache 2.0 | GPU/CPU generica |
| Alternativas cuantizadas GGUF de Qwen3-1.7B | 1,7B | No disponible | GGUF | Apache 2.0 | CPU/GPU consumer |

La comparativa se limita al modelo base y a sus cuantizaciones genericas, ya que no se dispone de datos de otros modelos en la informacion proporcionada. Frente al Qwen3-1.7B en BF16, este repositorio reduce el tamano a 1,98-2,38 GB y permite ejecucion en NPU, con una perdida de calidad medible (KL 0,0086-0,0962, top-1 87,99-96,14%).

## Limitaciones y advertencias

- Dependencia total del hardware Mobilint ARIES MLA100 y del stack `aries-open-driver`/`aries-open-runtime`: los bundles `.mxqpack` no son portables a GPU ni CPU.
- Perdida de calidad por cuantizacion: el bundle W4A16 mixto baja el top-1 al 87,99% y el KL sube a 0,0962, frente al 96,14% y KL 0,0086 del W8A16.
- Riesgo de alucinacion inherente al modelo base Qwen3-1.7B, no cuantificado en la model card.
- No se documentan sesgos conocidos, limites de contexto ni cobertura idiomatica detallada mas alla de ingles, coreano y multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni respaldada por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint.
- Los benchmarks se han medido en un unico entorno de referencia (Ryzen 5 9600X, PCIe 4.0 x8, firmware 1.2.8) y con decodificacion greedy; el rendimiento puede variar en otras configuraciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio del compilador/quantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y MANIFEST: referenciados en la model card dentro del propio repositorio de Hugging Face.
