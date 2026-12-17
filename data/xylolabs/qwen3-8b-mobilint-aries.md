# Xylolabs/Qwen3-8B-Mobilint-ARIES

## Resumen

Qwen3-8B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo Qwen/Qwen3-8B (commit `b968826d9c`), empaquetado por Xylolabs para ejecutarse sobre la NPU Mobilint ARIES (MLA100). No es un modelo nuevo: es una compilación del checkpoint oficial de Qwen3-8B en precision W8A8, generada con el compilador `aries-open-compiler` y destinada al runtime `aries-open-runtime` sobre el driver `aries-open-driver`.

El bundle contiene un unico fichero, `qwen3_8b_w8a8_4core.mxqpack`, de 8,86 GB, que ocupa 7.265 MiB de DRAM en la NPU. Segun las mediciones del autor sobre 2.048 tokens de WikiText-2, la cuantizacion mantiene una divergencia KL de 0,0275 frente a BF16 y un top-1 del 89,89%, con 8/8 aciertos en QA. En una tarjeta MLA100 PCIe 4.0 x8 real se midieron 6.509 ms de prefill (`pp51`) y 7,02 tok/s de generacion (`tg128`) con un 93,6% de ocupacion de la NPU y 24,17 W de consumo.

Su relevancia es acotada pero concreta: permite desplegar un LLM de 8.000 millones de parametros sobre hardware NPU de Mobilint sin pasar por GPU, con un formato y un runtime propios. Es un proyecto comunitario independiente, no afiliado ni respaldado por Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8B (modelo base Qwen3-8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A8 (pesos y activaciones a 8 bits), formato `.mxqpack` |
| Idiomas soportados | Ingles, coreano, multilingue (segun etiquetas del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle propietario para NPU Mobilint ARIES / MLA100); no se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 8,9 GB |
| Fichero principal | `qwen3_8b_w8a8_4core.mxqpack` (8,86 GB) |
| DRAM en NPU | 7.265 MiB |
| Hardware objetivo | Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8) |
| Runtime requerido | `aries-open-runtime` >= 3713242, `aries-open-driver` a1bfa28 |
| Compilador | `aries-open-compiler` (277c94f) |
| Libreria | `mobilint` |
| SHA-256 (prefijo) | `f5ac31f8ec18` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros desarrollado por Qwen (Alibaba). La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base y no aparecen en este repositorio.

La contribucion de este paquete es exclusivamente de cuantizacion y compilacion. Xylolabs aplica una cuantizacion W8A8 (8 bits en pesos y activaciones) y compila el grafo para la NPU MLA100 con `aries-open-compiler`, generando un bundle `.mxqpack` que ejecuta con 4 nucleos locales ("4-core local gang") sobre el runtime `aries-open-runtime`. El resultado se valida frente a BF16 en 2.048 tokens de WikiText-2, reportando una divergencia KL de 0,0275 y un top-1 del 89,89%. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, coreano y multilingue, heredadas del modelo base Qwen3-8B.
- Razonamiento y matematicas: capacidades propias de Qwen3-8B; el paquete no las altera salvo por la perdida de precision de la cuantizacion W8A8.
- Generacion de codigo: soportada por el modelo base; no hay evaluacion especifica de codigo en la informacion proporcionada.
- Modo conversacional: el runtime expone un flag `--chat` para plantillas de chat.
- Etiquetas think: el modelo base Qwen3 emplea etiquetas think para razonamiento; la model card de este paquete no las menciona explicitamente.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Vision y audio: no soportados (pipeline `text-generation`).
- Ejecucion en NPU: capacidad diferencial del paquete, con telemetria de potencia y ocupacion de NPU (93,6% de duty, 24,17 W).

## Casos de uso

- Inferencia de LLM en servidores sin GPU: el bundle permite ejecutar Qwen3-8B sobre una tarjeta Mobilint MLA100 con 7.265 MiB de DRAM en NPU, util en entornos donde no hay aceleradores NVIDIA o AMD disponibles.
- Despliegue en edge o appliances con NPU dedicada: el consumo medido de 24,17 W y 3,445 J/token lo hace adecuado para cajas de inferencia con restricciones termicas y de potencia.
- Evaluacion de la plataforma ARIES: el repositorio incluye benchmarks comparativos entre NPUs (`npu-benchmarks`), por lo que sirve como referencia para medir el rendimiento de MLA100 frente a otras alternativas.
- Prototipado de asistentes conversacionales en ingles y coreano: el runtime ofrece modo `--chat` con plantilla de conversacion, suficiente para demos y pruebas de integracion.
- Generacion de texto por lotes con requisitos de reproducibilidad: el fichero incluye SHA-256 y una configuracion fija de 4 nucleos, lo que facilita despliegues deterministas.
- Investigacion sobre cuantizacion W8A8: los datos de KL (0,0275) y top-1 (89,89%) frente a BF16 permiten estudiar el impacto de la cuantizacion en un modelo de 8B sobre hardware no GPU.
- Integracion en pipelines de CI para validacion de hardware: el comando `aries-rt pack-llm` con `--max-tokens 32` permite pruebas de humo rapidas en cada compilacion del runtime.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos frente a BF16 sobre 2.048 tokens de WikiText-2 y en una MLA100 PCIe 4.0 x8 real, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, 4 nucleos locales, greedy `tg128`):

