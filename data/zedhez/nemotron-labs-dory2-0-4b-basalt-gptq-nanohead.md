# ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-NanoHead

## Resumen

Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-NanoHead es un empaquetado cuantizado de terceros del modelo de razonamiento NVIDIA Nemotron-Labs-Dory2.0-4B, publicado por el usuario ZedHez. Se trata de un modelo de 4.000 millones de parametros con arquitectura hibrida "looped" basada en gated delta product (GDP) y atencion NoPE, con una ventana de contexto nativa de 262.144 tokens. El pack usa el formato propietario Basalt (`.basalt`) y aplica una mezcla de cuantizaciones NVFP4, IQ4_NL, MXFP8 y BF16/GPTQ para reducir el peso a 2,31 GiB, un 29,8% menos que el empaquetado NVFP4 oficial de NVIDIA.

El objetivo del pack es ofrecer la variante mas ligera y rapida del modelo, pensada para ejecutarse en GPU consumer de gama alta (RTX 5090). El autor reporta mas de 300 tok/s en generacion con razonamiento a 4 bucles y un consumo de 19,30 GiB de VRAM a contexto completo de 262K. Su relevancia actual radica en que permite desplegar un modelo de contexto ultralargo y decodificacion especulativa en hardware de una sola GPU consumer, algo que los pesos oficiales en BF16 o NVFP4 no permiten con igual margen de memoria.

