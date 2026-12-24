# Renesas/OLMoE-1B-7B-GGUF

## Resumen

Renesas/OLMoE-1B-7B-GGUF es un repositorio de referencia publicado por Renesas para ejecutar el modelo allenai/OLMoE-1B-7B-0125-Instruct sobre la NPU NPX6 del SoC R-Car X5H mediante NPX_Toolkit, un SDK basado en llama.cpp con backend de NPU. El repositorio no contiene pesos: enlaza el GGUF FP16 publicado por allenai en un commit concreto y documenta el rendimiento medido en el hardware.

OLMoE-1B-7B es un transformer disperso de mezcla de expertos (MoE) con 7.000 millones de parametros totales y 1.000 millones activos por token, afinado como modelo instructivo. Su interes para desarrolladores y sistemas embebidos es la combinacion de calidad de un modelo de 7B con el coste de inferencia de uno de 1B, lo que permite desplegarlo en plataformas de automocion y edge con memoria limitada.

La ficha es relevante ahora porque documenta cifras reales de despliegue en silicio Renesas R-Car X5H (7,27 tok/s en decodificacion con FP16 y 7,54 tok/s con W8A8 en una instancia NPX6 de 12 nucleos a 1066 MHz), con verificacion de precision mediante divergencia KL frente a CPU en F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) dispersa |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | 1.000 millones (modelo base) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo; ventana maxima del modelo base: no disponible en la informacion |
| Tipos de cuantizacion | FP16 (GGUF) y W8A8 (cuantizacion en carga con `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16); el repositorio no aloja pesos, solo enlaces al archivo de allenai |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 7.000 millones de parametros totales y 1.000 millones activos por token, lo que reduce el coste computacional e de memoria activa respecto a un modelo denso de 7B. La variante 0125-Instruct de allenai esta afinada para seguir instrucciones. La informacion disponible no detalla el numero de expertos por capa, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; estos datos deben consultarse en la model card del modelo base.

La innovacion tecnica que documenta este repositorio no esta en el modelo sino en el stack de ejecucion: NPX_Toolkit 1.0-rc5 es llama.cpp con un backend de NPU para la NPX6 del R-Car X5H, con utilidades equivalentes a llama-cli, llama-server (API compatible con OpenAI) y llama-bench. Incluye cuantizacion W8A8 aplicada en el momento de la carga a partir del GGUF FP16, y ejecucion con atencion flash activada (`-fa on`). Los comandos de ejemplo fijan `NPX_MEMORY_MB=18432`, es decir, alrededor de 18 GB de memoria asignada al NPU.

## Capacidades

- Generacion de texto y seguimiento de instrucciones (variante Instruct del modelo base).
- Razonamiento de varios pasos, codigo y matematicas segun lo permite la familia OLMoE; no hay evaluaciones especificas en la informacion disponible.
- Inventario de herramientas y acceso a funciones del SDK: llama-cli, llama-server con API compatible con OpenAI, llama-bench y catalogo de dispositivos NPU.
- Capacidades multilingues: no disponible (los idiomas del repo figuran como no disponibles).
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Asistente de voz o interfaz conversacional en cabina de automocion: sobre un R-Car X5H, el modelo corre en NPU con 18 GB de presupuesto de memoria y una ventana de trabajo de 4096 tokens, suficiente para dialogos multi-turno de mandos y navegacion.
- Servicio local de generacion de texto en el borde: llama-server expone una API compatible con OpenAI, de modo que una aplicacion existente puede apuntar a `localhost` sin cambiar el codigo de cliente.
- Clasificacion y resumen de tickets en infraestructura de computo embebido: el modelo de 1B activos reduce el tiempo por token frente a un denso de 7B, aunque a 7,5 tok/s en X5H solo es viable para respuestas cortas.
- Evaluacion comparativa de modelos en la Renesas AI Dashboard: el repositorio y sus comandos sirven como referencia reproducible para medir otras variantes GGUF en el mismo hardware.
- Pruebas de cuantizacion en plataforma: comparando FP16 y W8A8 en el mismo NPU se obtiene una tabla de divergencia KL (0,002 frente a 0,0089) que permite decidir si la perdida de precision es aceptable para el producto.
- Validacion de precisión de un backend en silicio real: llama-perplexity con `--kl-divergence` frente a CPU en F32 (6 x 256 tokens) permite certificar que el backend NPU no degrada el modelo por encima de umbrales definidos.
- Pipeline de integracion de modelos embebidos: `hf download` con `--revision` fija y comprobacion SHA-256 permiten incorporar el artefacto a un build reproducible.

## Benchmarks y rendimiento

Se han publicado mediciones propias del modelo base (no de calidad de texto, sino de decodificacion y de aprendizaje de distribucion) en la NPU NPX6 del R-Car X5H: una instancia, 12 nucleos, 1066 MHz, batch 1.

| SDK | Precision | Decodificacion (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 7,27 | 20,7 | 0,002 | 97,8% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 7,54 | 20,9 | 0,0089 | 96,3% |

Con 2048 tokens ya en cache (contexto precargado), los valores bajan a:

| SDK | Precision | Decodificacion (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,89 | 20,2 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 5,03 | 20,0 |

Detalles de la medicion: `llama-bench` con pp512 (prefill) y tg64 (decode); la precision se mide con `llama-perplexity --kl-divergence` frente a la CPU en F32 sobre 6 x 256 tokens.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: NPU NPX6 del Renesas R-Car X5H (12 nucleos, 1066 MHz), con driver de NPU cargado; probado con xOS v4.32.
- Memoria: el NPX_Toolkit se lanza con `NPX_MEMORY_MB=18432` (18 GB) en los ejemplos, tanto para FP16 como para W8A8. El repositorio no publica requisitos minimos de VRAM o memoria inferiores.
- GPU: no disponible; el repositorio no documenta requisitos de GPU dedicadas ni de consumer GPU.
- Despliegue: NPX_Toolkit 1.0-rc5 (llama.cpp con backend NPU) distribuido como `npx-llm-b001-1.0-rc5.tgz` en el portal seguro de Renesas; utilidades llama-cli, llama-server y llama-bench. El GGUF FP16 es compatible con llama.cpp estandar fuera del NPU, pero esas cifras no se publican aqui.
- Latencia y throughput medidos: 7,27 tok/s (FP16) y 7,54 tok/s (W8A8) en decodificacion; prefill de 20,7 y 20,9 tok/s, respectivamente. Las opciones de ejecucion incluyen `-fa on -t 4 --no-mmap -c 4096` (FP16) y los mismos parametros con `NPX_W8A8=1` (W8A8).

## Comparativa con modelos similares

No se ha publicado en la informacion disponible una comparativa con otros modelos GGUF del mismo tamano o MoE. La model card remite a la Renesas AI Dashboard para comparar este modelo con otros ejecutados en el mismo hardware.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|
| OLMoE-1B-7B-GGUF (Renesas, NPX_Toolkit) | 7B totales / 1B activos | 4096 en los ejemplos de ejecucion | 7,27 tok/s FP16 / 7,54 tok/s W8A8 en NPX6 del R-Car X5H | Apache 2.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier descarga debe hacerse desde allenai/OLMoE-1B-7B-0125-Instruct-GGUF en el commit `2ac1d27` y verificarse con el SHA-256 `b9258178b1bbab5726901d4d25ef54be8e68bf93ad26af4bbab50400bc8da20e`; el archivo o la revision pueden variar con el tiempo.
- El SDK NPX_Toolkit solo esta disponible mediante el portal seguro de Renesas con login de myRenesas; no es un paquete publico en PyPI ni en GitHub.
- Las cifras de rendimiento corresponden a una unica instancia NPX6 a 1066 MHz, batch 1 y, con la cache a 2048 tokens, la decodificacion cae a unos 5 tok/s: el uso interactivo con contextos largos esta muy limitado.
- La cuantizacion W8A8 introduce una divergencia KL de 0,0089 frente a F32 (4,45 veces la de FP16) y reduce la coincidencia del token top-1 al 96,3%: debe evaluarse por caso de uso.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a un modelo instructivo de 7B totales y 1B activos; no hay evaluaciones de fidelidad publicadas aqui.
- Idiomas soportados: no disponible; el modelo base esta orientado principalmente al ingles, pero este dato no se confirma en la informacion.
- La licencia Apache 2.0 se hereda del modelo base de allenai; el software SDK tiene sus propias condiciones, no detalladas en la model card.
- Para produccion conviene fijar revisiones y comprobar hashes de los archivos, ya que con el modelo se verifico un archivo concreto del GGUF FP16.

## Enlaces

- Repositorio: https://huggingface.co/Renesas/OLMoE-1B-7B-GGUF
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- GGUF FP16 publicado por allenai (commit `2ac1d27`): https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct-GGUF/blob/2ac1d27317927518c9ef7bd99f91f3f1e4ee288d/OLMoE-1B-7B-0125-Instruct-F16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro para el SDK (Gen5 R-Car X5x SW AI, requiere myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