| Metrica | Valor |
|---|---|
| Precision | W8A8 |
| Tamano del fichero | 8,86 GB |
| DRAM en NPU | 7.265 MiB |
| Divergencia KL vs BF16 | 0,0275 |
| Top-1 vs BF16 | 89,89% |
| QA | 8/8 |
| Prefill `pp51` | 6.509 ms |
| Generacion `tg128` | 7,02 tok/s |
| Ocupacion de NPU | 93,6% |
| Potencia | 24,17 W |
| Energia por token | 3,445 J/tok |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. El autor remite a `BENCHMARKS.md` para metricas detalladas, desglose de pasos NPU/host y telemetria de potencia.

## Requisitos de hardware

- Hardware obligatorio: NPU Mobilint MLA100 (ARIES), interfaz PCIe 4.0 x8, firmware 1.2.8. El bundle `.mxqpack` no es ejecutable en GPU ni en CPU con los runtimes habituales.
- Memoria en dispositivo: 7.265 MiB de DRAM en la NPU para el fichero W8A8 de 8,86 GB.
- Memoria de host: no especificada; la configuracion de referencia usaba 64 GB DDR5-5200.
- CPU de referencia: AMD Ryzen 5 9600X (6C/12T) sobre placa AMD B850, con 4 nucleos asignados al "gang" local.
- Sistema operativo de referencia: Ubuntu 26.04.1 LTS.
- No cabe en GPU de consumo: el formato es especifico de la NPU MLA100.
- Despliegue: `aries-open-driver` + `aries-open-runtime` (>= 3713242) y el binario `aries-rt`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 6.509 ms de prefill para 51 tokens y 7,02 tok/s en generacion greedy de 128 tokens, con 93,6% de ocupacion de NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Mobilint-ARIES | 8B | No disponible | W8A8, `.mxqpack` | NPU Mobilint MLA100 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-8B | 8B | No disponible en la informacion proporcionada | BF16 (safetensors) | GPU o CPU | Apache 2.0 | Hugging Face, modelo base oficial |
| Cuantizaciones GGUF de Qwen3-8B (p. ej. Q4_K_M, Q8_0) | 8B | No disponible | GGUF (2-8 bits) | CPU, GPU de consumo, Apple Silicon | Apache 2.0 | Ampliamente disponible en Hugging Face |

La diferencia clave frente al modelo base y a las cuantizaciones GGUF es el hardware objetivo: este paquete solo funciona en NPU Mobilint, mientras que el checkpoint BF16 y los GGUF son portables. El rendimiento de 7,02 tok/s no es directamente comparable con GPU de consumo sin datos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware propietario: sin una NPU Mobilint MLA100 y el driver `aries-open-driver` no se puede ejecutar el modelo. No hay fallback a CPU o GPU documentado.
- Perdida de calidad por cuantizacion: KL de 0,0275 y top-1 del 89,89% frente a BF16 implican degradacion medible; no se han publicado evaluaciones en tareas de razonamiento, codigo o matematicas.
- Riesgo de alucinacion: inherente al modelo base Qwen3-8B; la cuantizacion W8A8 puede amplificarlo en tareas sensibles a la precision numerica.
- Cobertura de idiomas: las etiquetas declaran ingles, coreano y multilingue, pero no hay evaluacion por idioma en la informacion proporcionada; el espanol no se menciona explicitamente.
- Longitud de contexto: no documentada en este repositorio; debe consultarse la model card de Qwen3-8B.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario y de correccion de errores.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es comunitario e independiente, sin respaldo de Mobilint; las marcas Mobilint y ARIES son propiedad de Mobilint, Inc.
- Versionado de runtime y compilador: el bundle depende de commits concretos (`aries-open-runtime` >= 3713242, driver a1bfa28); cambios de version pueden romper la compatibilidad.
- Sin soporte de tool calling, agentes ni vision documentado; el pipeline es exclusivamente `text-generation`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Mobilint-ARIES
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Benchmarks del bundle: https://huggingface.co/Xylolabs/Qwen3-8B-Mobilint-ARIES/blob/main/BENCHMARKS.md
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Benchmarks entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
