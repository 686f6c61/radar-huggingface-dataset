# RedHatAI/Qwen4-35B-A3B-FP8-MoNe20

## Resumen
Qwen4-35B-A3B-FP8-MoNE20 es una version comprimida del modelo MoE multimodal Qwen4-35B-A3B de Alibaba Cloud, publicada por Red Hat AI en colaboracion con Nebius y Nvidia. Combina la cuantizacion FP8 en bloque de los expertos enrutados con una poda estructurada de expertos mediante MoNE (Mixture of Novices and Experts) con una tasa de esparsidad del 20 %. El objetivo es reducir el numero de expertos completos que se ejecutan en tiempo de inferencia para aumentar el throughput, reducir el peso del modelo y liberar memoria para cache KV.

El modelo acepta texto, imagen y video como entrada y produce texto, lo que lo situa en la categoria de modelos multimodales de razonamiento y agentes. Su relevancia inmediata radica en que ofrece una recuperacion de accuracy del 98 % en GPQA Diamond y SWE-bench Verified respecto al modelo base sin comprimir, con una ventana de contexto de 262 144 tokens y despliegue en una sola GPU mediante tensor-parallel-size 1. Los pesos completos declarados en el Hub suman 50,4 miles de millones de parametros.

El modelo se publica bajo licencia Apache 2.0 y esta orientado a cargas de trabajo agenticas (SWE-bench, tool calling) y de razonamiento general, aunque la recuperacion en benchmarks de conocimiento puro como MMLU-Pro baja al 92 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE multimodal) |
| Parametros totales | 50.410.154.643 (metadatos del Hub) |
| Parametros activos | 35B-A3B (3B activos segun el identificador del modelo base; dato no detallado en la model card) |
| Longitud de contexto | 262 144 tokens (configurado en el comando de despliegue) |
| Tipos de cuantizacion | FP8 en bloque para expertos enrutados; pesos en compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) y capacidad multimodal de entrada (texto, imagen y video), implementado en la clase `Qwen4MoeForConditionalGeneration`. La compression se aplica en dos frentes: cuantizacion FP8 en bloque de los expertos enrutados y poda estructurada con MoNE, que sustituye expertos redundantes por aproximaciones de bajo coste computacional (novices). A diferencia de tecnicas como REAP, MoNE reduce el numero de expertos completos que se ejecutan en tiempo de inferencia, lo que se traduce en menos GPU necesarias y mas espacio disponible para cache KV.

La calibracion se realizo con una mezcla de dos conjuntos: RazorCal (2 048 muestras, 2 226 489 tokens) y Qwen4-35B-A3B-swesmith-traces (124 muestras, 2 500 064 tokens), orientada a razonamiento general y trazas de SWE-bench. La receta usada es `MoNePruningModifier(sparsity=0.20)` de LLM-Compressor con `moe_calibrate_all_experts=False`. No se detallan en la informacion proporcionada el numero de tokens de preentrenamiento del modelo base ni si hubo fases de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento en modo think con control de esfuerzo (`enable_thinking` y `reasoning_effort` configurable, por ejemplo `xhigh`).
- Comprension de imagen y video como entrada, con salida en texto (pipeline image-text-to-text).
- Tool calling y function calling nativos, con parser dedicado `qwen4` y `--enable-auto-tool-choice`.
- Razonamiento agéntico multi-paso, validado en SWE-bench Verified con un 73,6 % pass@1.
- Razonamiento cientifico y resolucion de problemas complejos (GPQA Diamond 83,8 % pass@1).
- Soporte de ventana de contexto larga de hasta 262 144 tokens y prefix caching en vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Agentes de ingenieria de software: con un 73,6 % pass@1 en SWE-bench Verified y tool calling nativo, el modelo puede resolver issues reales sobre repositorios, generar parches y ejecutar bucles de test-correccion dentro de pipelines de CI/CD.
- Asistente de investigacion cientifica: su 83,8 % en GPQA Diamond lo hace adecuado para responder preguntas de nivel doctoral en fisica, quimica y biologia, integrado en herramientas de analisis documental.
- Automatizacion de atencion al cliente multimodal: al aceptar imagen y video de entrada, puede procesar capturas de pantalla o grabaciones enviadas por el usuario y responder con instrucciones concretas en conversaciones multi-turno de hasta 262 144 tokens.
- Analisis de documentacion tecnica con imagenes: extraccion de informacion de diagramas de arquitectura, planos o tablas escaneadas y generacion de resumenes o codigo asociado.
- Revision de codigo automatizada en produccion: el soporte de tool calling y el parser `qwen4` permiten conectarlo a linters, ejecutores de tests y sistemas de control de versiones para revisiones de pull requests.
- Agentes de automatizacion de navegador o escritorio: con razonamiento multi-paso y entrada visual, puede interpretar capturas de pantalla y decidir acciones sucesivas en flujos de trabajo.
- Despliegue en una sola GPU para inferencia de alta concurrencia: la combinacion de FP8, esparsidad MoNE del 20 % y tensor-parallel-size 1 reduce el numero de GPU necesarias y libera memoria para cache KV, lo que resulta util en entornos con presupuesto de hardware limitado.
- Procesamiento de video para moderacion o etiquetado: la entrada de video permite clasificar y describir contenido audiovisual en pipelines de revision de contenido.