Se trata de una publicacion no oficial de la comunidad, vinculada al modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF` y al empaquetado NVFP4 oficial de NVIDIA, y queda sujeta a la licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido "looped" con gated delta product (GDP), atencion NoPE y 3 reflexiones de Householder por token; 52 capas fisicas (14 de entrada + 24 recurrentes x K bucles + 14 de salida) |
| Parametros totales | 4B (4.000 millones) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4, IQ4_NL, MXFP8, BF16, F32 y GPTQ NVFP4 calibrado por activaciones (249 tensores NVFP4, 1 IQ4_NL, 151 MXFP8, 67 BF16, 555 F32) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Basalt (`.basalt`), 2,306 GiB (2.476.161.041 bytes), con motor precompilado `engine/bin/basalt` incluido |
| Tamano del repo | 2,5 GB |
| Libreria | basalt |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 y nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura de Dory 2.0 es un diseno hibrido "looped" de 4.000 millones de parametros: 52 capas fisicas organizadas en 14 capas de entrada, 24 recurrentes que se ejecutan repetidamente a traves de K bucles y 14 capas de salida. La innovacion central es el uso de gated delta product (GDP) con tres reflexiones de Householder por token en lugar de attention convencional, combinado con atencion NoPE (sin positional encoding explicito). Este diseno recurrente permite alcanzar una ventana de contexto nativa de 262.144 tokens con un coste de KV cache menor que el de un transformer estandar del mismo tamano.

Los detalles de datos de entrenamiento (numero de tokens, composicion del dataset, si se empleo RLHF o DPO) no estan disponibles en la informacion proporcionada. Si se conoce que el modelo esta orientado al razonamiento y dispone de un modo de "thinking" y modo sin thinking, asi como soporte de tool calling, segun los benchmarks del autor. El empaquetado Basalt aplica cuantizacion GPTQ NVFP4 calibrada con activaciones sobre la matriz `lm_head` (`output.weight`, reducida de 396 MiB a 216 MiB) y mantiene intactas las matrices MXFP8 oficiales; el author declara que la calibracion se realizo con 17.652 tokens de asistente en formato teacher-forced.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (cadena de razonamiento interna) y modo non-thinking.
- Razonamiento matematico: GSM8K thinking con 84,5% en todos los prompts y 92,9% en respuestas finalizadas; GSM8K non-thinking con 83,5%.
- Generacion de codigo: HumanEval non-thinking con 86,6% de pass@1.
- Tool calling / function calling: 13 de 16 llamadas con argumentos JSON validos, con 2 fugas XML reportadas.
- Contexto ultralargo de 262.144 tokens, con soporte de prefill eficiente (3.851 tok/s a 16K y 3.537 tok/s a 32K en RTX 5090).
- Decodificacion especulativa nativa mediante el bucle de borradores (`--loop-draft 7`) integrado en el motor Basalt.
- Soporte de agentes y razonamiento multi-paso mediante bucle recurrente configurable (K=4 en los benchmarks).
- Idioma: solo ingles.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Analisis de documentos largos: el contexto nativo de 262.144 tokens permite cargar informes, codigos o expedientes completos sin chunking, reduciendo la perdida de coherencia en tareas de extraccion y resumen.
- Generacion de codigo asistida en IDE o CI/CD: HumanEval pass@1 del 86,6% y soporte de tool calling permiten integrar el modelo en pipelines de revision de codigo, generacion de tests o llamadas a herramientas de compilacion.
- Razonamiento matematico automatizado: el modo thinking con GSM8K al 84,5% (92,9% en respuestas finalizadas) lo hace adecuado para sistemas de resolucion de problemas paso a paso, con traza de razonamiento auditable.
- Agentes conversacionales multi-turno: la ventana de 262K y el bajo consumo de KV permiten mantener historiales extensos sin truncar, lo que reduce la necesidad de gestionar memoria de conversacion.
- Despliegue en workstation de un solo GPU consumer: con 2,31 GiB de pesos y 19,30 GiB totales a contexto completo en RTX 5090, es viable ejecutar el modelo en local para prototipado o servicios internos de baja concurrencia.
- Generacion especulativa de alto throughput: mediante `--loop-draft 7` y el motor Basalt incluido, se obtienen entre 244 y 355 tok/s en fixtures de conversacion, estructurados y prosa, adecuado para tareas de generacion intensiva en batch.
- Prototipado de investigacion sobre arquitecturas recurrentes: la disponibilidad de pesos cuantizados y benchmarks por configuracion permite comparar variantes K=1..4 y estudiar el impacto de la recursion en calidad.

## Benchmarks y rendimiento

| Metrica | NanoHead (este pack) | GPTQ Mini | NVFP4 oficial (referencia) |
|---|---|---|---|
| Tamano del pack | 2,306 GiB (-29,8%) | 2,615 GiB (-20,4%) | 3,285 GiB |
| Top-1 vs BF16 | 95,85% | 96,30% | 96,50% |
| KLD vs BF16 (nats) | 0,01796 | 0,01479 | 0,01319 |
| Ratio de perplejidad vs BF16 | 1,0205 | no disponible | no disponible |
| GSM8K thinking (todos los prompts) | 84,5% | 81,0% | no disponible |
| GSM8K thinking (respuestas finalizadas) | 92,9% | no disponible | no disponible |
| GSM8K non-thinking | 83,5% | no disponible | no disponible |
| HumanEval non-thinking pass@1 | 86,6% | 86,0% | no disponible |
| Tool calls (JSON valido) | 13/16 (2 fugas XML) | no disponible | no disponible |
| Throughput conv/struct/prose (K4, draft7) | 244 / 355 / 247 tok/s | 237 / 336 / 229 tok/s | no disponible |
| Thinking single-stream | 286 tok/s | 268 tok/s | no disponible |
| Top-1 fuera de distribucion (4.800 tokens) | 92,22% | no disponible | no disponible |
| KLD fuera de distribucion | 0,03332 | no disponible | no disponible |

Metricas adicionales del pack: prefill 16K = 3.851 tok/s; prefill 32K = 3.537 tok/s; memoria total a 262K = 19,30 GiB en una RTX 5090 (incluye ~0,95 GiB de escritorio).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 2,31 GiB; el consumo total a contexto completo de 262K es de 19,30 GiB en una RTX 5090 (incluye ~0,95 GiB de escritorio).
- Reduccion de memoria: con la variable `BASALT_DORY2_LAST_LOOP=1` en el pack oficial se reduce el KV cache ~2,5x hasta ~10,6 GiB totales, con un coste de precision explicitado por el autor.
- GPU recomendadas: el autor ha construido y medido el pack en una NVIDIA RTX 5090; el motor precompilado `engine/bin/basalt` esta orientado a `sm_120` (arquitectura Blackwell). Existe un parche de codigo fuente en el repo para otras GPU, aunque no se detallan modelos concretos.
- Cabe en GPU consumer: si, en RTX 5090 con contexto completo; en GPU consumer de menor VRAM seria necesario reducir la longitud de contexto o activar `BASALT_DORY2_LAST_LOOP=1`.
- Opciones de despliegue: motor Basalt propio (`engine/bin/basalt`), con soporte del parche PR #4612 de llama.cpp para los pesos oficiales NVFP4; requiere soporte IQ4_NL para `token_embd` (incluido en el motor del pack).
- Latencia y throughput: 244-355 tok/s en K=4 con `--loop-draft 7` segun fixture; 286 tok/s en generacion thinking single-stream; prefill 3.851 tok/s a 16K y 3.537 tok/s a 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Top-1 vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-NanoHead (este) | 4B | 262.144 | Basalt (`NVFP4`/`IQ4_NL`/`MXFP8`) | 95,85% | OpenMDW-1.1 | Hugging Face, autor comunitario |
| ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-Mini | 4B | 262.144 | Basalt | 96,30% | OpenMDW-1.1 | Hugging Face, autor comunitario |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 (oficial) | 4B | 262.144 | NVFP4 | 96,50% | OpenMDW-1.1 | Hugging Face, NVIDIA |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (oficial) | 4B | 262.144 | GGUF | referencia BF16 | OpenMDW-1.1 | Hugging Face, NVIDIA |

No se dispone en la informacion proporcionada de benchmarking frente a modelos de otras familias (Llama, Qwen, Mistral, etc.), por lo que no es posible presentar comparativas cruzadas con datos verificados.

## Limitaciones y advertencias

- Empaquetado no oficial: construido y verificado por un autor comunitario (ZedHez) en una unica GPU (RTX 5090); no cuenta con validacion de NVIDIA, lo que implica riesgo de soporte y de reproducibilidad.
- Requiere motor y parche especificos: precisa soporte de IQ4_NL para `token_embd` y el motor Basalt precompilado; no es compatible directamente con el stock PR #4612 de llama.cpp sin el motor incluido o el parche de codigo.
- Solo ingles: no dispone de capacidades multilingues declaradas, por lo que su uso en castellano no esta soportado.
- Perdida de fidelidad por cuantizacion: Top-1 vs BF16 del 95,85% y KLD de 0,01796 nats; en distribucion fuera de entrenamiento el Top-1 cae a 92,22% y la KLD sube a 0,03332, con mayor riesgo de degradacion en dominios no vistos.
- Tool calling con fugas: 2 de 16 llamadas reportadas con fugas XML y argumentos JSON validos en 13/16, lo que exige validacion en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni benchmarks tipo TruthfulQA; como modelo de razonamiento con modo thinking es esperable alucinacion en tareas abiertas, y dado su contexto de 262K puede arrastrar errores sobre ventanas extensas.
- Coste de memoria a contexto completo: 19,30 GiB en RTX 5090; el atajo `BASALT_DORY2_LAST_LOOP=1` reduce el KV cache pero con un trade-off de precision no cuantificado en la informacion disponible.
- Licencia OpenMDW-1.1: debe revisarse en https://openmdw.ai/license/1-1/ antes de uso comercial; los terminos aplican a los pesos originales de NVIDIA, no al empaquetado comunitario, que no anade garantias.
- Estado del repo: 0 descargas y 0 likes en el momento de la consulta, lo que indica un lanzamiento reciente sin validacion comunitaria.
- Sin datos sobre sesgos, toxicidad ni evaluaciones de seguridad, por lo que no se recomienda su despliegue en aplicaciones sensibles sin revision adicional.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-NanoHead
- Repo del autor: https://huggingface.co/ZedHez
- Otro pack del autor: https://huggingface.co/ZedHez/Nemotron-Labs-Dory2.0-4B-Basalt-GPTQ-Mini
- Otro pack del autor: https://huggingface.co/ZedHez/Nemotron-Labs-Cascade-3-30B-A3B-Basalt
- Modelo base GGUF (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base NVFP4 (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
