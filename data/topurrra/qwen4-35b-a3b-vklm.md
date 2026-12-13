# Topurrra/Qwen4-35B-A3B-VKLM

## Resumen

Qwen4-35B-A3B-VKLM es un repositorio de distribucion que contiene conversiones pre-compiladas en formato `.vklm` del modelo Qwen4-35B-A3B-Heretic, una variante abliterada (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Alibaba Qwen. El autor del repositorio, Topurrra, empaqueta estos pesos especificamente para vkllm, un motor de inferencia escrito en C11 con backend Vulkan de aproximadamente 1 MB y sin dependencias externas, que funciona sobre GPUs NVIDIA, AMD, Intel y CPU.

El modelo base es una arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, lo que permite ejecutarlo en hardware de consumo con requisitos de VRAM relativamente bajos si se combinan cuantizaciones agresivas y streaming desde SSD. El repositorio ofrece tres cuantizaciones (Q4, Q3 e IQ2mix) mas un draft model DFlash2 para decodificacion especulativa por bloques.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar un MoE de 35B en GPUs de 8 GB o incluso 4 GB, combinando offloading de expertos a SSD, cuantizacion calibrada con imatrix y decodificacion especulativa. No obstante, es un artefacto de nicho: el formato `.vklm` solo lo consume vkllm, no hay pipeline declarado, no se publican idiomas soportados y el modelo no cuenta con descargas ni validacion de la comunidad en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; derivado abliterado de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (expertos Q4 / densas Q4), Q3 calibrada (expertos Q3 / densas Q4), IQ2mix (gate/up Q2 calibrados + down Q3 / densas Q4), draft Q8 (DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.vklm` (propietario de vkllm), `.dflash2` (draft para decodificacion especulativa); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token a costa de requerir el almacenamiento completo de los pesos. La variante Heretic se obtiene aplicando abliteracion con `heretic-llm`, una tecnica que elimina la direccion de rechazo en el espacio de activaciones para producir un modelo sin negativas aprendidas. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales sobre el modelo base.

La innovacion tecnica principal no esta en el entrenamiento sino en la cadena de conversion: los pesos se convierten con `tools/convert.py` de vkllm y se recuantizan con `tools/requant.py --imatrix`, usando una matriz de importancia para calibrar las cuantizaciones Q3 e IQ2mix. El repositorio incluye un draft model DFlash2 en Q8 (420 MB) para decodificacion especulativa por bloques, y el motor vkllm implementa un esquema de "Engram" que mantiene en VRAM las 40 capas densas y aproximadamente 1.300 expertos "calientes", mientras transmite 11,5 GB de expertos frios directamente desde NVMe. El motor usa tensor cores via Vulkan para el prefill.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Capacidad de code generation y matematicas, sujeta al rendimiento del modelo base (no verificada en este repositorio).
- Ausencia de mecanismos de rechazo por abliteracion: el modelo no declina peticiones que el base rechazaria.
- Decodificacion especulativa por bloques mediante el draft DFlash2 opcional, que acelera la generacion en GPUs de 16-24 GB o en CPU.
- Ejecucion en GPU via Vulkan (NVIDIA, AMD, Intel) y en CPU, con offloading selectivo de expertos a SSD.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el build IQ2mix ocupa unos 14 GB totales y cabe al 100% en GPUs de 16 GB, lo que permite ejecutar un MoE de 35B en una RTX 4060 Ti, 4070 Ti Super o similar sin depender de la nube.
- Despliegue en equipos con 4 GB de VRAM y 32 GB de RAM: con `--gpu -1 --gpu-experts 0` el motor mantiene las 40 capas densas en GPU (~3 GB de VRAM) y el resto en RAM (~21 GB), adecuado para estaciones de trabajo modestas.
- Prototipado de asistentes sin filtros editoriales: al estar abliterado, el modelo es util para investigacion sobre comportamiento de modelos sin rechazo, red teaming controlado o generacion de contenido que el base bloquearia, siempre bajo responsabilidad del operador.
- Servicio de chat local de baja concurrencia: con ~34 tok/s de decodificacion y ~96-99 tok/s de prefill en una RTX 4060 de 8 GB, es viable para un unico usuario interactivo o para automatizaciones por lotes pequenas.
- Evaluacion de motores de inferencia alternativos: el repositorio sirve como banco de pruebas para comparar vkllm frente a llama.cpp, vLLM u Ollama en terminos de throughput, uso de VRAM y estrategias de offloading.
- Experimentacion con decodificacion especulativa: el draft DFlash2 permite medir el impacto de la especulacion por bloques en un MoE con expertos offloaded, un escenario poco cubierto por los motores mainstream.
- Despliegue en hardware heterogeneo: al usar Vulkan, funciona sobre GPUs AMD e Intel ademas de NVIDIA, lo que amplia las opciones frente a motores CUDA-only.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones del autor sobre una RTX 4060 de 8 GB, i9-14900KF, 64 GB DDR5 y NVMe:

| Metrica | Valor |
|---|---|
| Prefill (260 tokens, Vulkan Tensor Cores) | 96-99 tok/s |
| Decodificacion (MTP activado, 400 tokens greedy) | ~34 tok/s |
| Decodificacion sostenida (2.455 tokens, chat, temp 1.0) | ~28 tok/s |
| VRAM usada (Q4) | ~4,5-4,9 GB |
| VRAM usada (modo 4 GB GPU + 32 GB RAM) | ~3 GB |
| Penalizacion de perplexity Q3 vs Q4 | +3,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4 requiere 8 GB+ de GPU con 32-64 GB de RAM (24 GB de GPU permiten alojar el modelo al 100% en VRAM); Q3 ahorra 4 GB de RAM; IQ2mix ahorra 6 GB y cabe en GPUs de 16 GB.
- Configuracion minima: 4 GB de VRAM + 32 GB de RAM con `--gpu -1 --gpu-experts 0`.
- GPUs recomendadas: RTX 4060 8 GB (medida por el autor), RTX 4090 24 GB para alojamiento completo en VRAM; cualquier GPU con soporte Vulkan (NVIDIA, AMD, Intel).
- Cabe en GPU de consumo: si, desde 4 GB de VRAM en configuracion con offloading.
- Opciones de despliegue: unicamente vkllm (binario `vkllm.exe` en Windows o compilacion con `make` en Linux). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: ~34 tok/s de decodificacion y 96-99 tok/s de prefill en la configuracion medida; el uso de DFlash2 puede mejorarlos en GPUs de 16-24 GB o en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-VKLM (este) | 35B | 3B | no disponible | Apache-2.0 | `.vklm` | vkllm |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | safetensors | vLLM, TGI, llama.cpp |
| Qwen4-35B-A3B-Heretic (abliterado) | 35B | 3B | no disponible | Apache-2.0 | safetensors | vLLM, TGI, llama.cpp |

La comparativa con alternativas de otros fabricantes (por ejemplo, Mixtral 8x7B o DeepSeek-V2-Lite) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo del modelo base: puede generar contenido danino, ilegal o inseguro sin negarse. No apto para produccion orientada al publico sin filtros externos.
- El formato `.vklm` es propietario de vkllm: no hay interoperabilidad con el ecosistema estandar (safetensors, GGUF) ni con motores ampliamente adoptados.
- Sin descargas ni likes en el momento de la consulta: no hay validacion independiente de la calidad de las cuantizaciones ni de la fidelidad al modelo base.
- No se documentan idiomas soportados, contexto maximo, sesgos conocidos ni tasas de alucinacion.
- El rendimiento medido (~34 tok/s) corresponde a un unico hardware y a decodificacion greedy; no hay datos de concurrencia ni de latencia bajo carga.
- El offloading a NVMe introduce dependencia de la velocidad del disco y puede degradar el throughput en configuraciones con expertos frios.
- El modelo base Qwen4-35B-A3B es de diciembre de 2026 segun la fecha del repositorio; verificar la vigencia de la licencia Apache-2.0 y de las condiciones de uso del modelo base antes de un despliegue comercial.
- El autor no publica el pipeline ni la configuracion de generacion recomendada, lo que dificulta reproducir resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Topurrra/Qwen4-35B-A3B-VKLM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor vkllm: https://github.com/topurrra/vkllm
- Heretic (abliteracion): no disponible enlace directo en la informacion proporcionada
- Paper, blog o demo del modelo: no disponible