## Benchmarks y rendimiento

| Benchmark | Qwen/Qwen4-35B-A3B | RedHatAI/Qwen4-35B-A3B-FP8-MoNE20 | Recuperacion |
|---|---:|---:|---:|
| GPQA Diamond (pass@1) | 85,9 % | 83,8 % | 98,0 % |
| MMLU-Pro (pass@1) | 85,6 % | 79,1 % | 92,0 % |
| SWE-bench Verified (pass@1) | 75,0 % | 73,6 % | 98,0 % |

El objetivo declarado de la regresion era recuperar el 95 % en tareas agenticas y el 90 % en el resto. Se cumple en GPQA Diamond y SWE-bench Verified, pero MMLU-Pro se queda en el 92 %, por debajo del 95 % fijado para tareas no agenticas. La model card atribuye la menor recuperacion en conocimiento puro a la mezcla de calibracion, centrada en razonamiento general y trazas de SWE-bench.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 53,8 GB en disco con pesos FP8; con 50,4 mil millones de parametros en FP8 el peso teorico ronda los 50 GB, a lo que hay que sumar cache KV y overhead de runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada; el despliegue de referencia usa `--tensor-parallel-size 1`, lo que indica que cabe en una sola GPU de gama alta con suficiente memoria.
- GPU de consumo: no disponible. Con pesos de aproximadamente 50 GB en FP8 no cabe en tarjetas consumer de 24 GB sin cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM con los cambios del PR vllm#77731 (obligatorio para el mejor rendimiento segun la model card), con `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice`, `--enable-prefix-caching` y `--max-model-len 262144`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card afirma que MoNE aumenta el throughput y reduce el numero de GPU, pero no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | MMLU-Pro | SWE-bench Verified | Licencia | Formato |
|---|---|---|---:|---:|---:|---|---|
| RedHatAI/Qwen4-35B-A3B-FP8-MoNE20 | 50,4 B totales (3 B activos segun identificador) | 262 144 | 83,8 % | 79,1 % | 73,6 % | Apache 2.0 | safetensors FP8 |
| Qwen/Qwen4-35B-A3B | 50,4 B totales | no disponible | 85,9 % | 85,6 % | 75,0 % | no disponible | safetensors |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | safetensors FP8 |

Las unicas alternativas con datos comparables en la informacion proporcionada son el modelo base Qwen4-35B-A3B y su variante FP8 sin poda, que actua como modelo de partida del script de compression. No se dispone de datos de otros modelos de la misma categoria para comparar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias
- Sensibilidad a la mezcla de calibracion: MoNE depende del dataset de calibracion; con la mezcla usada se pierde un 8 % de rendimiento en MMLU-Pro frente al modelo base, por lo que conviene recalibrar con datos representativos del dominio objetivo.
- Riesgo de alucinacion: es un modelo generativo de razonamiento y codigo sin mecanismo de verificacion integrado; sus respuestas deben validarse en entornos de produccion.
- Idiomas soportados no declarados en la ficha del Hub, por lo que no se puede garantizar calidad multilingue fuera del ingles sin evaluacion previa.
- Contexto efectivo: aunque se configura `--max-model-len 262144`, el rendimiento en contextos muy largos no se documenta.
- Requiere una version concreta de vLLM (PR #77731) y el formato compressed-tensors; no se documenta compatibilidad con llama.cpp u otros runtimes.
- Capacidad multimodal: aunque el pipeline es image-text-to-text, el comando de despliegue de referencia usa `--language-model-only`, por lo que el modo multimodal no esta guiado en ese ejemplo.
- Licencia Apache 2.0: permite uso comercial e modificacion con atribucion y conservacion del aviso de licencia; revisar las obligaciones de la licencia del modelo base si el desarrollo derivado las exige.
- Datos de hardware, latencia y throughput no publicados; el dimensionamiento debe hacerse por medicion propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-FP8-MoNE20
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper MoNE: https://arxiv.org/abs/2507.00390
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Paper SWE-smith: https://arxiv.org/abs/2504.21798
- Dataset RazorCal: https://huggingface.co/datasets/inference-optimization/RazorCal
- Dataset Qwen4-35B-A3B-swesmith-traces: https://huggingface.co/datasets/inference-optimization/Qwen4-35B-A3B-swesmith-traces
- PR de LLM-Compressor con los scripts: https://github.com/vllm-project/llm-compressor/pull/3745
- PR de vLLM para el despliegue: https://github.com/vllm-project/vllm/pull/77731
- Red Hat AI: https://www.redhat.com/en/artificial-intelligence
- Perfil de Nebius en Hugging Face: https://huggingface.co/nebius
- Perfil de Nvidia en Hugging Face: https://huggingface.co/nvidia
